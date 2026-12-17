"""Convert the Season 22 Login Scene (World95 - ships at sea) and Character Select Scene
(World94 - purple forest, waterfalls & pedestal) into MuWeb terrain JSON + BMD models,
including the decrypted Camera_Angle_Position.bmd from each world.
"""
from __future__ import annotations

import base64
import json
import math
import re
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
    95: "login",       # Season 22 Login Scene (Ships at sea)
    94: "charselect",  # Season 22 Character Select Scene (Purple forest & pedestal)
}


def read_camera_config(path: Path) -> dict:
    """Decrypt and parse MU Season 22 Camera_Angle_Position.bmd (MAP\\x01 ModulusCryptor)."""
    if not path or not path.exists():
        return {}
    raw = path.read_bytes()
    dec = decrypt_modulus_cryptor(raw[4:]) if raw[:4] == b"MAP\x01" else raw
    text = dec.decode("latin-1", errors="replace")
    section = ""
    cfg: Dict[str, dict] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m_sec = re.match(r"^\[(.+)\]$", line)
        if m_sec:
            section = m_sec.group(1).strip()
            cfg[section] = {}
            continue
        if "=" in line and section:
            k, v = line.split("=", 1)
            try:
                cfg[section][k.strip()] = float(v.strip())
            except ValueError:
                cfg[section][k.strip()] = v.strip()
    return cfg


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
    light_rgb = parse_ozb_lightmap(light_p).tobytes() if light_p else bytes([220]) * (65536 * 3)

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

    raw_obj = find_ci_multi(wdirs, f"EncTerrain{world}.obj").read_bytes()
    obj_dec = decrypt_modulus_cryptor(raw_obj[4:]) if raw_obj[:4] == b"OBJ\x01" else map_file_decrypt(raw_obj)
    ver, _, count = struct.unpack_from("<BBh", obj_dec, 0)
    rec_size = {0: 30, 1: 32, 2: 33, 3: 45, 4: 46, 5: 54}[ver]
    objects = []
    used: Set[int] = set()
    off = 4
    for _ in range(count):
        otype, px, py, pz, ax, ay, az, sc = struct.unpack_from("<h7f", obj_dec, off)
        off += rec_size
        if not all(math.isfinite(x) and abs(x) < 1e6 for x in (px, py, pz, ax, ay, az, sc)):
            continue
        if sc <= 0.001:
            continue
        objects.append([
            otype, round(px, 1), round(py, 1), round(pz, 1),
            round(ax, 1), round(ay, 1), round(az, 1), round(sc, 3),
        ])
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

    # Mark MU additive glow/lightbeam textures (*_r) for AdditiveBlending in BMDLoader
    for stem, meta in tex_manifest.items():
        if stem.endswith("_r") or "sunshin" in stem or "light" in stem or "beam" in stem:
            meta["additive"] = True

    cam_cfg = read_camera_config(find_ci_multi(wdirs, "Camera_Angle_Position.bmd"))

    data = {
        "mapId": world - 1,
        "name": name,
        "size": 256,
        "scale": 100,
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
        "cameraConfig": cam_cfg,
    }
    (out / "terrain.json").write_text(json.dumps(data, allow_nan=False), encoding="utf-8")
    print(f"World{world} ({name}): {len(tile_map)} tiles, {len(models)}/{len(used)} models, {len(objects)} objects, cam={bool(cam_cfg)}")


if __name__ == "__main__":
    for w, n in SCENES.items():
        convert_scene(w, n)
