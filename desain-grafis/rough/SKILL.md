# Rough.js — Gambar Gaya Sketsa Tangan untuk Bentuk Apa Pun

## Apa itu

Library grafis kecil (<9 kB) untuk menggambar dengan gaya _sketchy_, seperti sketsa tangan, di Canvas maupun SVG. Menyediakan primitif garis, kurva, busur, poligon, lingkaran, elips, dan path SVG — semuanya digambar dengan goresan yang sengaja tidak rapi.

- Repo resmi: https://github.com/rough-stuff/rough
- Situs + demo: https://roughjs.com
- Docs/API lengkap: https://github.com/pshihn/rough/wiki
- Status repo (diverifikasi 2026-11-28): publik, dibuat 2016-12-13, ~21.508 stars, 686 forks, 469 commit, 15 releases. Matang, stabil, dan terawat sejak 2016.

Dipakai luas sebagai fondasi gaya visual "whiteboard/sketsa" — antara lain oleh Excalidraw dan diagrams.net (tercantum sebagai sponsor di README).

## Lisensi

**MIT** (Copyright (c) 2019 Preet Shihn). Gratis untuk komersial. Terverifikasi dari file `LICENSE` dan halaman repo GitHub, 2026-11-28.

## Kebutuhan

- Browser apa pun (Canvas atau SVG). Tanpa dependensi runtime.
- JavaScript/TypeScript; tersedia bundle CommonJS, ESM, dan IIFE untuk browser langsung.
- Tidak butuh GPU, API key, akun, atau secret apa pun.
- Berjalan di halaman preview HTML — cocok untuk workflow HyperFrames/GSAP di VM ini.

## Cara install & pakai

```bash
npm install --save roughjs
```

Atau langsung di browser tanpa build (unpkg):

```html
<script src="https://unpkg.com/roughjs@latest/bundled/rough.js"></script>
```

Format bundle di paket npm: CommonJS `roughjs/bundled/rough.cjs.js`, ESM `roughjs/bundled/rough.esm.js`, browser IIFE `roughjs/bundled/rough.js`. Versi saat dicek: 4.6.6.

Pola kanonik (dari README resmi) — Canvas:

```js
const rc = rough.canvas(document.getElementById('canvas'));
rc.rectangle(10, 10, 200, 200); // x, y, width, height
rc.circle(80, 120, 50);         // centerX, centerY, diameter
rc.ellipse(300, 100, 150, 80);  // centerX, centerY, width, height
rc.line(80, 120, 300, 100);     // x1, y1, x2, y2
```

SVG:

```js
const rc = rough.svg(svg);
let node = rc.rectangle(10, 10, 200, 200);
svg.appendChild(node);
```

### Isian (fill) dan gaya sketsa

```js
// Isian hachure (default): arsiran garis miring
rc.circle(50, 50, 80, { fill: 'red' });
rc.circle(50, 150, 80, { fill: 'rgb(10,150,10)', fillWeight: 3 }); // arsiran lebih tebal
rc.rectangle(220, 15, 80, 80, { fill: 'red', hachureAngle: 60, hachureGap: 8 });
rc.rectangle(120, 105, 80, 80, { fill: 'rgba(255,0,200,0.2)', fillStyle: 'solid' });

// Gaya fill: hachure (default), solid, zigzag, cross-hatch, dots, dashed, zigzag-line

// Seberapa "kasar" goresannya
rc.rectangle(15, 15, 80, 80, { roughness: 0.5, fill: 'red' });   // rapi
rc.rectangle(120, 15, 80, 80, { roughness: 2.8, fill: 'blue' }); // sangat kasar
rc.rectangle(220, 15, 80, 80, { bowing: 6, stroke: 'green', strokeWidth: 3 });

// Path SVG juga bisa
rc.path('M80 80 A 45 45, 0, 0, 0, 125 125 L 125 80 Z', { fill: 'green' });
```

### Alur kerja yang benar untuk proyek video

1. Gambar aset (ikon, diagram, panah, bingkai) dengan Rough.js di halaman preview — SVG lebih enak karena node-nya bisa dianimasikan per elemen dengan GSAP.
2. Untuk animasi "digambar tangan": animasikan `stroke-dashoffset` pada path SVG hasil Rough.js, atau gambar ulang bertahap dengan `seed` yang sama supaya goresannya konsisten antar frame.
3. Karena Rough.js **tidak punya timeline/animasi**, gerakannya tetap urusan GSAP / HyperFrames — Rough.js hanya menggambar bentuknya.
4. Tetapkan `seed` yang sama untuk bentuk yang harus terlihat identik di tiap frame; tanpa seed tetap, tiap render bisa menghasilkan goresan yang sedikit berbeda (ini fitur, bukan bug — tapi berantakan untuk video kalau tidak dikontrol).

## Batasan — baca dulu

- **Bukan library animasi.** Tidak ada timeline, keyframe, atau tween. Semua gerak harus dari GSAP/kode sendiri.
- **Hasilnya acak per render** kecuali `seed` diisi — goresan yang sama digambar dua kali bisa berbeda. Untuk video, selalu set seed atau render sekali lalu pakai hasilnya sebagai aset statis.
- **Hanya gaya sketsa.** Tidak bisa gaya lain; kalau butuh garis presisi/rapi, pakai SVG biasa.
- **Bukan untuk teks.** Rough.js menggambar bentuk, bukan tipografi — teks sketsa harus dari font handwriting, bukan dari library ini.
- **Rilis terakhir sudah lama relatif stabil** (v4.6.6; repo matang tapi update jarang). Bukan masalah untuk pemakaian, tapi jangan harap fitur baru cepat.

## Kapan cocok / tidak cocok

**Cocok:**
- Diagram, papan tulis, dan ilustrasi gaya "sketchbook" untuk video explainer (mis. diagram subnetting, skema mesin, storyboard kasar).
- Elemen dekoratif tangan: panah, lingkaran penanda, coretan, bingkai — di atas scene HyperFrames/GSAP.
- Prototipe visual cepat: coret bentuk dulu, perhalus nanti.

**Tidak cocok:**
- Sebagai pengganti timeline animasi — tetap butuh GSAP/Remotion.
- Visual yang menuntut garis presisi, logo, atau tipografi.
- Render real-time berat dengan ribuan bentuk (setiap bentuk dihitung ulang dari seed acak).

## SOP keamanan

- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Kalau memuat dari CDN (unpkg), pin versinya (`roughjs@4.6.6`) jangan `@latest`, supaya build tidak berubah diam-diam.
