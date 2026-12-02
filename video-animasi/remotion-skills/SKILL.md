# Remotion Skills — 14 Skill Resmi Video Remotion

> Status: **skill Markdown siap dipakai; render Remotion butuh Node.js +
> headless Chromium — belum dites di VM ini (tanpa Chrome). Jalankan render
> di laptop.**

## Apa itu

Kumpulan resmi 14 skill dari tim Remotion yang mengajarkan coding agent best
practice membangun video sebagai kode React: create → markup → preview
(Studio) → render → captions → upgrade.

- **Repo resmi:** https://github.com/remotion-dev/skills
- **Docs:** https://www.remotion.dev/docs
- **Stars:** ~8.077 (27 Nov 2026) · dibuat 2026-01-19 · 102 commit
- **Lisensi:** TIDAK ada file LICENSE di root repo (terverifikasi 27 Nov
  2026). Lisensi mengikuti **Remotion License** (bukan MIT, bukan
  open-source standar).

## 14 skill

| Skill | Fungsi |
| --- | --- |
| /remotion-best-practices | Router — mencakup semua skill lain; pakai bila ragu |
| /remotion-create | Buat proyek/komposisi baru |
| /remotion-markup | Markup React: komposisi, animasi, layout, tipografi, media, efek, audio, font, timing |
| /remotion-studio | Preview di Studio |
| /remotion-render | Render video/still, ekspor OpenTimelineIO |
| /remotion-maps | Animasi peta (Mapbox, MapLibre, MapTiler, GeoJSON, flyover 3D CesiumJS) |
| /remotion-elements | Cari/pakai Elements (komponen video reusable) |
| /remotion-captions | Caption & subtitle |
| /remotion-saas | Arsitektur app/SaaS berbasis Remotion |
| /remotion-interactivity | Membuat kode bisa diedit di Studio |
| /remotion-docs | Cari docs Remotion, ambil halaman sebagai Markdown |
| /remotion-license | Info lisensi & pembelian |
| /remotion-upgrade | Upgrade Remotion, paket terkait, dan skill ini |
| /remotion-multimedia | Multimedia browser via Mediabunny (metadata video/audio) |

Catatan: sumber sekunder pernah menyebut 13 skill — README resmi saat ini
mencantumkan 14. Angka 14 yang benar.

## Install

Di dalam proyek Remotion:

```bash
npx remotion skills add
```

Tanpa Remotion di proyek:

```bash
npx skills add remotion-dev/skills
# atau: gh skill install remotion-dev/skills
# proyek baru dengan semua skill: npx create-video@latest --skills
```

Di workspace ini skill sudah disalin ke
`~/workspace/custom-skills/remotion-skills/` — panduan Markdown-nya bisa
dibaca langsung; install runtime tetap mengikuti perintah di atas di laptop.

## Cara pakai (alur kanonis)

1. Daftarkan Composition (id, width, height, fps, durationInFrames,
   komponen, default props).
2. Di komponen: `useCurrentFrame()`, `useVideoConfig()`; animasikan dengan
   `interpolate(frame, …)` dan `spring({frame, fps, …})`; susun dengan
   `<Sequence>` / `<Series>`.
3. Preview: `npm start` (Studio). Render:
   `npx remotion render src/index.tsx <CompositionId> out/video.mp4`.
4. Aturan determinisme (wajib): tanpa `Date.now()`, `Math.random()`,
   `setTimeout`/`requestAnimationFrame`, atau CSS transition/animation untuk
   motion — semua diturunkan dari frame; aset async dibungkus
   `delayRender()`/`continueRender()`; pakai `random(seed)` Remotion bila
   butuh acak.

## Lisensi & batas komersial (PENTING)

Remotion BUKAN MIT. Aturan terverifikasi dari situs resmi:

- Gratis (termasuk komersial & otomasi): individu, organisasi/non-profit,
  dan tim/perusahaan sampai **3 orang** (dihitung dari total headcount
  perusahaan, bukan jumlah pengguna Remotion).
- Perusahaan ≥4 orang butuh Company License berbayar: Creators
  $25/bulan/kursi; Automators $0,01/render (min $100/bulan); Enterprise
  mulai $500/bulan.
- Selalu cek `/remotion-license` atau https://www.remotion.dev/license
  sebelum produksi komersial skala tim.

## Kebutuhan

- Node.js, React + TypeScript, headless Chromium (diunduh otomatis saat
  render pertama, ~150 MB), FFmpeg bawaan.
- GPU: tidak wajib untuk render 2D; WebGL/3D headless rapuh di Linux/CI
  (perlu flag GL).
- API key / akun: tidak untuk render lokal. Render cloud (Lambda/Cloud Run)
  butuh akun cloud masing-masing.
- VM ini: Node tersedia (v24), tapi **tanpa Chrome/Chromium** — render belum
  bisa dites di sini. Jangan paksa install Chromium di VM (RAM terbatas).

## SOP keamanan

- Tes di folder/proyek kosong; jangan jalankan `npx create-video` di dalam
  folder proyek yang sudah ada tanpa backup.
- Jangan tempel secret/key/token (AWS, dsb.) ke file skill atau contoh.
  Kredensial cloud hanya lewat environment/secret manager bila memakai
  Lambda.
- Periksa lisensi tim sebelum render komersial (lihat atas).

## Kapan cocok / tidak cocok (proyek user)

Cocok:

- Semua video yang memang dibangun di Remotion — jalur kedua user
  (claude-animated-shorts, 55–70 dtk, Remotion+three.js, YouTube 16:9).
- Video template massal/data-driven, serial dengan sistem desain sama,
  caption bawaan (/remotion-captions), animasi peta (/remotion-maps).
- Gantikan prompting Remotion ad-hoc (effectcraft/claude-motion) dengan
  skill resmi — khususnya /remotion-markup, /remotion-captions,
  /remotion-render.

Tidak cocok:

- Shorts 10 detik yang sudah jadi di HyperFrames/GSAP (Router = Tukang
  Bakso) — migrasi ke Remotion overkill: boilerplate React + render
  Chromium + risiko desync, tanpa manfaat cerita.
- Satu video sekali-jadi yang sederhana; tim tanpa React; perusahaan >3
  orang tanpa anggaran lisensi.
- Video yang butuh presisi matematika/diagram — itu Manim.
