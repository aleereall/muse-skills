# PixiJS — Render 2D Kencang (WebGL/WebGPU, Partikel, 60fps)

## Apa itu

PixiJS adalah **creation engine / renderer 2D** untuk web: menggambar sprite, bentuk, dan teks ke canvas lewat GPU (WebGL, opsional WebGPU) dengan overhead minimal. Bukan game engine lengkap — tidak ada fisika, scene switching, atau audio bawaan. Fokusnya: memindahkan banyak elemen visual di layar secepat mungkin.

- Repo resmi: https://github.com/pixijs/pixijs
- Docs: https://pixijs.com (guides) — paket npm: `pixi.js`
- Status (diverifikasi 2026-11-27): MIT, ~48.900 stars, v8.23.0 (Nov 2026). v8 adalah rewrite besar (rilis Mar 2024).
- Skill resmi PixiJS (referensi, 26 skill, MIT): https://github.com/pixijs/pixijs-skills — `npx skills add https://github.com/pixijs/pixijs-skills`

## Lisensi

**MIT** — gratis termasuk komersial, tanpa batas tim, tanpa paid tier.

## Kebutuhan

- Browser dengan WebGL (default & direkomendasikan) atau WebGPU (eksperimental — implementasi browser masih inkonsisten). Ada fallback Canvas 2D eksperimental sejak v8.16.
- JavaScript/TypeScript, tanpa API key/akun/secret.
- Bukan renderer video — untuk MP4 butuh dibungkus HyperFrames / Remotion / headless Chrome + FFmpeg.
- Catatan VM: PixiJS butuh GPU/browser untuk jalan; di VM ini (tanpa GPU, tanpa Chromium) hanya bisa dipakai sebagai library di halaman yang di-render di mesin lain (laptop). Jangan mengharapkan render PixiJS jalan di VM ini.

## Cara install

```bash
npm install pixi.js
# atau scaffold proyek: npm create pixi.js@latest
```

## Pola kanonik (v8 — API berubah dari v7!)

```js
import { Application, Assets, Sprite, Graphics, Text } from 'pixi.js';

// v8: init ASYNC — jangan pakai pola v7 (new Application({ ... }) sinkron)
const app = new Application();
await app.init({ width: 1080, height: 1920, background: '#0b1020' });
document.body.appendChild(app.canvas);

// Aset
const texture = await Assets.load('bakso.png');
const sprite = new Sprite(texture);
sprite.x = 540; sprite.y = 960; sprite.anchor.set(0.5);
app.stage.addChild(sprite);

// Gambar prosedural
const g = new Graphics();
g.circle(0, 0, 60).fill(0xffcc00);
app.stage.addChild(g);

// Animasi per frame (ticker = requestAnimationFrame)
app.ticker.add((ticker) => {
  sprite.rotation += 0.01 * ticker.deltaTime;
  sprite.x += 2 * ticker.deltaTime;
});
```

Perubahan v7 → v8 yang paling sering bikin gagal: `app.init()` async, `app.view` → `app.canvas`, Loader lama → Assets API, satu paket `pixi.js` menggantikan `@pixi/*`, API Graphics baru (`circle().fill()` bukan `beginFill/drawCircle`).

## Determinisme untuk render frame-by-frame

Ticker memakai jam dinding — untuk render video:

1. `app.ticker.stop()` lalu majukan manual per frame (`app.ticker.update(t)` dengan waktu yang dihitung dari nomor frame), atau
2. Hitung semua posisi/rotasi sebagai fungsi murni dari `t = frame / fps` dan set langsung tiap frame tanpa ticker.

Jangan biarkan ticker jalan sendiri saat render — hasilnya tidak deterministik. Partikel/filter yang memakai `Math.random` internal juga harus di-seed atau diganti nilai tetap.

## Cocok / tidak cocok untuk proyek video user

Cocok:

- Scene 2D berat di dalam halaman HyperFrames/Remotion: ratusan sprite/partikel (mis. paket data beterbangan, hujan bakso, confetti, debu) yang akan lambat bila tiap elemen jadi node DOM/SVG.
- Efek visual 2D (filter, blend mode, mask) yang tidak ada di SVG murni.
- Satu shot 3D-ringan/2.5D di claude-animated-shorts sebagai alternatif three.js yang lebih murah.

Tidak cocok:

- Animasi DOM/SVG sederhana — GSAP lebih ringan dan sudah jadi inti pipeline; PixiJS menambah renderer + boilerplate tanpa manfaat.
- Diagram/grafik data (pakai `d3`), fisika (pakai `matter-js` di atas canvas PixiJS, atau `react-three-rapier` untuk 3D).
- Video naratif karakter SVG ("Router = Tukang Bakso") — tidak ada kebutuhan render 2D berat di sana.
- Render di VM ini (tanpa GPU/Chromium).

## Hubungan dengan pipeline

- HyperFrames: PixiJS hidup di dalam halaman HTML yang di-render HyperFrames — canvas PixiJS di-capture per frame seperti elemen lain. GSAP tetap mengatur timeline; PixiJS hanya menggambar.
- three.js: sepupu 3D-nya. Pilih PixiJS bila scenenya murni 2D dan butuh performa sprite; pilih three.js bila butuh 3D/kamera.
- three.quarks (partikel 3D) vs PixiJS: partikel 2D di PixiJS lebih murah; partikel 3D tetap di three.quarks.
