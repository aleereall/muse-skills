# three.quarks — Particle System / VFX untuk three.js

> **PANDUAN SAJA — tidak jalan di VM ini, butuh browser dengan WebGL/GPU (laptop) dan/atau headless Chrome untuk render frame. Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).**

## Apa itu

Library partikel real-time dan VFX untuk three.js, ditulis TypeScript. Dipakai untuk percikan (sparks), asap, api, ledakan, debu, efek magis, dan **trail/ribbon** di belakang objek bergerak. Bukan mesin video dan bukan editor video — ia hanya menghasilkan partikel di dalam scene three.js; MP4-nya tetap harus ditangkap frame-per-frame lewat HyperFrames / headless Chrome / Remotion.

- Repo resmi: https://github.com/Alchemist0823/three.quarks
- Docs & demo: https://quarks.art — Visual editor: https://quarks.art (three.quarks-editor)
- Status repo (diverifikasi 2026-11-27): publik, dibuat 2019-06-16, ~1.319 stars, 92 forks, 378 commit, 0 release, 2 tags. Komunitas kecil.

## Lisensi

**MIT.** Gratis untuk komersial, tanpa batas ukuran tim. (Terverifikasi dari halaman repo GitHub, 2026-11-27.)

## Kebutuhan

- three.js + browser dengan WebGL (atau WebGPU via `three.quarks/webgpu`).
- GPU: partikel berat butuh GPU diskret/terintegrasi yang memadai; di laptop tanpa GPU bisa lambat.
- Node.js + npm untuk install. Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

```bash
npm install three.quarks
# React Three Fiber:
npm install quarks.r3f three.quarks
```

Pola kanonik (vanilla, dari README resmi):

```js
import * as THREE from 'three';
import {
  BatchedRenderer, ParticleSystem, ConstantValue, IntervalValue,
  ConstantColor, PointEmitter, RenderMode
} from 'three.quarks';

// 1. Batch renderer — satu manajer untuk semua sistem partikel (minim draw call)
const batchRenderer = new BatchedRenderer();
scene.add(batchRenderer);

// 2. Definisikan sistem partikel
const particles = new ParticleSystem({
  duration: 2,
  looping: true,
  startLife: new IntervalValue(1, 2),
  startSpeed: new ConstantValue(5),
  startSize: new IntervalValue(0.1, 0.3),
  startColor: new ConstantColor(new THREE.Vector4(1, 1, 1, 1)),
  maxParticle: 100,
  emissionOverTime: new ConstantValue(20),
  shape: new PointEmitter(),
  material: new THREE.MeshBasicMaterial({ map: yourTexture, transparent: true }),
  renderMode: RenderMode.BillBoard
});

// 3. Daftarkan
scene.add(particles.emitter);
batchRenderer.addSystem(particles);

// 4. Update di animation loop
function animate() {
  const delta = clock.getDelta();
  batchRenderer.update(delta);
  renderer.render(scene, camera);
  requestAnimationFrame(animate);
}
```

### Jalur tanpa kode: visual editor + JSON

1. Desain efek di three.quarks-editor (quarks.art), ekspor sebagai JSON.
2. Muat di runtime dengan `QuarksLoader`:

```js
import { QuarksLoader, QuarksUtil, BatchedRenderer } from 'three.quarks';
const loader = new QuarksLoader();
loader.load('effects/explosion.json', (effect) => {
  QuarksUtil.addToBatchRenderer(effect, batchRenderer);
  scene.add(effect);
});
```

### Emitter & behavior yang tersedia

- **Emitter shapes:** Point, Sphere, Hemisphere, Cone, Circle, Mesh Surface, Grid.
- **Behaviors:** Color/Size/Rotation over lifetime, force fields, orbital motion, texture animation, sub-emitter, plugin custom.
- **Render mode:** Billboard, Stretched Billboard, Mesh, Trail (ribbon di belakang partikel/objek).
- **Material:** MeshBasicMaterial, MeshStandardMaterial (PBR), blending, texture atlas.
- Kompatibel impor Unity Shuriken. Varian WebGPU: `three.quarks/webgpu`.

## Peringatan determinisme (PENTING untuk video)

**Tidak deterministik secara default.** Quick-start README memakai `clock.getDelta()` (jam dinding), dan library memakai `Math.random` di dalam — dua render normalnya menghasilkan frame yang berbeda. Untuk video (HyperFrames/Remotion) ini fatal kalau tidak ditangani.

SOP sebelum dipakai di video:

1. Seed `Math.random` (ganti dengan PRNG ber-seed tetap) sebelum scene dibuat.
2. Ganti jam dinding dengan clock tetap: majukan partikel dengan delta tetap `1/fps` per frame (mis. `batchRenderer.update(1/30)`), bukan `clock.getDelta()`.
3. **Uji determinisme dulu:** render dua kali scene yang sama, bandingkan frame demi frame (hash piksel). Kalau berbeda, jangan pakai untuk video — pakai hanya untuk preview interaktif.
4. Catatan: solusi seed + fixed clock ini **tidak dinyatakan di README resmi** — perlakukan sebagai risiko yang harus dibuktikan dengan test, bukan janji library.

## Kapan cocok / tidak cocok

**Cocok:**
- Satu shot 3D di dalam claude-animated-shorts (Remotion + three.js): percikan, jejak cahaya, ledakan, debu — sebagai lapisan VFX di atas scene three.js, idealnya lewat `quarks.r3f` atau JSON dari editor.
- Game / demo interaktif web yang butuh partikel.

**Tidak cocok:**
- Video 2D SVG/DOM murni (HyperFrames + GSAP) — tidak ada three.js di sana; menambah three.quarks hanya menambah beban GPU dan risiko determinisme tanpa nilai cerita.
- Diagram, explainer presisi, atau proyek yang menuntut determinisme frame tanpa kerja seeding/fixed-clock.
- Shorts "Router = Tukang Bakso": tidak perlu — tidak ada kebutuhan partikel 3D. Opsi garnish saja kalau suatu saat ada shot "paket data beterbangan / percikan", dan itu pun harus lolos uji determinisme dulu.
- Bukan simulasi fluida/asap volumetrik nyata, bukan physics collision.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Efek JSON dari editor adalah file lokal biasa; jangan unduh efek dari sumber tak dikenal tanpa memeriksa isinya (JSON hanya data, tapi tetap periksa sebelum dipakai).
