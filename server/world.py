"""Authoritative Lorencia 3D World simulation (movement, A*, AI, combat, drops, MU Helper, NPCs)."""

from __future__ import annotations
import heapq
import json
import math
import random
import secrets
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

import config
from db import Database


# Coeficientes de CalcAbilityGauge no CalcCharacter.lua do IGCN Season 22.
AG_WEIGHTS = {
    0: (20, 40, 30, 20, 0),
    1: (15, 20, 30, 100, 0),
    2: (30, 20, 30, 20, 0),
    3: (20, 25, 30, 30, 0),
    4: (30, 20, 10, 15, 30),
    5: (20, 25, 30, 15, 0),
}


def exp_for_next_level(level: int) -> int:
    # Classic authentic Webzen/IGCN MU Online EXP curve: (L+9)*L*L*10
    return int((level + 9) * level * level * 10)


@dataclass
class GroundDrop:
    id: str
    x: float
    y: float
    kind: str  # "zen" or "item"
    amount: int = 0
    item_key: Optional[str] = None
    item_level: int = 0
    name: str = ""
    is_jewel: bool = False
    expires_at: float = 0.0


@dataclass
class MonsterEntity:
    id: int
    monster_id: int
    name: str
    level: int
    x: float
    y: float
    home_x: float
    home_y: float
    dir: float
    hp: int
    max_hp: int
    dmg_min: int
    dmg_max: int
    defense: int
    atk_range: float
    view_range: float
    exp: int
    zen_min: int
    zen_max: int
    respawn_sec: float
    state: str = "idle"  # idle, move, attack, dead
    target_char_id: Optional[int] = None
    next_atk_at: float = 0.0
    next_wander_at: float = 0.0
    respawn_at: float = 0.0
    move_tx: float = 0.0
    move_ty: float = 0.0


@dataclass
class PlayerSession:
    char: Dict[str, Any]
    ws: Any
    dir: float = 0.0
    state: str = "idle"  # idle, walk, attack, skill
    path: List[Tuple[int, int]] = field(default_factory=list)
    target_monster_id: Optional[int] = None
    shop_id: Optional[str] = None
    active_skill_id: Optional[int] = None
    next_atk_at: float = 0.0
    ag: int = 0
    sd: int = 0
    buff_until: float = 0.0
    auto_hunt: bool = False
    auto_pick: bool = True
    auto_pot: bool = True
    anchor_x: float = 133.0
    anchor_y: float = 128.0
    last_regen_at: float = field(default_factory=time.time)
    last_save_at: float = field(default_factory=time.time)
    dirty: bool = False
    vault_open: bool = False


class GameWorld:
    def __init__(self, db: Database):
        self.db = db
        self.game_db = json.loads((config.DATA_DIR / "game_db.json").read_text(encoding="utf-8"))
        self.att = (config.DATA_DIR / "world1_att.bin").read_bytes()
        self.size = 256

        self.players: Dict[int, PlayerSession] = {}  # char_id -> PlayerSession
        self.monsters: Dict[int, MonsterEntity] = {}
        self.drops: Dict[str, GroundDrop] = {}
        self.pending_events: List[Dict[str, Any]] = []

        self.warps: Dict[str, Tuple[int, int, str]] = {
            "safe": (133, 128, "Lorencia (Cidade)"),
            "cidade": (133, 128, "Lorencia (Cidade)"),
            "spiders": (163, 127, "Portão Leste (Aranhas & Budge Dragons)"),
            "aranhas": (163, 127, "Portão Leste (Aranhas & Budge Dragons)"),
            "bulls": (134, 92, "Portão Sul (Bull Fighters & Hounds)"),
            "touros": (134, 92, "Portão Sul (Bull Fighters & Hounds)"),
            "skeletons": (176, 165, "Cemitério (Lich, Giants & Skeletons)"),
            "esqueletos": (176, 165, "Cemitério (Lich, Giants & Skeletons)"),
            "boss": (182, 96, "Campo Dourado (Golden Budge Dragon)"),
        }
        self._spawn_lorencia_monsters()

    # ---------------- Grid & Pathfinding ----------------

    def tile_att(self, x: int, y: int) -> int:
        if x < 0 or y < 0 or x >= self.size or y >= self.size:
            return 0x0C
        return self.att[y * self.size + x]

    def is_walkable(self, x: int, y: int) -> bool:
        a = self.tile_att(x, y)
        return (a & 0x0C) == 0

    def is_safe_zone(self, x: int, y: int) -> bool:
        return (self.tile_att(x, y) & 0x01) != 0

    def nearest_walkable(self, x: int, y: int, forbid_safe: bool = False) -> Tuple[int, int]:
        for r in range(0, 12):
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    nx, ny = x + dx, y + dy
                    if self.is_walkable(nx, ny):
                        if forbid_safe and self.is_safe_zone(nx, ny):
                            continue
                        return nx, ny
        return config.SPAWN_POINT

    def find_path(self, sx: int, sy: int, gx: int, gy: int, max_nodes: int = 380) -> List[Tuple[int, int]]:
        if not self.is_walkable(gx, gy):
            gx, gy = self.nearest_walkable(gx, gy)
        if (sx, sy) == (gx, gy):
            return []
        # ClientDLL 5/7 costs with full octile distance for our bounded search.
        def estimate(x, y):
            dx, dy = abs(gx - x), abs(gy - y)
            return 5 * abs(dx - dy) + 7 * min(dx, dy)

        closed = set()
        open_heap: List[Tuple[int, int, Tuple[int, int]]] = []
        heapq.heappush(open_heap, (0, 0, (sx, sy)))
        came_from: Dict[Tuple[int, int], Tuple[int, int]] = {}
        g_score: Dict[Tuple[int, int], int] = {(sx, sy): 0}
        visited = 0
        best_node = (sx, sy)
        best_dist = math.hypot(gx - sx, gy - sy)
        dirs = [
            (1, 0, 5), (-1, 0, 5), (0, 1, 5), (0, -1, 5),
            (1, 1, 7), (1, -1, 7), (-1, 1, 7), (-1, -1, 7),
        ]

        while open_heap and visited < max_nodes:
            _, _, cur = heapq.heappop(open_heap)
            if cur in closed:
                continue
            closed.add(cur)
            visited += 1
            if cur == (gx, gy):
                best_node = cur
                break
            cx, cy = cur
            d_goal = math.hypot(gx - cx, gy - cy)
            if d_goal < best_dist:
                best_dist = d_goal
                best_node = cur
            base_g = g_score[cur]
            for dx, dy, cost in dirs:
                nx, ny = cx + dx, cy + dy
                if not self.is_walkable(nx, ny):
                    continue
                ng = base_g + cost
                nxt = (nx, ny)
                if nxt not in closed and ng < g_score.get(nxt, 1e9):
                    g_score[nxt] = ng
                    came_from[nxt] = cur
                    f = ng + estimate(nx, ny)
                    heapq.heappush(open_heap, (f, -ng, nxt))

        path: List[Tuple[int, int]] = []
        node = best_node
        while node in came_from:
            path.append(node)
            node = came_from[node]
        path.reverse()
        return path[:48]

    # ---------------- Spawning Monsters ----------------

    def _spawn_lorencia_monsters(self) -> None:
        m_defs = self.game_db["monsters"]
        rng = random.Random(42)
        next_id = 1

        # Curated lively Lorencia gate spots + imported MonsterSetBase spots
        curated_spots = [
            # East gate (Spiders & Budge Dragons - beginner friendly!)
            (3, 155, 118, 180, 142, 16),  # Spider
            (2, 158, 110, 185, 148, 12),  # Budge Dragon
            # South gate (Bull Fighters & Hounds)
            (0, 118, 78, 155, 108, 16),   # Bull Fighter
            (1, 108, 70, 152, 98, 12),    # Hound
            # West gate (Spiders, Bull Fighters, Elite Bull)
            (3, 82, 112, 106, 142, 10),   # Spider
            (0, 74, 102, 102, 145, 10),   # Bull Fighter
            (4, 65, 95, 95, 138, 10),     # Elite Bull Fighter
            # North / Northeast graveyard (Lich, Giant, Skeleton)
            (4, 150, 150, 185, 185, 10),  # Elite Bull Fighter
            (6, 160, 155, 198, 195, 12),  # Lich
            (7, 170, 145, 210, 190, 12),  # Giant
            (14, 175, 160, 218, 205, 14), # Skeleton
            # Mini-Bosses
            (43, 178, 88, 192, 104, 2),   # Golden Budge Dragon
            (42, 195, 185, 212, 202, 1),  # Red Dragon Boss
        ]

        for mid, x1, y1, x2, y2, count in curated_spots:
            mdef = m_defs.get(str(mid))
            if not mdef:
                continue
            for _ in range(count):
                placed = None
                for _attempt in range(20):
                    rx = rng.randint(x1, x2)
                    ry = rng.randint(y1, y2)
                    if self.is_walkable(rx, ry) and not self.is_safe_zone(rx, ry):
                        placed = (rx, ry)
                        break
                if not placed:
                    continue
                hx, hy = placed
                self.monsters[next_id] = MonsterEntity(
                    id=next_id,
                    monster_id=mid,
                    name=mdef["name"],
                    level=mdef["level"],
                    x=float(hx),
                    y=float(hy),
                    home_x=float(hx),
                    home_y=float(hy),
                    dir=rng.uniform(0, math.tau),
                    hp=mdef["maxHp"],
                    max_hp=mdef["maxHp"],
                    dmg_min=mdef["dmgMin"],
                    dmg_max=mdef["dmgMax"],
                    defense=mdef["defense"],
                    atk_range=max(1.6, float(mdef["atkRange"])),
                    view_range=float(mdef["viewRange"]),
                    exp=mdef["exp"],
                    zen_min=mdef["zenMin"],
                    zen_max=mdef["zenMax"],
                    respawn_sec=float(mdef["respawnSec"]),
                    next_wander_at=time.time() + rng.uniform(1.0, 6.0),
                )
                next_id += 1

    # ---------------- Derived Character Stats ----------------

    def compute_stats(self, session: PlayerSession) -> Dict[str, Any]:
        c = session.char
        cls = self.game_db["classes"][str(c["classId"])]
        formula_id = int(cls.get("formulaClassId", c["classId"]))
        items_db = self.game_db["items"]

        eq_dmg_min = 0
        eq_dmg_max = 0
        eq_def = 0
        eq_magic_pct = 0
        for slot, eq in c["equipment"].items():
            if not eq:
                continue
            idef = items_db.get(eq["key"])
            if not idef:
                continue
            lvl = eq.get("level", 0)
            lvl_bonus = lvl * 3 + (max(0, lvl - 9) * 2)
            eq_dmg_min += idef.get("dmgMin", 0) + (lvl_bonus if idef.get("dmgMin", 0) > 0 else 0)
            eq_dmg_max += idef.get("dmgMax", 0) + (lvl_bonus if idef.get("dmgMax", 0) > 0 else 0)
            eq_def += idef.get("defense", 0) + (lvl_bonus if idef.get("defense", 0) > 0 else 0)
            if idef.get("magicPower", 0) > 0:
                eq_magic_pct += idef["magicPower"] + lvl * 2

        max_hp = int(cls["baseHp"] + (c["level"] - 1) * cls["lvlHp"] + c["vit"] * cls["vitToHp"] + c["resets"] * 30)
        max_mp = int(cls["baseMp"] + (c["level"] - 1) * cls["lvlMp"] + c["ene"] * cls["eneToMp"])

        # Exact IGCN Season 22 CalcCharacter.lua class formulas
        cid = formula_id
        s, a, v, e, cm = c["str"], c["agi"], c["vit"], c["ene"], c["cmd"]
        if cid in (0, 5):  # Dark Wizard / Summoner (MagicDamageCalc)
            base_min = int(e / 9)
            base_max = int(e / 4)
            if eq_magic_pct > 0:
                base_min = int(base_min * (1 + eq_magic_pct / 200.0)) + int(eq_magic_pct / 8)
                base_max = int(base_max * (1 + eq_magic_pct / 200.0)) + int(eq_magic_pct / 5)
            base_def = int(a / (4 if cid == 0 else 3))
        elif cid == 1:  # Dark Knight (KnightDamageCalc)
            base_min = int(s / 6)
            base_max = int(s / 4)
            base_def = int(a / 3)
        elif cid == 2:  # Fairy Elf (ElfWithBowDamageCalc)
            base_min = int(s / 14 + a / 7)
            base_max = int(s / 8 + a / 4)
            base_def = int(a / 10)
        elif cid == 3:  # Magic Gladiator (GladiatorDamageCalc)
            base_min = int(s / 6 + e / 12)
            base_max = int(s / 4 + e / 8)
            base_def = int(a / 4)
        else:  # Dark Lord (LordDamageCalc)
            base_min = int(s / 7 + e / 14 + cm / 7)
            base_max = int(s / 5 + e / 10 + cm / 5)
            base_def = int(a / 7)

        dmg_min = max(4, base_min + eq_dmg_min)
        dmg_max = max(dmg_min + 3, base_max + eq_dmg_max)
        defense = int(base_def + eq_def)

        buff_active = time.time() < session.buff_until
        if buff_active:
            dmg_min = int(dmg_min * 1.35) + 12
            dmg_max = int(dmg_max * 1.35) + 18
            defense = int(defense * 1.35) + 15

        atk_cd = max(0.32, 0.85 - min(0.45, c["agi"] / 650.0))
        attributes = (c["str"], c["agi"], c["vit"], c["ene"], c["cmd"])
        max_ag = sum(value * weight for value, weight in zip(attributes, AG_WEIGHTS[formula_id])) // 100
        # CalcCharacter.ini, ShieldGageConstA/B; Summoner usa divisor 40.
        shield_divisor = 40 if formula_id == 5 else 30
        max_sd = sum(attributes) * 12 // 10 + c["level"] ** 2 // shield_divisor + defense
        return {
            "maxAg": max_ag,
            "maxSd": max_sd,
            "maxHp": max_hp,
            "maxMp": max_mp,
            "dmgMin": dmg_min,
            "dmgMax": dmg_max,
            "defense": defense,
            "atkCd": atk_cd,
            "expNext": exp_for_next_level(c["level"]) if c["level"] < config.MAX_LEVEL else 0,
            "buffSec": max(0, int(session.buff_until - time.time())),
        }

    # ---------------- Player Join / Leave ----------------

    def add_player(self, char_data: Dict[str, Any], ws: Any) -> PlayerSession:
        cid = char_data["id"]
        if cid in self.players:
            raise ValueError("Personagem já está conectado.")
        if not self.is_walkable(int(char_data["x"]), int(char_data["y"])):
            sx, sy = config.SPAWN_POINT
            char_data["x"], char_data["y"] = float(sx), float(sy)
        char_data["skillSlots"] = list(char_data.get("skillSlots") or char_data["skills"][:5])
        char_data["skillSlots"] = (char_data["skillSlots"] + [0] * 5)[:5]
        char_data["warehouse"] = list(char_data.get("warehouse") or [])
        sess = PlayerSession(
            char=char_data,
            ws=ws,
            anchor_x=float(char_data["x"]),
            anchor_y=float(char_data["y"]),
        )
        st = self.compute_stats(sess)
        sess.char["hp"] = min(max(1, sess.char["hp"]), st["maxHp"])
        sess.char["mp"] = min(max(0, sess.char["mp"]), st["maxMp"])
        sess.ag, sess.sd = st["maxAg"], st["maxSd"]
        sess.active_skill_id = next(
            (sid for sid in sess.char["skills"] if self._known_skill(sess, sid)), None
        )
        self.players[cid] = sess
        self.emit({"type": "chat", "system": True, "text": f"⚔️ {char_data['name']} entrou em Lorencia!"})
        return sess

    def remove_player(self, char_id: int) -> None:
        sess = self.players.pop(char_id, None)
        if sess:
            self.db.save_character(sess.char)
            self.emit({"type": "chat", "system": True, "text": f"👋 {sess.char['name']} desconectou."})

    def emit(self, event: Dict[str, Any]) -> None:
        self.pending_events.append(event)

    # ---------------- Client Actions ----------------

    def _known_skill(self, sess: PlayerSession, skill_id: Any) -> Optional[Dict[str, Any]]:
        if type(skill_id) is not int or skill_id not in sess.char["skills"]:
            return None
        skill = self.game_db["skills"].get(str(skill_id))
        return skill if skill and sess.char["classId"] in skill.get("classes", []) else None

    def _merchant(self, shop_id):
        return next((npc for npc in self.game_db["lorenciaNpcs"]
                     if npc.get("shopId") == shop_id and npc["role"] == "shop"), None)

    @staticmethod
    def _near_merchant(c, npc):
        # Web interaction radius includes Lumen behind the blocked bar tiles.
        return math.hypot(c["x"] - npc["x"], c["y"] - npc["y"]) <= 3

    def _open_shop(self, sess, shop_id):
        npc = self._merchant(shop_id)
        if not npc or sess.auto_hunt:
            return {"type": "toast", "text": "Desative o Helper para negociar." if sess.auto_hunt else "Loja indisponível."}
        c = sess.char
        path = []
        if not self._near_merchant(c, npc):
            path = self.find_path(round(c["x"]), round(c["y"]), npc["x"], npc["y"])
            end = next((i for i, (x, y) in enumerate(path)
                        if self._near_merchant({"x": x, "y": y}, npc)), None)
            if end is None:
                return {"type": "toast", "text": "Chegue mais perto do comerciante."}
            path = path[:end + 1]
        sess.target_monster_id = None
        sess.path = path
        sess.shop_id = shop_id
        return None

    def _active_shop(self, sess):
        if sess.shop_id and not sess.path:
            npc = self._merchant(sess.shop_id)
            if npc and self._near_merchant(sess.char, npc):
                return sess.shop_id
        return None

    def _sell_price(self, item):
        idef = self.game_db["items"].get(item["key"])
        return max(25, int(idef["price"] * 0.35)) * item.get("qty", 1) if idef and idef.get("sellToNpc", True) else 0

    def _sell_prices(self, c):
        items = c["inventory"] + list(c["equipment"].values()) + c.get("warehouse", [])
        return {it["uid"]: self._sell_price(it) for it in items if it and it.get("uid")}

    def handle_action(self, sess: PlayerSession, msg: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        action = msg.get("type")
        c = sess.char
        now = time.time()

        if action in ("move", "attack", "warp", "toggle_autohunt", "shop_close", "pickup", "shop_open"):
            sess.shop_id = None
            if action != "shop_close":
                sess.vault_open = False
        if action == "skills_open":
            return {"type": "skills_data", "skills": c.get("skills", []), "skillSlots": c.get("skillSlots", [])}
        if action == "npc_interact" and type(msg.get("npcId")) is int and msg.get("npcId") == 240:
            return self.handle_action(sess, {"type": "vault_open"})
        if action == "npc_interact" and type(msg.get("npcId")) is int and msg.get("npcId") == 257:
            npc = next((n for n in self.game_db["lorenciaNpcs"] if n["id"] == 257 and math.hypot(c["x"]-n["x"], c["y"]-n["y"]) <= 4), None)
            if not npc or math.hypot(c["x"] - npc["x"], c["y"] - npc["y"]) > 4:
                return {"type": "toast", "text": "Aproxime-se do Shadow Phantom Soldier."}
        if action == "skill_slots":
            slots = msg.get("slots")
            if (not isinstance(slots, list) or len(slots) != 5
                    or len(set(slots) - {0}) != sum(bool(s) for s in slots)
                    or any(type(s) is not int or (s != 0 and self._known_skill(sess, s) is None) for s in slots)):
                return {"type": "toast", "text": "Barra de habilidades inválida."}
            c["skillSlots"] = slots
            sess.dirty = True
            return {"type": "skills_data", "skills": c["skills"], "skillSlots": slots, "toast": "Atalhos de skills salvos."}
        if action == "vault_open":
            if sess.auto_hunt:
                return {"type": "toast", "text": "Desative o Helper para usar o baú."}
            npc = next((n for n in self.game_db["lorenciaNpcs"] if n["id"] == 240 and math.hypot(c["x"]-n["x"], c["y"]-n["y"]) <= 4), None)
            if not npc or math.hypot(c["x"] - npc["x"], c["y"] - npc["y"]) > 4:
                return {"type": "toast", "text": "Aproxime-se do Guarda do Cofre."}
            sess.shop_id = None
            sess.path.clear()
            sess.vault_open = True
            return {"type": "vault_data", "sellPrices": self._sell_prices(c), "inventory": c.get("inventory", []), "warehouse": c.get("warehouse", [])}
        if action in ("vault_store", "vault_withdraw"):
            npc = next((n for n in self.game_db["lorenciaNpcs"] if n["id"] == 240 and math.hypot(c["x"]-n["x"], c["y"]-n["y"]) <= 4), None)
            if not sess.vault_open or not npc or math.hypot(c["x"] - npc["x"], c["y"] - npc["y"]) > 4:
                sess.vault_open = False
                return {"type": "toast", "text": "Abra o cofre junto ao Guarda do Cofre."}
            uid = str(msg.get("uid", ""))
            if action == "vault_store":
                inv = c["inventory"]
                item = next((it for it in inv if it["uid"] == uid), None)
                if not item or not self.game_db["items"][item["key"]]["storeWarehouse"] or len(c.get("warehouse", [])) >= 120:
                    return {"type": "toast", "text": "Item indisponível ou cofre cheio."}
                inv.remove(item)
                c.setdefault("warehouse", []).append(item)
            else:
                warehouse = c.get("warehouse", [])
                item = next((it for it in warehouse if it["uid"] == uid), None)
                if not item or len(c["inventory"]) >= 48:
                    return {"type": "toast", "text": "Item indisponível ou inventário cheio."}
                c["inventory"].append(item)
                warehouse.remove(item)
            sess.dirty = True
            return {"type": "vault_data", "sellPrices": self._sell_prices(c), "inventory": c["inventory"], "warehouse": c["warehouse"]}
        if action == "vault_close":
            sess.vault_open = False
            return None
        if action == "shop_close":
            return None
        if action == "shop_open":
            return self._open_shop(sess, str(msg.get("shopId", "")))

        if action == "move":
            try:
                raw_x, raw_y = msg.get("x", c["x"]), msg.get("y", c["y"])
                if (isinstance(raw_x, bool) or isinstance(raw_y, bool)
                        or not math.isfinite(float(raw_x)) or not math.isfinite(float(raw_y))):
                    raise ValueError
                gx = int(round(float(raw_x)))
                gy = int(round(float(raw_y)))
            except (TypeError, ValueError, OverflowError):
                return {"type": "toast", "text": "Destino inválido."}
            if not (0 <= gx < 256 and 0 <= gy < 256):
                return {"type": "toast", "text": "Destino fora do mapa."}
            sess.target_monster_id = None
            sess.path = self.find_path(int(round(c["x"])), int(round(c["y"])), gx, gy)
            if sess.auto_hunt:
                sess.anchor_x, sess.anchor_y = float(gx), float(gy)
            return None

        if action == "attack":
            if self.is_safe_zone(int(c["x"]), int(c["y"])):
                sess.target_monster_id = None
                return {"type": "toast", "text": "Saia da zona segura para atacar."}
            mid = msg.get("monsterId")
            if type(mid) is int and mid in self.monsters and self.monsters[mid].state != "dead":
                sess.target_monster_id = mid
            return None

        if action == "set_skill":
            skill = self._known_skill(sess, msg.get("skillId"))
            if skill is None:
                return self.build_self_payload(sess, toast="Essa habilidade não foi aprendida.")
            sess.active_skill_id = skill["id"]
            if skill.get("heal"):
                return self._cast_heal(sess, skill, time.time())
            return self.build_self_payload(sess)

        if action == "toggle_autohunt":
            for key in ("enabled", "autoPick", "autoPot"):
                if key in msg and type(msg[key]) is not bool:
                    return {"type": "toast", "text": "Configuração do Helper inválida."}

        if action == "toggle_autohunt":
            sess.auto_hunt = bool(msg.get("enabled", not sess.auto_hunt))
            if "autoPick" in msg:
                sess.auto_pick = bool(msg["autoPick"])
            if "autoPot" in msg:
                sess.auto_pot = bool(msg["autoPot"])
            if sess.auto_hunt:
                if self.is_safe_zone(int(c["x"]), int(c["y"])):
                    # Walk out to East Gate Spiders automatically!
                    sess.anchor_x, sess.anchor_y = 173.0, 127.0
                    sess.path = self.find_path(int(c["x"]), int(c["y"]), 173, 127)
                else:
                    sess.anchor_x, sess.anchor_y = c["x"], c["y"]
            else:
                sess.target_monster_id = None
            return {"type": "autohunt_state", "enabled": sess.auto_hunt, "autoPick": sess.auto_pick, "autoPot": sess.auto_pot}

        if action == "pickup":
            did = str(msg.get("dropId", ""))
            return self._try_pickup(sess, did)

        if action == "add_stat":
            stat = str(msg.get("stat", ""))
            raw_amount = msg.get("amount", 1)
            if type(raw_amount) is not int or not 0 < raw_amount <= c["points"]:
                return {"type": "toast", "text": "Quantidade de pontos inválida."}
            amt = min(raw_amount, c["points"])
            if stat in ("str", "agi", "vit", "ene", "cmd") and c["points"] >= amt:
                c[stat] += amt
                c["points"] -= amt
                st = self.compute_stats(sess)
                c["hp"] = min(c["hp"] + (5 if stat == "vit" else 0), st["maxHp"])
                c["mp"] = min(c["mp"] + (2 if stat == "ene" else 0), st["maxMp"])
                sess.dirty = True
                return self.build_self_payload(sess)
            return None

        if action == "use_item":
            uid = str(msg.get("uid", ""))
            return self._use_or_equip_item(sess, uid, msg.get("targetSlot"))

        if action == "unequip":
            slot = str(msg.get("slot", ""))
            eq = c["equipment"].get(slot)
            if eq and len(c["inventory"]) < 48:
                c["equipment"][slot] = None
                c["inventory"].append(eq)
                sess.dirty = True
                return self.build_self_payload(sess)
            if eq:
                return {"type": "toast", "text": "Inventário cheio!"}
            return None

        if action in ("shop_buy", "shop_sell"):
            shop_id = self._active_shop(sess)
            if not shop_id or msg.get("shopId") != shop_id:
                return {"type": "toast", "text": "Aproxime-se e abra a loja do comerciante."}

        if action == "shop_buy":
            offers = self.game_db["shops"][shop_id]["offers"]
            index = msg.get("offer")
            if type(index) is not int or not 0 <= index < len(offers):
                return {"type": "toast", "text": "Oferta indisponível."}
            offer = offers[index]
            item_key = offer["key"]
            idef = self.game_db["items"][item_key]
            price = int(idef["price"])
            if c["zen"] < price:
                return {"type": "toast", "text": f"Zen insuficiente! Precisa de {price:,} Zen."}
            if not self._add_item_to_inventory(c, item_key, offer["level"], 1, offer):
                return {"type": "toast", "text": "Inventário cheio!"}
            c["zen"] -= price
            sess.dirty = True
            return self.build_self_payload(sess, toast=f"Comprou {idef['name']} (-{price:,} Zen)")

        if action == "shop_sell":
            uid = str(msg.get("uid", ""))
            for i, it in enumerate(c["inventory"]):
                if it["uid"] == uid:
                    idef = self.game_db["items"].get(it["key"], {})
                    sell_val = self._sell_price(it)
                    if not sell_val:
                        return {"type": "toast", "text": "Item sem preço de venda."}
                    c["inventory"].pop(i)
                    c["zen"] += sell_val
                    sess.dirty = True
                    return self.build_self_payload(sess, toast=f"Vendeu {idef.get('name', 'Item')} (+{sell_val:,} Zen)")
            return {"type": "toast", "text": "Item fora do inventário."}

        if action == "npc_interact":
            npc_id = msg.get("npcId", 0)
            if type(npc_id) is not int:
                return {"type": "toast", "text": "Interação inválida."}
            if npc_id == 257:  # Shadow Phantom Soldier Buffer
                sess.buff_until = now + 600
                self.emit({"type": "combat_fx", "kind": "buff", "x": c["x"], "y": c["y"], "color": "#44ffaa", "text": "ELF BUFF!"})
                return self.build_self_payload(sess, toast="✨ Shadow Phantom Buff ativo (+35% Dano e Defesa por 10 min)!")
            return None

        if action == "reset":
            return self._try_reset(sess)

        if action == "warp":
            dest = str(msg.get("dest", "safe")).lower()
            if dest in self.warps:
                wx, wy, label = self.warps[dest]
                c["x"], c["y"] = float(wx), float(wy)
                sess.path.clear()
                sess.target_monster_id = None
                sess.anchor_x, sess.anchor_y = float(wx), float(wy)
                sess.dirty = True
                return self.build_self_payload(sess, toast=f"🌀 Teleportado para {label} ({wx}, {wy})")
            return None

        if action == "chat":
            text = str(msg.get("text", "")).strip()[:160]
            if not text:
                return None
            if text.startswith("/"):
                return self._handle_command(sess, text)
            self.emit({"type": "chat", "charId": c["id"], "name": c["name"], "text": text})
            return None

        return None

    def _handle_command(self, sess: PlayerSession, cmd_text: str) -> Optional[Dict[str, Any]]:
        parts = cmd_text.split()
        cmd = parts[0].lower()
        if cmd in ("/move", "/warp", "/m"):
            dest = parts[1].lower() if len(parts) > 1 else "safe"
            if dest in self.warps:
                return self.handle_action(sess, {"type": "warp", "dest": dest})
            keys = ", ".join(sorted({"safe", "aranhas", "touros", "esqueletos", "boss"}))
            return {"type": "toast", "text": f"Destinos: /move {keys}"}
        if cmd == "/reset":
            return self._try_reset(sess)
        if cmd == "/online":
            names = [p.char["name"] for p in self.players.values()]
            return {"type": "chat", "system": True, "text": f"👥 Online ({len(names)}): {', '.join(names)}"}
        if cmd == "/buff":
            return self.handle_action(sess, {"type": "npc_interact", "npcId": 257})
        return {"type": "toast", "text": "Comandos: /move <safe|aranhas|touros|esqueletos|boss>, /reset, /buff, /online"}

    def _try_reset(self, sess: PlayerSession) -> Dict[str, Any]:
        c = sess.char
        if config.RESET_LEVEL <= 0:
            return {"type": "toast", "text": "O sistema de reset está desativado neste servidor."}
        if c["level"] < config.RESET_LEVEL:
            return {"type": "toast", "text": f"Reset disponível no Nível {config.RESET_LEVEL} (você está no Nível {c['level']})."}
        cls = self.game_db["classes"][str(c["classId"])]
        c["resets"] += 1
        c["level"] = 1
        c["exp"] = 0
        c["str"], c["agi"], c["vit"], c["ene"], c["cmd"] = cls["str"], cls["agi"], cls["vit"], cls["ene"], cls["cmd"]
        c["points"] = c["resets"] * config.RESET_BONUS_POINTS
        c["x"], c["y"] = float(config.SPAWN_POINT[0]), float(config.SPAWN_POINT[1])
        sess.path.clear()
        sess.target_monster_id = None
        st = self.compute_stats(sess)
        c["hp"], c["mp"] = st["maxHp"], st["maxMp"]
        sess.ag, sess.sd = st["maxAg"], st["maxSd"]
        sess.dirty = True
        self.db.save_character(c)
        self.emit({"type": "chat", "system": True, "text": f"🔥 {c['name']} realizou o RESET #{c['resets']}!"})
        self.emit({"type": "combat_fx", "kind": "levelup", "x": c["x"], "y": c["y"], "color": "#ffd740", "text": f"RESET #{c['resets']}!"})
        return self.build_self_payload(sess, toast=f"🔥 Reset #{c['resets']} concluído! +{c['points']} pontos livres!")

    def _add_item_to_inventory(self, c: Dict[str, Any], key: str, level: int, qty: int, offer=None) -> bool:
        idef = self.game_db["items"].get(key)
        if not idef:
            return False
        metadata = {}
        if offer:
            metadata = {"durability": offer["durability"], "skill": offer["skill"]}
        stackable = idef["section"] == 14
        if stackable:
            for it in c["inventory"]:
                if it["key"] == key and it.get("level", 0) == level and it.get("qty", 1) + qty <= 99:
                    if any(it.get(k, 0) != metadata.get(k, 0) for k in ("durability", "skill")):
                        continue
                    it["qty"] = min(99, it.get("qty", 1) + qty)
                    return True

        if len(c["inventory"]) >= 48:
            return False
        if not 1 <= qty <= 99:
            return False
        c["inventory"].append({"uid": secrets.token_hex(6), "key": key, "level": level, "qty": qty, **metadata})
        return True

    def _use_or_equip_item(self, sess: PlayerSession, uid: str, target_slot: Optional[str] = None) -> Optional[Dict[str, Any]]:
        c = sess.char
        idx = next((i for i, it in enumerate(c["inventory"]) if it["uid"] == uid), None)
        if idx is None:
            return None
        it = c["inventory"][idx]
        idef = self.game_db["items"].get(it["key"])
        if not idef:
            return None
        st = self.compute_stats(sess)

        skill_id = idef.get("learnSkill")
        if skill_id is not None:
            skill = self.game_db["skills"][str(skill_id)]
            if c["classId"] not in skill["classes"]:
                return {"type": "toast", "text": "Sua classe não pode aprender essa habilidade."}
            if skill_id in c["skills"]:
                return {"type": "toast", "text": "Essa habilidade já foi aprendida."}
            if c["level"] < skill["reqLvl"] or c["ene"] < skill["reqEne"]:
                return {"type": "toast", "text": f"Requer nível {skill['reqLvl']} e {skill['reqEne']} de Energia."}
            self._consume_one(c, idx)
            c["skills"].append(skill_id)
            sess.dirty = True
            return self.build_self_payload(sess, toast=f"Você aprendeu {skill['name']}.")

        # Consumables (potions & jewels!)
        if idef["section"] == 14:
            k = it["key"]
            hp_map = {"14:0": 35, "14:1": 80, "14:2": 180, "14:3": 420}
            mp_map = {"14:4": 60, "14:5": 150, "14:6": 360}
            if k in hp_map:
                c["hp"] = min(st["maxHp"], c["hp"] + hp_map[k])
                self._consume_one(c, idx)
                sess.dirty = True
                return self.build_self_payload(sess, sfx="potion")
            if k in mp_map:
                c["mp"] = min(st["maxMp"], c["mp"] + mp_map[k])
                self._consume_one(c, idx)
                sess.dirty = True
                return self.build_self_payload(sess, sfx="potion")
            if k in ("14:13", "14:14", "14:16"):  # Jewel of Bless / Soul / Life
                gear_slots = ("weapon", "shield", "helm", "armor", "pants", "gloves", "boots", "wing")
                slot = target_slot if target_slot in gear_slots else "weapon"
                eq = c["equipment"].get(slot)
                if not eq:
                    # Fallback to first equipped piece
                    for sname, eitem in c["equipment"].items():
                        if eitem and sname in gear_slots:
                            slot, eq = sname, eitem
                            break
                if not eq:
                    return {"type": "toast", "text": "Equipe uma arma ou armadura para aprimorar com a Joia!"}
                cur_lvl = eq.get("level", 0)
                if k == "14:13" and cur_lvl >= 6:
                    return {"type": "toast", "text": "Jewel of Bless aprimora até +6. Use Jewel of Soul até +9!"}
                if cur_lvl >= 13:
                    return {"type": "toast", "text": "Item já está no nível máximo (+13)!"}
                chance = 1.0 if k == "14:13" else (0.75 if cur_lvl < 9 else 0.55)
                self._consume_one(c, idx)
                if random.random() <= chance:
                    eq["level"] = cur_lvl + 1
                    ename = self.game_db["items"].get(eq["key"], {}).get("name", "Item")
                    sess.dirty = True
                    self.emit({"type": "combat_fx", "kind": "levelup", "x": c["x"], "y": c["y"], "color": "#55ddff", "text": f"+{eq['level']}!"})
                    return self.build_self_payload(sess, toast=f"💎 Sucesso! {ename} agora é +{eq['level']}!", sfx="jewel")
                else:
                    eq["level"] = max(0, cur_lvl - 1)
                    sess.dirty = True
                    return self.build_self_payload(sess, toast=f"💔 A Joia falhou! Item voltou para +{eq['level']}.")
            return None

        # Equipable item (enforce authentic IGCN ItemList.xml class & stat requirements!)
        slot = idef["slot"]
        if slot == "ring":
            rings = ("ring1", "ring2")
            if target_slot is None:
                target_slot = next((k for k in rings if not c["equipment"].get(k)), None)
            if target_slot not in rings:
                return {"type": "toast", "text": "Escolha qual anel substituir."}
            slot = target_slot
        if slot in ("weapon", "shield", "helm", "armor", "pants", "gloves", "boots", "wing",
                    "ring1", "ring2", "pendant", "helper"):
            allowed = idef.get("classes") or []
            if allowed and c["classId"] not in allowed:
                return {"type": "toast", "text": f"Sua classe não pode equipar {idef['name']}."}
            missing = []
            if c["level"] < idef.get("reqLvl", 0): missing.append(f"Lv.{idef['reqLvl']}")
            if c["str"] < idef.get("reqStr", 0): missing.append(f"{idef['reqStr']} STR")
            if c["agi"] < idef.get("reqAgi", 0): missing.append(f"{idef['reqAgi']} AGI")
            if c["ene"] < idef.get("reqEne", 0): missing.append(f"{idef['reqEne']} ENE")
            if c["vit"] < idef.get("reqVit", 0): missing.append(f"{idef['reqVit']} VIT")
            if c["cmd"] < idef.get("reqCmd", 0): missing.append(f"{idef['reqCmd']} CMD")
            if missing:
                return {"type": "toast", "text": f"Requer {', '.join(missing)} para equipar {idef['name']}!"}

            prev = c["equipment"].get(slot)
            c["inventory"].pop(idx)
            c["equipment"][slot] = it
            if prev:
                c["inventory"].append(prev)
            sess.dirty = True
            return self.build_self_payload(sess, toast=f"Equipou {idef['name']} +{it.get('level', 0)}")
        return None

    def _consume_one(self, c: Dict[str, Any], inv_idx: int) -> None:
        it = c["inventory"][inv_idx]
        it["qty"] = it.get("qty", 1) - 1
        if it["qty"] <= 0:
            c["inventory"].pop(inv_idx)

    def _try_pickup(self, sess: PlayerSession, drop_id: str) -> Optional[Dict[str, Any]]:
        d = self.drops.get(drop_id)
        if not d:
            return None
        c = sess.char
        if math.hypot(c["x"] - d.x, c["y"] - d.y) > 9.0:
            sess.path = self.find_path(int(c["x"]), int(c["y"]), int(d.x), int(d.y))
            return None
        if d.kind == "zen":
            c["zen"] += d.amount
            self.drops.pop(drop_id, None)
            sess.dirty = True
            return self.build_self_payload(sess, toast=f"+{d.amount:,} Zen", sfx="zen")
        if d.item_key and self._add_item_to_inventory(c, d.item_key, d.item_level, 1):
            self.drops.pop(drop_id, None)
            sess.dirty = True
            return self.build_self_payload(sess, toast=f"Coletou {d.name}", sfx="jewel" if d.is_jewel else "click")
        return {"type": "toast", "text": "Inventário cheio!"}

    def _cast_heal(self, sess: PlayerSession, skill: Dict[str, Any], now: float) -> Dict[str, Any]:
        c = sess.char
        st = self.compute_stats(sess)
        if now < sess.next_atk_at:
            return self.build_self_payload(sess, toast="Aguarde a recarga da habilidade.")
        if c["mp"] < skill["mp"]:
            return self.build_self_payload(sess, toast="Mana insuficiente.")
        if sess.ag < skill.get("ag", 0):
            return self.build_self_payload(sess, toast="AG insuficiente.")
        if c["hp"] >= st["maxHp"]:
            return self.build_self_payload(sess, toast="Sua vida já está cheia.")
        c["mp"] -= skill["mp"]
        sess.ag -= skill.get("ag", 0)
        sess.next_atk_at = now + skill["cd"]
        self._heal_player(sess, int(60 + c["ene"] * 1.4), st["maxHp"], skill["color"])
        return self.build_self_payload(sess)

    def _heal_player(self, sess: PlayerSession, amount: int, max_hp: int, color: str) -> None:
        c = sess.char
        restored = max(0, min(amount, max_hp - c["hp"]))
        if restored:
            c["hp"] += restored
            sess.dirty = True
            self.emit({"type": "combat_fx", "kind": "heal", "x": c["x"], "y": c["y"], "color": color, "text": f"+{restored}"})

    # ---------------- Main 10Hz World Tick ----------------

    def tick(self, dt: float) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
        now = time.time()

        # Expire old ground drops
        expired = [did for did, d in self.drops.items() if now >= d.expires_at]
        for did in expired:
            self.drops.pop(did, None)

        # Update Players
        for sess in list(self.players.values()):
            self._tick_player(sess, dt, now)

        # Update Monsters
        for mon in self.monsters.values():
            self._tick_monster(mon, dt, now)

        events = self.pending_events
        self.pending_events = []
        snapshot = self.build_snapshot()
        return snapshot, events

    def _tick_player(self, sess: PlayerSession, dt: float, now: float) -> None:
        c = sess.char
        formula_id = int(self.game_db["classes"][str(c["classId"])].get("formulaClassId", c["classId"]))
        st = self.compute_stats(sess)

        sess.ag = min(sess.ag, st["maxAg"])
        sess.sd = min(sess.sd, st["maxSd"])

        # Os recursos são atualizados no mesmo ciclo de recuperação do mundo.
        if now - sess.last_regen_at >= 1.5:
            sess.last_regen_at = now
            safe = self.is_safe_zone(int(c["x"]), int(c["y"]))
            hp_r = int(st["maxHp"] * (0.12 if safe else 0.025)) + 2
            mp_r = int(st["maxMp"] * (0.14 if safe else 0.05)) + 3
            c["hp"] = min(st["maxHp"], c["hp"] + hp_r)
            c["mp"] = min(st["maxMp"], c["mp"] + mp_r)
            ag_percent = 5 if formula_id == 1 else 3
            sess.ag = min(st["maxAg"], sess.ag + (5 if safe else 2) + st["maxAg"] * ag_percent // 100)
            if safe:
                sess.sd = min(st["maxSd"], sess.sd + max(1, st["maxSd"] // 30))

        # Periodic SQLite autosave
        if sess.dirty and now - sess.last_save_at >= 12.0:
            self.db.save_character(c)
            sess.last_save_at = now
            sess.dirty = False

        # Auto-Hunt (MU Helper)
        if self.is_safe_zone(int(c["x"]), int(c["y"])):
            # Preserve movement through the gate, including the Helper's exit path.
            sess.target_monster_id = None
            if sess.state in ("attack", "skill"):
                sess.state = "idle"
        elif sess.auto_hunt:
            self._tick_autohunt(sess, st, now)

        # Follow target monster if attacking
        target_mon = self.monsters.get(sess.target_monster_id) if sess.target_monster_id else None
        if target_mon and target_mon.state == "dead":
            sess.target_monster_id = None
            target_mon = None

        skill_def = self._known_skill(sess, sess.active_skill_id)
        if skill_def and not self._can_use_attack_skill(sess, skill_def):
            skill_def = None
        atk_range = float(skill_def["range"]) if skill_def else (6.0 if formula_id in (0, 2, 5) else 2.6)

        if target_mon:
            dist = math.hypot(target_mon.x - c["x"], target_mon.y - c["y"])
            if dist <= atk_range:
                sess.path.clear()
                sess.dir = math.atan2(target_mon.y - c["y"], target_mon.x - c["x"])
                if now >= sess.next_atk_at:
                    self._perform_player_attack(sess, target_mon, st, skill_def, now)
                else:
                    sess.state = "idle"
                return
            elif not sess.path:
                sess.path = self.find_path(int(round(c["x"])), int(round(c["y"])), int(round(target_mon.x)), int(round(target_mon.y)))

        # Move along path
        if sess.path:
            tx, ty = sess.path[0]
            dx, dy = tx - c["x"], ty - c["y"]
            dist = math.hypot(dx, dy)
            speed = 4.2 * dt  # tiles/sec (classic MU run cadence)
            if dist <= speed:
                c["x"], c["y"] = float(tx), float(ty)
                sess.path.pop(0)
            else:
                c["x"] += (dx / dist) * speed
                c["y"] += (dy / dist) * speed
            sess.dir = math.atan2(dy, dx)
            sess.state = "walk"
        else:
            if now >= sess.next_atk_at - 0.15:
                sess.state = "idle"

    def _tick_autohunt(self, sess: PlayerSession, st: Dict[str, Any], now: float) -> None:
        c = sess.char
        # Auto-pot
        if sess.auto_pot:
            if c["hp"] < st["maxHp"] * 0.55:
                for key in ("14:3", "14:2", "14:1", "14:0"):
                    pot = next((it for it in c["inventory"] if it["key"] == key), None)
                    if pot:
                        self._use_or_equip_item(sess, pot["uid"])
                        break
            if c["mp"] < st["maxMp"] * 0.35:
                for key in ("14:6", "14:5", "14:4"):
                    pot = next((it for it in c["inventory"] if it["key"] == key), None)
                    if pot:
                        self._use_or_equip_item(sess, pot["uid"])
                        break

        # Auto-pick nearby drops
        if sess.auto_pick:
            for did, d in list(self.drops.items()):
                if math.hypot(c["x"] - d.x, c["y"] - d.y) <= 7.5:
                    self._try_pickup(sess, did)

        # Acquire nearest living monster around anchor
        if not sess.target_monster_id or sess.target_monster_id not in self.monsters or self.monsters[sess.target_monster_id].state == "dead":
            best = None
            best_d = 22.0
            for mon in self.monsters.values():
                if mon.state == "dead":
                    continue
                d_anchor = math.hypot(mon.x - sess.anchor_x, mon.y - sess.anchor_y)
                if d_anchor > 24.0:
                    continue
                d_me = math.hypot(mon.x - c["x"], mon.y - c["y"])
                if d_me < best_d:
                    best_d = d_me
                    best = mon
            if best:
                sess.target_monster_id = best.id
            elif not sess.path and math.hypot(c["x"] - sess.anchor_x, c["y"] - sess.anchor_y) > 4.0:
                sess.path = self.find_path(int(c["x"]), int(c["y"]), int(sess.anchor_x), int(sess.anchor_y))

    def _can_use_attack_skill(self, sess: PlayerSession, skill: Dict[str, Any]) -> bool:
        return not skill.get("heal") and sess.char["mp"] >= skill["mp"] and sess.ag >= skill.get("ag", 0)

    def _perform_player_attack(
        self,
        sess: PlayerSession,
        primary: MonsterEntity,
        st: Dict[str, Any],
        skill_def: Optional[Dict[str, Any]],
        now: float,
    ) -> None:
        c = sess.char
        if self.is_safe_zone(int(c["x"]), int(c["y"])):
            sess.target_monster_id = None
            return
        use_skill = skill_def is not None and self._can_use_attack_skill(sess, skill_def)
        if use_skill:
            c["mp"] -= skill_def["mp"]
            sess.ag -= skill_def.get("ag", 0)
            sess.dirty = True
            mult = float(skill_def["mult"])
            aoe = float(skill_def["aoe"])
            color = skill_def["color"]
            cd = max(st["atkCd"], float(skill_def["cd"]))
            sess.state = "skill"
        else:
            mult = 1.0
            aoe = 0.0
            color = "#ffffff"
            cd = st["atkCd"]
            sess.state = "attack"

        sess.next_atk_at = now + cd

        targets = [primary]
        chain = skill_def.get("chain", []) if use_skill else []
        if chain:
            remaining = [mon for mon in self.monsters.values() if mon.id != primary.id and mon.state != "dead"]
            for _ in chain[1:]:
                last = targets[-1]
                nearby = [(math.hypot(mon.x - last.x, mon.y - last.y), mon.id, mon) for mon in remaining]
                if not nearby:
                    break
                distance, _, closest = min(nearby)
                if distance > aoe:
                    break
                targets.append(closest)
                remaining.remove(closest)
        elif aoe > 0:
            for mon in self.monsters.values():
                if mon.id != primary.id and mon.state != "dead":
                    if math.hypot(mon.x - primary.x, mon.y - primary.y) <= aoe:
                        targets.append(mon)
                        if len(targets) >= 5:
                            break

        self.emit({
            "type": "combat_fx",
            "kind": "skill" if use_skill else "swing", "cooldown": cd,
            "charId": c["id"],
            "sx": c["x"], "sy": c["y"],
            "tx": primary.x, "ty": primary.y,
            "color": color,
            "aoe": 0 if chain else aoe,
            "skillId": skill_def["id"] if use_skill else 0,
            **({"chainTargets": [{"x": mon.x, "y": mon.y} for mon in targets[1:]]} if chain else {}),
        })

        for index, mon in enumerate(targets):
            raw_dmg = random.randint(st["dmgMin"], st["dmgMax"]) * mult
            if chain:
                raw_dmg *= chain[index]
            is_crit = random.random() < 0.16
            if is_crit:
                raw_dmg *= 1.45
            dmg = max(2, int(raw_dmg - mon.defense * 0.45))
            mon.hp = max(0, mon.hp - dmg)
            mon.target_char_id = c["id"]

            self.emit({
                "type": "combat_fx",
                "kind": "hit",
                "monsterId": mon.id,
                "x": mon.x, "y": mon.y,
                "dmg": dmg,
                "crit": is_crit,
                "color": "#55ddff" if is_crit else "#ffdd55",
            })

            if use_skill and skill_def.get("drainLife"):
                self._heal_player(sess, int(c["ene"] / 15 + mon.level / 2.5), st["maxHp"], "#55ff99")
            if mon.hp <= 0:
                self._on_monster_killed(sess, mon, now)

    def _on_monster_killed(self, sess: PlayerSession, mon: MonsterEntity, now: float) -> None:
        c = sess.char
        mon.state = "dead"
        mon.target_char_id = None
        mon.respawn_at = now + mon.respawn_sec
        if sess.target_monster_id == mon.id:
            sess.target_monster_id = None

        # Grant EXP (and share 35% bonus EXP to nearby friends in Lorencia!)
        gain_exp = int(mon.exp * config.EXP_RATE)
        self._grant_exp(sess, gain_exp)
        for other in self.players.values():
            if other.char["id"] != c["id"]:
                if math.hypot(other.char["x"] - mon.x, other.char["y"] - mon.y) <= 18.0:
                    self._grant_exp(other, int(gain_exp * 0.45))

        # Drop Zen
        zen_amt = int(random.randint(mon.zen_min, mon.zen_max) * config.ZEN_RATE)
        zen_id = secrets.token_hex(5)
        self.drops[zen_id] = GroundDrop(
            id=zen_id,
            x=mon.x + random.uniform(-0.6, 0.6),
            y=mon.y + random.uniform(-0.6, 0.6),
            kind="zen",
            amount=zen_amt,
            name=f"{zen_amt:,} Zen",
            expires_at=now + 60.0,
        )

        # Roll Item / Potion / Jewel drop
        if random.random() <= config.DROP_RATE or mon.monster_id in (42, 43):
            drop_key, drop_lvl = self._roll_item_drop(mon)
            idef = self.game_db["items"].get(drop_key)
            if idef:
                did = secrets.token_hex(5)
                is_jewel = drop_key in ("14:13", "14:14", "14:16")
                label = f"{idef['name']} +{drop_lvl}" if drop_lvl > 0 else idef["name"]
                self.drops[did] = GroundDrop(
                    id=did,
                    x=mon.x + random.uniform(-0.9, 0.9),
                    y=mon.y + random.uniform(-0.9, 0.9),
                    kind="item",
                    item_key=drop_key,
                    item_level=drop_lvl,
                    name=label,
                    is_jewel=is_jewel,
                    expires_at=now + 75.0,
                )
                if is_jewel:
                    self.emit({"type": "combat_fx", "kind": "jewel_drop", "x": mon.x, "y": mon.y, "text": f"💎 {label}"})

    def _roll_item_drop(self, mon: MonsterEntity) -> Tuple[str, int]:
        r = random.random()
        # Bosses guarantee jewels or high-tier gear/wings!
        if mon.monster_id in (42, 43):
            return random.choice([("14:13", 0), ("14:14", 0), ("14:16", 0), ("12:0", 2), ("12:1", 2), ("0:14", 3), ("5:5", 3)])
        # Rare Jewel drop (8%)
        if r < 0.08:
            return random.choice([("14:13", 0), ("14:14", 0), ("14:16", 0)])
        # Potions (52%)
        if r < 0.60:
            if mon.level >= 12:
                return random.choice([("14:2", 0), ("14:5", 0), ("14:3", 0)])
            return random.choice([("14:1", 0), ("14:4", 0), ("14:2", 0)])
        # Gear matching monster DropLevel from IGCN ItemList.xml!
        eligible = [
            k for k, it in self.game_db["items"].items()
            if (it["section"] <= 11 and it.get("model") or it.get("learnSkill") is not None)
            and max(1, mon.level - 6) <= it.get("dropLevel", 999) <= (mon.level + 5)
        ]
        if eligible:
            key = random.choice(eligible)
            return key, 0 if self.game_db["items"][key].get("learnSkill") is not None else random.randint(0, 3)
        return random.choice(["0:1", "5:0", "4:0", "14:1"]), random.randint(0, 2)

    def _grant_exp(self, sess: PlayerSession, amount: int) -> None:
        c = sess.char
        if c["level"] >= config.MAX_LEVEL:
            return
        c["exp"] += amount
        leveled = False
        while c["exp"] >= exp_for_next_level(c["level"]) and c["level"] < config.MAX_LEVEL:
            c["exp"] -= exp_for_next_level(c["level"])
            c["level"] += 1
            c["points"] += config.POINTS_PER_LEVEL
            if c["level"] == config.MAX_LEVEL:
                c["exp"] = 0
            leveled = True
        if leveled:
            st = self.compute_stats(sess)
            c["hp"], c["mp"] = st["maxHp"], st["maxMp"]
            sess.ag, sess.sd = st["maxAg"], st["maxSd"]
            self.emit({"type": "combat_fx", "kind": "levelup", "charId": c["id"], "x": c["x"], "y": c["y"], "color": "#ffd740", "text": f"LEVEL {c['level']}!"})
            self.db.save_character(c)
        sess.dirty = True

    def _tick_monster(self, mon: MonsterEntity, dt: float, now: float) -> None:
        if mon.state == "dead":
            if now >= mon.respawn_at:
                mon.hp = mon.max_hp
                mon.x, mon.y = mon.home_x, mon.home_y
                mon.state = "idle"
                mon.target_char_id = None
            return

        # Validate target player
        target = self.players.get(mon.target_char_id) if mon.target_char_id else None
        if target:
            tc = target.char
            if self.is_safe_zone(int(tc["x"]), int(tc["y"])) or math.hypot(mon.x - mon.home_x, mon.y - mon.home_y) > 18.0:
                mon.target_char_id = None
                target = None

        # Aggro nearby players outside Safe Zone
        if not target:
            for p in self.players.values():
                pc = p.char
                if self.is_safe_zone(int(pc["x"]), int(pc["y"])):
                    continue
                if math.hypot(pc["x"] - mon.x, pc["y"] - mon.y) <= mon.view_range:
                    mon.target_char_id = pc["id"]
                    target = p
                    break

        if target:
            tc = target.char
            dx, dy = tc["x"] - mon.x, tc["y"] - mon.y
            dist = math.hypot(dx, dy)
            mon.dir = math.atan2(dy, dx)
            if dist <= mon.atk_range:
                mon.state = "attack"
                if now >= mon.next_atk_at:
                    mon.next_atk_at = now + 1.55
                    pst = self.compute_stats(target)
                    dmg = max(1, random.randint(mon.dmg_min, mon.dmg_max) - int(pst["defense"] * 0.55))
                    tc["hp"] = max(0, tc["hp"] - dmg)
                    self.emit({
                        "type": "combat_fx", "kind": "player_hit",
                        "monsterId": mon.id, "cooldown": mon.next_atk_at - now,
                        "charId": tc["id"], "x": tc["x"], "y": tc["y"],
                        "dmg": dmg, "color": "#ff4444",
                    })
                    if tc["hp"] <= 0:
                        tc["hp"] = pst["maxHp"]
                        tc["mp"] = pst["maxMp"]
                        target.ag, target.sd = pst["maxAg"], pst["maxSd"]
                        tc["x"], tc["y"] = float(config.SPAWN_POINT[0]), float(config.SPAWN_POINT[1])
                        target.shop_id = None
                        target.path.clear()
                        target.target_monster_id = None
                        target.auto_hunt = False
                        mon.target_char_id = None
                        self.emit({"type": "chat", "system": True, "text": f"💀 {tc['name']} foi derrotado por {mon.name} e voltou para Lorencia."})
            else:
                step = 2.7 * dt
                nx = mon.x + (dx / dist) * step
                ny = mon.y + (dy / dist) * step
                if self.is_walkable(int(nx), int(ny)) and not self.is_safe_zone(int(nx), int(ny)):
                    mon.x, mon.y = nx, ny
                    mon.state = "move"
                else:
                    mon.state = "idle"
            return

        # Idle / gentle wander around home
        if mon.state == "move":
            dx, dy = mon.move_tx - mon.x, mon.move_ty - mon.y
            dist = math.hypot(dx, dy)
            step = 1.6 * dt
            if dist <= step:
                mon.x, mon.y = mon.move_tx, mon.move_ty
                mon.state = "idle"
                mon.next_wander_at = now + random.uniform(2.5, 7.0)
            else:
                nx = mon.x + (dx / dist) * step
                ny = mon.y + (dy / dist) * step
                if self.is_walkable(int(nx), int(ny)) and not self.is_safe_zone(int(nx), int(ny)):
                    mon.x, mon.y = nx, ny
                    mon.dir = math.atan2(dy, dx)
                else:
                    mon.state = "idle"
                    mon.next_wander_at = now + 2.0
        elif now >= mon.next_wander_at:
            tx = int(mon.home_x + random.randint(-4, 4))
            ty = int(mon.home_y + random.randint(-4, 4))
            if self.is_walkable(tx, ty) and not self.is_safe_zone(tx, ty):
                mon.move_tx, mon.move_ty = float(tx), float(ty)
                mon.state = "move"
            else:
                mon.next_wander_at = now + 2.5

    # ---------------- Network Serialization ----------------

    def build_self_payload(self, sess: PlayerSession, toast: Optional[str] = None, sfx: Optional[str] = None) -> Dict[str, Any]:
        c = sess.char
        st = self.compute_stats(sess)
        payload: Dict[str, Any] = {
            "type": "self_update",
            "sellPrices": self._sell_prices(c),
            "char": {
                **c,
                **st,
                "ag": min(sess.ag, st["maxAg"]),
                "sd": min(sess.sd, st["maxSd"]),
                "autoHunt": sess.auto_hunt,
                "autoPick": sess.auto_pick,
                "autoPot": sess.auto_pot,
                "activeSkillId": sess.active_skill_id,
                "skillSlots": c.get("skillSlots", []),
                "warehouse": c.get("warehouse", []),
            },
        }
        if toast:
            payload["toast"] = toast
        if sfx:
            payload["sfx"] = sfx
        return payload

    def build_snapshot(self) -> Dict[str, Any]:
        players_out = []
        for sess in self.players.values():
            c = sess.char
            st = self.compute_stats(sess)
            eq_vis = {slot: ({"key": it["key"], "level": it.get("level", 0)} if it else None) for slot, it in c["equipment"].items()}
            players_out.append({
                "id": c["id"],
                "name": c["name"],
                "classId": c["classId"],
                "level": c["level"],
                "resets": c["resets"],
                "x": round(c["x"], 2),
                "y": round(c["y"], 2),
                "dir": round(sess.dir, 2),
                "state": sess.state,
                "shopId": self._active_shop(sess),
                "hp": c["hp"],
                "maxHp": st["maxHp"],
                "mp": c["mp"],
                "maxMp": st["maxMp"],
                "ag": min(sess.ag, st["maxAg"]),
                "maxAg": st["maxAg"],
                "sd": min(sess.sd, st["maxSd"]),
                "maxSd": st["maxSd"],
                "exp": c["exp"],
                "expNext": st["expNext"],
                "zen": c["zen"],
                "points": c["points"],
                "buffSec": st["buffSec"],
                "autoHunt": sess.auto_hunt,
                "equipment": eq_vis,
            })

        monsters_out = []
        for m in self.monsters.values():
            if m.state == "dead":
                continue
            monsters_out.append([
                m.id, m.monster_id, round(m.x, 2), round(m.y, 2),
                round(m.dir, 2), m.hp, m.max_hp, m.state,
            ])

        drops_out = [
            {
                "id": d.id, "x": round(d.x, 2), "y": round(d.y, 2),
                "kind": d.kind, "name": d.name, "isJewel": d.is_jewel,
            }
            for d in self.drops.values()
        ]

        return {
            "type": "state",
            "players": players_out,
            "monsters": monsters_out,
            "drops": drops_out,
        }
