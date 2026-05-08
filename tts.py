
from kokoro import KPipeline
import sounddevice as sd
import numpy as np


pipeline = KPipeline(lang_code='a')


def speak_text(
        text_to_convert: str,
        kokoro_voice: str = "af_heart"
):
    generator = pipeline(text_to_convert, voice=kokoro_voice)

    all_audio = []
    for i, (gs, ps, audio_tensor) in enumerate(generator):
        audio_np = audio_tensor.cpu().detach().numpy().astype(np.float32)
        all_audio.append(audio_np)
    
    sd.play(np.concatenate(all_audio), samplerate=24000)
