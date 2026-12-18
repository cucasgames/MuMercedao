"""Regular Season 22 skills from SkillList.xml.

UseType 0, 1 and 2 become castable or passive entries. Master and fourth-tree
rows stay out: their Damage field is a formula index, not hit points.
The eleven skills already tuned in game_db.json are omitted so those values win.
"""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
S22_SERVER = ROOT / "IGCN" / "IGC.Server Suite-FULL-22.1.1.0 T2" / "Server" / "Files" / "Data"
OUT_SERVER = ROOT / "mu-web" / "server" / "data" / "skills_s22.json"
OUT_CLIENT = ROOT / "mu-web" / "client" / "assets" / "data" / "skills_s22.json"

CLASS_COLUMNS = (
    (0, "DarkWizard"), (1, "DarkKnight"), (2, "FairyElf"), (3, "MagicGladiator"),
    (4, "DarkLord"), (5, "Summoner"), (6, "RageFighter"), (7, "GrowLancer"),
    (8, "RuneWizard"), (9, "Slayer"), (10, "GunCrusher"), (11, "LightWizard"),
    (12, "LemuriaMage"), (13, "IllusionKnight"), (14, "Alchemist"), (15, "Crusader"),
)
TUNED = {4, 9, 11, 22, 24, 26, 41, 42, 61, 214, 215}
COLORS = {
    0: "#e8e0c8", 1: "#ff6622", 2: "#44ccff", 3: "#88aa44",
    4: "#66ffcc", 5: "#8844ff", 6: "#cc88ff",
}
ATTACK_WORDS = ("damage", "attack", "berserk", "critical", "wrath")


def _int(attrs, key, default=0):
    try:
        return int(attrs.get(key, default))
    except (TypeError, ValueError):
        return default


def _norm(text: str) -> str:
    return "".join(ch for ch in text.lower() if ch.isalnum())


def scroll_indexes(server: Path, skill_names: dict[str, int]) -> set[int]:
    scrolls = set()
    root = ET.parse(server / "Items" / "ItemList.xml").getroot()
    for section in root.findall("Section"):
        if _int(section.attrib, "Index", -1) not in (12, 15):
            continue
        for item in section.findall("Item"):
            linked = _int(item.attrib, "SkillIndex", 0)
            name = item.attrib.get("Name", "").lower()
            for prefix in ("orb of ", "scroll of "):
                if name.startswith(prefix):
                    linked = skill_names.get(_norm(name[len(prefix):]), linked)
            if linked > 0:
                scrolls.add(linked)
    return scrolls


def build_catalog(server: Path = S22_SERVER) -> dict[str, dict]:
    names = {}
    for node in ET.parse(server / "Skills" / "SkillList.xml").getroot().iter("Skill"):
        sid = _int(node.attrib, "Index", -1)
        if sid >= 0:
            names[_norm(node.attrib.get("Name", ""))] = sid
    scrolls = scroll_indexes(server, names)
    skills = {}
    for node in ET.parse(server / "Skills" / "SkillList.xml").getroot().iter("Skill"):
        attrs = node.attrib
        sid = _int(attrs, "Index", -1)
        use_type = _int(attrs, "UseType", -1)
        if sid < 0 or sid in TUNED or use_type not in (0, 1, 2):
            continue
        classes = [cid for cid, column in CLASS_COLUMNS if _int(attrs, column, 0) > 0]
        if not classes:
            continue
        name = attrs.get("Name", f"Skill {sid}")
        lowered = name.lower()
        handlers = {part.strip() for part in attrs.get("Handlers", "").split(",") if part.strip()}
        is_damage = _int(attrs, "isDamage", 0)
        buff_index = _int(attrs, "BuffIndex", 0)
        distance = _int(attrs, "Distance", 0)
        delay = _int(attrs, "Delay", 0)
        if use_type == 2 or handlers == {"None"}:
            kind = "passive"
        elif "Teleport" in handlers:
            kind = "teleport"
        elif "TargetTeleport" in handlers:
            kind = "ally"
        elif "heal" in lowered:
            kind = "heal"
        elif buff_index > 0 and is_damage == 0:
            kind = "buff"
        elif is_damage == 0 and _int(attrs, "Damage", 0) == 0:
            kind = "passive"
        else:
            kind = "attack"
        area = kind == "attack" and "BeAttack" in handlers
        record = {
            "id": sid,
            "name": name,
            "iconNumber": _int(attrs, "IconNumber", -1),
            "baseDmg": _int(attrs, "Damage", 0),
            "mp": max(0, _int(attrs, "ManaUsage", 0)),
            "ag": max(0, _int(attrs, "BPUsage", 0)),
            "range": float(distance if distance > 0 else (6 if kind in ("attack", "teleport", "heal") else 0)),
            "reqLvl": _int(attrs, "ReqLevel", 0),
            "reqStr": _int(attrs, "ReqStrength", 0),
            "reqAgi": _int(attrs, "ReqDexterity", 0),
            "reqVit": _int(attrs, "ReqVitality", 0),
            "reqEne": _int(attrs, "ReqEnergy", 0),
            "reqCmd": _int(attrs, "ReqCommand", 0),
            "classes": classes,
            "aoe": min(8.0, max(2.5, float(distance or 3))) if area else 0.0,
            "mult": 1.0,
            "cd": delay / 1000 if delay > 0 else 0.6,
            "color": COLORS.get(_int(attrs, "Element", 0), "#e8e0c8"),
            "kind": kind,
            "scaled": kind == "attack",
            "magic": is_damage == 2,
            "itemSkill": bool(_int(attrs, "ItemSkill", 0)),
            "scroll": sid in scrolls,
            "duration": _int(attrs, "Duration", 0) or (60 if kind == "buff" else 0),
            "statType": _int(attrs, "StatType1", -1),
            "statValue": _int(attrs, "StatValue1", 0),
        }
        if kind == "heal":
            record["heal"] = True
        if kind == "buff":
            record["buffStat"] = "attack" if any(word in lowered for word in ATTACK_WORDS) else "defense"
        if "chain" in lowered and kind == "attack":
            record["chain"] = [1.0, 0.7, 0.5]
            record["aoe"] = max(record["aoe"], record["range"])
        if "drain" in lowered and kind == "attack":
            record["drainLife"] = True
            record["aoe"] = 0.0
        skills[str(sid)] = record
    return skills


def write_catalog(server: Path = S22_SERVER) -> dict[str, dict]:
    skills = build_catalog(server)
    payload = json.dumps(skills, ensure_ascii=False, separators=(",", ":"))
    for path in (OUT_SERVER, OUT_CLIENT):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(payload, encoding="utf-8")
    print(f"skills_s22.json: {len(skills)} regular skills")
    return skills


if __name__ == "__main__":
    write_catalog()
