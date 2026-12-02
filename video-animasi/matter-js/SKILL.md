# matter-js — Fisika 2D (Jatuh, Mantul, Tabrakan)

## Apa itu

Matter.js adalah **physics engine 2D rigid-body untuk web**: benda jatuh karena gravitasi, bertabrakan, memantul, menumpuk, diikat constraint (rantai, jembatan, pendulum), dan bisa di-drag dengan mouse.

- Repo resmi: https://github.com/liabru/matter-js
- Demo & docs: https://brm.io/matter-js/ — Wiki: https://github.com/liabru/matter-js/wiki
- Status (diverifikasi 2026-11-27): MIT, ~18.700 stars, versi 0.20.0, dibuat 2014 oleh Liam Brummitt. Repo aktif tapi rilis jarang (0.20.0 sudah lama menjadi versi stabil).

## Lisensi

**MIT** — gratis termasuk komersial, tanpa batas tim, tanpa paid tier.

## Kebutuhan

- JavaScript saja (browser atau Node). **Tanpa GPU**, tanpa API key/akun/secret. Ringan — murni CPU.
- Bukan renderer video — untuk MP4 butuh dibungkus HyperFrames / Remotion / headless Chrome + FFmpeg.
- Hanya rigid-body 2D: tidak ada soft-body, cloth, atau fluida.

## Cara install

```bash
npm install matter-js
```

atau sertakan build dari https://github.com/liabru/matter-js/tags langsung di halaman HTML.

## Pola kanonik

```js
import Matter from 'matter-js';
const { Engine, Bodies, Body, Composite, Constraint, Events } = Matter;

const engine = Engine.create();
engine.gravity.y = 1; // gravitasi ke bawah

// Dunia: lantai + bola + kotak
const ground = Bodies.rectangle(540, 1900, 1080, 40, { isStatic: true });
const ball = Bodies.circle(540, 200, 40, { restitution: 0.9 }); // restitution = memantul
const box = Bodies.rectangle(400, 100, 80, 80, { friction: 0.1 });
Composite.add(engine.world, [ground, ball, box]);

// Rantai: dua benda diikat constraint
const chain = Constraint.create({ bodyA: ball, bodyB: box, stiffness: 0.05, length: 150 });
Composite.add(engine.world, chain);

// Event tabrakan (mis. bunyi "plok" / trigger animasi lain)
Events.on(engine, 'collisionStart', (e) => {
  e.pairs.forEach((pair) => console.log('tabrakan:', pair.bodyA.label, pair.bodyB.label));
});
```

## Determinisme untuk render frame-by-frame — KEUNGGULAN UTAMA

Matter.js bisa di-step dengan **timestep tetap**, dan inilah yang membuatnya cocok untuk video:

```js
// JANGAN pakai Runner (jalan dengan jam dinding). Step manual:
const DT = 1000 / 60; // 16.666 ms per frame, TETAP
for (let frame = 0; frame < totalFrames; frame++) {
  Engine.update(engine, DT); // majukan fisika tepat 1 frame
  gambarScene(engine.world); // gambar ulang posisi benda ke SVG/canvas
  screenshotFrame(frame);    // capture HyperFrames
}
```

Dengan timestep tetap + kondisi awal yang sama, hasil simulasi **reproducible** — frame ke-N selalu sama. (Catatan: jangan ubah `engine.timing.timeScale` di tengah render, dan jangan campur `Runner.run` dengan step manual.)

## Menggambar hasil simulasi

Matter.js punya `Render` bawaan (canvas debug) — **jangan pakai untuk video final**, tampilannya debug. Gambar sendiri:

- Canvas 2D: loop `Composite.allBodies(engine.world)`, gambar tiap body dari `body.position` + `body.angle` + `body.vertices`.
- SVG: update atribut `transform="translate(x y) rotate(angle)"` tiap frame — cocok dengan gaya SVG "Router = Tukang Bakso".
- Atau render di atas canvas PixiJS (`pixijs`) bila butuh sprite bertekstur.

## Cocok / tidak cocok untuk proyek video user

Cocok:

- Satu shot fisika 2D sebagai "bukti" visual di Shorts edukasi: bola bakso jatuh menumpuk, domino runtuh, menara kotak roboh, jembatan rantai, pendulum, Galton board.
- Jauh lebih ringan dan 2D-native dibanding `react-three-rapier` (3D, WASM, React) — untuk fisika 2D, ini pilihan pertama.
- Scene HyperFrames canvas/SVG yang butuh gerakan yang benar-benar fisik, bukan easing tulisan tangan.

Tidak cocok:

- Gerakan yang harus 100% terkoreografi (keyframe GSAP lebih terkontrol — fisika itu simulasi, hasilnya "apa adanya").
- Soft-body/cloth/fluida, atau fisika 3D (pakai `react-three-rapier`).
- Shorts yang tidak butuh fisika sama sekali — jangan tambah engine hanya karena ada.
- Animasi karakter/naratif — fisika tidak menggantikan acting.

## Hubungan dengan pipeline

- HyperFrames: jalur utama — engine di-step manual 1/60 dtk per frame, digambar ke SVG/canvas, di-capture HyperFrames ke MP4 1080x1920.
- `react-three-rapier` adalah sepupu 3D-nya (di dalam Remotion/three.js). Pilih matter-js bila scenenya 2D; pilih rapier bila butuh 3D.
- `pixijs`: pasangan render — matter-js menghitung posisi, PixiJS menggambar sprite-nya bila butuh performa/tekstur.
