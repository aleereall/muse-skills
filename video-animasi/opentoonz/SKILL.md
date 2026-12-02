# OpenToonz

> **PANDUAN SAJA — tidak jalan di VM ini, butuh laptop (install desktop).**

## Apa itu

Aplikasi animasi **2D frame-by-frame** open-source ala studio anime (dipakai Studio Ghibli via versi Toonz-nya): gambar tiap frame di atas kertas digital (raster/vector), susun di timeline/Xsheet, warnai, lalu export video. Cocok untuk animasi tradisional gaya anime.

- Repo resmi: https://github.com/opentoonz/opentoonz
- Situs: https://opentoonz.github.io/ (unduhan resmi + dokumentasi)
- Jalur: aplikasi desktop (Windows/macOS/Linux). Bukan MCP, bukan API cloud.
- Fitur kunci: animasi frame-by-frame raster & vector, Xsheet/timeline, onion skin, pewarnaan + efek, integrasi plugin.

## Cara install & pakai (di laptop)

1. Unduh installer resmi dari https://opentoonz.github.io/ (atau dari repo rilis GitHub) sesuai OS.
2. Buka OpenToonz, buat proyek/scene baru, buat level (lapisan gambar) baru.
3. Gambar frame demi frame dengan brush vector/raster; pakai onion skin untuk melihat frame sebelum/sesudah.
4. Susun timing di Xsheet, tambah warna/efek, preview playback.
5. Export sebagai video/GIF dari menu render; cek hasil sebelum dipakai di proyek.
6. Pelajari dari dokumentasi resmi dan tutorial komunitas (alur Xsheet adalah hal pertama yang perlu dipahami).

## Butuh apa

- Laptop biasa (CPU-only, tanpa GPU khusus). Drawing tablet sangat membantu tapi tidak wajib.
- Tanpa API key, tanpa akun.
- ffmpeg dibutuhkan untuk sebagian format export video — ikuti petunjuk dokumentasi.

## Lisensi & batas komersial

- OpenToonz berlisensi BSD 3-Clause (cek file `LICENSE` di repo) — gratis dipakai, termasuk untuk karya komersial.
- Karya/animasi yang kamu buat adalah milikmu; perhatikan lisensi aset pihak ketiga kalau memakai aset orang lain.

## SOP keamanan

- Tes di proyek kosong dulu; pelajari workflow dasar sebelum mengerjakan proyek penting.
- Unduh hanya dari situs resmi opentoonz.github.io / repo resmi GitHub / package manager resmi OS.
- Jangan tulis secret/key/token/password di file mana pun.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS layanan apa pun yang dipakai bersama skill ini.
