import logging
from logging.config import dictConfig
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.app.api.routes import api_router
from src.app.core.exceptions import DeckValidationError, NotFoundError, DeckModelValidationError

LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "format": "%(asctime)s %(levelname)s [%(name)s] %(message)s"
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "default",
            "stream": "ext://sys.stdout",
        }
    },
    "root": {"level": "INFO", "handlers": ["console"]},
}

dictConfig(LOGGING_CONFIG)


def create_app() -> FastAPI:
    app = FastAPI(title="Gwent API", version="0.1.0")

    @app.exception_handler(DeckValidationError)
    async def deck_validation_error_handler(request: Request, exc: DeckValidationError):
        return JSONResponse(status_code=400, content={"detail": exc.message})

    @app.exception_handler(DeckModelValidationError)
    async def deck_model_validation_error_handler(request: Request, exc: DeckModelValidationError):
        return JSONResponse(status_code=400, content={"detail": exc.message})

    @app.exception_handler(NotFoundError)
    async def not_found_error_handler(request: Request, exc: NotFoundError):
        return JSONResponse(status_code=404, content={"detail": exc.message, "code": exc.code})

    app.include_router(api_router)
    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", reload=True)