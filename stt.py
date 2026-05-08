import logging

import whisper
import numpy as np


logger = logging.getLogger(__name__)


stt_model = whisper.load_model("base.en")


def transcribe_audio(filepath: str):
    logger.info("Transcribing...")
    transcription_response = stt_model.transcribe(audio=filepath)

    print(f"Transcribed message: {transcription_response}")
    return transcription_response["text"]