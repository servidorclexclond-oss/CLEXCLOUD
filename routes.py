import secrets
from fastapi import APIRouter, Depends, Header, HTTPException
from server.config import API_KEY
from server.database import latest_events
from server.monitor import get_system_status

router = APIRouter(prefix="/api", tags=["MTZ SERVER"])

def require_api_key(x_api_key: str | None = Header(default=None)):
    if not API_KEY or API_KEY == "COLOQUE_UMA_CHAVE_LONGA_AQUI":
        raise HTTPException(status_code=503, detail="Configure uma MTZ_API_KEY privada no arquivo .env.")
    if not x_api_key or not secrets.compare_digest(x_api_key, API_KEY):
        raise HTTPException(status_code=401, detail="Chave de API inválida.")
    return True

@router.get("/status")
def status(_: bool = Depends(require_api_key)):
    return {"project": "MTZ SERVER", "status": "online", "system": get_system_status()}

@router.get("/events")
def events(_: bool = Depends(require_api_key)):
    return {"events": latest_events()}
