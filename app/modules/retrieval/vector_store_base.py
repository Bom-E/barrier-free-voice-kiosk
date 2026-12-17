"""Abstract vector store interface."""

from abc import ABC, abstractmethod
from typing import Any


class VectorStore(ABC):
    """Search stored vectors and metadata."""

    @abstractmethod
    async def search(self, vector: list[float], limit: int) -> list[dict[str, Any]]:
        """Search for similar vectors."""
        raise NotImplementedError
