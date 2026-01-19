"""Vertex AI Search(Discovery Engine) への取り込み実装。"""

from __future__ import annotations

from google.cloud import discoveryengine_v1


class VertexSearchClient:
    """GCS 上のドキュメントを取り込むクライアント。"""

    def __init__(
        self,
        *,
        project: str,
        location: str,
        collection: str,
        data_store: str,
        branch: str,
        data_schema: str,
    ) -> None:
        """接続先のリソース名を構成するパラメータを受け取る。"""
        self._client = discoveryengine_v1.DocumentServiceClient()
        self._project = project
        self._location = location
        self._collection = collection
        self._data_store = data_store
        self._branch = branch
        self._data_schema = data_schema

    def _branch_path(self) -> str:
        # 取り込み先の branch リソース名を生成するヘルパーメソッド。
        # プロジェクト、ロケーション、コレクションなどの設定に基づいて、正しいリソースパスを構築します。
        if self._collection:
            return (
                "projects/"
                f"{self._project}/locations/{self._location}/collections/"
                f"{self._collection}/dataStores/{self._data_store}/branches/{self._branch}"
            )
        return (
            "projects/"
            f"{self._project}/locations/{self._location}/dataStores/"
            f"{self._data_store}/branches/{self._branch}"
        )

    async def import_documents(self, *, gcs_uri: str) -> str:
        # GCS URI を指定して取り込みを開始し、操作名を返すメソッド。
        # 指定された GCS パスを入力として、ドキュメントのインポートリクエストを作成し、実行します。
        request = discoveryengine_v1.ImportDocumentsRequest(
            parent=self._branch_path(),
            gcs_source=discoveryengine_v1.GcsSource(
                input_uris=[gcs_uri],
                data_schema=self._data_schema,
            ),
        )
        operation = self._client.import_documents(request=request)
        return operation.operation.name
