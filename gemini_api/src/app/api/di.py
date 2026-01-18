"""DIコンテナの定義。"""

from __future__ import annotations

from dependency_injector import containers, providers

from app.application.usecases import AnalyzeTextUseCase, ImportDocumentsUseCase
from app.core.config import settings
from app.infrastructure.gemini_client import GeminiClient
from app.infrastructure.vertex_search_client import VertexSearchClient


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

    vertex_search_client = providers.Singleton(
        VertexSearchClient,
        project=settings.vertex_project,
        location=settings.vertex_location,
        collection=settings.vertex_collection,
        data_store=settings.vertex_data_store,
        branch=settings.vertex_branch,
        data_schema=settings.vertex_data_schema,
    )

    import_documents_usecase = providers.Factory(
        ImportDocumentsUseCase,
        vertex_search=vertex_search_client,
    )
