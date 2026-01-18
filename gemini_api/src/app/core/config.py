"""環境変数から設定を読み込む。"""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """アプリ設定の読み込み定義。"""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    gemini_api_key: str
    gemini_model: str = "gemini-2.0-flash"
    vertex_project: str = ""
    vertex_location: str = "global"
    vertex_collection: str = "default_collection"
    vertex_data_store: str = ""
    vertex_branch: str = "default_branch"
    vertex_data_schema: str = "content"


settings = Settings()
