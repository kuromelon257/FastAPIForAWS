"""外部AIクライアントに求めるインターフェースを定義する。"""

from __future__ import annotations

from typing import Protocol


class GeminiPort(Protocol):
    """Gemini 互換の生成APIに必要な最小インターフェース。"""

    async def generate(self, *, prompt: str) -> str:
        """プロンプトを渡して生成結果を返す。"""
        ...
