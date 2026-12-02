# huashu-art-motion — 36 Gaya Seni + 9 Tata Bahasa Explainer, Digambar dengan Kode

> **PANDUAN SAJA — butuh uv + ffmpeg + Playwright Chromium, jadi render jalan di laptop user, bukan di VM ini (tanpa Chrome). Isi skill berbahasa Mandarin; README tersedia juga dalam Bahasa Indonesia (`README.id.md`).**

## Apa itu

Agent skill animasi seni: 36 gaya lukis (lukisan gua, mural Mesir, Van Gogh, Klimt, Bauhaus, komik Kirby, 8-bit, vaporwave, Shinkai, ...) + 9 tata bahasa video explainer (Kurzgesagt, Vox, whiteboard, storytime, kinetic type, 3Blue1Brown, keynote UI, finance chart, presenter-led) — semuanya digambar dengan kode, deterministik, dengan QA otomatis yang menolak film yang terasa seperti PPT.

- Repo resmi: https://github.com/alchaincyf/huashu-art-motion
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-06, ~8.064 stars, 778 forks, 29 commit, 5 release. Aktif.

## Lisensi

**MIT untuk kode dan dokumen.** Pengecualian (dari README resmi): data turunan stroke `reference_films/spacex/.../strokes.js` memakai Arphic Public License; font di `scripts/engine/lib/fonts/` memakai SIL OFL masing-masing; **artwork karakter Huashu dan Clawd (maskot Claude Code) hanya untuk demo, TIDAK ikut lisensi MIT** — jangan dipakai di video sendiri. Lukisan yang dipakai ulang berasal dari The Met Open Access (CC0) dan digambar ulang dengan kode. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Kebutuhan

- uv + ffmpeg + Playwright Chromium (`uv run --with playwright playwright install chromium` saat pertama kali).
- Render satu frame contoh: `uv run --with playwright python scripts/engine/render.py --solo 09_postimp --stills 0.3 --out cobarender`.
- Tanpa API key untuk animasi kode. Orang/karakter dalam film diserahkan ke image-generation model (bawa sendiri) — kode hanya menyusun, mengganti frame, dan memberi material.

## Cara install & pakai

```bash
npx skills add alchaincyf/huashu-art-motion
```

Yang ada di dalam (dari README resmi):

| Isi | Jumlah |
|---|---|
| Kartu resep gaya seni (parameter, motif gerak, transisi khas, kelemahan) | 53 kartu, `references/` |
| Scene code per gaya | 53, `scripts/engine/scenes/` |
| Kartu tata bahasa explainer (8 dengan demo film + klip terparameterisasi, 1 presenter-led berupa snapshot kode) | 9 |
| Demo long-scroll (karakter jalan kiri→kanan, tiap lewati batas ganti gaya lukis) | 1 skeleton + 3 dunia |
| Audit layout + stress test (out-of-bounds, teks tumpuk, teks kecil, vertikal, super-panjang) | `render.py --audit`, `clip_lint.py`, `stress_clip.py` |
| Pustaka gambar & animasi (brush, renderer, post, skeleton, kamera, chart, tipografi, ...) | 17, `scripts/engine/lib/` |
| Dokumen metode (bedah, mekanisme, satu-frame-dulu, gambar kode murni, ritme+musik, karakter, long-scroll, ...) | 12 inti |

### Alur kerja yang diajarkan skill ini

1. **Bedah dulu, baru buat.** `scripts/analyze/breakdown.py` mengukur referensi: transisi, beat grid, heatmap gerakan per segmen — lalu复刻 berdasarkan mekanisme, bukan meniru tampilannya.
2. **Satu frame dulu.** Desain satu frame sampai benar, baru dianimasikan.
3. **QA + gerbang film.** `qa.py` mengukur stabilitas, efisiensi, motion, smoothness, dan keterbacaan teks. `film_gate.py` adalah **gerbang anti-PPT**: film yang hampir tidak punya gerakan cepat di dalam shot langsung lampu merah, tidak boleh keluar. `deliver.py` menjalankan gerbang → salin film → tulis delivery note (fakta ditulis script, bukan karangan agen).
4. **Karakter konsisten.** "Keep a character": bangun karakter sekali, semua shot/pose/gaya memakai karakter yang sama — dari woodcut sampai toy brick.

## Kapan cocok / tidak cocok

**Cocok:**
- Menutup celah **gaya visual monoton** (satu gaya itu-itu saja): 36 gaya + 53 kartu resep memberi variasi look yang terukur, bukan ganti palet asal-asalan.
- Menutup celah **directing explainer lemah**: 9 tata bahasa (Kurzgesagt, Vox, whiteboard, storytime, 3Blue1Brown, ...) adalah pola narasi yang sudah terbukti di YouTube, lengkap dengan parameter dan demo.
- Shorts cerita bergaya lukis/doodle/anime — sejalan dengan minat user (anime, stickman, dracin).
- Gerbang anti-PPT (`film_gate.py`) adalah alat audit yang bisa dipakai untuk film dari jalur mana pun: render MP4 → jalankan gerbang → lihat apakah filmnya "hidup" atau slideshow.

**Tidak cocok:**
- Karakter manusia/figuran realistis: skill ini menyerahkan orang ke image-gen; jangan pakai artwork karakter Huashu/Clawd bawaan repo (bukan MIT).
- Isi referensi Mandarin — agen harus membaca Mandarin atau mengandalkan `README.id.md`/`README.en.md` + nama file yang jelas.
- Bukan untuk animasi 3D Blender — ini jalur 2D kode (Canvas/SVG) + compositing.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Jangan pakai artwork karakter Huashu/Clawd dari repo di video sendiri (lisensi demo saja).
- Bedah referensi untuk belajar tekniknya; jangan salin frame/aset orang.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
