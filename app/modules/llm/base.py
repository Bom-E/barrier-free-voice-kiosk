"""Abstract LLM fallback interface."""

from abc import ABC, abstractmethod


class LLMService(ABC):
    """Generate fallback responses for unresolved domain requests."""

    @abstractmethod
    async def generate(self, prompt: str) -> str:
        """Generate text from a prompt."""
        raise NotImplementedError
