# Upscayl — Upscale Gambar AI (Aplikasi Desktop)

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU (wajib Vulkan).**

## Apa itu

Upscayl adalah aplikasi desktop open-source untuk memperbesar
(upscale) dan mempertajam gambar dengan model AI (Real-ESRGAN dan
kawan-kawan). Cocok untuk memperbaiki gambar lama / resolusi rendah
sebelum dipakai di thumbnail, Shorts, atau cetak.

- **Repo resmi:** https://github.com/upscayl/upscayl
- **Jalur:** aplikasi desktop (Linux / Windows / macOS). Bukan MCP,
  bukan API cloud.
- **Butuh GPU:** **ya, wajib GPU dengan dukungan Vulkan.** Tanpa GPU
  Vulkan, aplikasi tidak bisa jalan.
- **Butuh API key / akun:** tidak.
- **Lisensi:** AGPL-3.0 (aplikasi); model punya lisensi masing-masing.

## Install (di mesin ber-GPU Vulkan — BUKAN VM ini)

1. Download installer dari rilis resmi GitHub repo di atas
   (atau situs upscayl.org).
2. Install seperti aplikasi biasa; pastikan driver GPU mendukung Vulkan.
3. Pilih model bawaan (mis. Real-ESRGAN) atau tambah model kustom
   dari sumber tepercaya.

## Pakai

1. Buka Upscayl → pilih gambar (atau satu folder sekaligus).
2. Pilih model + skala (2x / 4x) + format output (PNG/JPG/WebP).
3. Klik Upscayl → hasil tersimpan di folder output yang dipilih.

Tips: upscale 2x dulu untuk cek kualitas sebelum 4x; gambar yang
sudah tajam tidak banyak terbantu, gambar blur/kompresi berat yang
paling terasa bedanya.

## SOP keamanan

- Tes dengan 1 gambar salinan dulu, jangan timpa file asli.
- Jangan paste secret / API key / token apa pun.
- Download hanya dari rilis resmi repo; model kustom hanya dari
  sumber tepercaya.
- Semua proses lokal; matikan telemetri bila ada; patuhi lisensi
  model dan ToS platform publikasi.

## Batas

- **Tidak jalan di VM ini** (tanpa GPU Vulkan).
- Upscale AI mempertajam, bukan menciptakan detail asli — hasil bisa
  terlihat "plastik" di wajah kalau skala terlalu besar.
- Batch besar di GPU lemah lambat; kerjakan per folder kecil.
