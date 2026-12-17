"""Abstract text embedding interface."""

from abc import ABC, abstractmethod


class EmbeddingService(ABC):
    """Create vector embeddings from text."""

    @abstractmethod
    async def embed(self, text: str) -> list[float]:
        """Embed a single text value."""
        raise NotImplementedError
