"""APIルート定義。"""

from __future__ import annotations

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends

from app.api.di import Container
from app.application.usecases import AnalyzeTextUseCase
from app.domain.models import AnalyzeRequest, AnalyzeResponse

router = APIRouter()


@router.post("/analyze", response_model=AnalyzeResponse)
@inject
async def analyze(
    req: AnalyzeRequest,
    usecase: AnalyzeTextUseCase = Depends(Provide[Container.analyze_usecase]),
) -> AnalyzeResponse:
    """テキストを要約して返すエンドポイント。"""
    output = await usecase.execute(text=req.text)
    return AnalyzeResponse(output=output)
