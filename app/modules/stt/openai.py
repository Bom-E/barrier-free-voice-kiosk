"""OpenAI speech-to-text implementation skeleton."""

from app.modules.stt.base import STTService


class OpenAISTT(STTService):
    """Speech-to-text service backed by OpenAI."""

    async def transcribe(self, audio: bytes) -> str:
        """Transcribe audio bytes with OpenAI STT."""
        raise NotImplementedError
