"""APIルート定義。"""

from __future__ import annotations

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends

from app.api.di import Container
from app.application.usecases import AnalyzeTextUseCase, ImportDocumentsUseCase
from app.domain.models import (
    AnalyzeRequest,
    AnalyzeResponse,
    ImportDocumentsRequest,
    ImportDocumentsResponse,
)

router = APIRouter()


@router.post("/analyze", response_model=AnalyzeResponse)
@inject
async def analyze(
    req: AnalyzeRequest,
    usecase: AnalyzeTextUseCase = Depends(Provide[Container.analyze_usecase]),
) -> AnalyzeResponse:
    # テキストを要約して返すエンドポイント。
    # 依存性注入されたユースケースを使用して、リクエストされたテキストの要約を行います。
    # 入力テキストと生成された要約を含むレスポンスを返します。
    output = await usecase.execute(text=req.text)
    return AnalyzeResponse(output=output)


@router.post("/vertex/import", response_model=ImportDocumentsResponse)
@inject
async def import_documents(
    req: ImportDocumentsRequest,
    usecase: ImportDocumentsUseCase = Depends(Provide[Container.import_documents_usecase]),
) -> ImportDocumentsResponse:
    # GCS 上のドキュメントを Vertex AI Search に取り込むエンドポイント。
    # 指定された GCS URI からドキュメントを Vertex AI Search のデータストアにインポートします。
    # インポート処理のオペレーション名を返します。
    operation_name = await usecase.execute(gcs_uri=req.gcs_uri)
    return ImportDocumentsResponse(operation_name=operation_name)
