import numpy as np
import librosa
from audio_core import (
    normalize_peak, mix_signals, db_to_gain, pad_to_length, write_wav_16bit, fade_in_out
)

def place_segment(track: np.ndarray, seg: np.ndarray, start_s: float, sr: int) -> np.ndarray:
    start = int(start_s * sr)
    end = start + len(seg)
    if end > len(track):
        track = np.pad(track, (0, end - len(track)), mode='constant')
    track[start:end] += seg
    # clip
    mx = np.max(np.abs(track)) + 1e-9
    if mx > 1.0:
        track = track / mx
    return track

def build_530_song(beat: np.ndarray, sr: int,
                   intro: np.ndarray, verse1: np.ndarray, chorus1: np.ndarray,
                   verse2: np.ndarray, bridge: np.ndarray, verse3: np.ndarray,
                   chorus2: np.ndarray, outro: np.ndarray) -> np.ndarray:
    total_s = 330
    base = np.zeros(sr * total_s, dtype=np.float32)

    # Gains
    g_rap = db_to_gain(-6)
    g_chorus = db_to_gain(-4)
    g_spoken = db_to_gain(-6)
    g_outro = db_to_gain(-8)
    g_beat = db_to_gain(-6)

    # place beat entire length
    beat = pad_to_length(beat, len(base))
    base = beat * g_beat

    # Timeline (s)
    t = {
        "intro": 0.0,           # 0:30
        "verse1": 30.0,         # 0:45
        "chorus1": 75.0,        # 0:45
        "verse2": 120.0,        # 0:45
        "bridge": 165.0,        # 0:30
        "verse3": 195.0,        # 0:45
        "chorus2": 240.0,       # 0:45
        "outro": 285.0          # 0:45 -> 330
    }

    # Intro
    intro = fade_in_out(intro, sr, 10, 50)
    base = place_segment(base, intro * g_spoken, t["intro"], sr)

    # Verse1
    base = place_segment(base, verse1 * g_rap, t["verse1"], sr)

    # Chorus1
    base = place_segment(base, chorus1 * g_chorus, t["chorus1"], sr)

    # Verse2
    base = place_segment(base, verse2 * g_rap, t["verse2"], sr)

    # Bridge (spoken “Her cümle bir yara”)
    base = place_segment(base, bridge * g_spoken, t["bridge"], sr)

    # Verse3
    base = place_segment(base, verse3 * g_rap, t["verse3"], sr)

    # Chorus2
    base = place_segment(base, chorus2 * g_chorus, t["chorus2"], sr)

    # Outro
    outro = fade_in_out(outro, sr, 10, 300)
    base = place_segment(base, outro * g_outro, t["outro"], sr)

    # Final normalize slight headroom
    base = normalize_peak(base, peak_db=-1.0)
    return base
def arrange_lyrics(lyrics_path):
    with open(lyrics_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return {
        "intro": lines[0:2],
        "verse": lines[2:6],
        "chorus": lines[6:8],
        "outro": lines[8:]
    }