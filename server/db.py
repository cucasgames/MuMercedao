"""SQLite persistence for MuWeb 3D accounts, sessions, and characters."""

from __future__ import annotations
import hashlib
import hmac
import json
import secrets
import sqlite3
import time
from contextlib import closing
from pathlib import Path
from typing import Any, Dict, List, Optional


MAX_CHARACTERS_PER_ACCOUNT = 8


def _hash_password(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000).hex()


class Database:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._init_schema()
        self._install_item_guards()

    def _init_schema(self) -> None:
        cur = self.conn.cursor()
        cur.executescript(
            """
            CREATE TABLE IF NOT EXISTS helper_settings (
                character_id INTEGER PRIMARY KEY,
                preferences TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                created_at INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS sessions (
                token TEXT PRIMARY KEY,
                account_id INTEGER NOT NULL,
                created_at INTEGER NOT NULL,
                FOREIGN KEY (account_id) REFERENCES accounts(id)
            );

            CREATE TABLE IF NOT EXISTS characters (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                account_id INTEGER NOT NULL,
                name TEXT UNIQUE NOT NULL COLLATE NOCASE,
                class_id INTEGER NOT NULL,
                level INTEGER NOT NULL DEFAULT 1,
                resets INTEGER NOT NULL DEFAULT 0,
                exp INTEGER NOT NULL DEFAULT 0,
                points INTEGER NOT NULL DEFAULT 0,
                str INTEGER NOT NULL,
                agi INTEGER NOT NULL,
                vit INTEGER NOT NULL,
                ene INTEGER NOT NULL,
                cmd INTEGER NOT NULL DEFAULT 0,
                hp INTEGER NOT NULL,
                mp INTEGER NOT NULL,
                zen INTEGER NOT NULL DEFAULT 2500,
                map_id INTEGER NOT NULL DEFAULT 0,
                x REAL NOT NULL DEFAULT 133.0,
                y REAL NOT NULL DEFAULT 128.0,
                inventory_json TEXT NOT NULL DEFAULT '[]',
                equipment_json TEXT NOT NULL DEFAULT '{}',
                skills_json TEXT NOT NULL DEFAULT '[]',
                skill_slots_json TEXT NOT NULL DEFAULT '[]',
                warehouse_json TEXT NOT NULL DEFAULT '[]',
                updated_at INTEGER NOT NULL,
                FOREIGN KEY (account_id) REFERENCES accounts(id)
            );
            """
        )
        columns = {row["name"] for row in cur.execute("PRAGMA table_info(characters)")}
        for name in ("skill_slots_json", "warehouse_json"):
            if name not in columns:
                cur.execute(f"ALTER TABLE characters ADD COLUMN {name} TEXT NOT NULL DEFAULT '[]'")
        cur.execute("""CREATE TRIGGER IF NOT EXISTS remove_helper AFTER DELETE ON characters
                       BEGIN DELETE FROM helper_settings WHERE character_id=OLD.id; END""")
        self.conn.commit()

    def helper_settings(self, cid):
        row = self.conn.execute("SELECT preferences FROM helper_settings WHERE character_id=?", (cid,)).fetchone()
        return json.loads(row[0]) if row else {}

    def save_helper(self, cid, options):
        with self.conn:
            self.conn.execute("INSERT OR REPLACE INTO helper_settings VALUES (?, ?)", (cid,json.dumps(options)))

    def _install_item_guards(self):
        # SQLite triggers cover inserts from both character creation connections
        # and writes from the game loop. All container changes commit together.
        with self.conn:
            self.conn.execute("BEGIN IMMEDIATE")
            if self.conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='item_owner_v1'").fetchone():
                return
            self.conn.execute("""
                CREATE TABLE item_owner_v1 (
                    uid TEXT NOT NULL PRIMARY KEY CHECK(length(uid)>0),
                    character_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL CHECK(typeof(quantity)='integer' AND quantity>=1)
                ) WITHOUT ROWID
            """)
            self.conn.execute("CREATE INDEX items_by_owner ON item_owner_v1(character_id)")
            self.conn.execute("""
                CREATE VIEW character_items_v1 AS
                SELECT c.id AS owner, j.value AS item FROM characters c, json_each(c.inventory_json) j
                UNION ALL
                SELECT c.id, j.value FROM characters c, json_each(c.equipment_json) j WHERE j.type != 'null'
                UNION ALL
                SELECT c.id, j.value FROM characters c, json_each(c.warehouse_json) j
            """)
            insert = """
                INSERT INTO item_owner_v1(uid,character_id,quantity)
                SELECT json_extract(item,'$.uid'),owner,coalesce(json_extract(item,'$.qty'),1)
                FROM character_items_v1
            """
            self.conn.execute(insert)
            for name,event in (("create","INSERT"),("store","UPDATE OF inventory_json,equipment_json,warehouse_json,zen")):
                self.conn.execute(f"""
                    CREATE TRIGGER guard_{name}_v1 AFTER {event} ON characters
                    BEGIN
                        SELECT CASE WHEN typeof(NEW.zen)!='integer' OR NEW.zen NOT BETWEEN 0 AND 2000000000
                            THEN RAISE(ABORT,'invalid zen') END;
                        DELETE FROM item_owner_v1 WHERE character_id=NEW.id;
                        {insert} WHERE owner=NEW.id;
                    END
                """)
            self.conn.execute("""
                CREATE TRIGGER guard_remove_v1 AFTER DELETE ON characters
                BEGIN
                    DELETE FROM item_owner_v1 WHERE character_id=OLD.id;
                END
            """)

    def register_account(self, username: str, password: str) -> Dict[str, Any]:
        username = username.strip()
        if len(username) < 3 or len(username) > 16 or not username.replace("_", "").isalnum():
            raise ValueError("Usuário deve ter 3-16 caracteres (letras, números ou _).")
        if len(password) < 4:
            raise ValueError("Senha deve ter pelo menos 4 caracteres.")
        salt = secrets.token_hex(16)
        pw_hash = _hash_password(password, salt)
        now = int(time.time())
        try:
            cur = self.conn.execute(
                "INSERT INTO accounts (username, password_hash, salt, created_at) VALUES (?, ?, ?, ?)",
                (username, pw_hash, salt, now),
            )
            self.conn.commit()
        except sqlite3.IntegrityError:
            raise ValueError("Este nome de usuário já existe.")
        token = self._create_session(cur.lastrowid)
        return {"accountId": cur.lastrowid, "username": username, "token": token}

    def login_account(self, username: str, password: str) -> Dict[str, Any]:
        row = self.conn.execute(
            "SELECT * FROM accounts WHERE username = ?", (username.strip(),)
        ).fetchone()
        if not row:
            raise ValueError("Usuário ou senha inválidos.")
        calc = _hash_password(password, row["salt"])
        if not hmac.compare_digest(calc, row["password_hash"]):
            raise ValueError("Usuário ou senha inválidos.")
        token = self._create_session(row["id"])
        return {"accountId": row["id"], "username": row["username"], "token": token}

    def _create_session(self, account_id: int) -> str:
        token = secrets.token_urlsafe(32)
        self.conn.execute(
            "INSERT INTO sessions (token, account_id, created_at) VALUES (?, ?, ?)",
            (token, account_id, int(time.time())),
        )
        self.conn.commit()
        return token

    def get_account_by_token(self, token: str) -> Optional[Dict[str, Any]]:
        if not token:
            return None
        row = self.conn.execute(
            """
            SELECT a.id, a.username
            FROM sessions s
            JOIN accounts a ON a.id = s.account_id
            WHERE s.token = ?
            """,
            (token,),
        ).fetchone()
        return {"id": row["id"], "username": row["username"]} if row else None

    def list_characters(self, account_id: int) -> List[Dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT * FROM characters WHERE account_id = ? ORDER BY id ASC", (account_id,)
        ).fetchall()
        return [self._row_to_char(r) for r in rows]

    def get_character(self, char_id: int, account_id: Optional[int] = None) -> Optional[Dict[str, Any]]:
        if account_id is not None:
            row = self.conn.execute(
                "SELECT * FROM characters WHERE id = ? AND account_id = ?", (char_id, account_id)
            ).fetchone()
        else:
            row = self.conn.execute("SELECT * FROM characters WHERE id = ?", (char_id,)).fetchone()
        return self._row_to_char(row) if row else None

    def create_character(
        self,
        account_id: int,
        name: str,
        class_id: int,
        class_info: Dict[str, Any],
        spawn_xy: tuple[int, int],
    ) -> Dict[str, Any]:
        name = self._validate_character_data(name, class_info)
        # Starter equipment & inventory
        sw_sec, sw_idx = class_info["starterWeapon"]
        starter_weapon = {
            "uid": secrets.token_hex(16),
            "key": f"{sw_sec}:{sw_idx}",
            "level": 1,
            "qty": 1,
        }
        equipment = {"weapon": starter_weapon}
        inventory = [
            {"uid": secrets.token_hex(16), "key": "14:1", "level": 0, "qty": 10},  # 10x Small HP Potion
            {"uid": secrets.token_hex(16), "key": "14:4", "level": 0, "qty": 10},  # 10x Small MP Potion
            {"uid": secrets.token_hex(16), "key": "14:13", "level": 0, "qty": 1},  # 1x Starter Jewel of Bless
        ]
        skills = [class_info["starterSkill"]]
        # Give DK/DW/Elf a second classic skill right away to test AoE/buffs!
        if class_id == 0:
            skills.append(9)   # Evil Spirit
        elif class_id == 1:
            skills.append(41)  # Twisting Slash
        elif class_id == 2:
            skills.append(26)  # Heal
        elif class_id == 3:
            skills.append(41)  # Twisting Slash
        elif class_id == 5:
            skills.append(214)  # Drain Life
        elif class_info.get("starterSkill") not in (4, 9, 11, 22, 24, 26, 41, 42, 61, 214, 215):
            skills = [class_info["starterSkill"]]

        max_hp = int(class_info["baseHp"] + class_info["vit"] * class_info["vitToHp"])
        max_mp = int(class_info["baseMp"] + class_info["ene"] * class_info["eneToMp"])
        now = int(time.time())
        try:
            with closing(sqlite3.connect(str(self.db_path))) as conn, conn:
                cur = conn.execute(
                    """
                    INSERT INTO characters (
                        account_id, name, class_id, level, resets, exp, points,
                        str, agi, vit, ene, cmd, hp, mp, zen, map_id, x, y,
                        inventory_json, equipment_json, skills_json, updated_at,
                        skill_slots_json, warehouse_json
                    )
                    SELECT ?, ?, ?, 1, 0, 0, 10, ?, ?, ?, ?, ?, ?, ?, 3500, 0, ?, ?, ?, ?, ?, ?, ?, ?
                    WHERE (SELECT COUNT(*) FROM characters WHERE account_id = ?) < ?
                    """,
                    (
                        account_id, name, class_id,
                        class_info["str"], class_info["agi"], class_info["vit"],
                        class_info["ene"], class_info["cmd"], max_hp, max_mp,
                        float(spawn_xy[0]), float(spawn_xy[1]),
                        json.dumps(inventory), json.dumps(equipment), json.dumps(skills), now,
                        json.dumps([]), json.dumps([]),
                        account_id, MAX_CHARACTERS_PER_ACCOUNT,
                    ),
                )
        except sqlite3.IntegrityError:
            raise ValueError("Já existe um personagem com esse nome.")
        if cur.rowcount == 0:
            raise ValueError(f"Limite máximo de {MAX_CHARACTERS_PER_ACCOUNT} personagens por conta.")
        return self.get_character(cur.lastrowid, account_id)

    def expand_character(self, account_id: int, name: str, class_id: int, class_info: Dict[str, Any]) -> Dict[str, Any]:
        name = self._validate_character_data(name, class_info)
        c = class_info
        weapon = {"uid": secrets.token_hex(16), "key": f'{c["starterWeapon"][0]}:{c["starterWeapon"][1]}', "level": 1, "qty": 1}
        inventory = [
            {"uid": secrets.token_hex(16), "key": "14:1", "level": 0, "qty": 10},
            {"uid": secrets.token_hex(16), "key": "14:4", "level": 0, "qty": 10},
        ]
        now = int(time.time())
        try:
            with closing(sqlite3.connect(str(self.db_path))) as conn, conn:
                cur = conn.execute("""
                    INSERT INTO characters(
                        account_id,name,class_id,level,resets,exp,points,str,agi,vit,ene,cmd,hp,mp,zen,
                        map_id,x,y,inventory_json,equipment_json,skills_json,skill_slots_json,warehouse_json,updated_at
                    )
                    SELECT ?,?,?,1,0,0,10,?,?,?,?,?,?,?,3500,0,133,128,?,?,?,'[]','[]',?
                    WHERE (SELECT COUNT(*) FROM characters WHERE account_id=?) < ?
                """, (
                    account_id,name,class_id,c["str"],c["agi"],c["vit"],c["ene"],c["cmd"],
                    c["baseHp"] + c["vit"] * c["vitToHp"], c["baseMp"] + c["ene"] * c["eneToMp"],
                    json.dumps(inventory), json.dumps({"weapon": weapon}),
                    json.dumps([c["starterSkill"]] if c["starterSkill"] else []), now, account_id, MAX_CHARACTERS_PER_ACCOUNT,
                ))
        except sqlite3.IntegrityError:
            raise ValueError("Já existe um personagem com esse nome.")
        if not cur.rowcount:
            raise ValueError(f"Limite máximo de {MAX_CHARACTERS_PER_ACCOUNT} personagens por conta.")
        return self.get_character(cur.lastrowid, account_id)

    @staticmethod
    def _validate_character_data(name: str, class_info: Dict[str, Any]) -> str:
        name = name.strip()
        if (not 3 <= len(name) <= 14 or not name.replace("_", "").isalnum()
                or name.startswith("_") or name.endswith("_") or "__" in name):
            raise ValueError("Nome do personagem deve ter 3-14 caracteres (letras, números ou _).")
        weapon = class_info.get("starterWeapon")
        if (not isinstance(weapon, list) or len(weapon) != 2
                or any(type(part) is not int or part < 0 for part in weapon)
                or type(class_info.get("starterSkill")) is not int or class_info["starterSkill"] < 0
                or any(type(class_info.get(key)) not in (int, float) or class_info[key] < 0
                       for key in ("str", "agi", "vit", "ene", "cmd", "baseHp", "baseMp", "lvlHp", "lvlMp", "vitToHp", "eneToMp"))):
            raise ValueError("Dados iniciais da classe inválidos.")
        return name

    def delete_character(self, char_id: int, account_id: int) -> bool:
        cur = self.conn.execute(
            "DELETE FROM characters WHERE id = ? AND account_id = ?",
            (char_id, account_id),
        )
        self.conn.commit()
        return cur.rowcount > 0

    def save_character(self, c: Dict[str, Any]) -> None:
        with self.conn:
            self.conn.execute(
                """
                UPDATE characters SET
                    level=?, resets=?, exp=?, points=?,
                    str=?, agi=?, vit=?, ene=?, cmd=?,
                    hp=?, mp=?, zen=?, map_id=?, x=?, y=?,
                    inventory_json=?, equipment_json=?, skills_json=?, skill_slots_json=?,
                    warehouse_json=?, updated_at=?
                WHERE id=?
                """,
                (
                    c["level"], c["resets"], c["exp"], c["points"],
                    c["str"], c["agi"], c["vit"], c["ene"], c["cmd"],
                    c["hp"], c["mp"], c["zen"], c["mapId"], c["x"], c["y"],
                    json.dumps(c["inventory"]), json.dumps(c["equipment"]),
                    json.dumps(c["skills"]), json.dumps(c.get("skillSlots", [])),
                    json.dumps(c.get("warehouse", [])), int(time.time()), c["id"],
                ),
            )

    def _row_to_char(self, r: sqlite3.Row) -> Dict[str, Any]:
        return {
            "id": r["id"],
            "accountId": r["account_id"],
            "name": r["name"],
            "classId": r["class_id"],
            "level": r["level"],
            "resets": r["resets"],
            "exp": r["exp"],
            "points": r["points"],
            "str": r["str"],
            "agi": r["agi"],
            "vit": r["vit"],
            "ene": r["ene"],
            "cmd": r["cmd"],
            "hp": r["hp"],
            "mp": r["mp"],
            "zen": r["zen"],
            "mapId": r["map_id"],
            "x": r["x"],
            "y": r["y"],
            "inventory": json.loads(r["inventory_json"] or "[]"),
            "equipment": json.loads(r["equipment_json"] or "{}"),
            "skills": json.loads(r["skills_json"] or "[]"),
            "skillSlots": json.loads(r["skill_slots_json"] or "[]"),
            "warehouse": json.loads(r["warehouse_json"] or "[]"),
        }
