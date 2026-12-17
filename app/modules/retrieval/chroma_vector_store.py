"""ChromaDB vector store implementation skeleton."""

from typing import Any

from app.modules.retrieval.vector_store_base import VectorStore


class ChromaVectorStore(VectorStore):
    """Vector store backed by ChromaDB."""

    async def search(self, vector: list[float], limit: int) -> list[dict[str, Any]]:
        """Search ChromaDB for similar vectors."""
        raise NotImplementedError
