# FastAPIForAWS

FastAPI × クリーンアーキテクチャ（Ports & Adapters）× コンテナAWSデプロイを想定した
Gemini API テンプレートです。最小構成で起動・テスト・型チェックまで通せます。

## 特徴

- FastAPI で API 化
- Ports & Adapters で依存方向を整理（`application` は `Protocol` のみに依存）
- DI で実装差し替え可能（`dependency-injector`）
- ユニットテスト + autospec モック
- 型安全（Pydantic + mypy strict）
- コンテナデプロイ前提（Dockerfile 同梱）

## ディレクトリ構成

```
gemini_api/
  pyproject.toml         # 依存関係とツール設定
  Dockerfile             # コンテナ実行用
  .dockerignore          # Dockerビルド除外
  .env.example           # 環境変数のサンプル
  src/
    app/
      main.py            # FastAPIアプリの入口
      api/               # プレゼンテーション層（HTTP I/O）
        routes.py        # エンドポイント定義
        di.py            # DIコンテナ設定
      core/              # 共通設定
        config.py        # 環境変数から設定を読む
      domain/            # ドメイン層（入出力モデル）
        models.py        # Pydanticの入出力定義
      application/       # アプリケーション層（ユースケース）
        ports.py         # Port(Protocol)定義
        usecases.py      # ユースケース実装
      infrastructure/    # インフラ層（外部サービス実装）
        gemini_client.py # Gemini SDKラッパー
  tests/                 # テスト
    test_usecase.py      # ユースケース単体
    test_api.py          # API + DI差し替え
  mypy.ini               # mypy設定
```

## できること（要件対応）

- FastAPI で API 提供
- Clean Architecture（Ports & Adapters）構成
- コンテナで AWS にそのままデプロイ可能
- UseCase 単体 / API 統合のユニットテスト
- `create_autospec(Protocol)` によるモック自動生成
- Pydantic + mypy による型安全

## mypy / Pydantic / autospec の解説

### mypy（型チェック）

- `mypy` は静的型チェックツールです。型アノテーション通りに使えているかを検査します。
- 本プロジェクトでは `mypy.ini` と `pyproject.toml` で `strict=true` を指定し、型の抜け漏れを早期に検出します。
- 実行例: `mypy`

### Pydantic（データ検証と型安全）

- リクエスト/レスポンスのスキーマを `BaseModel` で定義し、API入出力の型とバリデーションを担います。
- 例: `AnalyzeRequest` の `text` は `min_length=1` で空入力を弾きます。
- FastAPI と連携して自動でバリデーションが行われ、型安全な API を作れます。

### autospec（モック自動生成）

- `unittest.mock.create_autospec()` は、`Protocol` などのインターフェースからモックを生成します。
- 存在しないメソッド呼び出しを防げるため、テストの誤りを早期に検出できます。
- 本プロジェクトでは `GeminiPort` を `autospec` して、`AnalyzeTextUseCase` のテストに利用しています。

## 主なエントリポイント

- API ルート: `gemini_api/src/app/api/routes.py`
- DI コンテナ: `gemini_api/src/app/api/di.py`
- UseCase: `gemini_api/src/app/application/usecases.py`
- Gemini 実装: `gemini_api/src/app/infrastructure/gemini_client.py`
- アプリ起動: `gemini_api/src/app/main.py`

## 実行方法（ローカル）

```bash
cd gemini_api

# Python 3.11 と pip が必要

# 依存
pip install -e ".[dev]"

# 型チェック
mypy

# テスト
pytest -q

# 起動
export GEMINI_API_KEY="xxx"
uvicorn app.main:app --reload --port 8080
```

## コンテナでのローカル実行

```bash
cd gemini_api

# ビルド
docker build -t gemini_api:local .

# 起動（環境変数は .env を使用）
cp .env.example .env
docker run --rm -p 8080:8080 --env-file .env gemini_api:local
```

## リクエスト例

```bash
curl -X POST http://localhost:8080/analyze \
  -H "Content-Type: application/json" \
  -d '{"text":"FastAPIはPythonの高速なWebフレームワークです。"}'
```

レスポンス例:

```json
{"output":"ダミーの要約結果です。"}
```

Vertex AI Search 取り込み例:

```bash
curl -X POST http://localhost:8080/vertex/import \
  -H "Content-Type: application/json" \
  -d '{"gcs_uri":"gs://your-bucket/path/to/document.pdf"}'
```

## セットアップ

前提:

- Python 3.11 以上
- pip が使えること

セットアップ手順:

```bash
cd gemini_api
pip install -e ".[dev]"
```

## 環境変数

`.env.example` を参考に `.env` を作成します。

```
GEMINI_API_KEY=your_key
GEMINI_MODEL=gemini-2.0-flash
VERTEX_PROJECT=your_project_id
VERTEX_LOCATION=global
VERTEX_COLLECTION=default_collection
VERTEX_DATA_STORE=your_data_store_id
VERTEX_BRANCH=default_branch
VERTEX_DATA_SCHEMA=content
```

## AWS へのデプロイ候補

- App Runner: ECR のコンテナをそのまま HTTP 公開
- ECS(Fargate): 本番運用向けの王道構成
- Lambda + コンテナ: 実行時間/コールドスタートを許容できる場合

## 次の拡張案

- 検査ロジック（PII/NG 判定/監査ログ/レート制限）
- 例外設計（エラーレスポンス統一）
- Vertex AI 認証対応
- pyright/ruff/pre-commit の強化
