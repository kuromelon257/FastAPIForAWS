"""ユースケース層の処理を定義する。"""

from __future__ import annotations

from app.application.ports import GeminiPort


class AnalyzeTextUseCase:
    """入力テキストを要約するユースケース。"""

    def __init__(self, gemini: GeminiPort) -> None:
        """依存する生成クライアントを受け取る。"""
        self._gemini = gemini

    async def execute(self, *, text: str) -> str:
        """テキストを要約して返す。"""
        prompt = f"次の文章を要約し、重要点を箇条書きで返して:\n\n{text}"
        return await self._gemini.generate(prompt=prompt)
