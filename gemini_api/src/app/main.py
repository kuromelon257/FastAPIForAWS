"""FastAPIアプリのエントリポイント。"""

from __future__ import annotations

from fastapi import FastAPI

from app.api.di import Container
from app.api.routes import router


def create_app() -> FastAPI:
    """DI コンテナを組み込んだアプリを生成する。"""
    container = Container()
    app = FastAPI(title="Gemini API (Clean Architecture)")
    app.container = container  # type: ignore[attr-defined]
    app.include_router(router)
    return app


app = create_app()
