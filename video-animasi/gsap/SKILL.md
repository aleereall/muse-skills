# GSAP — Mesin Animasi (GreenSock Animation Platform)

## Apa itu

Library animasi JavaScript untuk menganimasikan "apa pun yang bisa disentuh JavaScript": CSS, SVG, canvas, React, Vue, WebGL, warna, string, motion path, objek generik. Inti: **tween + timeline + easing + plugin**. Standar de facto animasi web, dipakai di "lebih dari 12 juta situs" menurut README.

**Ini adalah INTI workflow video user**: mesin animasi di HyperFrames (HTML+GSAP → MP4), bang-motion, dan motion-video-kit. Prioritas #1 — tanpa GSAP, semua jalur Shorts SVG tidak bisa dieksekusi.

- Repo resmi: https://github.com/greensock/GSAP
- Docs: https://gsap.com/docs/v3/ — Ease Visualizer: https://gsap.com/docs/v3/Eases
- Status repo (diverifikasi 2026-11-27): publik, dibuat 2012-09-21, ~31.327 stars, 2.475 forks, 118 tags.

## Lisensi — KOREKSI PENTING: gratis ≠ MIT

**GSAP 100% GRATIS termasuk semua plugin bonus (dulu Club GSAP berbayar) dan termasuk komersial — TAPI BUKAN MIT dan bukan open-source.**

- Lisensi: GreenSock "standard 'no charge' license" — proprietary, di https://gsap.com/standard-license. Hak IP tetap milik Webflow (pemilik GreenSock).
- Repo GitHub **tidak punya file LICENSE** (tidak ada di root) — lisensinya hanya merujuk ke halaman gsap.com di atas.
- Pembatasan yang relevan: jangan memakai GSAP di produk yang bersaing dengan Webflow sebagai visual website builder (no-code/visual animation builder). Untuk video Shorts biasa, marketing site, dan produk SaaS, pembatasan ini umumnya tidak relevan.
- **Jangan pernah klaim GSAP "MIT"** — itu salah. Sebut: "gratis termasuk komersial di bawah lisensi proprietary GreenSock/Webflow".
- Jangan membangun produk "builder animasi visual" di atas GSAP tanpa membaca lisensi itu dulu.

## Kebutuhan

- JavaScript saja, **zero dependencies**, framework-agnostic, jalan di semua browser mayor.
- Tanpa Node/build tool wajib (bisa CDN), tanpa GPU khusus, tanpa API key/akun/secret.
- GSAP **tidak me-render MP4 sendiri** — untuk video butuh renderer luar (HyperFrames / Remotion).

## Cara install

CDN (dipakai di halaman HyperFrames):

```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js"></script>
```

npm:

```bash
npm install gsap
```

```js
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";
import Flip from "gsap/Flip";
import Draggable from "gsap/Draggable";
import { gsap, ScrollTrigger, Draggable, MotionPathPlugin } from "gsap/all";
gsap.registerPlugin(ScrollTrigger, Draggable, Flip, MotionPathPlugin);
```

React: paket `@gsap/react` dengan hook `useGSAP()` (pengganti `useEffect`/`useLayoutEffect`, otomatis cleanup).

## Pola kanonik

### 1. Tween & timeline (lebih disukai daripada rantai delay)

```js
gsap.to("#gerobak", { x: 200, duration: 1, ease: "power2.out" });
gsap.from("#judul", { opacity: 0, y: 40, duration: 0.6 });
gsap.fromTo("#bakso", { scale: 0 }, { scale: 1, duration: 0.5, ease: "back.out(1.7)" });

// Timeline dengan position parameter, label, dan nesting
const tl = gsap.timeline();
tl.to("#router", { x: 100, duration: 0.8, ease: "power2.inOut" })
  .to("#gerobak", { x: 0, duration: 0.8 }, "-=0.4")   // mulai 0.4 dtk lebih awal
  .addLabel("ending")
  .to("#teks", { opacity: 1, duration: 0.5 }, "ending");
```

### 2. POLA WAJIB HyperFrames: timeline `paused` + `seek` per frame

Ini pola kanonik pemakaian GSAP di HyperFrames — **satu-satunya cara animasi terekam deterministik ke MP4**:

```js
// WAJIB paused: true — jangan biarkan ticker jalan dengan wall-clock
const tl = gsap.timeline({ paused: true });
tl.to("#router", { x: 100, duration: 1 })
  .to("#gerobak", { rotation: 360, duration: 1 });

// Daftarkan di window.__timelines dengan ID = data-composition-id
window.__timelines = window.__timelines || {};
window.__timelines["router-ep2"] = tl;
```

Aturan keras HyperFrames (dari riset HyperFrames & proyek Router = Tukang Bakso):

- Timeline **harus** `paused: true` dan terdaftar di `window.__timelines` dengan ID yang sama dengan `data-composition-id`. Kalau terlewat → hasilnya **frame diam tanpa gerakan, tanpa error jelas**.
- HyperFrames me-`seek(t)` timeline per frame (t = waktu frame). Animasi yang tidak seekable (mis. `repeat: -1`, `setTimeout`, `requestAnimationFrame` liar) **merusak capture** — semua animasi harus berhingga dan diturunkan dari waktu timeline.
- Halaman tanpa timeline membuat render menunggu ~45 detik sebelum timeout — solusi: `data-no-timeline` di root.
- ScrollTrigger / ScrollSmoother **tidak relevan** untuk render video offline — jangan pakai di scene HyperFrames.

### 3. Easing — aturan rasa gerak

- Gerakan masuk: `power2.out` / `back.out(1.7)` (overshoot ringan, playful).
- Gerakan keluar: `power2.in`.
- Transisi antar scene: `power2.inOut` / `power3.inOut`.
- **Jangan pakai `linear` untuk gerakan spasial** (terlihat robotik) — kecuali untuk putaran konstan (mis. roda/fan berputar stabil).
- Cek visual easing di Ease Visualizer gsap.com sebelum mengunci nilai.

### 4. Kinetic typography dengan SplitText (butuh GSAP 3.13+)

Pola kinetic typography — teks yang merakit dirinya sendiri per kata/karakter
— adalah pembeda terbesar video motion graphics viral dari slideshow.
**SplitText gratis sejak GSAP 3.13** (dulu Club GSAP berbayar), dengan `mask`
dan `autoSplit` baru. Lisensi GSAP tetap proprietary, bukan MIT.

> PERINGATAN: salinan GSAP lokal di VM ini masih **3.12.5**
> (`suara-gemuruh-hujan/v2-sketsa/gsap.min.js`). Pola di bawah ini BUTUH
> 3.13+ — upgrade salinan lokal atau pakai CDN `gsap@3.13` sebelum
> menggunakannya. Jangan klaim pola ini jalan dengan 3.12.5.

```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13/dist/SplitText.min.js"></script>
```

```js
gsap.registerPlugin(SplitText);

// A. Masked line reveal — pola berdampak terbesar, pakai ini dulu
const split = SplitText.create(".headline", { type: "lines", mask: "lines" });
tl.from(split.lines, { yPercent: 110, duration: 0.9, stagger: 0.1,
  ease: "expo.out" });

// B. Word reveal + sedikit tilt (~0,8 dtk)
const w = SplitText.create(".hook", { type: "words", mask: "words" });
tl.from(w.words, { yPercent: 110, rotation: 4, duration: 0.8,
  stagger: 0.09, ease: "expo.out" });

// C. Karakter — hanya untuk headline pendek (3–4 kata), stagger rapat
const c = SplitText.create(".short", { type: "chars,words" });
tl.from(c.chars, { y: 40, opacity: 0, duration: 0.6,
  stagger: 0.02, ease: "expo.out" });
```

Aturan:
- Stagger: karakter 0,01–0,03 dtk; kata 0,06–0,08 dtk (rentang riset
  60–120 ms); baris 0,1 dtk. Kata untuk headline panjang (mata mengelompok
  per kata); karakter hanya untuk display pendek; baris untuk copy paragraf.
- Tunggu font load sebelum split — posisi karakter salah kalau font belum
  render. Di HyperFrames, font via `@font-face` file lokal.
- `mask` membungkus tiap unit dengan `overflow: hidden` — unit naik dari
  balik tepi terpotong, bukan sekadar fade. Ini reveal sinematiknya.
- Reset per scene: tiap timeline scene diawali `gsap.set(...)` untuk semua
  elemen yang disentuh (scene bisa di-replay/seek; tween yang di-kill
  meninggalkan inline style basi). Pre-build timeline `paused: true`, lalu
  `restart()` — jangan buat tween baru ber-delay di saat trigger.
- Alternatif tanpa SplitText (sudah terbukti di gemuruh v2): pecah caption
  jadi `<span class="w">` per kata lewat JS, lalu
  `tl.from("#caption .w", { y: 20, opacity: 0, duration: 0.3, stagger: 0.06, ease: "power2.out" })`.

### Plugin yang relevan untuk video

| Plugin | Guna di video |
|---|---|
| (inti) | Tween/timeline/easing — semua scene |
| MotionPathPlugin | Objek mengikuti jalur (mis. gerobak lewat gang) |
| MorphSVGPlugin | Morph satu bentuk SVG ke bentuk lain |
| DrawSVGPlugin | Efek garis tergambar (stroke draw-on) |
| SplitText | Animasi teks per huruf/kata/baris |
| Flip | Transisi layout antar state |
| ScrollTrigger | **Tidak dipakai** di video offline |

## Kapan cocok / tidak cocok

**Cocok:**
- Hampir semua animasi DOM/SVG/Canvas/WebGL — termasuk **seluruh jalur HTML+GSAP**: Shorts 9:16 (HyperFrames) dan video YouTube 16:9 (mesin jet turbofan, 85 detik).
- Tetap pakai GSAP + HyperFrames untuk Shorts SVG 10 detik — SVG dianimasikan timeline GSAP, di-seek per frame oleh HyperFrames ke MP4 1080x1920. Tidak ada alasan mengganti mesin ini.

**Tidak cocok:**
- Sebagai renderer video mandiri (tidak me-render MP4, tidak sinkron audio/VO, tidak punya storyboard).
- Sebagai pengganti Remotion untuk video data-driven massal.
- Animasi yang butuh simulasi fisika/partikel berat (itu ranah rapier / three.quarks).
- Di claude-animated-shorts (Remotion+three.js): GSAP hanya pelengkap — Remotion punya `interpolate`/`spring` sendiri dan animasi harus murni fungsi frame. GSAP hanya boleh dipakai bila di-drive per-frame (paused + seek), **bukan** via ticker.

## SOP keamanan

- Tes scene di halaman preview terpisah / folder kosong dulu sebelum masuk ke proyek video.
- GSAP dari CDN resmi (jsdelivr) atau npm resmi — jangan pakai salinan dari sumber tak dikenal.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
