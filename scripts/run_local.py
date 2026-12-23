"""Локальный запуск без Docker: встроенный Postgres, Redis в памяти, миграции, бот (polling).

    .venv/Scripts/python scripts/run_local.py

Остальные настройки берутся из .env. Данные Postgres лежат в .pgdata/, Redis при перезапуске очищается.
"""
import os
import subprocess
import sys
import threading
from pathlib import Path

import pgserver
from dotenv import dotenv_values
from fakeredis import TcpFakeServer

ROOT = Path(__file__).resolve().parent.parent
REDIS_PORT = 6390


def main() -> None:
    os.chdir(ROOT)

    server = pgserver.get_server(str(ROOT / ".pgdata"), cleanup_mode="stop")
    if "bc_dev" not in server.psql("SELECT datname FROM pg_database;"):
        server.psql("CREATE DATABASE bc_dev;")
    os.environ["DATABASE_URL"] = server.get_uri().rsplit("/", 1)[0] + "/bc_dev"

    redis = TcpFakeServer(("127.0.0.1", REDIS_PORT), server_type="redis")
    threading.Thread(target=redis.serve_forever, daemon=True).start()
    os.environ["REDIS_URL"] = f"redis://127.0.0.1:{REDIS_PORT}/0"

    # Боевой webhook локально не ставим никогда.
    os.environ["WEBHOOK_BASE_URL"] = ""

    subprocess.run([sys.executable, "-m", "alembic", "upgrade", "head"], check=True)

    if not (os.environ.get("BOT_TOKEN") or dotenv_values(ROOT / ".env").get("BOT_TOKEN")):
        raise SystemExit("Postgres, Redis и миграции готовы. Впиши BOT_TOKEN в .env и запусти ещё раз.")

    sys.path.insert(0, str(ROOT))
    from app.main import main as run_bot

    run_bot()


if __name__ == "__main__":
    main()
