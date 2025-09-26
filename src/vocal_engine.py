from TTS.api import TTS
import numpy as np
from audio_core import normalize_peak, fade_in_out, write_wav_16bit, ensure_dir

def generate_vocal_tts(text: str, lang: str = "tr") -> str:
    tts = TTS(model_name="tts_models/tr/common-voice/vits", progress_bar=False)
    audio_array = tts.tts(text)
    audio_array = normalize_peak(fade_in_out(audio_array, 44100))
    ensure_dir("out")
    path = "out/vocal.wav"
    write_wav_16bit(path, audio_array, 44100)
    return path
# vocal_engine.py
from TTS.api import TTS
import numpy as np
from audio_core import normalize_peak, fade_in_out, write_wav_16bit, ensure_dir

def generate_vocal_tts(text_blocks: list, lang: str = "tr") -> str:
    tts = TTS(model_name="tts_models/tr/common-voice/vits", progress_bar=False)
    sr = 44100
    vocals = []

    for block in text_blocks:
        audio = tts.tts(block)
        audio = fade_in_out(audio, sr, fade_duration=0.1)
        vocals.append(audio)

    full_vocal = np.concatenate(vocals)
    full_vocal = normalize_peak(full_vocal)
    ensure_dir("out")
    path = "out/vocal.wav"
    write_wav_16bit(path, full_vocal, sr)
    return path

import numpy as np
from audio_core import fade_in_out, normalize_peak, write_wav_16bit, ensure_dir

def bark_generate(prompt: str) -> bytes:
    sr = 44100
    silence = np.zeros(sr, dtype=np.float32)
    silence = fade_in_out(silence, sr)
    silence = normalize_peak(silence)
    ensure_dir("out")
    path = "out/vocal_test.wav"
    write_wav_16bit(path, silence, sr)
    with open(path, "rb") as f:
        return f.read()

def generate_vocal(text: str, style: str = "emotional", gender: str = "male", tone: str = "soft", lang: str = "tr") -> str:
    prompt = f"[{lang}][{gender}][{style}][{tone}] {text}"
    vocal_bytes = bark_generate(prompt)
    ensure_dir("out")
    vocal_path = "out/vocal.wav"
    with open(vocal_path, "wb") as f:
        f.write(vocal_bytes)
    return vocal_path
