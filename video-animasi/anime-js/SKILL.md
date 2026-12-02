# Anime.js — Engine Animasi Web Ringan

## Apa itu

Anime.js adalah library animasi JavaScript yang ringan untuk menganimasikan CSS, SVG, atribut DOM, dan objek JavaScript biasa lewat satu API. Inti: **tween + timeline + staggering + easing**.

- Repo resmi: https://github.com/juliangarnier/anime
- Docs: https://animejs.com (v4)
- Status (diverifikasi 2026-11-27): MIT, ~75.100 stars, ~1,15 juta unduhan npm/minggu, versi terbaru v4.5.0 (Juni 2026), aktif dirawat.

## Lisensi

**MIT** — gratis termasuk komersial, boleh diubah dan didistribusikan ulang, dengan syarat menyimpan copyright + notice lisensi di salinan kode. Tidak ada batas tim, tidak ada paid tier.

## Kebutuhan

- JavaScript saja (browser atau Node). Tanpa GPU khusus, tanpa API key/akun/secret.
- Anime.js **tidak me-render MP4 sendiri** — untuk video butuh renderer luar (HyperFrames / Remotion) seperti GSAP.
- Perhatian versi: **v4 adalah rewrite dengan breaking change dari v3**. Jangan campur API v3 dan v4.

## Cara install

```bash
npm install animejs
```

CDN (jsDelivr):

```html
<script src="https://cdn.jsdelivr.net/npm/animejs@4/dist/anime.min.js"></script>
```

## Pola kanonik (v4)

```js
import { animate, stagger, createTimeline } from 'animejs';

// Tween tunggal
animate('.square', {
  x: 320,
  rotate: { from: -180 },
  duration: 1250,
  delay: stagger(65, { from: 'center' }),
  ease: 'inOutQuint',
  loop: true,
  alternate: true,
});

// Timeline (lebih disukai daripada rantai delay)
const tl = createTimeline({ defaults: { duration: 600, ease: 'outQuad' } });
tl.add('#judul', { opacity: [0, 1], y: [40, 0] })
  .add('#gerobak', { x: [0, 200] }, '<')   // '<' = mulai bersamaan dengan step sebelumnya
  .add('.bakso', { scale: [0, 1], delay: stagger(80) });
```

Fitur yang paling berguna untuk video:

- `stagger()` — menganimasikan banyak elemen berurutan (teks per huruf, deretan bakso, paket data).
- `createTimeline()` + position parameter (`'<'`, `'>'`, `'+=200'`) — sequencing seperti GSAP timeline.
- `createDraggable()` / scroll observer (v4) — **tidak relevan untuk render video offline**, abaikan.
- SVG: animasi `strokeDashoffset` (efek garis menggambar sendiri), morph path sederhana, transform.

## Determinisme untuk render frame-by-frame

Anime.js memakai `requestAnimationFrame` / jam dinding secara default. Untuk HyperFrames:

1. Buat animasi/timeline dalam keadaan `paused` (atau `autoplay: false`).
2. Tiap frame, majukan waktu secara eksplisit dengan `seek(t)` pada objek animasi/timeline, lalu screenshot.
3. Jangan biarkan ticker jalan sendiri saat render — hasilnya tidak deterministik.

(Verifikasi nama method `seek()` di docs animejs.com untuk versi yang dipakai; API v4 masih menyediakan kontrol playback `play/pause/seek` pada objek animasi.)

## Cocok / tidak cocok untuk proyek video user

Cocok:

- Alternatif GSAP yang lebih ringan untuk animasi SVG/DOM di halaman HyperFrames — stagger teks, entrance elemen, garis menggambar sendiri.
- Scene sederhana yang butuh sedikit kode dan bundle kecil (v4 versi browser-only ~3 KB).

Tidak cocok:

- Mengganti GSAP sebagai mesin utama — GSAP sudah jadi inti HyperFrames/bang-motion/motion-video-kit dan timeline-nya lebih matang untuk video; Anime.js menambah satu stack tanpa manfaat render.
- Fisika/partikel (pakai `matter-js` / `pixijs`), grafik data (pakai `d3`), animasi React berbasis spring (pakai `react-spring`).
- Animasi yang butuh scroll/drag/pointer — tidak ada itu di video.

## Hubungan dengan pipeline

- HyperFrames / bang-motion / motion-video-kit: pelengkap opsional di samping GSAP, bukan pengganti. Satu halaman boleh memakai keduanya, tapi jangan campur dalam satu timeline yang sama.
- Remotion / claude-animated-shorts: bisa dipakai bila di-drive per frame (seek), tapi Remotion punya `interpolate`/`spring` sendiri — Anime.js hanya masuk akal bila ada kode animasi Anime.js yang mau dipakai ulang.
- Untuk "Router = Tukang Bakso": tidak perlu — SVG + GSAP sudah mencakup kebutuhannya.
