# DeepFilterNet — Bersihkan Suara dari Kebisingan

> **PANDUAN SAJA — belum dites di VM ini. Versi Python butuh torch (berat); versi biner tidak butuh torch, tapi hanya menerima WAV 48 kHz.**

## Apa itu

DeepFilterNet adalah model pengurang derau (speech enhancement) untuk audio full-band 48 kHz. Dipakai untuk membersihkan rekaman suara dari ruangan bising, dengan hasil yang lebih jernih untuk voiceover atau wawancara.

- **Repo resmi:** https://github.com/Rikorose/DeepFilterNet
- **Jalur:** biner `deep-filter` (CLI) atau paket Python `deepfilternet`. Bukan MCP, bukan API cloud.
- **Lisensi:** MIT atau Apache-2.0, pilih salah satu (kode dan bobot model).
- **Butuh GPU:** tidak. Versi biner berjalan di CPU.
- **Butuh API key / akun:** tidak.

## Install

Pilihan 1, biner (tanpa Python):
1. Unduh biner `deep-filter` dari halaman Release resmi repo.
2. Taruh di folder di PATH, lalu cek dengan `deep-filter --version`.

Pilihan 2, Python (di mesin dengan torch):

```bash
python3 -m venv ~/.venvs/deepfilternet
source ~/.venvs/deepfilternet/bin/activate
# Pasang torch dari situs pytorch.org sesuai mesin dulu, lalu:
pip install deepfilternet
```

## Pakai

```bash
# Biner: audio harus WAV 48 kHz
deep-filter --out-dir ./hasil rekaman.wav

# Tambah post-filter untuk derau yang kuat
deep-filter --pf --out-dir ./hasil rekaman.wav

# Python
deepFilter path/to/rekaman.wav --output-dir ./hasil
```

Konversi audio dulu bila bukan WAV 48 kHz, misalnya dengan ffmpeg: `ffmpeg -i rekaman.m4a -ar 48000 rekaman.wav`.

## SOP keamanan

- Tes di folder kosong dengan satu rekaman pendek dulu.
- Keluaran adalah file baru. Jangan timpa rekaman asli.
- Proses lokal. Rekaman suara seseorang adalah data pribadi: jangan unggah ke layanan online.
- Pastikan punya hak atas suara yang diproses dan dipublikasikan.

## Batas

- Biner hanya menerima WAV 48 kHz.
- Post-filter bisa membuat suara terdengar sedikit tertekan pada derau yang sangat kuat.
- Model ini membersihkan derau, bukan memperbaiki rekaman yang pecah atau terlalu pelan.
- Kualitas bergantung pada rekaman asli. Dengarkan hasilnya sebelum dipakai.
