# Pixelorama

> **PANDUAN SAJA — tidak jalan di VM ini, butuh laptop (install desktop). CPU-only, tanpa GPU — satu-satunya skill di kelompok ini yang bisa jalan di laptop biasa.**

## Apa itu

Aplikasi **pixel art** open-source: menggambar sprite pixel, membuat animasi frame-by-frame, dan mengekspor **sprite sheet** untuk game (Godot, Unity, dll.). Ringan dan CPU-only — jalan di laptop biasa tanpa GPU.

- Repo resmi: https://github.com/Orama-Interactive/Pixelorama
- Situs: https://orama-interactive.itch.io/pixelorama (unduhan + info)
- Jalur: aplikasi desktop (Windows/macOS/Linux), dibuat dengan Godot Engine. Bukan MCP, bukan API cloud.
- Fitur kunci: layer, animasi + onion skin, palet, tilemap, export sprite sheet (PNG + data JSON/dll.), dukung ukuran kanvas kecil khas pixel art.

## Cara install & pakai (di laptop)

1. Unduh dari situs resmi/itch.io atau dari rilis GitHub repo sesuai OS (atau dari package manager OS).
2. Buka Pixelorama, buat proyek baru dengan ukuran kanvas pixel (mis. 16×16 atau 32×32).
3. Gambar dengan pencil/brush per-pixel; pakai layer untuk memisahkan bagian sprite.
4. Untuk animasi: tambah frame di timeline, gambar tiap frame, pakai onion skin untuk melihat frame sebelumnya.
5. Export sprite sheet: `File → Export` — pilih format sprite sheet yang cocok dengan engine game yang dipakai (Godot/Unity), lalu cek hasil PNG-nya sebelum dipakai di proyek.

## Butuh apa

- Laptop biasa (**CPU-only, tanpa GPU**).
- Tanpa API key, tanpa akun.

## Lisensi & batas komersial

- **Cek file `LICENSE` dulu sebelum dipakai komersial** — ada satu sumber sekunder yang kontradiktif soal lisensi MIT, dan status MIT-nya **belum terverifikasi langsung** dari repo. Yang berlaku adalah isi file `LICENSE` di repo pada versi yang dipakai.
- Karya/sprite yang kamu gambar adalah milikmu; perhatikan lisensi aset pihak ketiga kalau memakai aset orang lain.

## SOP keamanan

- Tes di proyek kosong dulu; pelajari workflow dasar sebelum mengerjakan aset penting.
- Unduh hanya dari situs resmi/itch.io resmi / repo resmi GitHub / package manager resmi OS.
- Jangan tulis secret/key/token/password di file mana pun.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS layanan apa pun yang dipakai bersama skill ini.
