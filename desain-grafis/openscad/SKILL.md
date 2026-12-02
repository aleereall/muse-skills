# OpenSCAD

> **PANDUAN SAJA — tidak jalan di VM ini, butuh laptop (install desktop). Bukan untuk Roblox.**

## Apa itu

Aplikasi CAD berbasis script (bukan klik-drag): kamu menulis kode untuk mendeskripsikan bentuk 3D (kubus, silinder, operasi boolean, modul, parameter), lalu OpenSCAD me-render jadi model 3D. Standar untuk membuat model 3D print yang parametrik dan bisa diulang.

- Repo resmi: https://github.com/openscad/openscad
- Situs: https://openscad.org/ (unduhan resmi + dokumentasi + cheat sheet)
- Jalur: aplikasi desktop (Windows/macOS/Linux) + CLI (`openscad` bisa render dari terminal). Bukan MCP, bukan API cloud.
- **Bukan untuk Roblox** — output-nya model CAD/STL untuk 3D print atau desain teknik, bukan karakter/rig game.

## Cara install & pakai (di laptop)

1. Unduh installer resmi dari https://openscad.org/downloads.html sesuai OS laptop (atau install dari package manager OS).
2. Buka OpenSCAD, tulis script pertama, misal:
   `cube([10, 10, 10]);`
3. Tekan F5 untuk preview, F6 untuk render penuh.
4. Export hasil sebagai STL (`File → Export → Export as STL`) untuk 3D print, atau DXF/SVG untuk 2D.
5. Untuk render tanpa GUI: `openscad -o hasil.stl model.scad` (lihat `openscad --help`).
6. Pelajari bahasa-nya dari cheat sheet resmi (variabel, modul, `difference()`, `union()`, `linear_extrude`, dll.).

## Butuh apa

- Laptop biasa (CPU-only, tanpa GPU khusus).
- Tanpa API key, tanpa akun.
- Printer 3D hanya kalau mau mencetak hasil; untuk belajar/desain tidak perlu.

## Lisensi & batas komersial

- OpenSCAD berlisensi GPL (cek file `COPYING`/lisensi di repo) — aplikasi gratis, model yang kamu tulis dengan script adalah karyamu sendiri.
- Perhatikan: library/ekstensi pihak ketiga (mis. BOSL2, MCAD) punya lisensi masing-masing — cek sebelum dipakai komersial.

## SOP keamanan

- Tes di folder kosong dulu; script `.scad` adalah kode — baca dulu script dari internet sebelum menjalankannya (script bisa berisi pemanggilan eksternal).
- Unduh hanya dari situs resmi openscad.org / repo resmi GitHub.
- Jangan tulis secret/key/token/password di file mana pun.
- Matikan telemetri kalau ada opsi itu (OpenSCAD tidak dikenal mengirim telemetri, tapi cek pengaturan).
- Patuhi ToS layanan apa pun yang dipakai bersama skill ini.
