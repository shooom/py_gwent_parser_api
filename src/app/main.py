from fastapi import FastAPI

from src.app.api.routes import api_router


def create_app() -> FastAPI:
    app = FastAPI(title="Gwent API", version="0.1.0")
    app.include_router(api_router)
    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", reload=True)