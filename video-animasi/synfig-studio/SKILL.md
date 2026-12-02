# Synfig Studio

> **PANDUAN SAJA — tidak jalan di VM ini, butuh laptop (install desktop).**

## Apa itu

Aplikasi animasi **2D vector** open-source: gambar karakter/objek sebagai vector, lalu animasikan dengan **tweening** (interpolasi antar keyframe) dan **bone rigging** — tanpa perlu menggambar tiap frame. Cocok untuk animasi cut-out, motion graphics 2D, dan animasi karakter sederhana.

- Repo resmi: https://github.com/synfig/synfig
- Situs: https://www.synfig.org/ (unduhan resmi + tutorial)
- Jalur: aplikasi desktop (Windows/macOS/Linux). Bukan MCP, bukan API cloud.
- Fitur kunci: tweening otomatis, bone/skeleton rigging, vector + bitmap, efek, export video/GIF.

## Cara install & pakai (di laptop)

1. Unduh installer resmi dari https://www.synfig.org/download/ sesuai OS (atau dari package manager OS).
2. Buka Synfig Studio, buat proyek baru, gambar bentuk sederhana dengan tool vector.
3. Buat keyframe di timeline, pindah objek/tulang, buat keyframe lagi — Synfig mengisi gerakan di antaranya (tweening).
4. Untuk karakter: buat skeleton bone, hubungkan (link) bagian tubuh ke tulang, lalu animasikan tulangnya.
5. Export sebagai video (ffmpeg) atau GIF dari menu render; cek hasil sebelum dipakai di proyek.
6. Pelajari dari tutorial resmi di synfig.org (bagian "Tutorials" / wiki).

## Butuh apa

- Laptop biasa (CPU-only, tanpa GPU khusus).
- Tanpa API key, tanpa akun.
- ffmpeg (biasanya sudah disertakan/dibutuhkan untuk export video — ikuti petunjuk installer).

## Lisensi & batas komersial

- Synfig Studio berlisensi GPL (cek file `COPYING`/lisensi di repo) — gratis dipakai, termasuk untuk karya komersial.
- Karya/animasi yang kamu buat adalah milikmu; perhatikan lisensi aset pihak ketiga kalau memakai aset orang lain.

## SOP keamanan

- Tes di proyek kosong dulu; pelajari workflow dasar sebelum mengerjakan proyek penting.
- Unduh hanya dari situs resmi synfig.org / repo resmi GitHub / package manager resmi OS.
- Jangan tulis secret/key/token/password di file mana pun.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS layanan apa pun yang dipakai bersama skill ini.
