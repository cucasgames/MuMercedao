"""Master IGCN Season 22 -> MuWeb 3D Asset & Database Pipeline.

Sources:
  - 3D Models, Textures, Terrains, Audio: IGCN Season 22 Full Client + Client Patch overlay
  - Game Database (Items, Monsters, Spawns, Skills, Shops, Formulas): IGCN Season 22 Server XMLs
  - HUD Item Icons (.gif): Server ItemIcons cache (optional)
"""

from __future__ import annotations
import base64
import io
import json
import shutil
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from mu_crypto import (
    bux_convert,
    decrypt_bmd_to_plain,
    decrypt_modulus_cryptor,
    map_file_decrypt,
    parse_bmd_metadata,
)

ROOT = Path(__file__).resolve().parents[2]
IGCN_ROOT = ROOT / "IGCN" / "IGC.Server Suite-FULL-22.1.1.0 T2"
S22_CLIENT = IGCN_ROOT / "Client" / "Cliente Test Season 22" / "Data"
S22_PATCH = IGCN_ROOT / "Client" / "Client Patch" / "Data"
S22_SERVER = IGCN_ROOT / "Server" / "Files" / "Data"
ICONS_SRC = ROOT / "MuSoloRZ" / "server-files" / "Data" / "ItemIcons"

OUT_CLIENT = ROOT / "mu-web" / "client" / "assets"
OUT_SERVER = ROOT / "mu-web" / "server" / "data"

WORLD1_OBJECT_NAMES: Dict[int, str] = {
    0: "Tree01", 1: "Tree02", 2: "Tree03", 3: "Tree04", 4: "Tree05",
    5: "Tree06", 6: "Tree07", 7: "Tree08", 8: "Tree09", 9: "Tree10",
    10: "Tree11", 11: "Tree12", 12: "Tree13",
    20: "Grass01", 21: "Grass02", 22: "Grass03", 23: "Grass04",
    24: "Grass05", 25: "Grass06", 26: "Grass07", 27: "Grass08",
    30: "Stone01", 31: "Stone02", 32: "Stone03", 33: "Stone04", 34: "Stone05",
    40: "StoneStatue01", 41: "StoneStatue02", 42: "StoneStatue03", 43: "SteelStatue01",
    44: "Tomb01", 45: "Tomb02", 46: "Tomb03",
    50: "FireLight01", 51: "FireLight02", 52: "BonFire01",
    55: "DoungeonGate01", 56: "MerchantAnimal01", 57: "MerchantAnimal02",
    58: "TreasureDrum01", 59: "TreasureChest01", 60: "Shop01",
    65: "SteelWall01", 66: "SteelWall02", 67: "SteelWall03", 68: "SteelDoor01",
    69: "StoneWall01", 70: "StoneWall02", 71: "StoneWall03",
    72: "StoneWall04", 73: "StoneWall05", 74: "StoneWall06",
    75: "StoneMuWall01", 76: "StoneMuWall02", 77: "StoneMuWall03", 78: "StoneMuWall04",
    80: "Bridge01", 81: "Fence01", 82: "Fence02", 83: "Fence03", 84: "Fence04",
    85: "BridgeStone01", 90: "StreetLight01",
    91: "Cannon01", 92: "Cannon02", 93: "Cannon03",
    95: "Curtain01", 96: "Sign01", 97: "Sign02",
    98: "Carriage01", 99: "Carriage02", 100: "Carriage03", 101: "Carriage04",
    102: "Straw01", 103: "Straw02",
    105: "Waterspout01", 106: "Well01", 107: "Well02", 108: "Well03", 109: "Well04",
    110: "Hanging01", 111: "Stair01",
    115: "House01", 116: "House02", 117: "House03", 118: "House04", 119: "House05",
    120: "Tent01",
    121: "HouseWall01", 122: "HouseWall02", 123: "HouseWall03",
    124: "HouseWall04", 125: "HouseWall05", 126: "HouseWall06",
    127: "HouseEtc01", 128: "HouseEtc02", 129: "HouseEtc03",
    130: "Light01", 131: "Light02", 132: "Light03", 133: "PoseBox01",
    140: "Furniture01", 141: "Furniture02", 142: "Furniture03", 143: "Furniture04",
    144: "Furniture05", 145: "Furniture06", 146: "Furniture07",
    150: "Candle01", 151: "Beer01", 152: "Beer02", 153: "Beer03",
}

WORLD1_TILE_FILES: Dict[int, str] = {
    0: "TileGrass01.OZJ",
    1: "TileGrass02.OZJ",
    2: "TileGround01.OZJ",
    3: "TileGround02.OZJ",
    4: "TileGround03.OZJ",
    5: "TileWater01.OZJ",
    6: "TileWood01.OZJ",
    7: "TileRock01.OZJ",
    8: "TileRock02.OZJ",
    9: "TileRock03.OZJ",
    10: "TileRock04.OZJ",
    11: "TileRock05.OZJ",
    12: "TileRock06.OZJ",
    13: "TileRock07.OZJ",
    30: "TileGrass01.OZT",
    31: "TileGrass02.OZT",
    32: "TileGrass03.OZT",
}

_DIR_INDEX: Dict[Path, Dict[str, Path]] = {}


def index_dir(folder: Path) -> Dict[str, Path]:
    if folder not in _DIR_INDEX:
        idx: Dict[str, Path] = {}
        if folder.exists():
            for p in folder.iterdir():
                if p.is_file():
                    idx[p.name.lower()] = p
        _DIR_INDEX[folder] = idx
    return _DIR_INDEX[folder]


def find_ci_multi(folders: List[Path], filename: str) -> Optional[Path]:
    key = filename.lower()
    for folder in folders:
        p = index_dir(folder).get(key)
        if p:
            return p
    return None


def s22_dirs(sub: str) -> List[Path]:
    """Return [ClientPatch/Data/<sub>, ClientFull/Data/<sub>] so Patch overrides Full."""
    return [S22_PATCH / sub, S22_CLIENT / sub]


def convert_ozj_to_jpg(src: Path, dst: Path) -> None:
    raw = src.read_bytes()
    jpg_bytes = raw[24:] if len(raw) > 24 else raw
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(jpg_bytes)


def convert_ozt_to_png(src: Path, dst: Path) -> None:
    raw = src.read_bytes()
    img = Image.open(io.BytesIO(raw[4:])).convert("RGBA")
    dst.parent.mkdir(parents=True, exist_ok=True)
    img.save(dst, format="PNG")


def convert_texture_for_bmd(
    tex_name: str,
    search_dirs: List[Path],
    out_dir: Path,
    manifest: Dict[str, dict],
) -> Optional[str]:
    clean = tex_name.replace("\\", "/").split("/")[-1].strip()
    if not clean:
        return None
    stem = Path(clean).stem.lower()
    if stem in manifest:
        return manifest[stem]["file"]

    ext_orig = Path(clean).suffix.lower()
    candidates = (
        [f"{stem}.ozt", f"{stem}.tga", f"{stem}.ozj", f"{stem}.jpg", f"{stem}.png"]
        if ext_orig == ".tga"
        else [f"{stem}.ozj", f"{stem}.jpg", f"{stem}.ozt", f"{stem}.tga", f"{stem}.png"]
    )
    for folder in search_dirs:
        idx = index_dir(folder)
        for cand in candidates:
            src = idx.get(cand)
            if not src:
                continue
            try:
                if cand.endswith(".ozj"):
                    out_file = f"{stem}.jpg"
                    convert_ozj_to_jpg(src, out_dir / out_file)
                    manifest[stem] = {"file": out_file, "alpha": False}
                    return out_file
                elif cand.endswith(".ozt"):
                    out_file = f"{stem}.png"
                    convert_ozt_to_png(src, out_dir / out_file)
                    manifest[stem] = {"file": out_file, "alpha": True}
                    if ext_orig == ".tga":
                        manifest[f"{stem}.tga"] = manifest[stem]
                    return out_file
                elif cand.endswith(".tga"):
                    out_file = f"{stem}.png"
                    img = Image.open(src).convert("RGBA")
                    out_dir.mkdir(parents=True, exist_ok=True)
                    img.save(out_dir / out_file, format="PNG")
                    manifest[stem] = {"file": out_file, "alpha": True}
                    if ext_orig == ".tga":
                        manifest[f"{stem}.tga"] = manifest[stem]
                    return out_file
                else:
                    out_file = f"{stem}{src.suffix.lower()}"
                    out_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, out_dir / out_file)
                    manifest[stem] = {"file": out_file, "alpha": cand.endswith(".png")}
                    return out_file
            except Exception as exc:
                print(f"  [warn] failed texture {src.name}: {exc}")
    return None


def export_bmd(
    src_path: Optional[Path],
    dst_path: Path,
    tex_search_dirs: List[Path],
    tex_out_dir: Path,
    tex_manifest: Dict[str, dict],
) -> bool:
    if not src_path or not src_path.exists():
        return False
    try:
        raw = src_path.read_bytes()
        plain = decrypt_bmd_to_plain(raw)
        _, _, _, _, textures = parse_bmd_metadata(plain)
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        dst_path.write_bytes(plain)
        for t in textures:
            convert_texture_for_bmd(t, tex_search_dirs, tex_out_dir, tex_manifest)
        return True
    except Exception as exc:
        print(f"  [warn] failed BMD {src_path.name}: {exc}")
        return False


def parse_ozb_height(path: Path) -> bytes:
    raw = path.read_bytes()
    if len(raw) == 66618:
        return raw[4 + 1078 : 4 + 1078 + 65536]
    img = Image.open(io.BytesIO(raw[4:])).convert("L").resize((256, 256))
    return img.tobytes()


def parse_ozb_lightmap(path: Path) -> Image.Image:
    raw = path.read_bytes()
    bmp_data = raw[4:]
    if len(bmp_data) >= 54 + 256 * 256 * 3 and bmp_data[:2] == b"BM":
        pixels = bytearray(256 * 256 * 3)
        body = bmp_data[54:]
        for i in range(256 * 256):
            pixels[i * 3] = body[i * 3 + 2]
            pixels[i * 3 + 1] = body[i * 3 + 1]
            pixels[i * 3 + 2] = body[i * 3]
        return Image.frombytes("RGB", (256, 256), bytes(pixels))
    return Image.open(io.BytesIO(bmp_data)).convert("RGB").resize((256, 256))


def convert_world1() -> dict:
    print("1/5 Converting Season 22 World1 (Lorencia) terrain, tiles, and 3D objects...")
    w1_dirs = s22_dirs("World1")
    obj1_dirs = s22_dirs("Object1")
    w1_out = OUT_CLIENT / "maps" / "world1"
    w1_out.mkdir(parents=True, exist_ok=True)
    OUT_SERVER.mkdir(parents=True, exist_ok=True)

    # Official unencrypted IGCN Server ATT (exact 256x256 8-bit walkability + safezone!)
    srv_att_path = S22_SERVER / "Map" / "Terrains" / "00_Lorencia.att"
    if srv_att_path.exists():
        srv_att_raw = srv_att_path.read_bytes()
        att_grid = srv_att_raw[len(srv_att_raw) - 65536 :]
    else:
        raw_att = find_ci_multi(w1_dirs, "EncTerrain1.att").read_bytes()
        if raw_att[:4] == b"ATT\x01":
            att_dec = bux_convert(decrypt_modulus_cryptor(raw_att[4:]))
            # 16-bit entries -> take low byte (flags 0x01=Safe, 0x04=NoMove, 0x08=NoGround)
            att_grid = bytes(att_dec[4 + i * 2] for i in range(65536))
        else:
            att_dec = bux_convert(map_file_decrypt(raw_att))
            att_grid = att_dec[4 : 4 + 65536]
    (OUT_SERVER / "world1_att.bin").write_bytes(att_grid)

    raw_map = find_ci_multi(w1_dirs, "EncTerrain1.map").read_bytes()
    if raw_map[:4] == b"MAP\x01":
        map_dec = decrypt_modulus_cryptor(raw_map[4:])
    else:
        map_dec = map_file_decrypt(raw_map)
    layer1 = map_dec[2 : 2 + 65536]
    layer2 = map_dec[2 + 65536 : 2 + 131072]
    alpha = map_dec[2 + 131072 : 2 + 196608]

    height = parse_ozb_height(find_ci_multi(w1_dirs, "TerrainHeight.OZB"))
    light_img = parse_ozb_lightmap(find_ci_multi(w1_dirs, "TerrainLight.OZB"))
    light_img.save(w1_out / "lightmap.png", format="PNG")
    light_rgb = light_img.tobytes()

    used_tiles = sorted(set(layer1) | set(layer2))
    tile_map: Dict[str, str] = {}
    tiles_out = w1_out / "tiles"
    tiles_out.mkdir(parents=True, exist_ok=True)
    for tid in used_tiles:
        fname = WORLD1_TILE_FILES.get(tid)
        if not fname:
            continue
        src = find_ci_multi(w1_dirs, fname)
        if not src:
            continue
        if fname.lower().endswith(".ozj"):
            out_name = f"tile_{tid}.jpg"
            convert_ozj_to_jpg(src, tiles_out / out_name)
        else:
            out_name = f"tile_{tid}.png"
            convert_ozt_to_png(src, tiles_out / out_name)
        tile_map[str(tid)] = f"assets/maps/world1/tiles/{out_name}"

    obj_dec = map_file_decrypt(find_ci_multi(w1_dirs, "EncTerrain1.obj").read_bytes())
    ver, _, count = struct.unpack_from("<BBh", obj_dec, 0)
    rec_size = {0: 30, 1: 32, 2: 33, 3: 45, 4: 46, 5: 54}[ver]
    objects = []
    used_types: Set[int] = set()
    off = 4
    for _ in range(count):
        otype, px, py, pz, ax, ay, az, scale = struct.unpack_from("<h7f", obj_dec, off)
        off += rec_size
        if otype not in WORLD1_OBJECT_NAMES:
            continue
        used_types.add(otype)
        objects.append([
            otype, round(px, 1), round(py, 1), round(pz, 1),
            round(ax, 1), round(ay, 1), round(az, 1), round(scale, 3),
        ])

    obj_tex_manifest: Dict[str, dict] = {}
    obj_models: Dict[str, str] = {}
    obj_bmd_out = OUT_CLIENT / "models" / "object1"
    obj_tex_out = OUT_CLIENT / "textures" / "object1"
    for otype in sorted(used_types):
        mname = WORLD1_OBJECT_NAMES[otype]
        aliases = [mname]
        if mname.lower().startswith("furniture"):
            aliases.append("Forniture" + mname[9:])
        if mname.lower() == "shop01":
            aliases.append("Ship01")
        found = None
        for cand in aliases:
            found = find_ci_multi(obj1_dirs, f"{cand}.bmd")
            if found:
                break
        if found:
            out_file = f"{mname.lower()}.bmd"
            if export_bmd(found, obj_bmd_out / out_file, obj1_dirs + w1_dirs, obj_tex_out, obj_tex_manifest):
                obj_models[str(otype)] = f"assets/models/object1/{out_file}"

    if "light_02" in obj_tex_manifest:
        obj_tex_manifest["light_02"]["additive"] = True
    flame = find_ci_multi(s22_dirs("Effect"), "Fire02.OZJ")
    if flame:
        convert_ozj_to_jpg(flame, obj_tex_out / "bridge-flame.jpg")

    terrain_data = {
        "mapId": 0, "name": "Lorencia", "size": 256, "scale": 100,
        "att": base64.b64encode(att_grid).decode("ascii"),
        "layer1": base64.b64encode(layer1).decode("ascii"),
        "layer2": base64.b64encode(layer2).decode("ascii"),
        "alpha": base64.b64encode(alpha).decode("ascii"),
        "height": base64.b64encode(height).decode("ascii"),
        "light": base64.b64encode(light_rgb).decode("ascii"),
        "tiles": tile_map,
        "objectModels": obj_models,
        "objectTextures": obj_tex_manifest,
        "objects": objects,
    }
    (w1_out / "terrain.json").write_text(json.dumps(terrain_data), encoding="utf-8")
    print(f"   S22 World1 OK: {len(tile_map)} tiles, {len(obj_models)} models, {len(objects)} objects")
    return {"objects": len(objects), "models": len(obj_models)}


def convert_player_library(node=None):
    """Convert all Player BMDs recursively. Preserve folders and discover complete bodies."""
    from audit_data import read_models, model
    from collections import defaultdict
    import re
    src_root = S22_CLIENT / "Player"
    models = OUT_CLIENT / "models" / "player"
    textures = OUT_CLIENT / "textures" / "player"
    lookup = [src_root, S22_CLIENT/"Item", S22_CLIENT/"Item"/"Texture"]
    inputs = sorted(p for p in src_root.rglob('*') if p.is_file() and p.suffix.lower()=='.bmd')
    if not inputs:
        raise FileNotFoundError(src_root)
    manifest, missing = {}, {}
    bodies = defaultdict(set)
    parts = {"helm","armor","pant","glove","boot"}
    rows = [{"src":p, "path":p.relative_to(src_root).as_posix().lower()} for p in inputs]
    if len(set(row["path"] for row in rows)) != len(rows):
        raise ValueError("Player paths collide when lowercased")
    def entries():
        for row in rows:
            yield row, row["src"].read_bytes()
    converted = []
    for row,plain in read_models(entries(),node):
        rel = row["path"]
        meta = model(plain)
        out = models/rel
        out.parent.mkdir(exist_ok=True,parents=True)
        out.write_bytes(plain)
        converted.append(rel)
        match = re.fullmatch(r"(helm|armor|pant|glove|boot)class(\d+)\.bmd",rel)
        if match and meta["triangulos"]:
            bodies[int(match[2])].add(match[1])
        for texture in parse_bmd_metadata(plain)[4]:
            if not convert_texture_for_bmd(texture,[row["src"].parent,*lookup],textures,manifest):
                missing.setdefault(rel,[]).append(texture)
    if len(converted)!=len(inputs):
        raise ValueError([(r["path"],r["nota"]) for r in rows if "nota" in r])
    complete = sorted(i for i,found in bodies.items() if found==parts)
    if not set(range(1,17)).issubset(complete):
        raise ValueError("Incomplete S22 class bodies")
    (OUT_CLIENT/"data").mkdir(exist_ok=True,parents=True)
    library = {"bodies":complete,"files":sorted(converted),"missingTextures":missing}
    (OUT_CLIENT/"data"/"player_library.json").write_text(json.dumps(library,indent=2),encoding="utf8")
    (OUT_CLIENT/"textures"/"player_manifest.json").write_text(json.dumps(manifest),encoding="utf8")
    print("Player:",len(converted),"models,",len(complete),"bodies,",len(manifest),"texture entries,",len(missing),"with unresolved textures")
    return library


def convert_lorencia_armor(node=None):
    """Armor stored in Item uses the player skeleton and material lookup."""
    from audit_data import read_models
    base = OUT_CLIENT / "textures"
    path = base / "player_manifest.json"
    manifest = json.loads(path.read_bytes())
    files = [{"src":S22_CLIENT/"Item"/file, "path":file.lower()}
             for file in ("GloveMale92.bmd","BootMale92.bmd")]
    completed = 0
    for row,plain in read_models(((r,r["src"].read_bytes()) for r in files),node):
        for texture in parse_bmd_metadata(plain)[4]:
            if not convert_texture_for_bmd(texture,[S22_CLIENT/"Item/texture"],base/"player",manifest):
                raise ValueError(texture)
        (OUT_CLIENT/"models/item"/row["path"]).write_bytes(plain)
        completed += 1
    if completed != len(files):
        raise ValueError("Incomplete Lorencia armor")
    path.write_bytes(json.dumps(manifest).encode())


def convert_players_and_items() -> dict:
    print("2/5 Converting Season 22 Player skeleton, class bodies, sets, weapons & wings...")
    p_dirs = s22_dirs("Player")
    i_dirs = s22_dirs("Item") + [S22_PATCH / "Item" / "Texture", S22_CLIENT / "Item" / "Texture"]
    i_out = OUT_CLIENT / "models" / "item"
    i_tex_out = OUT_CLIENT / "textures" / "item"
    i_manifest: Dict[str, dict] = {}
    exported_player = convert_player_library()["files"]

    i_out.mkdir(parents=True,exist_ok=True)
    convert_lorencia_armor()
    exported_items = []
    item_specs = [
        ("Sword", range(1, 20)),
        ("Axe", range(1, 9)),
        ("Mace", range(1, 10)),
        ("Spear", range(1, 7)),
        ("Bow", range(1, 9)),
        ("CrossBow", range(1, 7)),
        ("Staff", range(1, 10)),
        ("Shield", range(1, 15)),
        ("Wing", range(1, 7)),
    ]
    for prefix, rng in item_specs:
        for idx in rng:
            fname = f"{prefix}{idx:02d}.bmd"
            src = find_ci_multi(i_dirs, fname)
            if src and export_bmd(src, i_out / fname.lower(), i_dirs + p_dirs, i_tex_out, i_manifest):
                exported_items.append(fname.lower())

    (OUT_CLIENT / "textures" / "item_manifest.json").write_text(json.dumps(i_manifest), encoding="utf-8")
    print(f"   S22 Players & Items OK: {len(exported_player)} armor pieces, {len(exported_items)} weapons/wings")
    return {"player_parts": len(exported_player), "items": len(exported_items)}


def convert_skill_library(node=None):
    return _convert_visual_library("Skill",node)


def convert_effect_library(node=None):
    return _convert_visual_library("Effect",node)


def _convert_visual_library(folder,node):
    layer = folder.lower()
    from audit_data import read_models, model
    source = S22_CLIENT / folder
    models = OUT_CLIENT / "models" / layer
    textures = OUT_CLIENT / "textures" / layer
    directory = OUT_CLIENT / "data"
    for dest in (models, textures, directory):
        dest.mkdir(exist_ok=True, parents=True)
    manifest, library, legacy = {}, {}, []
    inputs, presets = [], {}
    for path in sorted(source.rglob("*")):
        suffix = path.suffix.lower()
        if suffix == ".bmd":
            if folder == "Skill" and path.name.lower() == "skill.bmd" and path.parent == source:
                data = path.read_bytes()
                if len(data) % 38:
                    raise ValueError("Unexpected legacy skill table")
                for off in range(0,len(data),38):
                    record = bux_convert(data[off:off+38])
                    name = record[:32].split(b"\0")[0].decode("cp949", "replace")
                    if name:
                        legacy.append({"slot":off//38, "name":name, "values":list(record[32:])})
            else:
                inputs.append({"src":path, "path":path.relative_to(source).as_posix().lower()})
        elif suffix == ".ein" and folder == "Effect":
            presets[path.relative_to(source).as_posix().lower()] = json.loads(path.read_bytes())
        elif suffix in (".ozj",".ozt"):
            stem = path.relative_to(source).with_suffix("").as_posix().lower()
            ext = ".jpg" if suffix == ".ozj" else ".tga"
            key = stem + ext
            if key in manifest:
                raise ValueError(f"Conflicting {folder} texture: {path}")
            out = stem + (".jpg" if suffix==".ozj" else ".png")
            convert = convert_ozj_to_jpg if suffix==".ozj" else convert_ozt_to_png
            (textures/out).parent.mkdir(exist_ok=True,parents=True)
            convert(path,textures/out)
            manifest[key] = {"file":out, "alpha":suffix==".ozt"}
    shared = [S22_CLIENT/n for n in ("Effect","Item/texture","Item","Monster","Object31","NPC","Object1","Object9","Skill","Item/Jewel/Texture")]
    def entries():
        for row in inputs:
            yield row,row["src"].read_bytes()
    for row,plain in read_models(entries(),node):
        path = row["path"]
        meta = model(plain)
        out = models/path
        out.parent.mkdir(exist_ok=True,parents=True)
        out.write_bytes(plain)
        refs = []
        for tex in parse_bmd_metadata(plain)[4]:
            key = tex.replace("\\","/").split("/")[-1].strip().lower()
            if not key:
                continue
            if key not in manifest:
                stem = Path(key).stem
                other = manifest.get(stem+".jpg") or manifest.get(stem+".tga")
                if other:
                    manifest[key] = other
                else:
                    fallback = {}
                    if not convert_texture_for_bmd(key,shared,textures,fallback):
                        raise ValueError(f"Missing texture {path}: {tex}")
                    manifest[key] = fallback[stem]
            refs.append(key)
        library[path] = {"meshes":meta["malhas"], "bones":meta["ossos"], "actions":meta["acoes"],
                         "frames":meta["quadros"], "textures":refs}
    if not inputs or len(inputs)!=len(library):
        raise ValueError([r for r in inputs if "nota" in r])
    payload = {"models":library}
    if folder == "Skill":
        xml = ET.parse(S22_SERVER/"Skills/SkillList.xml")
        icons = {el.get("Index"):int(el.get("IconNumber","-1")) for el in xml.iter("Skill")}
        convert_ozj_to_jpg(S22_CLIENT/"Interface/newui_skill00.OZJ",textures/"icons.jpg")
        payload.update(legacy=legacy,icons=icons)
    else:
        def resolve(effect):
            ref = Path(effect["Texture"].replace(chr(92),"/"))
            if ref.is_absolute() or ".." in ref.parts or ref.parts[0].lower() != "data":
                raise ValueError(ref)
            key = ref.with_suffix(".jpg" if ref.suffix.lower()==".ozj" else ".tga").name.lower()
            if key not in manifest:
                fallback = {}
                if not convert_texture_for_bmd(key,[S22_CLIENT/ref.parent.relative_to(ref.parts[0])],textures,fallback):
                    raise ValueError(ref)
                manifest[key] = fallback[Path(key).stem]
            effect["webTexture"] = manifest[key]["file"]
            for child in effect.get("Children") or []:
                resolve(child)
        payload["presets"] = {}
        for name,effect in presets.items():
            resolve(effect)
            dest = directory/"effect"/name
            dest.parent.mkdir(exist_ok=True,parents=True)
            dest.with_suffix(".json").write_text(json.dumps(effect,allow_nan=False),encoding="utf8")
            payload["presets"][name] = {k:effect[k] for k in ("Name","Type","Duration","Looping","webTexture")}
    (directory/f"{layer}_library.json").write_text(json.dumps(payload,indent=2),encoding="utf8")
    (OUT_CLIENT/f"textures/{layer}_manifest.json").write_text(json.dumps(manifest,sort_keys=True),encoding="utf8")
    print(folder,len(library),"models,",len(manifest),"texture keys,",len(presets),"presets")
    return library


def convert_monsters_and_npcs() -> dict:
    print("3/5 Converting Season 22 Lorencia Monsters and NPCs...")
    m_dirs = s22_dirs("Monster")
    n_dirs = s22_dirs("NPC")
    p_dirs = s22_dirs("Player")
    i_dirs = s22_dirs("Item")

    m_out = OUT_CLIENT / "models" / "monster"
    n_out = OUT_CLIENT / "models" / "npc"
    m_tex_out = OUT_CLIENT / "textures" / "monster"
    n_tex_out = OUT_CLIENT / "textures" / "npc"

    m_manifest: Dict[str, dict] = {}
    n_manifest: Dict[str, dict] = {}

    monster_files = [
        "Monster01.bmd", "Monster02.bmd", "Monster03.bmd", "Monster05.bmd",
        "Monster06.bmd", "Monster09.bmd", "Monster10.bmd", "Monster11.bmd",
        "Monster12.bmd", "Monster44.bmd",
    ]
    ok_m = 0
    for fn in monster_files:
        src = find_ci_multi(m_dirs, fn)
        if src and export_bmd(src, m_out / fn.lower(), m_dirs + i_dirs + p_dirs, m_tex_out, m_manifest):
            ok_m += 1

    npc_files = [
        "Girl01.bmd", "GirlHead01.bmd", "GirlUpper01.bmd", "GirlLower01.bmd",
        "GirlHead02.bmd", "GirlUpper02.bmd", "GirlLower02.bmd",
        "Man01.bmd", "ManHead01.bmd", "ManUpper01.bmd", "ManBoots01.bmd",
        "ManHead02.bmd", "ManUpper02.bmd", "ManBoots02.bmd",
        "Female01.bmd", "FemaleHead01.bmd", "FemaleUpper01.bmd", "FemaleLower01.bmd", "FemaleBoots01.bmd",
        "DeviasTrader01.bmd", "Elf01.bmd", "ElfWizard01.bmd", "Smith01.bmd", "Storage01.bmd",
    ]
    ok_n = 0
    for fn in npc_files:
        src = find_ci_multi(n_dirs, fn)
        if src and export_bmd(src, n_out / fn.lower(), n_dirs + m_dirs + p_dirs + i_dirs, n_tex_out, n_manifest):
            ok_n += 1

    (OUT_CLIENT / "textures" / "monster_manifest.json").write_text(json.dumps(m_manifest), encoding="utf-8")
    (OUT_CLIENT / "textures" / "npc_manifest.json").write_text(json.dumps(n_manifest), encoding="utf-8")
    print(f"   S22 Monsters & NPCs OK: {ok_m} monster models, {ok_n} NPC parts")
    return {"monsters": ok_m, "npcs": ok_n}


def copy_audio_and_icons() -> dict:
    print("4/5 Copying Season 22 Audio & Item Icons...")
    audio_out = OUT_CLIENT / "audio"
    audio_out.mkdir(parents=True, exist_ok=True)
    music_dirs = s22_dirs("Music")
    snd_dirs = s22_dirs("Sound")

    copied_audio = 0
    for dst_name, src_name in [
        ("bgm_lorencia.mp3", "MuTheme.mp3"),
        ("bgm_login.mp3", "login_theme.mp3"),
    ]:
        src = find_ci_multi(music_dirs, src_name)
        if src:
            shutil.copy2(src, audio_out / dst_name)
            copied_audio += 1

    for dst_name, src_name in [
        ("sfx_jewel.wav", "eGem.wav"),
        ("sfx_levelup.wav", "pLevelUp.wav"),
        ("sfx_swing.wav", "eSwingLightSword.wav"),
        ("sfx_potion.wav", "pDrink.wav"),
        ("sfx_zen.wav", "pDropMoney.wav"),
        ("sfx_click.wav", "iButtonClick.wav"),
        ("sfx_bull_atk.wav", "mBullAttack1.wav"),
        ("sfx_spider.wav", "mSpider1.wav"),
    ]:
        src = find_ci_multi(snd_dirs, src_name)
        if src:
            shutil.copy2(src, audio_out / dst_name)
            copied_audio += 1

    icons_out = OUT_CLIENT / "icons"
    copied_icons = 0
    if ICONS_SRC.exists():
        for sec in range(16):
            sdir = ICONS_SRC / str(sec)
            if not sdir.exists():
                continue
            ddir = icons_out / str(sec)
            ddir.mkdir(parents=True, exist_ok=True)
            for p in sdir.glob("*.gif"):
                stem = p.stem.lstrip("0") or "0"
                if stem.isdigit() and int(stem) <= 60:
                    shutil.copy2(p, ddir / f"{int(stem)}.gif")
                    copied_icons += 1

    print(f"   Audio & Icons OK: {copied_audio} S22 audio files, {copied_icons} item icons")
    return {"audio": copied_audio, "icons": copied_icons}


MONSTER_MODEL_MAP: Dict[int, dict] = {
    0: {"model": "monster01.bmd", "scale": 0.95, "tint": 0xFFFFFF},
    1: {"model": "monster02.bmd", "scale": 0.90, "tint": 0xFFFFFF},
    2: {"model": "monster03.bmd", "scale": 0.85, "tint": 0xFFFFFF},
    3: {"model": "monster10.bmd", "scale": 0.85, "tint": 0xFFFFFF},
    4: {"model": "monster01.bmd", "scale": 1.15, "tint": 0xFF8877},
    6: {"model": "monster05.bmd", "scale": 0.95, "tint": 0xCCAAFF},
    7: {"model": "monster11.bmd", "scale": 1.10, "tint": 0xFFFFFF},
    14: {"model": "monster06.bmd", "scale": 0.98, "tint": 0xE6E0D0},
    42: {"model": "monster44.bmd", "scale": 1.65, "tint": 0xFF5533},
    43: {"model": "monster03.bmd", "scale": 1.15, "tint": 0xFFD740},
}

NPC_MODEL_MAP: Dict[int, dict] = {
    240: {"name": "Safety Guardian", "role": "vault", "shopId": None, "parts": ["storage01.bmd"]},
    251: {"name": "Hanzo the Blacksmith", "role": "shop", "shopId": "hanzo", "parts": ["smith01.bmd"]},
    255: {"name": "Lumen the Barmaid", "role": "shop", "shopId": "lumen", "parts": ["girl01.bmd", "girlhead01.bmd", "girlupper01.bmd", "girllower01.bmd"]},
    254: {"name": "Pasi the Mage", "role": "shop", "shopId": "pasi", "parts": ["female01.bmd", "femalehead01.bmd", "femaleupper01.bmd", "femalelower01.bmd", "femaleboots01.bmd"]},
    253: {"name": "Potion Girl Amy", "role": "shop", "shopId": "lumen", "parts": ["girl01.bmd", "girlhead02.bmd", "girlupper02.bmd", "girllower02.bmd"]},
    250: {"name": "Wandering Merchant Harold", "role": "shop", "shopId": "hanzo", "parts": ["man01.bmd", "manhead02.bmd", "manupper02.bmd", "manboots02.bmd"]},
    257: {"name": "Shadow Phantom Soldier", "role": "buffer", "shopId": None, "parts": ["elf01.bmd"]},
}


def _int(a: dict, k: str, default: int = 0) -> int:
    try:
        return int(float(a.get(k, default)))
    except (TypeError, ValueError):
        return default


def import_igcn_s22_database() -> dict:
    print("5/5 Importing 100% Authentic IGCN Season 22 XML Database...")

    # 1. Official MU Class starter stats (standard Webzen/IGCN)
    classes = {
        "0": {"id": 0, "name": "Dark Wizard", "short": "DW", "body": 1, "starterWeapon": [5, 0], "starterSkill": 4,
              "str": 18, "agi": 18, "vit": 15, "ene": 30, "cmd": 0, "baseHp": 60, "baseMp": 60, "lvlHp": 1.0, "lvlMp": 2.0, "vitToHp": 2.0, "eneToMp": 2.0,
              "desc": "Mestre das magias arcanas (Fire Ball, Evil Spirit)"},
        "1": {"id": 1, "name": "Dark Knight", "short": "DK", "body": 2, "starterWeapon": [0, 1], "starterSkill": 22,
              "str": 28, "agi": 20, "vit": 25, "ene": 10, "cmd": 0, "baseHp": 110, "baseMp": 20, "lvlHp": 2.0, "lvlMp": 0.5, "vitToHp": 3.0, "eneToMp": 1.0,
              "desc": "Guerreiro corpo-a-corpo com alta vida e Twisting Slash"},
        "2": {"id": 2, "name": "Fairy Elf", "short": "ELF", "body": 3, "starterWeapon": [4, 0], "starterSkill": 24,
              "str": 22, "agi": 25, "vit": 20, "ene": 15, "cmd": 0, "baseHp": 80, "baseMp": 30, "lvlHp": 1.0, "lvlMp": 1.5, "vitToHp": 2.0, "eneToMp": 1.5,
              "desc": "Arqueira ágil com Triple Shot e cura"},
        "3": {"id": 3, "name": "Magic Gladiator", "short": "MG", "body": 4, "starterWeapon": [0, 5], "starterSkill": 4,
              "str": 26, "agi": 26, "vit": 26, "ene": 26, "cmd": 0, "baseHp": 110, "baseMp": 60, "lvlHp": 1.0, "lvlMp": 1.0, "vitToHp": 2.0, "eneToMp": 2.0,
              "desc": "Híbrido poderoso de espada e magia"},
        "4": {"id": 4, "name": "Dark Lord", "short": "DL", "body": 5, "starterWeapon": [2, 8], "starterSkill": 61,
              "str": 26, "agi": 20, "vit": 20, "ene": 15, "cmd": 25, "baseHp": 90, "baseMp": 40, "lvlHp": 1.5, "lvlMp": 1.0, "vitToHp": 2.0, "eneToMp": 1.5,
              "desc": "Comandante sombrio com Fire Burst e liderança"},
        "5": {"id": 5, "name": "Summoner", "short": "SUM", "body": 6, "starterWeapon": [5, 0], "starterSkill": 4,
              "str": 21, "agi": 21, "vit": 18, "ene": 23, "cmd": 0, "baseHp": 70, "baseMp": 40, "lvlHp": 1.0, "lvlMp": 1.5, "vitToHp": 2.0, "eneToMp": 1.5,
              "desc": "Invocadora mística de maldições e raios"},
    }
    # Class entries in the S22 skill XML are the authoritative class roster.
    class_columns = [
        ("RageFighter", "Rage Fighter", "RF", 1, [2, 0], "Lutador corpo a corpo"),
        ("GrowLancer", "Grow Lancer", "GL", 2, [3, 2], "Lanceira ágil"),
        ("RuneWizard", "Rune Wizard", "RW", 0, [5, 0], "Maga rúnica"),
        ("Slayer", "Slayer", "SL", 1, [0, 1], "Guerreira de lâminas"),
        ("GunCrusher", "Gun Crusher", "GC", 0, [4, 0], "Atirador mágico"),
        ("LightWizard", "Light Wizard", "LW", 0, [5, 0], "Mago da luz"),
        ("LemuriaMage", "Lemuria Mage", "LM", 5, [5, 0], "Feiticeira elemental"),
        ("IllusionKnight", "Illusion Knight", "IK", 1, [0, 1], "Cavaleiro da ilusão"),
        ("Alchemist", "Alchemist", "AL", 0, [5, 0], "Alquimista"),
        ("Crusader", "Crusader", "CR", 1, [0, 1], "Cavaleiro de armadura pesada"),
    ]
    class_map = ET.parse(S22_SERVER / "Skills" / "SkillList.xml").getroot()
    skill_ids_by_class = {}
    class_ids = {"RageFighter": 6, "GrowLancer": 7, "RuneWizard": 8, "Slayer": 9,
                 "GunCrusher": 10, "LightWizard": 11, "LemuriaMage": 12,
                 "IllusionKnight": 13, "Alchemist": 14, "Crusader": 15}
    archetype_map = {6: 1, 7: 2, 8: 0, 9: 1, 10: 0, 11: 0, 12: 5, 13: 1, 14: 0, 15: 1}
    for column, name, short, formula_id, weapon, description in class_columns:
        if not any(_int(skill.attrib, column, 0) for skill in class_map.iter("Skill")):
            continue
        cid = class_ids[column]
        archetype = classes[str(formula_id)]
        valid_skills = [
            _int(skill.attrib, "Index", -1) for skill in class_map.iter("Skill")
            if _int(skill.attrib, column, 0) > 0 and _int(skill.attrib, "Index", -1) in (4, 9, 11, 22, 24, 26, 41, 42, 61, 214, 215)
        ]
        skill_ids_by_class[cid] = valid_skills
        starter = valid_skills[0] if valid_skills else 4
        classes[str(cid)] = {
            "id": cid, "name": name, "short": short, "body": cid + 1, "prototype": True,
            "formulaClassId": formula_id, "starterWeapon": weapon, "starterSkill": starter,
            **{key: archetype[key] for key in ("str", "agi", "vit", "ene", "cmd", "baseHp", "baseMp", "lvlHp", "lvlMp", "vitToHp", "eneToMp")},
            "desc": description + " · Atributos e skills em validação.",
        }

    library = json.loads((OUT_CLIENT/"data"/"player_library.json").read_text(encoding="utf8"))
    for cls in classes.values():
        cls["appearanceStages"] = [b for b in library["bodies"] if b%100 == cls["body"]]

    # 2. Monsters from IGCN Monsters/MonsterList.xml (100% original HP/Dmg/Def!)
    monsters: Dict[str, dict] = {}
    ml_root = ET.parse(S22_SERVER / "Monsters" / "MonsterList.xml").getroot()
    for m_el in ml_root.iter("Monster"):
        a = m_el.attrib
        mid = _int(a, "Index", -1)
        if mid not in MONSTER_MODEL_MAP:
            continue
        lvl = max(1, _int(a, "Level", 1))
        hp = max(10, _int(a, "HP", 30))
        # Keep Golden Budge Dragon original 2200 HP; scale Red Dragon (500k in S22) to fun Lorencia raid boss 25000 HP
        if mid == 42 and hp > 50000:
            hp = 25000
        monsters[str(mid)] = {
            "id": mid,
            "name": a.get("Name", f"Monster {mid}"),
            "level": lvl,
            "maxHp": hp,
            "dmgMin": max(2, _int(a, "DamageMin", 4)),
            "dmgMax": max(4, _int(a, "DamageMax", 7)),
            "defense": _int(a, "Defense", 1),
            "attackRate": _int(a, "AttackRate", 20),
            "blockRate": _int(a, "BlockRate", 5),
            "atkRange": max(1, min(_int(a, "AttackRange", 1), 5)),
            "viewRange": max(5, min(_int(a, "ViewRange", 5), 9)),
            "moveSpeed": _int(a, "MoveSpeed", 400),
            "atkSpeed": max(1200, _int(a, "AttackSpeed", 1600)),
            "respawnSec": max(8, min(_int(a, "RegenTime", 10), 180)),
            # Authentic classic MU base monster EXP formula: (level + 10) * level
            "exp": max(25, (lvl + 10) * lvl * 3),
            "zenMin": max(15, lvl * 18),
            "zenMax": max(40, lvl * 45),
            **MONSTER_MODEL_MAP[mid],
        }

    # 3. Lorencia NPCs & Spawns from IGCN Monsters/MonsterSpawn.xml
    lorencia_npcs = []
    lorencia_spawns = []
    ms_root = ET.parse(S22_SERVER / "Monsters" / "MonsterSpawn.xml").getroot()
    for mp in ms_root.findall(".//Map"):
        if mp.attrib.get("Number") != "0":
            continue
        for spot in mp.findall("Spot"):
            stype = _int(spot.attrib, "Type", -1)
            for sp in spot.findall("Spawn"):
                sa = sp.attrib
                mid = _int(sa, "Index", -1)
                if stype == 0 and mid in NPC_MODEL_MAP:
                    lorencia_npcs.append({
                        "id": mid,
                        "x": _int(sa, "StartX", 130),
                        "y": _int(sa, "StartY", 128),
                        "dir": _int(sa, "Dir", 2),
                        **NPC_MODEL_MAP[mid],
                    })
                elif stype in (1, 2) and str(mid) in monsters:
                    sx, sy = _int(sa, "StartX", 160), _int(sa, "StartY", 128)
                    ex, ey = _int(sa, "EndX", sx), _int(sa, "EndY", sy)
                    qty = min(max(1, _int(sa, "Count", 1)), 12)
                    lorencia_spawns.append({
                        "monsterId": mid,
                        "x1": min(sx, ex), "y1": min(sy, ey),
                        "x2": max(sx, ex), "y2": max(sy, ey),
                        "qty": qty,
                    })
        break

    # Ensure core Lorencia NPCs exist even if IGCN moved one
    seen_npcs = {n["id"] for n in lorencia_npcs}
    for nid, nx, ny, ndir in [(251, 116, 141, 3), (255, 123, 135, 2), (254, 119, 113, 3), (257, 130, 127, 2)]:
        if nid not in seen_npcs:
            lorencia_npcs.append({"id": nid, "x": nx, "y": ny, "dir": ndir, **NPC_MODEL_MAP[nid]})

    # Preserve XML order and variants. ItemList also contains shop-only
    # scrolls above the usual web importer index limit.
    shops = {}
    shop_keys = set()
    for shop_id, name, filename in (
        ("hanzo", "Ferraria do Hanzo", "NPC(251)_Hanzo_the_Blacksmith.xml"),
        ("lumen", "Bar da Lumen", "NPC(255)_Lumen_the_Barmaid.xml"),
        ("pasi", "Loja Mágica do Pasi", "NPC(254)_Pasi_the_Mage.xml"),
    ):
        offers = []
        for entry in ET.parse(S22_SERVER / "Shops" / filename).iter("Item"):
            a = entry.attrib
            key = f"{int(a['Cat'])}:{int(a['Index'])}"
            shop_keys.add(key)
            offers.append({"key": key, "level": _int(a, "Level"),
                           "durability": _int(a, "Durability"), "skill": _int(a, "Skill")})
        shops[shop_id] = {"name": name, "offers": offers}

    lorencia_bag = S22_SERVER/"Items/Drop/EachMonsterMapDrop/MonsterMap_(0)_Bag.xml"
    drop_keys = {f"{r.get('Cat')}:{r.get('Index')}" for r in ET.parse(lorencia_bag).iter("DropItem")}

    # 4. Authentic Items from IGCN Items/ItemList.xml (real stats, real requirements, real ModelFile!)
    items: Dict[str, dict] = {}
    slot_names = {
        0: "weapon", 1: "weapon", 2: "weapon", 3: "weapon", 4: "weapon", 5: "weapon",
        6: "shield", 7: "helm", 8: "armor", 9: "pants", 10: "gloves", 11: "boots",
        12: "wing", 13: "misc", 14: "consumable", 15: "scroll",
    }
    il_root = ET.parse(S22_SERVER / "Items" / "ItemList.xml").getroot()
    for sec_el in il_root.findall("Section"):
        sec = _int(sec_el.attrib, "Index", -1)
        if sec < 0 or sec > 15:
            continue
        for it_el in sec_el.findall("Item"):
            a = it_el.attrib
            idx = _int(a, "Index", -1)
            if idx < 0:
                continue
            if idx > 45 and f"{sec}:{idx}" not in shop_keys | drop_keys:
                continue
            key = f"{sec}:{idx}"
            slot = "misc" if sec == 12 and idx > 45 else slot_names.get(sec, "misc")
            if sec == 13:
                slot = {8: "helper", 9: "pendant", 10: "ring", 11: "ring"}.get(_int(a, "Slot", -1), slot)
            drop_lvl = _int(a, "DropLevel", 1)
            dmg_min = _int(a, "DamageMin", 0)
            dmg_max = _int(a, "DamageMax", 0)
            magic_pw = _int(a, "MagicPower", 0)
            defense = _int(a, "Defense", 0)

            # Classic MU shop price curve based on DropLevel
            if sec == 14:
                price_map = {0: 30, 1: 90, 2: 240, 3: 600, 4: 90, 5: 240, 6: 600, 13: 50000, 14: 40000, 16: 60000}
                price = price_map.get(idx, 200)
            elif sec == 12:
                price = max(30000, drop_lvl * 800)
            else:
                price = max(120, int((drop_lvl ** 2) * 14 + drop_lvl * 75))

            # Exact 3D model from XML ModelPath + ModelFile!
            model_path = None
            mf = (a.get("ModelFile") or "").strip().lower()
            mp_str = (a.get("ModelPath") or "").replace("\\", "/").lower()
            if mf:
                if "player" in mp_str and (OUT_CLIENT / "models" / "player" / mf).exists():
                    model_path = f"assets/models/player/{mf}"
                elif (OUT_CLIENT / "models" / "item" / mf).exists():
                    model_path = f"assets/models/item/{mf}"
                elif (OUT_CLIENT / "models" / "player" / mf).exists():
                    model_path = f"assets/models/player/{mf}"

            icon_path = f"assets/icons/{sec}/{idx}.gif" if (OUT_CLIENT / "icons" / str(sec) / f"{idx}.gif").exists() else None
            allowed_classes = []
            for cid, cname in [(0, "DarkWizard"), (1, "DarkKnight"), (2, "FairyElf"), (3, "MagicGladiator"), (4, "DarkLord"), (5, "Summoner"), (6, "RageFighter"), (7, "GrowLancer"), (8, "RuneWizard"), (9, "Slayer"), (10, "GunCrusher"), (11, "LightWizard"), (12, "LemuriaMage"), (13, "IllusionKnight"), (14, "Alchemist"), (15, "Crusader")]:
                if _int(a, cname, 0) > 0:
                    allowed_classes.append(cid)

            items[key] = {
                "key": key,
                "section": sec,
                "index": idx,
                "name": a.get("Name", key),
                "slot": slot,
                "w": _int(a, "Width", 1),
                "h": _int(a, "Height", 1),
                "dropLevel": drop_lvl,
                "dmgMin": dmg_min,
                "dmgMax": dmg_max,
                "magicPower": magic_pw,
                "defense": defense,
                "atkSpeed": _int(a, "AttackSpeed", 20),
                "reqLvl": _int(a, "ReqLevel", 0),
                "reqStr": _int(a, "ReqStrength", 0),
                "reqAgi": _int(a, "ReqDexterity", 0),
                "reqEne": _int(a, "ReqEnergy", 0),
                "reqVit": _int(a, "ReqVitality", 0),
                "reqCmd": _int(a, "ReqCommand", 0),
                "classes": allowed_classes,
                "twoHand": bool(_int(a, "TwoHand")),
                "durability": _int(a, "Durability"),
                "skillIndex": _int(a, "SkillIndex"),
                "sellToNpc": bool(_int(a, "SellToNPC", 1)),
                "storeWarehouse": bool(_int(a, "StoreWarehouse")),
                "price": price,
                "model": model_path,
                "icon": icon_path,
            }

    # Add friendly Portuguese descriptions for potions & jewels
    descs = {
        "14:0": "Restaura +35 HP",
        "14:1": "Restaura +80 HP",
        "14:2": "Restaura +180 HP",
        "14:3": "Restaura +420 HP",
        "14:4": "Restaura +60 MP",
        "14:5": "Restaura +150 MP",
        "14:6": "Restaura +360 MP",
        "14:13": "Aprimora equipamento até +6 (100%)",
        "14:14": "Aprimora equipamento até +9 (75%)",
        "14:16": "Aprimora equipamento adicional",
    }
    for k, d in descs.items():
        if k in items:
            items[k]["desc"] = d

    # 5. Authentic Skills from IGCN Skills/SkillList.xml
    skill_visuals = {
        4:   {"aoe": 0.0, "mult": 1.30, "cd": 0.68, "color": "#ff6622"},  # Fire Ball
        11:  {"aoe": 0.0, "mult": 1.50, "cd": 0.78, "color": "#44ccff"},  # Power Wave
        9:   {"aoe": 5.5, "mult": 1.70, "cd": 0.90, "color": "#8844ff"},  # Evil Spirit
        22:  {"aoe": 0.0, "mult": 1.50, "cd": 0.72, "color": "#66ddff"},  # Cyclone
        41:  {"aoe": 3.8, "mult": 1.75, "cd": 0.80, "color": "#ffaa22"},  # Twisting Slash
        42:  {"aoe": 4.2, "mult": 2.05, "cd": 1.35, "color": "#ff3322"},  # Rageful Blow
        24:  {"aoe": 2.8, "mult": 1.45, "cd": 0.68, "color": "#66ff88"},  # Triple Shot
        26:  {"aoe": 0.0, "mult": 0.0,  "cd": 1.50, "color": "#55ffaa", "heal": True},  # Heal
        61:  {"aoe": 3.5, "mult": 1.80, "cd": 0.85, "color": "#ff8811"},  # Fire Burst
        214: {"aoe": 0.0, "mult": 1.65, "cd": 0.85, "color": "#cc66ff", "drainLife": True},
        215: {"aoe": 4.0, "mult": 1.65, "cd": 0.85, "color": "#cc66ff", "chain": [1.0, 0.7, 0.5]},
    }
    skills: Dict[str, dict] = {}
    sk_root = ET.parse(S22_SERVER / "Skills" / "SkillList.xml").getroot()
    for sk_el in sk_root.iter("Skill"):
        a = sk_el.attrib
        sid = _int(a, "Index", -1)
        if sid not in skill_visuals:
            continue
        vis = skill_visuals[sid]
        cls_list = [cid for cid, cn in [(0, "DarkWizard"), (1, "DarkKnight"), (2, "FairyElf"), (3, "MagicGladiator"), (4, "DarkLord"), (5, "Summoner"), (6, "RageFighter"), (7, "GrowLancer"), (8, "RuneWizard"), (9, "Slayer"), (10, "GunCrusher"), (11, "LightWizard"), (12, "LemuriaMage"), (13, "IllusionKnight"), (14, "Alchemist"), (15, "Crusader")] if _int(a, cn, 0) > 0]
        skills[str(sid)] = {
            "id": sid,
            "name": a.get("Name", f"Skill {sid}"),
            "iconNumber": _int(a,"IconNumber",-1),
            "baseDmg": _int(a, "Damage", 10),
            "mp": max(3, _int(a, "ManaUsage", 10)),
            "ag": max(0, _int(a, "BPUsage", 0)),
            "range": max(2.6, float(_int(a, "Distance", 6) or 6)),
            "reqLvl": _int(a, "ReqLevel", 0),
            "reqEne": _int(a, "ReqEnergy", 0),
            "classes": cls_list,
            **vis,
        }

    for class_id, starter_list in skill_ids_by_class.items():
        classes[str(class_id)]["starterSkill"] = next((sid for sid in starter_list if str(sid) in skills), 0)

    # Keep the authoritative S22 progression/skill-tree configuration available
    # to client and server without activating unimplemented quest mechanics.
    class_quests = []
    for quest_el in ET.parse(S22_SERVER / "ClassQuest.xml").getroot().findall("QuestInfo"):
        quest = {"id": _int(quest_el.attrib, "Index", -1), "name": quest_el.attrib.get("Name", "")}
        quest["jobs"] = [
            {key: _int(job.attrib, key, 0) for key in (
                "Type", "ReqItemCat", "ReqItemIndex", "ItemLevel", "ItemCount", "MonsterMinLevel",
                "MonsterMaxLevel", "DropRate", "RewardType", "RewardSubType", "RewardCount", "LinkConditionIndex"
            )} | {"classes": [cid for cid, col in enumerate(("DarkWizard", "DarkKnight", "FairyElf", "MagicGladiator", "DarkLord", "Summoner", "RageFighter", "GrowLancer", "RuneWizard", "Slayer", "GunCrusher", "LightWizard", "LemuriaMage", "IllusionKnight", "Alchemist", "Crusader")) if _int(job.attrib, col, 0) > 0]}
            for job in quest_el.findall("./QuestJob/Job")
        ]
        quest["conditions"] = [
            {key: _int(condition.attrib, key, 0) for key in ("Type", "Index", "MinLevel", "MaxLevel", "ReqStrength", "ReqMoney", "StartContext")}
            for condition in quest_el.findall("./QuestCondition/Condition")
        ]
        class_quests.append(quest)

    master_trees = {}
    for tree_name, filename in (("3rd", "SkillTreeData_3rd.xml"), ("4th", "SkillTreeData_4th.xml")):
        root = ET.parse(S22_SERVER / "Skills" / filename).getroot()
        master_trees[tree_name] = {}
        for class_el in root.findall("Class"):
            class_key = class_el.attrib.get("ID", "")
            if tree_name == "3rd":
                master_trees[tree_name][class_key] = [
                    {"tree": _int(tree.attrib, "Type", 0), "skills": [
                        {key: _int(skill.attrib, key, -1) for key in ("Index", "ReqMinPoint", "MaxPoint", "ParentSkill1", "ParentSkill2", "MagicNumber", "ValueType")}
                        | {"name": skill.attrib.get("Name", "")}
                        for skill in tree.findall("Skill")
                    ]}
                    for tree in class_el.findall("Tree")
                ]
            else:
                master_trees[tree_name][class_key] = [
                    {key: _int(skill.attrib, key, -1) for key in (
                        "Line", "Group", "UIGroup", "Index", "BuffIndex", "Type", "FormulaID", "ReqMinPoint",
                        "MaxPoint", "ActivateNextSlotPoint", "ParentSkill1", "NeedPoint1", "ParentSkill2", "NeedPoint2", "ParentSkill3", "NeedPoint3"
                    )}
                    for skill in class_el.findall("Skill")
                ]

    for key, skill_id in {"15:19": 215, "15:20": 214}.items():
        if key in items and str(skill_id) in skills:
            items[key]["learnSkill"] = skill_id

    for shop in shops.values():
        for offer in shop["offers"]:
            if offer["key"] not in items:
                raise ValueError(f"Missing ItemList entry for {offer}")

    db = {
        "source": "IGCN Season 22.1.1.0",
        "classes": classes,
        "monsters": monsters,
        "lorenciaNpcs": lorencia_npcs,
        "lorenciaSpawns": lorencia_spawns,
        "items": items,
        "skills": skills,
        "shops": shops,
        "classQuests": class_quests,
        "masterSkillTrees": master_trees,
    }

    OUT_SERVER.mkdir(parents=True, exist_ok=True)
    from local_bmd import export as export_local_bmd
    export_local_bmd(db)
    (OUT_SERVER / "game_db.json").write_text(json.dumps(db, indent=2, ensure_ascii=False), encoding="utf-8")
    data_out = OUT_CLIENT / "data"
    data_out.mkdir(parents=True, exist_ok=True)
    (data_out / "game_db.json").write_text(json.dumps(db, ensure_ascii=False), encoding="utf-8")

    print(f"   IGCN S22 DB OK: {len(classes)} classes, {len(monsters)} monsters, {len(lorencia_spawns)} spots, {len(lorencia_npcs)} NPCs, {len(items)} items, {len(skills)} skills")
    from skill_catalog import write_catalog
    write_catalog()
    return db


def main() -> None:
    print("=== MuMercedes 3D — IGCN Season 22 Full Conversion Pipeline ===")
    convert_world1()
    convert_players_and_items()
    convert_skill_library()
    convert_effect_library()
    convert_monsters_and_npcs()
    copy_audio_and_icons()
    import_igcn_s22_database()
    print("=== SEASON 22 CONVERSION COMPLETE! ===")


if __name__ == "__main__":
    main()
