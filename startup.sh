#!/data/data/com.termux/files/usr/bin/bash
set -e
cd "$(dirname "$0")/.."

if [ ! -d ".venv" ]; then
  python -m venv .venv
fi
source .venv/bin/activate
pip install -r requirements.txt

if [ ! -f ".env" ]; then
  echo "Arquivo .env não encontrado."
  echo "Execute: cp .env.example .env"
  exit 1
fi

HOST="${MTZ_HOST:-127.0.0.1}"
PORT="${MTZ_PORT:-8000}"
exec uvicorn server.main:app --host "$HOST" --port "$PORT"
