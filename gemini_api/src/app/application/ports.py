"""外部AIクライアントに求めるインターフェースを定義する。"""

from __future__ import annotations

from typing import Protocol


class GeminiPort(Protocol):
    """Gemini 互換の生成APIに必要な最小インターフェース。"""

    async def generate(self, *, prompt: str) -> str:
        """プロンプトを渡して生成結果を返す。"""
        ...


class VertexSearchPort(Protocol):
    """Vertex AI Search への取り込みに必要な最小インターフェース。"""

    async def import_documents(self, *, gcs_uri: str) -> str:
        """GCS 上のPDFなどを取り込み、操作名を返す。"""
        ...
