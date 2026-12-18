"""FastAPI + WebSocket entrypoint for MuWeb 3D Multiplayer Server."""

from __future__ import annotations
import asyncio
import json
import sys
import time
from collections import deque
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, Dict

from fastapi import FastAPI, HTTPException, Query, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

sys.path.insert(0, str(Path(__file__).parent))
import config
from db import Database, MAX_CHARACTERS_PER_ACCOUNT
from world import GameWorld

db = Database(config.DB_PATH)
world = GameWorld(db)


async def world_loop() -> None:
    interval = 1.0 / config.TICK_HZ
    last = time.perf_counter()
    while True:
        now = time.perf_counter()
        dt = min(0.25, max(0.01, now - last))
        last = now

        if world.players:
            snapshot, events = world.tick(dt)
            snap_text = json.dumps(snapshot, separators=(",", ":"))
            event_texts = [(ev.get("recipient"), json.dumps(ev, separators=(",", ":"))) for ev in events]

            dead_ids = []
            for cid, sess in list(world.players.items()):
                try:
                    await sess.ws.send_text(snap_text)
                    for recipient, et in event_texts:
                        if recipient is None or recipient == cid:
                            await sess.ws.send_text(et)
                except Exception:
                    dead_ids.append((cid, sess))
            for cid, dead in dead_ids:
                if world.players.get(cid) is dead:
                    world.remove_player(cid)

        elapsed = time.perf_counter() - now
        await asyncio.sleep(max(0.005, interval - elapsed))


@asynccontextmanager
async def lifespan(_app: FastAPI):
    task = asyncio.create_task(world_loop())
    try:
        yield
    finally:
        task.cancel()
        for sess in list(world.players.values()):
            db.save_character(sess.char)


app = FastAPI(title="MuWeb 3D Multiplayer", lifespan=lifespan)
ALLOWED_ORIGINS = ["https://mumercedes.duckdns.org", "http://localhost:8080", "http://127.0.0.1:8080"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AuthBody(BaseModel):
    username: str = Field(min_length=3, max_length=16)
    password: str = Field(min_length=4, max_length=128)


class CreateCharBody(BaseModel):
    token: str = Field(min_length=20, max_length=256)
    name: str = Field(min_length=3, max_length=14)
    classId: int = Field(ge=0, le=15, strict=True)

class DeleteCharBody(BaseModel):
    token: str = Field(min_length=20, max_length=256)
    charId: int = Field(ge=1, strict=True)


@app.get("/api/status")
def api_status() -> Dict[str, Any]:
    return {
        "online": len(world.players),
        "players": [p.char["name"] for p in world.players.values()],
        "map": "Lorencia",
        "rates": {"exp": config.EXP_RATE, "drop": config.DROP_RATE, "zen": config.ZEN_RATE, "maxLevel": config.MAX_LEVEL, "resetLevel": config.RESET_LEVEL},
    }


@app.post("/api/register")
def api_register(body: AuthBody) -> Dict[str, Any]:
    try:
        return db.register_account(body.username, body.password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/api/login")
def api_login(body: AuthBody) -> Dict[str, Any]:
    try:
        return db.login_account(body.username, body.password)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc))


@app.get("/api/characters")
def api_characters(token: str = Query(...)) -> Dict[str, Any]:
    acc = db.get_account_by_token(token)
    if not acc:
        raise HTTPException(status_code=401, detail="Sessão expirada. Faça login novamente.")
    return {
        "account": acc,
        "characters": db.list_characters(acc["id"]),
        "maxCharacters": MAX_CHARACTERS_PER_ACCOUNT,
    }


@app.post("/api/characters/create")
def api_create_char(body: CreateCharBody) -> Dict[str, Any]:
    acc = db.get_account_by_token(body.token)
    if not acc:
        raise HTTPException(status_code=401, detail="Sessão expirada.")
    name = body.name.strip()
    if not name.replace("_", "").isalnum() or name.startswith("_") or name.endswith("_") or "__" in name:
        raise HTTPException(status_code=422, detail="Nome do personagem deve ter 3-14 caracteres válidos.")
    cls = world.game_db["classes"].get(str(body.classId))
    if not cls:
        raise HTTPException(status_code=400, detail="Classe inválida.")
    try:
        if cls.get("prototype"):
            char = db.expand_character(acc["id"], name, body.classId, cls)
        else:
            char = db.create_character(acc["id"], name, body.classId, cls, config.SPAWN_POINT)
        return {"character": char}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/api/characters/delete")
def api_delete_char(body: DeleteCharBody) -> Dict[str, Any]:
    acc = db.get_account_by_token(body.token)
    if not acc:
        raise HTTPException(status_code=401, detail="Sessão expirada.")
    if body.charId in world.players:
        raise HTTPException(status_code=400, detail="Personagem está online no momento.")
    ok = db.delete_character(body.charId, acc["id"])
    if not ok:
        raise HTTPException(status_code=404, detail="Personagem não encontrado.")
    return {"deleted": True}


@app.websocket("/ws")
async def ws_endpoint(ws: WebSocket, token: str = Query(...), charId: int = Query(...)) -> None:
    origin = ws.headers.get("origin")
    if origin and origin.rstrip("/") not in ALLOWED_ORIGINS:
        await ws.close(code=4403)
        return
    acc = db.get_account_by_token(token)
    if not acc:
        await ws.close(code=4001)
        return
    char_data = db.get_character(charId, acc["id"])
    if not char_data:
        await ws.close(code=4004)
        return

    if charId in world.players:
        await ws.close(code=4409)
        return
    await ws.accept()
    char_data = db.get_character(charId, acc["id"])
    if not char_data:
        await ws.close(code=4004)
        return
    try:
        sess = world.add_player(char_data, ws)
    except ValueError:
        await ws.close(code=4409)
        return
    try:
        # Send initial full character state + welcome
        await ws.send_text(json.dumps(world.build_self_payload(sess, toast="⚔️ Bem-vindo a Lorencia! Clique no chão para andar ou ligue o MU Helper.")))
        await ws.send_text(json.dumps(world.build_snapshot()))

        rates = deque()
        while True:
            raw = await ws.receive_text()
            if world.players.get(charId) is not sess:
                return
            if len(raw) > 4096:
                await ws.close(code=1009)
                return
            now = time.monotonic()
            rates.append(now)
            while rates and rates[0] < now - 1:
                rates.popleft()
            if len(rates) > 40:
                await ws.close(code=4429)
                return
            try:
                msg = json.loads(raw)
            except json.JSONDecodeError:
                continue
            if not isinstance(msg, dict) or not isinstance(msg.get("type"), str):
                continue
            try:
                reply = world.handle_action(sess, msg)
            except (TypeError, ValueError, KeyError, OverflowError):
                reply = {"type": "toast", "text": "Ação inválida. Verifique os dados e tente novamente."}
            if sess.dirty:
                db.save_character(sess.char)
                sess.dirty = False
                sess.last_save_at = time.time()
            if reply:
                await ws.send_text(json.dumps(reply))
    except WebSocketDisconnect:
        pass
    except Exception:
        pass
    finally:
        if world.players.get(charId) is sess:
            world.remove_player(charId)


# Serve Web Client & Converted Assets
@app.get("/")
def serve_index():
    return FileResponse(str(config.CLIENT_DIR / "index.html"))


app.mount("/", StaticFiles(directory=str(config.CLIENT_DIR), html=True), name="client")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host=config.HOST, port=config.PORT, reload=False)
