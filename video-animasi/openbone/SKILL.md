# Open Bone

> **PANDUAN SAJA — tidak jalan di VM ini, butuh laptop + Node.js/Python (sesuai README repo). Repo sangat muda — audit dulu.**

## Apa itu

Tool animasi karakter **2D** berbasis tulang (bone/skeletal animation) dengan integrasi MCP: karakter 2D dirigging dengan tulang, lalu bisa dianimasikan/digerakkan lewat agent. Mirip konsep Spine/DragonBones, tapi open-source dan masih sangat awal.

- Repo resmi: https://github.com/UXCentury/open-bone
- Jalur: repo + MCP server (detail setup mengikuti README repo). Bukan aplikasi matang seperti Spine.
- **2D saja** — bukan untuk karakter 3D, bukan untuk rig 3D.
- **Repo sangat muda: ±23★, dibuat 8 Nov 2026.** Fitur, API, dan format file bisa berubah sewaktu-waktu; jangan jadikan fondasi proyek jangka panjang tanpa mengunci versi.

## Cara install & pakai (di laptop)

1. Buka README repo dan baca dulu status proyek + cara install terbaru (karena repo muda, instruksi bisa berubah cepat).
2. Clone repo: `git clone https://github.com/UXCentury/open-bone.git`
3. Install dependency sesuai README (Node.js dan/atau Python — ikuti yang tertulis di repo).
4. Jalankan sesuai petunjuk repo (aplikasi/MCP server), lalu uji dengan karakter 2D sederhana: buat rig tulang minimal, gerakkan satu pose, export hasilnya.
5. Pin commit eksak yang sudah kamu uji — jangan pakai `main` yang bergerak.

## Butuh apa

- Laptop biasa (CPU-only untuk 2D).
- Runtime sesuai README repo (Node.js/Python).
- Tanpa API key, tanpa akun (untuk pemakaian lokal).

## Lisensi & batas komersial

- Cek file `LICENSE` di repo sebelum dipakai komersial — repo semuda ini bisa belum menetapkan lisensi final.
- Jangan pakai aset contoh dari repo untuk karya komersial tanpa cek lisensi asetnya.

## SOP keamanan

- **Audit kode dulu sebelum install/jalan** — repo sangat muda dan belum banyak mata yang memeriksa. Baca server MCP/bridge-nya: tool apa saja yang diekspos, apa yang bisa ditulis/dieksekusi.
- Tes di folder kosong dulu; jangan arahkan ke proyek berisi aset penting.
- Pin versi/commit eksak; jangan auto-update.
- Mode read-only dulu: mulai dengan tool baca/inspeksi; jangan auto-approve tool tulis/eksekusi/hapus.
- Jangan expose port server ke internet — hanya localhost.
- Jangan tulis secret/key/token/password di file mana pun.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS layanan apa pun yang dipakai bersama skill ini.
