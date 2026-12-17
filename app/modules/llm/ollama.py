"""Ollama LLM implementation skeleton."""

from app.modules.llm.base import LLMService


class OllamaLLM(LLMService):
    """LLM service backed by Ollama."""

    async def generate(self, prompt: str) -> str:
        """Generate text with Ollama."""
        raise NotImplementedError
