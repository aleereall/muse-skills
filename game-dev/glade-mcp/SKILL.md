# Glade MCP

> **PANDUAN SAJA — tidak jalan di VM ini, butuh laptop + Unity atau Godot + Node.js/Python (sesuai README repo). Repo sangat muda — audit dulu.**

## Apa itu

Server MCP yang memungkinkan coding agent mengedit proyek game secara langsung: edit scene, script, physics, dan menjalankan build — untuk **Unity atau Godot**. Agent bisa mengubah scene dan kode game lewat tool MCP, bukan lewat klik di editor.

- Repo resmi: https://github.com/Glade-tool/glade-mcp
- Jalur: MCP server + bridge/plugin di Unity/Godot. Bukan aplikasi mandiri.
- **Repo sangat muda: ±204★.** Fitur, API, dan keamanan masih awal; jangan jadikan fondasi proyek penting tanpa mengunci versi dan mengaudit.

## Cara install & pakai (di laptop)

1. Buka README repo dan baca dulu status proyek + cara install terbaru (repo muda, instruksi bisa berubah cepat).
2. Clone repo: `git clone https://github.com/Glade-tool/glade-mcp.git`
3. Install server + plugin/bridge untuk engine yang dipakai (Unity atau Godot), mengikuti README.
4. Daftarkan server ke MCP client sesuai contoh konfigurasi di repo.
5. Uji di **proyek game kosong/dummy dulu**: minta agent membuat scene sederhana + satu script, lalu build; pastikan hasilnya benar sebelum menyentuh proyek asli.

## Butuh apa

- Laptop dengan Unity (Unity Hub + editor) atau Godot terinstall, sesuai engine yang dipakai.
- Runtime server sesuai README (Node.js/Python).
- Tanpa API key, tanpa akun (untuk pemakaian lokal).

## Lisensi & batas komersial

- Cek file `LICENSE` di repo sebelum dipakai komersial — repo semuda ini bisa belum menetapkan lisensi final.
- Perhatikan juga lisensi Unity/Godot dan aset game yang dipakai; skill ini hanya jembatan, bukan pemberi lisensi aset.

## SOP keamanan

- **Audit kode dulu sebelum install/jalan** — ini MCP yang mengontrol game engine (bisa menulis file, menjalankan build, mengeksekusi script). Baca server + bridge/plugin-nya: tool apa saja yang diekspos.
- **Server berjalan di localhost:8765/8766 — jangan pernah expose ke internet** (jangan port-forward, jangan jalankan di VPS publik).
- Tes di proyek game kosong/dummy dulu; jangan arahkan ke proyek produksi sebelum paham tool-nya.
- Pin versi/commit eksak; jangan pakai `main` yang bergerak.
- Mode read-only dulu: mulai dengan tool baca/inspeksi scene; jangan auto-approve tool tulis/eksekusi/build/hapus.
- Jangan tulis secret/key/token/password di file konfigurasi MCP atau di chat.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS Unity/Godot dan layanan apa pun yang dipakai bersama skill ini.
