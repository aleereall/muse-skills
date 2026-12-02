# WhisperX — Transkrip dengan Timestamp per Kata

> Status: **bisa jalan di CPU (model kecil, int8)** — runtime tidak dites
> di VM ini. **JANGAN install torch di VM ini** (terlalu berat).
> Pasang di laptop / mesin yang lebih kuat.

## Apa itu

WhisperX adalah tool transkripsi otomatis berbasis OpenAI Whisper
(lewat `faster-whisper`) dengan keunggulan utama: **timestamp akurat
per kata** (word-level alignment) dan diarization speaker (opsional).
Dipakai untuk subtitle/caption Shorts, pencarian isi video, dan
sinkronisasi animasi ke kata yang diucapkan.

- **Repo resmi:** https://github.com/m-bain/whisperX
- **Jalur:** CLI (`whisperx`) + library Python. Bukan MCP, bukan API cloud.
- **Butuh GPU:** tidak wajib — model `tiny`/`base` jalan di CPU dengan
  `int8`. GPU mempercepat, terutama untuk audio panjang.
- **Butuh API key / akun:** tidak, kecuali diarization (butuh token
  Hugging Face untuk model `pyannote` — lihat di bawah).

## ⚠️ Bahasa Indonesia — verifikasi dulu

WhisperX mendukung banyak bahasa termasuk Indonesia, **tapi akurasi
alignment (timestamp per kata) Bahasa Indonesia belum terverifikasi
di sini**. Sebelum mengandalkan timestamp per kata untuk caption
atau sinkronisasi animasi:

1. Transkrip 1 audio Bahasa Indonesia pendek (30–60 detik).
2. Bandingkan timestamp kata dengan audio aslinya secara manual.
3. Baru pakai untuk produksi kalau hasilnya konsisten.

Kalau alignment meleset, pakai timestamp per segmen (bawaan Whisper)
atau perbaiki manual di editor subtitle.

## Install (mesin yang lebih kuat — BUKAN VM ini)

```bash
python3 -m venv ~/.venvs/whisperx
source ~/.venvs/whisperx/bin/activate
pip install whisperx
# Catatan: ini menarik torch + faster-whisper (ratusan MB).
# Jangan lakukan ini di VM RAM ~900 MB.
```

## Pakai

```bash
# Transkrip CPU, model base, int8, Bahasa Indonesia
whisperx audio.mp3 --model base --compute_type int8 --language id \
  --output_dir ./transkrip --output_format srt

# Tanpa tentukan bahasa (auto-detect) — lebih lambat, kadang salah bahasa
whisperx audio.mp3 --model base --compute_type int8 \
  --output_dir ./transkrip

# Model tiny = paling ringan/cepat, akurasi lebih rendah
whisperx audio.mp3 --model tiny --compute_type int8 --language id
```

Format output: `srt`, `vtt`, `json`, `txt` (atur `--output_format`).
Diarization speaker (opsional, butuh token Hugging Face):

```bash
export HF_TOKEN="<token-dari-huggingface>"
whisperx audio.mp3 --model base --compute_type int8 --language id \
  --diarize --hf_token "$HF_TOKEN"
```

## SOP keamanan

- Tes di folder kosong dengan audio pendek dulu.
- **Jangan pernah paste token HF / secret / API key ke chat atau file
  skill.** Token hanya lewat environment variable (`HF_TOKEN`) dan
  jangan di-commit ke repo.
- Audio diproses lokal; jangan upload rekaman sensitif ke layanan
  transkrip online sebagai jalan pintas.
- Matikan telemetri bila ada; patuhi ToS Hugging Face untuk model
  pyannote (gated model — butuh persetujuan akses di situsnya).

## Batas

- Model `tiny`/`base` CPU: akurat untuk audio jernih, menurun di audio
  bising / banyak speaker / aksen kental.
- Audio panjang di CPU lambat — bagi per segmen (mis. per 5–10 menit)
  atau pakai GPU.
- Diarization menambah berat dan butuh token + akses model gated.
- Timestamp per kata Bahasa Indonesia wajib diverifikasi (lihat atas).
