# TRELLIS.2

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU ≥24 GB VRAM (kelas A100/H100), Linux-only.**

## Apa itu

Model AI dari Microsoft untuk generate aset 3D dari gambar/teks, dengan kualitas geometry dan tekstur yang lebih detail dari pendahulunya (TRELLIS). Dipakai untuk membuat aset 3D siap pakai dari satu gambar.

- Repo resmi: https://github.com/microsoft/TRELLIS.2
- Jalur: repo Python (PyTorch) + model weights, dijalankan lokal via CLI/Gradio. Bukan API cloud resmi.
- Jangan tertukar dengan TRELLIS v1 (repo `microsoft/TRELLIS`).

## Cara install & pakai (di mesin ber-GPU besar)

1. Siapkan mesin **Linux** dengan GPU NVIDIA kelas A100/H100 (lihat kebutuhan di bawah).
2. Clone repo: `git clone https://github.com/microsoft/TRELLIS.2.git`
3. Ikuti README repo: buat environment, install dependency (termasuk dependensi 3D seperti `nvdiffrast`/`kaolin` bila diminta), unduh weights dari Hugging Face.
4. Jalankan script inference/demo dari repo dengan satu gambar input; uji dulu dengan gambar sederhana.
5. Cek hasil mesh/tekstur di viewer 3D sebelum dipakai di proyek.

## Butuh apa

- GPU: **≥24 GB VRAM** (A100/H100 atau setara). GPU laptop biasa dan VM ini tidak cukup.
- OS: **Linux-only** (tidak didukung resmi di Windows/macOS).
- Python + PyTorch + CUDA, disk besar untuk weights.
- Tanpa API key, tanpa akun (untuk pemakaian lokal).

## Lisensi & batas komersial

- Cek file `LICENSE` di repo sebelum dipakai komersial (lisensi Microsoft Research — baca syarat pemakaian model dan batasannya, termasuk soal data latih/output).
- Jangan mengandalkan ingatan soal lisensi: yang berlaku adalah file lisensi di repo pada versi yang dipakai.

## SOP keamanan

- Tes di folder kosong dulu; jangan jalankan di folder proyek berisi aset penting.
- Unduh weights hanya dari tautan resmi di README repo / Hugging Face resmi Microsoft.
- Jangan tulis secret/key/token/password di file mana pun.
- Jangan expose server demo/Gradio ke internet; jalankan di localhost.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS Hugging Face dan lisensi model.
