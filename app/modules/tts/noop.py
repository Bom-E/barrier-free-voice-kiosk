"""Placeholder text-to-speech implementation skeleton."""

from app.modules.tts.base import TTSService


class NoopTTS(TTSService):
    """Placeholder TTS implementation until a production provider is selected."""

    async def synthesize(self, text: str) -> bytes:
        """Synthesize text into audio."""
        raise NotImplementedError
