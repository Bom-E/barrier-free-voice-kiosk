"""Whisper speech-to-text implementation skeleton."""

from app.modules.stt.base import STTService


class WhisperSTT(STTService):
    """Speech-to-text service backed by Whisper."""

    async def transcribe(self, audio: bytes) -> str:
        """Transcribe audio bytes with Whisper."""
        raise NotImplementedError
