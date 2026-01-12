"""ユースケース単体テスト。"""

from __future__ import annotations

from unittest.mock import AsyncMock, create_autospec

import pytest

from app.application.ports import GeminiPort
from app.application.usecases import AnalyzeTextUseCase


@pytest.mark.asyncio
async def test_usecase_returns_generated_text() -> None:
    """Gemini の生成結果がそのまま返ることを確認する。"""
    gemini = create_autospec(GeminiPort, instance=True)
    gemini.generate = AsyncMock(return_value="ok")

    uc = AnalyzeTextUseCase(gemini=gemini)
    out = await uc.execute(text="hello")
    assert out == "ok"
    gemini.generate.assert_awaited_once()
