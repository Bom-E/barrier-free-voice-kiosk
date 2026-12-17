"""FastAPI application entrypoint."""

from fastapi import FastAPI

from app.api.v1.routes import voice


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(title="Barrier-Free Kiosk API")
    app.include_router(voice.router, prefix="/api/v1")
    return app


app = create_app()
