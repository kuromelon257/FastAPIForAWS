"""APIの入出力を定義するドメインモデル。"""

from __future__ import annotations

from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    """/analyze の入力ボディ。"""
    text: str = Field(min_length=1, max_length=20_000)


class AnalyzeResponse(BaseModel):
    """/analyze の出力ボディ。"""
    output: str
