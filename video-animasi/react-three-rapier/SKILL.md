# react-three-rapier

## Apa itu

Wrapper React untuk **Rapier**, physics engine berbasis WASM — dirancang untuk masuk mulus ke pipeline React Three Fiber (R3F). Bukan engine fisika sendiri; ia membungkus Rapier (https://rapier.rs/docs/user_guides/javascript).

- Repo resmi: https://github.com/pmndrs/react-three-rapier
- Status (diverifikasi 27 Nov 2026): dibuat 2022-04-30, **~1.776 star, 132 fork, 91 release, MIT**.
- Yang didapat: benda jatuh, tabrakan, tumpukan, joint (fixed/spherical/revolute/prismatic/rope/spring), sensor, dan event tabrakan — gerakan yang benar-benar fisik, tidak bisa ditiru meyakinkan dengan easing GSAP tulisan tangan.
- Contoh kanonik: domino jatuh, menara Jenga runtuh, bola Galton membentuk kurva lonceng, 1.000 instance identik lewat `<InstancedRigidBodies>`.

## Cara install & pakai

1. **Perhatikan versi — ini kritis, salah pasang = instalasi gagal:**
   - React 19 + `@react-three/fiber` v9 → `@react-three/rapier` **v2**
   - React 18 + `@react-three/fiber` v8 → `@react-three/rapier` **v1**
   ```bash
   npm install @react-three/rapier   # cek versi yang terinstall cocok dengan React/fiber di package.json
   ```
2. Pola dasar (dari README resmi):
   ```jsx
   import { Canvas } from "@react-three/fiber";
   import { Physics, RigidBody, CuboidCollider } from "@react-three/rapier";

   <Canvas>
     <Suspense>
       <Physics debug> {/* hapus `debug` sebelum render final */}
         <RigidBody colliders="hull" restitution={2}>
           <Torus />
         </RigidBody>
         <CuboidCollider position={[0, -2, 0]} args={[20, 0.5, 20]} />
       </Physics>
     </Suspense>
   </Canvas>
   ```
   `<Physics>` wajib di dalam `<Suspense>` (Rapier di-init malas via WASM). Collider otomatis: `cuboid` / `ball` / `trimesh` / `hull`, atau `colliders={false}` + collider manual.
3. **Manual stepping — wajib untuk video deterministik (Remotion):** default-nya simulasi mengikuti render loop realtime; kalau lupa ini, hasil render Remotion **tidak deterministik** (tiap render bisa beda).
   ```jsx
   const { step } = useRapier();
   // di dalam loop render frame-by-frame Remotion: majukan fisika tepat 1/60 detik per frame
   step(1 / 60);
   ```
   Kombinasikan dengan `updateLoop="independent"` + `frameloop="demand"` bila memakai R3F di Remotion. Snapshot dunia tersedia via `world.takeSnapshot()` (restore hanya aman bila urutan pembuatan objek identik).
4. Debug dulu dengan `<Physics debug>` untuk melihat collider — matikan sebelum render final.
5. Catatan: README **tidak menjanjikan determinisme/reproducibility** (tidak ada klaim seed tetap). Uji dengan render ganda dan bandingkan frame sebelum mengandalkan satu shot fisika untuk video final.

## Butuh apa

- React + React Three Fiber + **three.js** (skill `three-js`) — skill ini tidak bisa dipakai tanpa ketiganya. React Three Fiber sendiri tidak tercakup di kelompok ini; pastikan sudah terinstall di proyek Remotion.
- Tanpa GPU khusus di luar kebutuhan WebGL three.js; tanpa API key, tanpa akun.
- Biaya WASM & kompleksitas: tambah dependensi besar, debugging fisika butuh iterasi visual.

## Lisensi & batas komersial

- **MIT** (repo ini maupun Rapier) — bebas dipakai komersial.
- Tidak ada paid tier, tidak ada batas tim.

## SOP keamanan

- Tes di folder proyek kosong / proyek Remotion percobaan; pin versi React, fiber, dan rapier yang saling cocok.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md.
- Sebelum render penuh: render 2× dari frame awal yang sama, bandingkan — bila hasilnya berbeda, jangan pakai shot itu untuk video final tanpa investigasi (kemungkinan stepping belum manual).
- Hanya rigid-body (+ joint/sensor): tidak ada soft-body, cloth, atau fluida di API yang didokumentasikan README — jangan janjikan efek itu ke user.

## Kapan cocok / tidak cocok (proyek Muhammad)

- **Cocok:** explainer sains/matematika/fisika di dalam scene three.js/Remotion (domino, Galton board, tumpukan jatuh, rantai, pegas); satu shot fisika sebagai "bukti" visual di video YouTube 16:9.
- **Tidak cocok:** animasi 2D SVG (HyperFrames/GSAP), gerakan yang harus 100% ter-koreografi (keyframe GSAP lebih terkontrol), Shorts 10 detik yang tidak butuh fisika sama sekali, dan video tanpa setup R3F + manual stepping yang benar.
- **Hubungan:** plugin opsional di atas `three-js`, di dalam `claude-animated-shorts` (Remotion + three.js + R3F). Tidak berhubungan dengan HyperFrames/bang-motion (GSAP) atau effectcraft (JSON spec). Untuk "Router = Tukang Bakso": hampir tidak relevan, kecuali ada satu gagasan shot fisika (mis. bola bakso jatuh menumpuk / domino) — dan itu pun butuh setup R3F + manual stepping yang benar.
- **Tumpukan:** three.js → React Three Fiber → react-three-rapier. Mengadopsi skill ini tanpa `three-js` tidak mungkin.
