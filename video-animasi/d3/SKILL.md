# D3 — Grafik Bergerak & Visualisasi Data (Data-Driven Documents)

## Apa itu

D3.js (Data-Driven Documents) adalah library JavaScript untuk membuat **visualisasi data kustom** di browser — mengikat data ke elemen DOM/SVG lalu mentransformasikannya. Bukan chart library siap pakai (seperti Chart.js); D3 adalah toolkit level rendah: scale, axis, shape, transition, force simulation, geo projection.

- Repo resmi: https://github.com/d3/d3
- Situs & contoh: https://d3js.org — galeri contoh: https://observablehq.com/@d3/gallery
- Status (diverifikasi 2026-11-27): lisensi ISC, ~113.000 stars, versi stabil 7.9.0 (Mar 2024). Dibuat Mike Bostock (eks New York Times).

## Lisensi

**ISC** — permissive seperti MIT (pakai, ubah, distribusikan, termasuk komersial, dengan syarat menyimpan copyright + notice lisensi). Gratis di segala skala, tanpa paid tier, tanpa batas tim.

## Kebutuhan

- JavaScript saja (browser). Tanpa GPU khusus, tanpa API key/akun/secret.
- Bukan renderer video — untuk MP4 butuh dibungkus HyperFrames / Remotion / headless Chrome + FFmpeg.
- Catatan: dokumentasi & contoh resmi sudah bermigrasi ke format Observable notebook — untuk pemakaian HTML/JS standar, baca contoh lalu terjemahkan keluar dari notebook.

## Cara install

```bash
npm install d3            # semua modul
npm install d3-scale d3-shape d3-selection   # atau per modul saja, bila mau hemat
```

CDN (bundle penuh):

```html
<script src="https://cdn.jsdelivr.net/npm/d3@7"></script>
```

## Pola kanonik

```js
import * as d3 from 'd3';

// 1. Scale — petakan data ke piksel (ini 80% pekerjaan D3)
const x = d3.scaleLinear().domain([0, 100]).range([0, 1080]);
const y = d3.scaleBand().domain(['A', 'B', 'C']).range([0, 600]).padding(0.2);

// 2. Join data ke SVG (pola enter/update/exit)
const svg = d3.select('#chart').append('svg').attr('viewBox', '0 0 1080 1920');
svg.selectAll('rect')
  .data([{ k: 'A', v: 30 }, { k: 'B', v: 70 }, { k: 'C', v: 50 }])
  .join('rect')
  .attr('x', 100).attr('y', d => y(d.k))
  .attr('width', d => x(d.v)).attr('height', y.bandwidth())
  .attr('fill', '#ffcc00');

// 3. Bentuk: garis, area, arc (donat), path
const line = d3.line().x(d => x(d.t)).y(d => y2(d.v)).curve(d3.curveMonotoneX);

// 4. Force simulation (graph jaringan — "peta router"!)
const sim = d3.forceSimulation(nodes)
  .force('link', d3.forceLink(links).id(d => d.id))
  .force('charge', d3.forceManyBody().strength(-300))
  .force('center', d3.forceCenter(540, 960));
```

Modul yang paling relevan untuk video: `d3-scale`, `d3-shape`, `d3-selection`, `d3-ease`, `d3-interpolate`, `d3-force`, `d3-axis`, `d3-transition`, `d3-geo`.

## Determinisme untuk render frame-by-frame — PENTING

`d3.transition()` memakai jam dinding — **jangan pakai untuk render video**. Sebagai gantinya, pakai D3 sebagai **fungsi murni dari waktu `t`**:

```js
// Pola video: hitung nilai dari t, jangan transition
function frameAt(t) { // t = 0..1 (progress scene)
  const eased = d3.easeCubicOut(t);
  bar.attr('width', d => x(d.v) * eased);      // lebar batang = fungsi t
  node.attr('cx', d => d.x0 + (d.x1 - d.x0) * eased);
}
```

Aturan: `d3-scale`, `d3-shape`, `d3-ease`, `d3-interpolate` aman (fungsi murni). `d3-transition` dan `d3-force` (simulasi berjalan dengan timer) **tidak deterministik** — untuk force graph, jalankan simulasi sampai stabil dulu (`sim.tick(300)`), bekukan posisi akhir, lalu animasikan dari posisi beku itu sebagai fungsi `t`.

## Cocok / tidak cocok untuk proyek video user

Cocok:

- Episode edukasi yang butuh **grafik bergerak**: batang naik, garis tren, donat, animasi angka, peta jaringan (force graph: router — switch — client).
- Visualisasi data yang datanya nyata (mis. "traffic naik 3x setelah subnetting") — D3 membuat chart-nya akurat, bukan kira-kira.
- SVG-native → nyambung langsung dengan gaya SVG HyperFrames; hasil tajam di segala resolusi.

Tidak cocok:

- Chart standar yang statis — menggambar 3 batang manual dengan SVG/GSAP lebih cepat daripada setup D3.
- Animasi karakter/naratif, motion typography, UI spring (pakai `gsap` / `anime-js` / `react-spring`).
- Video 55-70 detik naratif (claude-animated-shorts) kecuali ada segmen chart yang jelas.
- Dashboard interaktif (tooltip/hover/zoom) — di video tidak ada interaksi; matikan semua itu.

## Hubungan dengan pipeline

- HyperFrames: jalur utama — D3 membangun/menghitung SVG, GSAP atau fungsi `t` menganimasikannya, HyperFrames me-render ke MP4 1080x1920.
- Manim: pesaing untuk diagram presisi matematis. Pilih D3 bila outputnya chart/grafik data di web; pilih Manim bila butuh presisi persamaan/geometri ala 3Blue1Brown.
- `three-js`: D3 untuk 2D/SVG; three.js bila visualisasi datanya butuh 3D.
