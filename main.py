from contextlib import asynccontextmanager
from fastapi import FastAPI
from server.config import APP_NAME
from server.database import add_event, initialize_database
from server.routes import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    add_event("Servidor iniciado")
    yield
    add_event("Servidor encerrado")

app = FastAPI(
    title=APP_NAME,
    description="Núcleo inicial de monitoramento do MTZ SERVER.",
    version="1.0.0",
    lifespan=lifespan,
)
app.include_router(router)

@app.get("/")
def home():
    return {
        "project": "MTZ SERVER",
        "version": "1.0.0",
        "message": "Servidor funcionando. Consulte /docs para a documentação da API.",
    }

@app.get("/health")
def health():
    return {"status": "ok", "service": "mtz-server"}
