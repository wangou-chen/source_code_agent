from abc import ABC, abstractmethod

class VectorStoreProvider(ABC):
    @abstractmethod
    def add(self, text: str):
        pass