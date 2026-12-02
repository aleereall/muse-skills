# Unity MCP

> **PANDUAN SAJA — tidak jalan di VM ini, butuh laptop + Unity + Node.js/Python (sesuai README repo).**

## Apa itu

Server MCP yang menghubungkan coding agent ke **Unity**: agent bisa mengedit scene, script C#, dan mengelola proyek Unity lewat tool MCP.

- Repo resmi: https://github.com/CoplayDev/unity-mcp
- Jalur: MCP server + package/bridge Unity. Bukan aplikasi mandiri.
- **Pin `#main`/tag** — cabang default repo adalah **beta**, jadi jangan mengandalkan `main` stabil tanpa mengecek: pin commit/tag eksak yang sudah kamu uji.

## Cara install & pakai (di laptop)

1. Install Unity (Unity Hub + editor, versi sesuai README repo) dan runtime server (Node.js/Python — ikuti README).
2. Clone repo: `git clone https://github.com/CoplayDev/unity-mcp.git`
3. Ikuti README repo: install server MCP + package/bridge Unity ke proyek.
4. Daftarkan server ke MCP client sesuai contoh konfigurasi di repo.
5. Uji di **proyek Unity kosong/dummy dulu**: minta agent membuat scene + satu script sederhana, lalu jalankan play mode; pastikan benar sebelum menyentuh proyek asli.

## Butuh apa

- Laptop dengan Unity + runtime server sesuai README.
- Tanpa API key, tanpa akun (untuk pemakaian lokal).

## Lisensi & batas komersial

- Cek file `LICENSE` di repo sebelum dipakai komersial.
- Perhatikan lisensi Unity (Personal/Pro) dan aset game yang dipakai; skill ini hanya jembatan, bukan pemberi lisensi aset.

## SOP keamanan

- **Audit kode dulu sebelum install/jalan** — ini MCP yang mengontrol Unity (bisa menulis file, mengeksekusi script, menjalankan build). Baca server + bridge-nya: tool apa saja yang diekspos.
- **Server berjalan di localhost:8080 — jangan pernah expose ke internet** (jangan port-forward, jangan jalankan di VPS publik).
- Tes di proyek Unity kosong/dummy dulu; jangan arahkan ke proyek produksi sebelum paham tool-nya.
- Pin commit/tag eksak (cabang default beta — jangan pakai yang bergerak tanpa diuji).
- Mode read-only dulu: mulai dengan tool baca/inspeksi scene; jangan auto-approve tool tulis/eksekusi/build/hapus.
- Jangan tulis secret/key/token/password di file konfigurasi MCP atau di chat.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS Unity dan layanan apa pun yang dipakai bersama skill ini.
