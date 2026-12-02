# Krita AI Diffusion — Generasi Gambar AI di dalam Krita

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU ≥6 GB VRAM.**

## Apa itu

Plugin Krita yang menambahkan generasi gambar AI (text-to-image,
inpainting, upscaling, live preview) langsung di dalam editor gambar
Krita, dengan backend ComfyUI lokal.

- **Repo resmi:** https://github.com/Acly/krita-ai-diffusion
- **Jalur:** plugin Krita + server ComfyUI lokal. Bukan MCP, bukan API cloud.
- **Butuh GPU:** **ya, wajib ≥6 GB VRAM** (disarankan 8 GB+ untuk
  performa nyaman). CPU saja tidak bisa.
- **Butuh API key / akun:** tidak (model lokal).

## Install (di mesin ber-GPU — BUKAN VM ini)

1. Install Krita (versi yang didukung plugin, lihat README repo).
2. Install ComfyUI dan pastikan bisa jalan dengan GPU.
3. Download plugin dari repo (rilis resmi) dan install lewat
   `Tools > Scripts > Import Python Plugin` di Krita, atau ikuti
   petunjuk instalasi di README repo.
4. Jalankan server ComfyUI lokal, lalu hubungkan dari panel plugin.
5. Model (checkpoint) diunduh terpisah — perhatikan lisensinya
   masing-masing (banyak model komunitas punya batas non-komersial).

## Pakai

- **Generate:** tulis prompt di panel plugin → gambar muncul sebagai
  layer baru.
- **Inpainting:** seleksi area → generate isi baru di area itu.
- **Live mode:** gambar ikut berubah saat kamu menggambar (butuh GPU kuat).
- **Upscale:** perbesar gambar dengan model upscaling.

## SOP keamanan

- Tes di instalasi Krita + folder proyek kosong dulu.
- Jangan paste secret / API key / token apa pun.
- Model dan plugin hanya dari sumber resmi (repo di atas / situs
  model tepercaya); jangan jalankan checkpoint `.safetensors`/`.ckpt`
  dari sumber tak dikenal tanpa memeriksa.
- Semua proses lokal; matikan telemetri bila ada; patuhi lisensi
  tiap model dan ToS platform publikasi.

## Batas

- **Tidak jalan di VM ini** (tanpa GPU, RAM ~900 MB).
- Kualitas hasil sangat tergantung model checkpoint yang dipakai.
- Live mode butuh GPU kelas atas; di GPU 6 GB, pakai mode generate
  biasa saja.
