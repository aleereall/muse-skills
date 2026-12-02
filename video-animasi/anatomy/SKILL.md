# Anatomy — Figur Isometrik Mesin/Sistem

> **PANDUAN SAJA — tidak jalan di VM ini, butuh Node.js 20.10+ dan
> Chrome/Chromium untuk checks (Chrome tidak ada di VM ini).** Skill ini
> hanya panduan tertulis; JANGAN coba install atau menjalankan runtime-nya
> di VM ini. Jalankan di laptop/PC yang punya Chrome.

## Apa itu

Skill Claude untuk menjelaskan sebuah ide dengan membangunnya sebagai benda
fisik yang benar-benar bekerja — figur isometrik interaktif sangat detail
dari mesin/sistem nyata, dalam SVG, WebGL, dan 3D (beta). Prinsip: objeknya
adalah penjelasan (bukan kotak-panah-label).

- **Repo resmi:** https://github.com/wheresryan22/anatomy
- **Situs:** https://skills.wheresryan.sh/anatomy
- **Lisensi:** MIT © 2026 Ryan (bebas komersial)
- **Stars:** ~29.585 (28 Nov 2026, via GitHub API) — tertinggi di kelompok 01–05 · dibuat
  2026-10-08 · 153 commit (27 Nov 2026; belum dicek ulang — GitHub API kena rate limit saat verifikasi ini)
- **Butuh GPU:** tidak wajib (WebGL untuk shader; SVG tetap terbaca tanpa
  WebGL). **Butuh API key / akun:** tidak.

## Alur kerja (ringkas)

1. Kumpulkan angka nyata dulu (ukuran, jumlah, laju, ambang).
2. Temukan metafora mesin (contoh: cache key → gembok pin-tumbler; Raptor
   engine, ripple tank, dial indicator).
3. Tulis parts list (minimal ~40 part berkelompok).
4. Bangun geometri sekali dengan `kit/` (kamera isometrik, solids, shading
   4-tone, painter's order).
5. Bingkai dalam kartu (judul, hint, live readout — semua angka dari model
   yang sama).
6. Verifikasi seperti kritikus: audit geometri (`kit/audit.mjs`),
   screenshot/close-up headless Chrome.

Tiga output: SVG murni, SVG + WebGL, 3D beta. 8 contoh bawaan
(dial-indicator ~300 baris, desk-computer, arcade-cabinet, raptor-engine,
ripple-tank, test-rig, spot-plate, turning-dial).

## Install (DI LAPTOP, bukan VM ini)

```bash
npx skills add wheresryan22/anatomy -g
# atau: git clone https://github.com/wheresryan22/anatomy.git ~/.claude/skills/anatomy
```

Pemakaian: `/anatomy explain how a token bucket rate limiter works, interactive`

Contoh build: `node examples/dial-indicator/build.mjs` · audit:
`node examples/raptor-engine/build.mjs --audit` · screenshot:
`node scripts/capture.mjs page.html --out shots/page.png`

## Kebutuhan (di laptop)

- Node.js 20.10+ (hanya built-in modules — "nothing to npm install"; skills
  CLI v1.7.1 minta Node 22.20+).
- Chrome/Chromium untuk checks (`capture.mjs`, `drive.mjs`, `lines.mjs`,
  `turn-check.mjs`); set `CHROME_PATH` bila perlu.
- React 18+ hanya untuk output React.
- VM ini: Node v24 tersedia, tapi **tanpa Chrome** — checks tidak bisa
  jalan; build Node murni mungkin jalan tapi tidak terverifikasi dan figur
  butuh sesi panjang. Jangan paksa.

## Batasan (dari README resmi)

- Bukan chart library — tanpa axes/series/plot.
- Hanya menggambar mesin, instrumen, perkakas, furnitur — bukan orang atau
  peta akurat.
- Sangat lambat dengan sengaja: figur butuh sesi panjang; build Raptor
  beberapa menit; audit orbit 3D 15–20 menit untuk 30 part.
- Output halaman HTML/SVG interaktif, bukan video: tanpa timeline, VO,
  render MP4.
- 3D masih beta; figur 380-part ~20 fps @1440px, 13–15 fps di profil ponsel
  throttled.
- Shaders butuh WebGL; tanpa itu SVG tetap terbaca.

## Lisensi & batas komersial

MIT — bebas komersial, tanpa paid tier.

## SOP keamanan

- Tes di folder kosong; jangan jalankan build di dalam folder proyek yang
  sudah ada tanpa backup.
- Jangan tempel secret/key/token apa pun ke file skill atau contoh. Skill
  ini tidak butuh kredensial apa pun — bila ada yang meminta API key, itu
  bukan dari repo resmi.
- Di Codex, checks Chrome bisa diblokir sandbox — jalankan check manual di
  terminal normal (`node scripts/capture.mjs ...`), jangan pakai
  `--sandbox danger-full-access` kecuali proyek tepercaya.

## Kapan cocok / tidak cocok (proyek user)

Cocok:

- Satu figur penjelasan hero untuk docs/blog/landing page; konten edukasi
  teknis yang butuh ketepatan mekanis; aset cetak (bisa ekspor PDF A4 via
  `scripts/print.mjs`).
- Pendamping web/interaktif atau thumbnail/still untuk video YouTube 16:9
  (mis. figur hero "mesin router-bakso" — metafora Router = Tukang Bakso
  adalah persis cara berpikir Anatomy).

Tidak cocok:

- Mesin utama Shorts 10 detik: tanpa timeline/VO, biaya jam kerja agen
  sangat besar, hasil akhir harus di-screen-record/dipotong agar jadi MP4.
- Animasi karakter, chart/data-viz, dan apa pun yang butuh cepat/murah.
- Dijalankan di VM ini (tanpa Chrome).

**Koreksi atas post:** post menaruh /anatomy di daftar "tools motion"
seolah alat video — menyesatkan bila dibaca begitu. Ini skill ilustrasi
interaktif; nilai video-nya hanya sebagai aset still/thumbnail.
