# anatomy-reveal

> **PANDUAN SAJA — tidak jalan di VM ini, butuh Node.js 20+, Google Chrome/Chromium, ffmpeg, dan ImageMagick 7 di laptop. VM ini tanpa Chrome.**

## Apa itu

Agent skill yang membangun **satu objek fisik apa pun** sebagai figur anatomi isometrik bergaya tinta-di-atas-kertas (banyak part kecil, solid, konveks) lalu menghasilkan dua output dari model geometri yang sama:

1. **Halaman diseksi interaktif** — drag untuk memutar, hover untuk membongkar, tombol untuk menjalankan fitur objek.
2. **Film reveal MP4** — 30 fps; rasio 9:16 (1080×1920, default), 4:5, 1:1, atau 16:9 (1920×1080); durasi default 10 detik, rentang 3–60 detik; background kertas putih. Alur film: objek masuk sambil berputar → whip ke macro shot detail → satu fitur ditunjukkan bekerja → explode ke part-part → snap kembali, dengan adaptive motion blur.

- Repo resmi: https://github.com/annnguyentt/anatomy-reveal-skill
- Halaman skill (TypingMind): https://typingmind.com/skills/annnguyentt-anatomy-reveal
- Contoh bawaan: mesin espresso dual-boiler + grinder, 82 part (`demo/espresso-machine.mp4`).
- Status repo (diverifikasi 27 Nov 2026): MIT, dibuat 2026-10-15, **1 commit, 154 star, 15 fork, 0 release** — repo sangat muda/imatur.
- Kredit: Ann Nguyen (X: @ann_nnng). Template kit berasal dari skill Anatomy (MIT).

## Cara install & pakai (di laptop)

1. Clone repo ke folder skill agent:
   ```bash
   git clone https://github.com/annnguyentt/anatomy-reveal-skill ~/.claude/skills/anatomy-reveal
   ```
   Atau di TypingMind: Plugins → Skills → Install from GitHub, paste `https://github.com/annnguyentt/anatomy-reveal-skill/tree/main`.
2. Pastikan terinstall: Node.js 20+, Chrome/Chromium/Edge (atau set `CHROME_PATH`), ffmpeg, ImageMagick 7 (`magick`).
3. Buat proyek baru dari template:
   ```bash
   node scripts/new-project.mjs my-object
   cd my-object
   ```
4. Bangun objek di `object/geometry.mjs` (part konveks, shading 4 tone, dari dimensi nyata — **bukan tracing gambar, bukan model 3D stok**), deskripsikan di `object/film.mjs`, koreografi di `motion/timeline.mjs`. Baca dulu `references/` di repo (inputs, objects, object, shots, look).
5. Alur manual:
   ```bash
   node object/test-page.mjs --light
   node object/build.mjs && node object/build.mjs --light
   node motion/build.mjs --duration 10 --ratio 9:16
   npm run check    # sweep explode dari 5 sudut + cek part saling tembus tiap frame
   npm run render   # render frame + adaptive motion blur
   npm run encode   # -> out/film.mp4
   ```
6. Cek MP4 hasil: ekstrak frame dengan ffmpeg, buat contact sheet, lihat satu per satu sebelum dipakai.

Catatan waktu: render sekitar **2 menit per detik film** (menurut SKILL.md resmi) — film 10 detik ≈ 20 menit. Jalankan di background. Objek "Hero" 100–150 part butuh sekitar 2–4 jam kerja agen untuk objeknya + ~1 jam untuk filmnya.

## Butuh apa

- Node.js 20+, Chrome/Chromium/Edge, ffmpeg, ImageMagick 7. Tanpa GPU khusus.
- Tanpa API key, tanpa akun. TypingMind memakai API key LLM user sendiri bila dipakai lewat TypingMind.
- Tanpa secret apa pun di file proyek.

## Lisensi & batas komersial

- **MIT** — bebas dipakai komersial, dengan syarat cantumkan lisensi. `template/kit/` dari Anatomy (MIT), lihat `THIRD_PARTY_NOTICES.md`.
- Beri kredit ke Ann Nguyen bila memakai/meremix/fork.
- Nama produk di contoh adalah milik pemiliknya; proyek ini tidak berafiliasi dengan produsen mana pun. Jangan gambar logo/trademark produsen kecuali user minta replika yang setia.

## SOP keamanan

- Tes di folder proyek kosong, jangan di folder berisi kerja lain.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md.
- Gambar/foto user hanya dipakai sebagai referensi dimensi — jangan embed piksel foto ke dalam figur/film.
- Sebelum render penuh, render 1–2 frame tes dan cek: part tidak saling tembus (`npm run check` harus bersih), rasio benar (9:16 untuk Shorts).

## Kapan cocok / tidak cocok (proyek Muhammad)

- **Cocok:** video product teardown / exploded-view satu produk fisik gaya editorial kertas-putih; konten edukasi "isi dalam produk X". Formatnya sama persis dengan Shorts kami (10 detik, 1080×1920, 30 fps) dan juga bisa 16:9 untuk YouTube.
- **Tidak cocok:** karakter/animasi cerita (Router = Tukang Bakso), gaya kartun SVG, fotorealisme, objek non-fisik/konsep abstrak, deadline ketat (repo imatur + build lambat).
- **Batasan penting:** film **bis**u — tidak ada voice-over, caption, atau teks narasi bawaan. VO Indonesia harus ditempel di luar (ffmpeg) setelah MP4 jadi. Akurasi dimensi bergantung tebakan agen dari foto/nama — tidak ada validasi dimensi terhadap objek asli.
- **Hubungan:** jalur kedua khusus exploded-view produk, pelengkap — bukan pengganti HyperFrames (jalur utama Shorts SVG 10 detik). Jangan jadikan mesin utama Shorts.
