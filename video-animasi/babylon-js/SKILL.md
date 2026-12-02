# Babylon.js — Game & Rendering Engine 3D untuk Web

> **PANDUAN SAJA — tidak jalan di VM ini, butuh browser dengan WebGL/WebGPU (laptop) dan/atau headless Chrome untuk render frame. Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).**

## Apa itu

Babylon.js adalah **game engine dan rendering engine 3D lengkap** untuk web, ditulis TypeScript. Bukan sekadar library grafis: ia membawa "baterai" bawaan — fisika, audio, GUI 2D/3D, animasi, partikel, XR (VR/AR), dan Inspector/debugger — yang di three.js harus dipasang terpisah sebagai add-on. Dipakai untuk game web, visualisasi 3D, konfigurator produk, dan demo interaktif.

- Repo resmi: https://github.com/BabylonJS/Babylon.js
- Docs: https://doc.babylonjs.com — Playground (coba langsung di browser): https://playground.babylonjs.com — Sandbox (drag & drop file .babylon / glTF): https://sandbox.babylonjs.com — Situs: https://www.babylonjs.com
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2013-06-27, **~26.546 stars, 3.757 forks, 48.075 commit, 679 release, 920 tag. Aktif, tidak diarsipkan.** Commit terakhir 1 Des 2026; versi terbaru **9.38.0** (26 Nov 2026).

## Lisensi

**Apache License 2.0.** Gratis untuk komersial, tanpa batas ukuran tim, tanpa biaya per render. Kewajiban utamanya: sertakan salinan lisensi + pemberitahuan hak cipta saat mendistribusikan ulang kode (mis. di file NOTICE/lisensi proyek). Engine-nya sendiri tidak punya paket berbayar — yang berbayar hanya layanan/dukungan di sekitarnya, bukan kode engine.

## Kebutuhan

- Browser dengan WebGL2 (atau WebGPU untuk fitur terbaru). Scene berat butuh GPU diskret/terintegrasi yang memadai; di laptop tanpa GPU bisa lambat.
- Node.js + npm untuk install (pengembangan repo-nya sendiri butuh Node 22.22.2+ atau 24.16.0+, tapi itu syarat kontributor — runtime library tidak seketat itu).
- Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

```bash
npm install babylonjs --save
# atau paket ES6 (tree-shaking, cara yang disarankan untuk proyek baru):
npm install @babylonjs/core @babylonjs/loaders @babylonjs/materials
```

Pola kanonik (dari README resmi — buat scene, kamera, cahaya, bola, tanah):

```js
import * as BABYLON from 'babylonjs';

// 1. Ambil elemen canvas
var canvas = document.getElementById('renderCanvas');

// 2. Muat engine 3D
var engine = new BABYLON.Engine(canvas, true, { preserveDrawingBuffer: true, stencil: true });

// 3. Buat scene
var createScene = function () {
    var scene = new BABYLON.Scene(engine);

    // Kamera bebas, posisi (0, 5, -10), menatap titik origin
    var camera = new BABYLON.FreeCamera('camera1', new BABYLON.Vector3(0, 5, -10), scene);
    camera.setTarget(BABYLON.Vector3.Zero());
    camera.attachControl(canvas, false);

    // Cahaya hemisfer (dari atas)
    var light = new BABYLON.HemisphericLight('light1', new BABYLON.Vector3(0, 1, 0), scene);

    // Bola bawaan (MeshBuilder)
    var sphere = BABYLON.MeshBuilder.CreateSphere('sphere1',
        { segments: 16, diameter: 2, sideOrientation: BABYLON.Mesh.FRONTSIDE }, scene);
    sphere.position.y = 1;

    // Tanah bawaan
    var ground = BABYLON.MeshBuilder.CreateGround('ground1',
        { width: 6, height: 6, subdivisions: 2, updatable: false }, scene);

    return scene;
};

var scene = createScene();

// 4. Render loop
engine.runRenderLoop(function () {
    scene.render();
});

window.addEventListener('resize', function () {
    engine.resize();
});
```

### CDN (belajar / eksperimen kecil saja — BUKAN untuk produksi)

```html
<script src="https://cdn.babylonjs.com/babylon.js"></script>
```

README resmi memperingatkan: CDN hanya untuk belajar/eksperimen kecil. Untuk aplikasi yang dibagikan ke publik, sajikan paket dari CDN sendiri.

### Paket tambahan (install sesuai kebutuhan)

- `@babylonjs/loaders` — muat glTF, .babylon, OBJ, STL.
- `@babylonjs/materials` — material lanjutan (sky, water, lava, dll).
- `@babylonjs/gui` — antarmuka 2D/3D di dalam scene.
- `@babylonjs/inspector` — debugger visual (Inspector).
- `@babylonjs/post-processes` — efek pasca-render.
- Ekspor dari DCC: exporter resmi untuk 3DS Max, Maya, dan **Blender** (`.babylon`).

## Fitur yang dibawa bawaan

- **Renderer:** WebGL2 + WebGPU (termasuk WebGPU XR), PBR/OpenPBR, bayangan, HDR.
- **MeshBuilder:** bola, kotak, tanah, torus, tabung, dll — siap pakai tanpa tulis geometri manual.
- **Animasi:** sistem animasi + Animation Curve Editor (Inspector Lite), skeleton/rig, morph target.
- **Fisika:** plugin Havok/cannon/Ammo (fisika bukan bawaan inti, tapi didukung resmi).
- **Audio:** WebAudio spatial 3D.
- **XR:** WebXR (VR/AR) bawaan, termasuk hand tracking.
- **Partikel & efek:** particle system, sprite, lens flare, glow layer, post-process.
- **Alat:** Playground (contoh interaktif), Sandbox (uji glTF drag & drop), CYOS (shader GLSL), Node Material Editor, GUI Editor.

## Babylon.js vs three.js (skill `three-js` yang sudah ada)

**Bukan duplikat — ini engine ALTERNATIF, bukan turunan three.js.** Perbedaan yang menentukan pilihan:

| | Babylon.js | three.js |
|---|---|---|
| Sifat | Game engine lengkap, "baterai bawaan" | Library grafis general-purpose, minimal |
| Fisika / audio / GUI / XR | Bawaan / didukung resmi | Add-on terpisah |
| Gaya API | Berorientasi objek, API lengkap dan eksplisit | Lebih rendah-level, fleksibel, ekosistem add-on besar |
| Cocok untuk | Game web, demo 3D interaktif, konfigurator, XR | Scene 3D kustom, fondasi untuk R3F / Remotion / HyperFrames |

Pilih Babylon.js kalau mau engine yang langsung jadi (game, XR, demo interaktif tanpa merangkai add-on). Pilih three.js kalau mau fondasi ringan, ekosistem React (R3F), atau integrasi ke jalur video Remotion/HyperFrames yang sudah dipakai di workspace ini.

## Peringatan determinisme (PENTING untuk video)

**Tidak deterministik secara default.** Contoh README memakai `engine.runRenderLoop` (jam dinding / requestAnimationFrame) — dua render normalnya menghasilkan frame yang berbeda. Untuk video (HyperFrames/Remotion) ini fatal kalau tidak ditangani.

SOP sebelum dipakai di video:

1. Jangan pakai `runRenderLoop` dengan jam dinding — majukan scene dengan delta tetap `1/fps` per frame.
2. Seed `Math.random` (ganti dengan PRNG ber-seed tetap) sebelum scene dibuat.
3. Tangkap frame dengan `preserveDrawingBuffer: true` (sudah ada di contoh resmi di atas) lalu `scene.render()` per frame.
4. **Uji determinisme dulu:** render dua kali scene yang sama, bandingkan frame demi frame (hash piksel). Kalau berbeda, jangan pakai untuk video — pakai hanya untuk preview interaktif.
5. Catatan: solusi seed + fixed clock ini **tidak dinyatakan di README resmi** — perlakukan sebagai risiko yang harus dibuktikan dengan test, bukan janji engine.

## Kapan cocok / tidak cocok

**Cocok:**
- Game web / demo 3D interaktif di browser (laptop) — inilah habitat aslinya.
- Satu shot 3D di video: model berputar, kamera melayang, objek jatuh — asal lolos uji determinisme di atas.
- Proyek Roblox/Blender: ekspor model `.babylon` atau glTF dari Blender, tampilkan di web.

**Tidak cocok:**
- Video 2D SVG/DOM murni (HyperFrames + GSAP) — menambah engine 3D hanya menambah beban GPU dan risiko determinisme tanpa nilai cerita.
- Diagram, explainer presisi, atau proyek yang menuntut determinisme frame tanpa kerja seeding/fixed-clock.
- Render di VM ini — tidak ada GPU dan tidak ada Chrome.
- Bukan editor video / NLE, bukan generator video AI.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Jangan unduh model/scene dari sumber tak dikenal tanpa memeriksa isinya; glTF/.babylon bisa membawa script/ekstensi.
