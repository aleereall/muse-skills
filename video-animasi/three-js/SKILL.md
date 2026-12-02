# three-js

## Apa itu

three.js adalah **library JavaScript 3D general-purpose** — fondasi de-facto 3D di web. Membuat scene, kamera, geometri, dan material, lalu me-render dengan WebGL/WebGPU (renderer SVG & CSS3D tersedia sebagai add-on).

- Repo resmi: https://github.com/mrdoob/three.js (juga https://threejs.org — contoh, docs, manual)
- Status (diverifikasi 27 Nov 2026, angka diperbarui 28 Nov 2026): dibuat 2010, **~119.597 star, ~37.058 fork, 179 release, MIT** — library paling matang di kelompok ini. Versi npm terbaru **0.187.0** (28 Nov 2026); contoh importmap di bawah mem-pin 0.180.0 dengan sengaja — pin itu tetap valid, tapi jangan dikira 0.180.0 adalah versi terbaru.
- Bukan skill, bukan workflow video, bukan renderer MP4 — library fondasi. MP4 hanya terjadi bila dibungkus Remotion / HyperFrames / Playwright + ffmpeg di luar three.js.

## Cara install & pakai

1. Install lewat npm (di proyek Node/React/Remotion):
   ```bash
   npm install three
   npm install --save-dev @types/three   # bila pakai TypeScript
   ```
   Atau CDN untuk halaman HTML biasa:
   ```html
   <script type="importmap">
     { "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.module.js" } }
   </script>
   ```
   Pin versinya — jangan pakai `latest` tanpa mencatat nomornya.
2. Pola minimal (dari README resmi):
   ```js
   import * as THREE from 'three';
   const camera = new THREE.PerspectiveCamera(70, width / height, 0.01, 10);
   camera.position.z = 1;
   const scene = new THREE.Scene();
   const mesh = new THREE.Mesh(
     new THREE.BoxGeometry(0.2, 0.2, 0.2),
     new THREE.MeshNormalMaterial()
   );
   scene.add(mesh);
   const renderer = new THREE.WebGLRenderer({ antialias: true });
   renderer.setSize(width, height);
   renderer.setAnimationLoop(animate);
   document.body.appendChild(renderer.domElement);
   function animate(time) {
     mesh.rotation.x = time / 2000;
     mesh.rotation.y = time / 1000;
     renderer.render(scene, camera);
   }
   ```
3. **Camera move** = animasikan posisi/rotasi kamera (atau target orbit) per frame — mis. dolly-in dengan `camera.position.z` berkurang linear, atau `OrbitControls` dari add-on untuk preview interaktif (jangan pakai kontrol interaktif saat render video).
4. **Untuk video (aturan determinisme):** jangan pakai wall-clock (`time` dari `setAnimationLoop`) saat render frame-by-frame. Semua gerakan harus fungsi eksplisit dari nomor frame `f` — mis. `mesh.rotation.y = f * (Math.PI * 2 / 180)` untuk 2° per frame di 30 fps. Di Remotion: baca `useCurrentFrame()` lalu hitung pose dari frame itu. Tanpa ini, render paralel menghasilkan flicker/desync.
5. Muat model dari Blender: ekspor `.glb` dari Blender → `GLTFLoader` dari `three/addons/`.
6. Jangan clone repo penuh bila tidak perlu — clone lengkap + histori ≈ 2 GB; pakai `git clone --depth=1` bila memang butuh repo.

## Butuh apa

- JavaScript (ES module), browser dengan WebGL/WebGPU + GPU untuk preview. Scene ringan jalan di GPU terintegrasi; scene berat butuh GPU diskret.
- Tanpa Node/Blender/ffmpeg untuk jalan sebagai halaman web; tapi **render ke MP4 butuh** Remotion/HyperFrames (headless Chromium) + ffmpeg di luar three.js.
- Tanpa API key, tanpa akun.
- VM ini tanpa Chrome/GPU: kode three.js bisa ditulis dan diuji logikanya di sini (Node), tapi preview visual & render frame harus di laptop atau lewat Remotion di mesin yang punya Chromium.

## Lisensi & batas komersial

- **MIT** — bebas dipakai komersial, termasuk produk berbayar; cukup sertakan notice lisensi.
- Tidak ada paid tier, tidak ada batas tim.

## SOP keamanan

- Tes di folder proyek kosong; pin versi three.js di `package.json` / importmap.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md.
- Model/teksur dari internet: cek lisensinya sebelum dipakai komersial; jangan hotlink aset pihak ketiga di video final — simpan salinan lokal.
- Sebelum render penuh: render 1 frame di beberapa titik waktu, cek kamera tidak menembus objek dan objek tetap dalam frame 9:16/16:9.

## Kapan cocok / tidak cocok (proyek Muhammad)

- **Cocok:** scene 3D prosedural di dalam Remotion (produk berputar, kamera dolly/push-in, visualisasi data 3D, latar 3D untuk Shorts/YouTube), dan semua yang butuh kontrol kamera presisi. Sudah dipakai di workflow kami: `claude-animated-shorts` memakai Remotion + three.js.
- **Tidak cocok:** animasi 2D SVG/GSAP murni (HyperFrames lebih cepat & ringan), video naratif karakter, atau saat tidak ada yang bisa me-review hasil 3D-nya.
- **Hubungan:** fondasi, bukan alternatif. HyperFrames = jalur 2D (HTML+GSAP); three.js = jalur 3D di dalam `claude-animated-shorts` (Remotion). Skill `react-three-rapier` (fisika) dan `react-postprocessing` (efek film) **keduanya dibangun di atas three.js** — tanpa three.js, keduanya tidak bisa dipakai. Untuk "Router = Tukang Bakso", three.js hanya relevan bila ada shot 3D (mis. router berputar / kamera masuk ke gerobak) — bukan untuk keseluruhan episode 10 detik yang berbasis SVG + VO.
