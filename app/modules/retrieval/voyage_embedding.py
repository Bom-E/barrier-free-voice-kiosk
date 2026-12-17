"""Voyage embedding implementation skeleton."""

from app.modules.retrieval.embedding_base import EmbeddingService


class VoyageEmbedding(EmbeddingService):
    """Embedding service backed by Voyage."""

    async def embed(self, text: str) -> list[float]:
        """Embed text with Voyage."""
        raise NotImplementedError
