# audio_core.py
import os
import numpy as np
import soundfile as sf
import librosa
import scipy.signal

def ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)

def write_wav_16bit(path: str, audio: np.ndarray, sr: int = 44100):
    audio = np.clip(audio, -1.0, 1.0)
    duration_sec = len(audio) / sr if audio.ndim == 1 else audio.shape[1] / sr
    print(f"🔊 Writing {path} — Duration: {duration_sec:.2f} seconds")

    if audio.ndim == 1:
        sf.write(path, audio, sr, subtype='PCM_16')
    elif audio.ndim == 2:
        sf.write(path, audio.T, sr, subtype='PCM_16')

def normalize_peak(audio: np.ndarray, peak_db: float = -1.0) -> np.ndarray:
    peak = np.max(np.abs(audio)) + 1e-9
    target = 10 ** (peak_db / 20.0)
    return audio * (target / peak)

def fade_in_out(audio: np.ndarray, sr: int, fade_in_ms: float = 15.0, fade_out_ms: float = 30.0) -> np.ndarray:
    fi = int(sr * fade_in_ms / 1000)
    fo = int(sr * fade_out_ms / 1000)
    if fi > 0:
        audio[:fi] *= np.linspace(0.0, 1.0, fi)
    if fo > 0:
        audio[-fo:] *= np.linspace(1.0, 0.0, fo)
    return audio

def apply_effects(audio: np.ndarray, sr: int, effects: list) -> np.ndarray:
    if "reverb" in effects:
        audio = add_reverb(audio, sr)
    if "echo" in effects:
        audio = add_echo(audio, sr)
    if "pitch_shift" in effects:
        audio = librosa.effects.pitch_shift(audio, sr, n_steps=2)
    return audio

def add_reverb(audio: np.ndarray, sr: int) -> np.ndarray:
    ir = np.random.randn(sr // 2) * 0.1
    return scipy.signal.fftconvolve(audio, ir, mode="full")[:len(audio)]

def add_echo(audio: np.ndarray, sr: int, delay_ms: int = 300, decay: float = 0.4) -> np.ndarray:
    delay = int(sr * delay_ms / 1000)
    echo = np.zeros(len(audio) + delay)
    echo[:len(audio)] += audio
    echo[delay:] += decay * audio
    return echo[:len(audio)]

def generate_beat(style: str = "Synthwave", duration: int = 600) -> str:
    sr = 44100
    t = np.arange(0, duration, 1 / sr)
    if style == "Synthwave":
        beat = 0.3 * np.sin(2 * np.pi * 90 * t) + 0.2 * np.sin(2 * np.pi * 180 * t)
    elif style == "EDM":
        beat = 0.4 * np.sin(2 * np.pi * 120 * t)
    elif style == "Ru-pop":
        beat = 0.25 * np.sin(2 * np.pi * 100 * t) + 0.15 * np.sin(2 * np.pi * 200 * t)
    else:
        beat = np.zeros_like(t)

    beat = fade_in_out(beat.astype(np.float32), sr, fade_in_ms=600, fade_out_ms=600)
    beat = normalize_peak(beat)
    ensure_dir("out")
    path = "out/beat.wav"
    write_wav_16bit(path, beat, sr)
    return path

def mix_and_export(vocal_path: str, beat_path: str, output_path: str = "out/final_mix.wav") -> str:
    vocal, sr_v = librosa.load(vocal_path, sr=None)
    beat, sr_b = librosa.load(beat_path, sr=None)
    sr = sr_v

    min_len = min(len(vocal), len(beat))
    vocal = vocal[:min_len]
    beat = beat[:min_len]

    mix = vocal * 0.6 + beat * 0.4
    mix = normalize_peak(mix)
    write_wav_16bit(output_path, mix, sr)
    return output_path
