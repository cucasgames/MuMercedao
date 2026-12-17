"""Convert the Season 22 Login Scene (World74 - ships at sea) and Character Select Scene
(World75 - purple forest & waterfalls) into MuWeb terrain JSON + BMD models.

Object naming in these scene maps follows the generic MU rule: type T -> ObjectNN.bmd (NN = T + 1).
"""
from __future__ import annotations

import base64
import json
import struct
import sys
from pathlib import Path
from typing import Dict, Set

sys.path.insert(0, str(Path(__file__).parent))
from build_assets import (  # noqa: E402
    OUT_CLIENT, WORLD1_TILE_FILES, convert_ozj_to_jpg, convert_ozt_to_png, export_bmd,
    find_ci_multi, parse_ozb_height, parse_ozb_lightmap, s22_dirs,
)
from mu_crypto import decrypt_modulus_cryptor, map_file_decrypt  # noqa: E402

SCENES = {
    74: "login",      # WD_73 New Login Scene (ships)
    75: "charselect", # WD_74 New Character Scene (purple forest)
}


def read_cws(path: Path):
    """CameraWalk script: 'CWS\\0', int count, then {int tileIdx, float x,y,z, int delay, float accel, float distLevel}."""
    if not path or not path.exists():
        return []
    raw = path.read_bytes()
    if raw[:3] != b"CWS":
        return []
    count = struct.unpack_from("<i", raw, 4)[0]
    pts = []
    off = 8
    for _ in range(count):
        idx, x, y, z, delay, accel, dist = struct.unpack_from("<i3fiff", raw, off)
        off += 28
        pts.append({"x": x, "y": y, "z": z, "delay": delay, "accel": accel, "dist": dist})
    return pts


def convert_scene(world: int, name: str) -> None:
    wdirs = s22_dirs(f"World{world}")
    odirs = s22_dirs(f"Object{world}")
    out = OUT_CLIENT / "maps" / name
    out.mkdir(parents=True, exist_ok=True)

    raw_map = find_ci_multi(wdirs, f"EncTerrain{world}.map").read_bytes()
    map_dec = decrypt_modulus_cryptor(raw_map[4:]) if raw_map[:4] == b"MAP\x01" else map_file_decrypt(raw_map)
    layer1 = map_dec[2: 2 + 65536]
    layer2 = map_dec[2 + 65536: 2 + 131072]
    alpha = map_dec[2 + 131072: 2 + 196608]
    height = parse_ozb_height(find_ci_multi(wdirs, "TerrainHeight.OZB"))
    light_p = find_ci_multi(wdirs, "TerrainLight.OZB")
    light_rgb = parse_ozb_lightmap(light_p).tobytes() if light_p else bytes([255]) * (65536 * 3)

    tile_map: Dict[str, str] = {}
    tiles_out = out / "tiles"
    tiles_out.mkdir(parents=True, exist_ok=True)
    for tid in sorted(set(layer1) | set(layer2)):
        fname = WORLD1_TILE_FILES.get(tid)
        src = find_ci_multi(wdirs, fname) if fname else None
        if not src:
            continue
        if fname.lower().endswith(".ozj"):
            out_name = f"tile_{tid}.jpg"
            convert_ozj_to_jpg(src, tiles_out / out_name)
        else:
            out_name = f"tile_{tid}.png"
            convert_ozt_to_png(src, tiles_out / out_name)
        tile_map[str(tid)] = f"assets/maps/{name}/tiles/{out_name}"

    obj_dec = map_file_decrypt(find_ci_multi(wdirs, f"EncTerrain{world}.obj").read_bytes())
    ver, _, count = struct.unpack_from("<BBh", obj_dec, 0)
    rec_size = {0: 30, 1: 32, 2: 33, 3: 45, 4: 46, 5: 54}[ver]
    objects = []
    used: Set[int] = set()
    off = 4
    for _ in range(count):
        otype, px, py, pz, ax, ay, az, sc = struct.unpack_from("<h7f", obj_dec, off)
        off += rec_size
        objects.append([otype, round(px, 1), round(py, 1), round(pz, 1),
                        round(ax, 1), round(ay, 1), round(az, 1), round(sc, 3)])
        used.add(otype)

    tex_manifest: Dict[str, dict] = {}
    models: Dict[str, str] = {}
    bmd_out = OUT_CLIENT / "models" / f"object{world}"
    tex_out = OUT_CLIENT / "textures" / f"object{world}"
    for otype in sorted(used):
        fname = f"Object{otype + 1:02d}.bmd"
        src = find_ci_multi(odirs, fname)
        if src and export_bmd(src, bmd_out / fname.lower(), odirs + wdirs, tex_out, tex_manifest):
            models[str(otype)] = f"assets/models/object{world}/{fname.lower()}"

    data = {
        "mapId": world - 1, "name": name, "size": 256, "scale": 100,
        "att": base64.b64encode(bytes(65536)).decode("ascii"),
        "layer1": base64.b64encode(layer1).decode("ascii"),
        "layer2": base64.b64encode(layer2).decode("ascii"),
        "alpha": base64.b64encode(alpha).decode("ascii"),
        "height": base64.b64encode(height).decode("ascii"),
        "light": base64.b64encode(light_rgb).decode("ascii"),
        "tiles": tile_map,
        "objectModels": models,
        "objectTextures": tex_manifest,
        "objectTextureDir": f"assets/textures/object{world}",
        "objects": objects,
        "cameraWalk": read_cws(find_ci_multi(wdirs, f"CWScript{world}.cws")),
    }
    (out / "terrain.json").write_text(json.dumps(data), encoding="utf-8")
    print(f"World{world} ({name}): {len(tile_map)} tiles, {len(models)}/{len(used)} models, {len(objects)} objects")


if __name__ == "__main__":
    for w, n in SCENES.items():
        convert_scene(w, n)
