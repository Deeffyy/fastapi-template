from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.core.config import settings
from app.core.logging import logger
from app.api.v1.endpoints import auth, users, health


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"Starting up | env={settings.APP_ENV}")
    yield
    logger.info("Shutting down")


app = FastAPI(
    title="FastAPI Production Template",
    description="Clean, production-ready FastAPI boilerplate with JWT auth and PostgreSQL",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(health.router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "version": "1.0.0", "env": settings.APP_ENV}
