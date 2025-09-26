<<<<<<< HEAD
# Dj Tools AI Studio 🎧

Beat, vokal ve görselin birleştiği dijital sahneye hoş geldin.  
Bu proje, AI destekli ses üretimi, görsel eşlik ve sahne arayüzü ile bağımsız müzik prodüksiyonunu destekler.

---

## ⚙️ Kurulum

1. Python 3.11.7 kur  
2. Ortam oluştur:

   ```bash
   python -m venv .venv311
   .\.venv311\Scripts\activate
3. Modülleri yükle: pip install TTS flask

from TTS.api import TTS

tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC")
tts.tts_to_file(text="Welcome to the digital stage, Dj Awaly!", file_path="static/vocal.wav")

## Ortam Sorunu

- Python 3.13 ile TTS modülü uyumsuz
- Çözüm: Python 3.11 ile ayrı ortam kuruldu (.venv311)

## PyCharm Ayarı

- Interpreter olarak .venv311 seçildi
- TTS modülü yüklendi ve test edildi

Author
Dj Awaly (Okan Durmaz)
Bağımsız dijital sahne sanatçısı
Synthwave, EDM ve Afrobeat üreticisi
AI vokal ve görsel tasarım tutkunu
GitHub: github.com/DjAwaly

## Bağımlılıklar

Tüm modüller `requirements.txt` dosyasında tanımlıdır.  
Dosya, AI vokal motoru ve sahne arayüzü için optimize edilmiştir.  
Her güncellemeden sonra `pip freeze > requirements.txt` komutu ile senkronize edilmelidir.


=======
# DjToolsAI_Studio
AI vokal ve beat motoru ile dijital sahne altyapısı
>>>>>>> 05bd6aa0ba8b1a0286b47f0944f54f2bdf6df4e2
