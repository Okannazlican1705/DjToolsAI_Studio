# Dj Tools Studio 🎧

Bu proje, beat, vokal ve görselin birleştiği dijital sahne altyapısını içerir.

## Kurulum

1. Python 3.11.7 kur
2. Ortam oluştur: python -m venv .venv311 .\.venv311\Scripts\activate
3. Modülleri yükle: pip install TTS flask

## Vokal Testi

```python
from TTS.api import TTS
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")
tts.tts_to_file(text="Welcome to the digital stage, Dj Awaly!", file_path="static/vocal.wav")

---

## 📸 3. Ekran görüntülerini sakla

- Arayüz, hata mesajları, klasör yapısı gibi görselleri `docs/` klasörüne koyabilirsin  
- Örn: `docs/interface.png`, `docs/error_tts.png`

---

## 🧠 4. Teknik notları bir `.md` dosyasında tut

Örn: `notes.md`

```markdown
## Ortam Sorunu

- Python 3.13 ile TTS modülü uyumsuz
- Çözüm: Python 3.11 ile ayrı ortam kuruldu (.venv311)

## PyCharm Ayarı

- Interpreter olarak .venv311 seçildi
- TTS modülü yüklendi ve test edildi
