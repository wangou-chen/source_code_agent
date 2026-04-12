from app.vectorstores.base import VectorStoreProvider

class ChromaProvider(VectorStoreProvider):
    def add(self, text: str):
        print(f"[Chroma] 已存储：{text[:20]}...")