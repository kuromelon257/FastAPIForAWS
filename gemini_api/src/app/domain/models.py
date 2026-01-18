"""APIの入出力を定義するドメインモデル。"""

from __future__ import annotations

from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    """/analyze の入力ボディ。"""
    text: str = Field(min_length=1, max_length=20_000)


class AnalyzeResponse(BaseModel):
    """/analyze の出力ボディ。"""
    output: str


class ImportDocumentsRequest(BaseModel):
    """Vertex AI Search へのドキュメント取り込みリクエスト。"""

    gcs_uri: str = Field(min_length=1)


class ImportDocumentsResponse(BaseModel):
    """Vertex AI Search 取り込みの受付結果。"""

    operation_name: str
