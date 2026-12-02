# mg-styles-15 — 15 Gaya Motion Design: Tonton Filmnya, Salin Prompt-nya, Baca Source-nya

> **PANDUAN + KOLEKSI REFERENSI — render butuh Node 22+ + Chrome + ffmpeg + Python 3.11, jadi jalan di laptop user, bukan di VM ini (tanpa Chrome). Prompt + source-nya bisa dibaca di VM.**

## Apa itu

15 film motion design, masing-masing 10 detik, satu gaya per film — semuanya dibuat Claude Opus 5.5 dengan menulis kode dari satu prompt. Tiap film diterbitkan lengkap: filmnya, catatan gayanya, prompt penuhnya, dan source code lengkapnya. Bukan template: ini 15 "bahasa visual" yang bisa dipelajari lalu dipakai ulang dengan cerita/brand sendiri.

- Repo resmi: https://github.com/Vincentwei1021/mg-styles-15
- Showcase: https://vincentwei1021.github.io/mg-styles-15/
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-02, ~4.295 stars, 516 forks, 33 commit. Aktif.

## Lisensi

**MIT** untuk kode, prompt, dokumen, dan film proyek. File pihak ketiga tetap di lisensinya masing-masing: sampel instrumen (VCSL), HDRI, tekstur kertas, foto, dan data peta (Natural Earth) berlisensi CC0/public domain; `site/vendor/highlight.min.js` BSD-3-Clause; outline glyph dari font SIL OFL. **File font tidak termasuk di repo** (lisensinya beda-beda, font Mandarin besar) — daftarnya di `assets/fonts/README.md`. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Kebutuhan

- Node.js 22.12+ (renderer + paket npm film), Google Chrome (capture frame headless; di luar macOS set `MG_CHROME=<path>`), ffmpeg (gabung gambar + audio), Python 3.11+ (soundtrack `audio.py`).
- Blender hanya untuk film gaya 3D (`demos/04-3d-render/README.md`).
- Tanpa API key, tanpa GPU.

## Cara install & pakai

```bash
git clone https://github.com/Vincentwei1021/mg-styles-15.git
cd mg-styles-15
npm install
pip install -r requirements.txt
python3 demos/01-flat-vector/audio.py          # soundtrack → out/audio.wav
node harness/render.mjs demos/01-flat-vector   # render tiap frame → out/video.mp4
```

Membuat film dari satu prompt (dari README resmi):

1. Buka AI assistant yang bisa menulis kode + menjalankan perintah di folder kosong (mesin butuh Node, Chrome, ffmpeg).
2. Buka satu file di `prompts/`, kirim seluruh blok prompt.
3. Untuk menjadikannya milik sendiri: hanya `Creative seed` yang spesifik cerita — ganti cerita, nama brand, copy, dan warna dengan milik sendiri, atau ubah `Output` ke vertikal 1080×1920 / durasi lain. **Pertahankan `Signature features`**: itulah yang membuat gayanya langsung dikenali.
4. Dorong lebih jauh: setelah film jadi, minta AI kedua mereview dengan `rubric.md`, tempel review-nya, revisi. Film aslinya melewati buat → review → revisi 2 ronde (skor juri AI 7,57–8,21 dari 10).
5. Menulis gaya baru: isi 4 bagian `template.md` (output spec, technical route, creative seed, signature features).

### Ke-15 gaya

| # | Gaya | Film |
|---|---|---|
| 01 | Frame-by-Frame / Line Boil | HAND MADE |
| 02 | Isometric 2.5D | ISOPOLIS — Let the City Grow |
| 03 | Flat Vector | popwise — One Dot |
| 04 | Line Art | ATELIER LINEA — One Line |
| 05 | 3D Render | soft. — Soft Landing (look C4D/Blender) |
| 06 | Shape Morph | morphe. — One Shape, Every Story |
| 07 | Sticker Explainer | How Many Elements Hide in a Phone? |
| 08 | Cyberpunk HUD / FUI | KESTREL-9 · Target Acquired |
| 09 | Collage / Cut-out | NOGGIN Quarterly |
| 10 | Aurora & Glassmorphism | Aurora — Think in Light |
| 11 | Geometric Bauhaus | KONSTRUKTION · 20 Beats |
| 12 | 80s Synthwave / VHS | NEON DRIVE — Midnight 1986 |
| 13 | Pixel Art | PIXEL QUEST |
| 14 | Liquid Motion | drop. — It All Starts with a Drop |
| 15 | Variety Captions (9:16 vertikal) | Miaowu Diary EP.07 |

Tiap film adalah halaman web dengan `window.renderAt(t)` (frame apa pun dari waktu apa pun) — headless Chrome menangkap tiap frame, `audio.py` mensintesis musik + SFX pada cue yang sama, ffmpeg menggabungkan jadi MP4 10 detik persis. Soundtrack deterministik (rerun = hasil sama). Film 3D satu-satunya pengecualian: gambar dari Blender, teks + grain dari halaman web.

## Kapan cocok / tidak cocok

**Cocok:**
- Menutup celah **motion kaku/monoton**: 15 gaya dengan "signature features" yang eksplisit — pilih gaya yang cocok dengan cerita, lalu pakai prompt-nya sebagai titik awal (bukan mulai dari kanvas kosong).
- Referensi belajar: tiap film ada catatan gaya + source lengkap — cara tercepat memahami kenapa satu gerakan terasa enak.
- Gaya 15 (Variety Captions 9:16) langsung relevan untuk Shorts vertikal.
- `harness/render.mjs` + `lib/audio` (mgaudio + 103 sampel instrumen) bisa dipakai ulang untuk film sendiri tanpa membangun renderer dari nol.

**Tidak cocok:**
- Satu jalan prompt jarang mencapai kualitas film asli — repo sendiri bilang tiap film asli melewati beberapa ronde iterasi. Jangan harap sekali jalan langsung bagus.
- Font tidak termasuk: tanpa font yang benar, tipografi akan berbeda dari film (browser fallback ke font sistem).
- Bukan skill "panggil lalu jadi": ini koleksi prompt + source + renderer yang harus dijalankan agen.

## SOP keamanan

- Pakai hanya aset berlisensi komersial (CC0, OFL, dsb.) saat membuat film sendiri — prompt repo sudah memintanya.
- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
