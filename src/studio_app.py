from flask import Flask, request, render_template
from vocal_engine import generate_vocal
from audio_core import generate_beat, mix_and_export, apply_effects, write_wav_16bit
import librosa
import os

app = Flask(__name__, template_folder="templates")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            # Form verilerini al
            text = request.form.get("text", "")
            style = request.form.get("style", "emotional")
            gender = request.form.get("gender", "male")
            tone = request.form.get("tone", "soft")
            lang = request.form.get("lang", "tr")
            beat_style = request.form.get("beat_style", "Synthwave")
            duration = int(request.form.get("duration", 600))
            effects = request.form.getlist("effects") or []

            # Vokal üretimi
            vocal_path = generate_vocal(text, style, gender, tone, lang)

            # Beat üretimi
            beat_path = generate_beat(beat_style, duration=duration)

            # Efekt uygulama ve miksleme
            vocal, sr = librosa.load(vocal_path, sr=None)
            vocal = apply_effects(vocal, sr, effects)
            vocal_fx_path = "out/vocal_fx.wav"
            write_wav_16bit(vocal_fx_path, vocal, sr)

            final_path = mix_and_export(vocal_fx_path, beat_path)
            cover_path = "static/cover.jpg"

            return render_template("index.html",
                                   final_mix_url=final_path,
                                   cover_image_url=cover_path)

        except Exception as e:
            print(f"⚠️ Hata oluştu: {e}")
            return render_template("index.html", error=str(e))

    return render_template("index.html")

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    app.run(debug=True)
