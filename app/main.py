from fastapi import FastAPI

from app.url_shortener.router import router as url_shortener_router


def create_app() -> FastAPI:
    app = FastAPI()
    register_routes(app)
    return app


def register_routes(app: FastAPI) -> None:
    app.include_router(url_shortener_router, prefix="/api/url_shortener", tags=['Url Shortener'])


app = create_app()
