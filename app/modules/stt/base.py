"""Abstract speech-to-text interface."""

from abc import ABC, abstractmethod


class STTService(ABC):
    """Convert speech audio into text."""

    @abstractmethod
    async def transcribe(self, audio: bytes) -> str:
        """Transcribe audio bytes into text."""
        raise NotImplementedError
