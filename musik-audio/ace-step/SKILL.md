# ACE-Step — Generate Lagu dari Teks (Text-to-Music)

> **PANDUAN SAJA — tidak jalan di VM ini, butuh CUDA GPU.**

## Apa itu

ACE-Step adalah model open-source untuk generate lagu/musik dari teks
(text-to-music): tulis deskripsi / lirik, model menghasilkan lagu
lengkap (vokal + instrumen) dalam berbagai genre.

- **Repo resmi:** https://github.com/ace-step/ACE-Step
- **Jalur:** model + kode Python (CLI/API lokal). Bukan MCP, bukan
  API cloud.
- **Butuh GPU:** **ya, wajib CUDA GPU.** CPU tidak praktis.
- **Butuh API key / akun:** tidak (model lokal).
- **Lisensi:** Apache 2.0 (cek LICENSE repo untuk detail).

## Install (di mesin ber-GPU CUDA — BUKAN VM ini)

```bash
git clone https://github.com/ace-step/ACE-Step.git
cd ACE-Step
# Ikuti petunjuk instalasi di README repo (pip + dependensi torch CUDA)
# Download checkpoint model sesuai petunjuk repo
```

## Pakai — pola dasar

1. Siapkan prompt: genre, mood, tempo, dan lirik (bila ada).
2. Generate lagu lewat script/CLI repo (lihat README — antarmuka
   bisa berubah antar versi).
3. Dengarkan hasil, iterasi prompt; export WAV/MP3 untuk dipakai
   sebagai musik latar / lagu Shorts.

Tips: mulai dari lagu pendek (30–60 detik) untuk mengukur VRAM dan
waktu generate sebelum lagu penuh.

## SOP keamanan

- Tes di folder kosong dengan prompt pendek dulu.
- Jangan paste secret / API key / token apa pun.
- Model hanya dari repo resmi / sumber yang ditunjuk repo.
- Proses lokal; matikan telemetri bila ada; patuhi lisensi Apache 2.0
  dan ToS platform publikasi (termasuk aturan musik AI di platform
  seperti YouTube/TikTok — klaim konten bisa berubah).

## Batas

- **Tidak jalan di VM ini** (tanpa CUDA GPU).
- Kualitas lirik/vokal AI masih bisa terdengar aneh, terutama bahasa
  non-Inggris — selalu dengarkan penuh sebelum rilis.
- Generate lagu penuh butuh VRAM + waktu; lagu pendek dulu.
