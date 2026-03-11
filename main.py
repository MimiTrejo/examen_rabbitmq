from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from infrastructure.adapters.database import init_db
from infrastructure.api import portal_routes, vacancy_routes


app = FastAPI(
    title=settings.APP_NAME,
    description=(
        "Servicio RRHH con Arquitectura Hexagonal. Guarda vacantes en MySQL y "
        "publica eventos en RabbitMQ para el portal interno."
    ),
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(vacancy_routes.router)
app.include_router(portal_routes.router)


@app.on_event("startup")
def startup_event() -> None:
    init_db()


@app.get("/", tags=["Health"])
def read_root() -> dict:
    return {
        "message": "API RRHH Vacantes",
        "status": "running",
        "docs": "/docs",
        "queue": settings.RABBITMQ_QUEUE,
        "portal_file": str(settings.PORTAL_FILE),
    }


@app.get("/health", tags=["Health"])
def health_check() -> dict:
    return {"status": "healthy", "service": "rrhh-vacantes"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=settings.API_PORT,
        reload=True,
    )
