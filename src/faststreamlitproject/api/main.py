from fastapi import FastAPI

from faststreamlitproject.api.routers import health, items


def create_app() -> FastAPI:
    application = FastAPI(
        title="faststreamlitproject API",
        description="Sample FastAPI module for the repo.",
        version="0.1.0",
    )
    application.include_router(health.router)
    application.include_router(items.router)
    return application


app = create_app()
