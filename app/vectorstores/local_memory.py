from app.vectorstores.base import VectorStoreProvider

class LocalMemoryStore(VectorStoreProvider):
    def __init__(self):
        self._data = []

    def add(self, text: str):
        self._data.append(text.strip())