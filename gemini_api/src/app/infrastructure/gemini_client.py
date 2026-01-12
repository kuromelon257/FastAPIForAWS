"""Gemini公式SDKを使うインフラ層の実装。"""

from __future__ import annotations

from google import genai


class GeminiClient:
    """
    google-genai (公式) を使う実装。
    認証は API Key (AI Studio) を想定。
    Vertex AI を使う場合も同SDKで寄せられます。
    """

    def __init__(self, *, api_key: str, model: str) -> None:
        """APIキーとモデル名を設定してクライアントを初期化する。"""
        self._client = genai.Client(api_key=api_key)
        self._model = model

    async def generate(self, *, prompt: str) -> str:
        """指定プロンプトで生成し、テキストのみ返す。"""
        # 動作確認用の固定レスポンス。実運用ではSDK呼び出しを有効化する。
        # resp = self._client.models.generate_content(
        #     model=self._model,
        #     contents=prompt,
        # )
        # return (resp.text or "").strip()
        return "ダミーの要約結果です。"
