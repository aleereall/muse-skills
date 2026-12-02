# Godot MCP

> **PANDUAN SAJA — tidak jalan di VM ini, butuh laptop + Godot + Node.js (build dari source). Jangan install via npx.**

## Apa itu

Server MCP yang menghubungkan coding agent ke **Godot Engine**: agent bisa mengedit scene, script GDScript, dan mengelola proyek Godot lewat tool MCP.

- Repo resmi (kanonik): https://github.com/Coding-Solo/godot-mcp
- Jalur: MCP server (Node.js) + plugin/add-on Godot. Bukan aplikasi mandiri.
- **Varian godot-mcp ada banyak** di GitHub/npm — yang kanonik untuk skill ini adalah repo **Coding-Solo**. Jangan asal pilih varian lain tanpa membandingkan.

## Cara install & pakai (di laptop)

1. Install Godot (versi sesuai README repo) dan Node.js di laptop.
2. Clone repo: `git clone https://github.com/Coding-Solo/godot-mcp.git`
3. **Build dari source** mengikuti README repo (clone → install dependency → build).
4. Install plugin/add-on Godot dari repo ke proyek Godot, dan daftarkan server MCP ke MCP client sesuai contoh konfigurasi di repo.
5. Uji di **proyek Godot kosong/dummy dulu**: minta agent membuat scene + satu script sederhana, lalu jalankan gamenya; pastikan benar sebelum menyentuh proyek asli.

## ⚠️ JANGAN via npx

- **Jangan install lewat `npx` / paket npm `godot-mcp@0.1.1`.** Paket npm 0.1.1 **tidak mengandung fix keamanan dari issue #95** di repo — memakai versi npm berarti memakai kode dengan celah keamanan yang sudah diperbaiki di source.
- Selalu build dari source repo (commit/tag terbaru yang sudah berisi fix tersebut), dan pin commit eksak yang dipakai.

## Butuh apa

- Laptop dengan Godot + Node.js.
- Tanpa API key, tanpa akun (untuk pemakaian lokal).

## Lisensi & batas komersial

- Cek file `LICENSE` di repo sebelum dipakai komersial.
- Godot sendiri berlisensi MIT — game yang kamu buat adalah milikmu; perhatikan lisensi aset pihak ketiga yang dipakai di game.

## SOP keamanan

- **Audit kode dulu sebelum install/jalan** — ini MCP yang mengontrol game engine (bisa menulis file dan mengeksekusi script). Baca server + plugin-nya: tool apa saja yang diekspos.
- Tes di proyek Godot kosong/dummy dulu; jangan arahkan ke proyek produksi sebelum paham tool-nya.
- Pin commit/tag eksak dari repo; jangan pakai `main` yang bergerak dan jangan pakai paket npm 0.1.1 (lihat peringatan di atas).
- Mode read-only dulu: mulai dengan tool baca/inspeksi; jangan auto-approve tool tulis/eksekusi/hapus.
- Jangan expose port server ke internet — hanya localhost.
- Jangan tulis secret/key/token/password di file konfigurasi MCP atau di chat.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS layanan apa pun yang dipakai bersama skill ini.
