# Kokoro — Text-to-Speech Ringan (CPU, 82M parameter)

> Status: **bisa jalan di CPU** — runtime tidak dites di VM ini (terlalu
> berat untuk RAM ~900 MB). Pasang di laptop / mesin dengan Python.

## Apa itu

Kokoro adalah model text-to-speech (TTS) open-source berukuran kecil
(82M parameter) dengan kualitas suara yang sangat baik untuk ukurannya.
Dipakai untuk voice-over (VO) video, narasi Shorts, dan audiobook pendek.

- **Repo resmi:** https://github.com/hexgrad/kokoro
- **Jalur:** library Python (+ CLI `kokoro-tts` bila tersedia). Bukan MCP,
  bukan API cloud.
- **Butuh GPU:** tidak. Jalan di CPU.
- **Butuh API key / akun:** tidak.
- **Lisensi:** Apache 2.0 (model + kode).

## ⚠️ Batas bahasa — penting

**Kokoro HANYA mendukung voice-over Bahasa Inggris.** Bahasa Indonesia
**TIDAK didukung** — jangan andalkan untuk narasi Bahasa Indonesia
(suara akan salah lafal / tidak natural).

Untuk konten Indonesia, pakai TTS lain dan jadikan Kokoro khusus untuk
segmen/konten berbahasa Inggris.

## Install

Syarat: Python 3.9+, dan `espeak-ng` di Linux (untuk fonemisasi).

```bash
# Debian/Ubuntu
sudo apt install espeak-ng

python3 -m venv ~/.venvs/kokoro
source ~/.venvs/kokoro/bin/activate
pip install kokoro
# Model + suara diunduh otomatis saat pertama dipakai
```

## Pakai

```python
from kokoro import KPipeline
import soundfile as sf

# 'a' = American English; pilih suara, mis. 'af_heart'
pipe = KPipeline(lang_code='a')
for _, _, audio in pipe("Hello, this is a test.", voice='af_heart'):
    sf.write('vo.wav', audio, 24000)
```

Suara bawaan: kode seperti `af_heart`, `af_bella`, `am_adam`
(`a`=American, `f/m`=female/male). Daftar lengkap ada di README repo.

Untuk VO panjang: pecah naskah per kalimat/paragraf, generate per potong,
lalu gabung dengan FFmpeg — jangan generate satu file raksasa sekaligus.

## SOP keamanan

- Tes di folder kosong dulu; jangan timpa file audio lama.
- Jangan paste secret / API key / token apa pun.
- Semua proses lokal, tidak ada data yang dikirim ke server.
  Matikan telemetri bila ada opsi terkait di dependensi.
- Jangan meniru suara orang nyata tanpa izin; pakai suara bawaan Kokoro
  dan patuhi lisensi Apache 2.0 + ToS platform tempat audio dipublikasikan.

## Batas

- Hanya Bahasa Inggris (lihat peringatan di atas).
- Kualitas suara natural tapi tetap TTS: intonasi dramatis / emosi kuat
  terbatas dibanding VO manusia.
- Model kecil = cepat di CPU, tapi jangan harapkan kualitas studio
  untuk narasi panjang tanpa editing (normalisasi loudness, jeda).
