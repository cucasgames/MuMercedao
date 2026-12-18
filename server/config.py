"""Server configuration for MuWeb 3D Multiplayer."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CLIENT_DIR = BASE_DIR.parent / "client"
DB_PATH = Path(os.getenv("MUWEB_DB_PATH", str(BASE_DIR / "mu_web.db")))

HOST = os.getenv("MUWEB_HOST", "0.0.0.0")
PORT = int(os.getenv("MUWEB_PORT", "8080"))

# Gameplay rates (easy to customize on your VPS!)
EXP_RATE = float(os.getenv("MUWEB_EXP_RATE", "12.0"))
DROP_RATE = float(os.getenv("MUWEB_DROP_RATE", "0.42"))
ZEN_RATE = float(os.getenv("MUWEB_ZEN_RATE", "4.0"))
POINTS_PER_LEVEL = int(os.getenv("MUWEB_POINTS_PER_LEVEL", "5"))
MAX_LEVEL = int(os.getenv("MUWEB_MAX_LEVEL", "2000"))
RESET_LEVEL = int(os.getenv("MUWEB_RESET_LEVEL", "0"))
RESET_BONUS_POINTS = int(os.getenv("MUWEB_RESET_BONUS_POINTS", "120"))

TICK_HZ = 10
SPAWN_POINT = (133, 128)  # Lorencia central Safe Zone square
