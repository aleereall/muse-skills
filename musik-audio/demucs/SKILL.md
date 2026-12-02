# Demucs — Pisah Vokal, Drum, Bass & Instrumen Lain

> **PANDUAN SAJA — tidak jalan di VM ini, butuh mesin kuat (torch).**

## Apa itu

Demucs (Meta) adalah model pemisah sumber audio (source separation):
dari satu file lagu, pisahkan menjadi stem **vokal, drum, bass, dan
instrumen lain** — untuk remix, karaoke, sampling, atau analisis musik.

- **Repo resmi:** https://github.com/facebookresearch/demucs
- **Jalur:** CLI (`demucs`) + library Python (torch). Bukan MCP,
  bukan API cloud.
- **Butuh GPU:** tidak wajib, tapi **sangat disarankan GPU / mesin kuat**
  — di CPU lambat, terutama lagu panjang. Torch wajib.
- **Butuh API key / akun:** tidak.
- **Lisensi:** MIT (cek LICENSE repo).

## ⚠️ Maintenance melambat

Pengembangan Demucs dari Meta **melambat** — jangan andalkan update
cepat atau dukungan model baru. Untuk proyek jangka panjang,
pertimbangkan alternatif yang masih aktif (mis. layanan/skill
separation lain) dan uji kualitasnya sebelum berkomitmen.

## Install (di mesin kuat — BUKAN VM ini)

```bash
python3 -m venv ~/.venvs/demucs
source ~/.venvs/demucs/bin/activate
pip install demucs
# Menarik torch (ratusan MB). Jangan install di VM RAM ~900 MB.
```

## Pakai

```bash
# Pisah lagu menjadi 4 stem (vokal, drum, bass, other)
demucs lagu.mp3
# Hasil di ./separated/htdemucs/lagu/{vocals,drums,bass,other}.wav

# Model lain / stem vokal saja
demucs --two-stems=vocals lagu.mp3
```

Untuk karaoke: ambil stem non-vokal. Untuk remix: pakai stem
per instrumen sebagai bahan.

## SOP keamanan

- Tes di folder kosong dengan 1 lagu pendek dulu.
- Jangan paste secret / API key / token apa pun.
- Model hanya dari repo resmi.
- Proses lokal; matikan telemetri bila ada; patuhi hak cipta lagu
  sumber — hasil separation **bukan** izin memakai lagu secara
  komersial. Cek lisensi lagu sebelum dipublikasikan.

## Batas

- **Tidak jalan di VM ini** (torch berat + butuh mesin kuat).
- Kualitas pisah tergantung genre/kualitas rekaman; vokal yang
  bercampur efek berat sering bocor ke stem lain.
- Maintenance melambat — risiko tidak ada perbaikan bug/model baru.
