"""Abstract text-to-speech interface."""

from abc import ABC, abstractmethod


class TTSService(ABC):
    """Convert response text into speech audio."""

    @abstractmethod
    async def synthesize(self, text: str) -> bytes:
        """Synthesize speech audio from text."""
        raise NotImplementedError
