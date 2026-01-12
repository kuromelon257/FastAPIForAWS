"""APIのDI差し替えを含むテスト。"""

from __future__ import annotations

import os
from unittest.mock import AsyncMock, create_autospec

import pytest
from httpx import ASGITransport, AsyncClient

os.environ.setdefault("GEMINI_API_KEY", "test")
os.environ.setdefault("GEMINI_MODEL", "gemini-2.0-flash")

from app.application.ports import GeminiPort
from app.main import create_app


@pytest.mark.asyncio
async def test_api_analyze_overridden_di() -> None:
    """DIのoverrideがルートに反映されることを確認する。"""
    app = create_app()

    gemini = create_autospec(GeminiPort, instance=True)
    gemini.generate = AsyncMock(return_value="mocked")

    app.container.gemini_client.override(gemini)  # type: ignore[attr-defined]

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        resp = await ac.post("/analyze", json={"text": "hi"})
        assert resp.status_code == 200
        assert resp.json() == {"output": "mocked"}
