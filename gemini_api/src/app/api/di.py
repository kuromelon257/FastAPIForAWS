"""DIコンテナの定義。"""

from __future__ import annotations

from dependency_injector import containers, providers

from app.application.usecases import AnalyzeTextUseCase
from app.core.config import settings
from app.infrastructure.gemini_client import GeminiClient


class Container(containers.DeclarativeContainer):
    """依存解決のためのプロバイダを束ねる。"""
    wiring_config = containers.WiringConfiguration(modules=["app.api.routes"])

    gemini_client = providers.Singleton(
        GeminiClient,
        api_key=settings.gemini_api_key,
        model=settings.gemini_model,
    )

    analyze_usecase = providers.Factory(
        AnalyzeTextUseCase,
        gemini=gemini_client,
    )
