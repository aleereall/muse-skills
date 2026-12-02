# react-postprocessing

## Apa itu

Wrapper React untuk library **postprocessing** (pmndrs), khusus `@react-three/fiber`. Menambah efek layar (screen-space) **setelah** tiap frame 3D di-render: Bloom, Depth of Field, Noise, Vignette, dan lain-lain — "film look" untuk scene 3D.

- Repo resmi: https://github.com/pmndrs/react-postprocessing
- Docs: https://docs.pmnd.rs/react-postprocessing/introduction
- Status (diverifikasi 27 Nov 2026): dibuat 2020-05-07, **~1.782 star, 190 fork, 73 release, MIT**.
- Keunggulan teknis (dari README resmi): `EffectPass` otomatis mengorganisasi & me-merge efek sehingga tidak ada penalti performa pass-chaining tradisional; tiap efek bisa memilih blend function sendiri; gamma correction out-of-the-box; WebGL2 MSAA sebagai default (hasil tajam tanpa tepi bergerigi).

## Cara install & pakai

1. Install (di proyek yang sudah punya React Three Fiber + three.js):
   ```bash
   npm install @react-three/postprocessing
   ```
2. Pola dasar (dari README resmi):
   ```jsx
   import { Bloom, DepthOfField, EffectComposer, Noise, Vignette } from '@react-three/postprocessing'
   import { Canvas } from '@react-three/fiber'

   function App() {
     return (
       <Canvas>
         {/* isi scene biasa ... */}
         <EffectComposer>
           <DepthOfField focusDistance={0} focalLength={0.02} bokehScale={2} height={480} />
           <Bloom luminanceThreshold={0} luminanceSmoothing={0.9} height={300} />
           <Noise opacity={0.02} />
           <Vignette eskil={false} offset={0.1} darkness={1.1} />
         </EffectComposer>
       </Canvas>
     )
   }
   ```
3. Aturan pakai:
   - Mulai dari **satu efek** (biasanya Bloom atau Vignette ringan), tambah satu per satu sambil melihat hasil — efek berlebihan (bloom terlalu kuat, DoF salah fokus) justru merusak keterbacaan, apalagi di video vertikal 9:16 yang ditonton di HP kecil.
   - Bloom bisa dibuat selektif hanya untuk material tertentu (lihat docs) — jangan biarkan seluruh scene bersinar.
   - Depth of Field: pastikan `focusDistance`/`focalLength` mengarah ke objek yang memang harus tajam di shot itu.
   - Matikan/lepaskan `EffectComposer` saat debugging scene — efek bisa menyembunyikan masalah geometri/lighting.
4. Batasan dari README sendiri: **"not (yet) meant for complex orchestration of effects"** — untuk rantai efek kompleks, library ini bukan alatnya; pakai library `postprocessing` langsung atau susun pass three.js manual.

## Butuh apa

- React + React Three Fiber + **three.js** (skill `three-js`) — skill ini tidak bisa dipakai tanpa ketiganya.
- WebGL2 untuk MSAA default; tiap efek = pass shader tambahan = biaya GPU. Di laptop tanpa GPU diskret, jaga jumlah efek tetap sedikit dan resolusi render sewajarnya.
- Tanpa API key, tanpa akun.
- Render video: seperti three.js pada umumnya — butuh Remotion (headless Chromium) + ffmpeg di luar skill ini; skill ini tidak menghasilkan MP4 sendiri.

## Lisensi & batas komersial

- **MIT** — bebas dipakai komersial.
- Tidak ada paid tier, tidak ada batas tim.

## SOP keamanan

- Tes di folder proyek kosong / proyek Remotion percobaan; pin versi `@react-three/postprocessing`, fiber, dan three.js yang saling cocok.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md.
- Sebelum render penuh: bandingkan frame dengan dan tanpa efek di beberapa titik waktu — pastikan efek tidak menutupi teks/objek penting dan tidak menimbulkan flicker antar frame.

## Kapan cocok / tidak cocok (proyek Muhammad)

- **Cocok:** sentuhan akhir untuk scene 3D di `claude-animated-shorts` (glow pada lampu/router, DoF untuk fokus ke satu objek, grain + vignette untuk nuansa film) — beberapa baris JSX mengubah render 3D polos jadi terlihat sinematik.
- **Tidak cocok:** video 2D SVG/GSAP (HyperFrames tidak memakai pipeline ini — efeknya harus dibuat dengan CSS/SVG filter), scene 3D yang belum matang (postprocessing hanya memoles; tanpa scene bagus ia hanya memoles kekosongan), dan saat waktu render sudah mepet.
- **Hubungan:** lapisan finishing di atas `three-js` (dan `react-three-rapier` bila ada fisika), di dalam `claude-animated-shorts` (Remotion + three.js + R3F). Tidak menyentuh HyperFrames, bang-motion, motion-video-kit, atau effectcraft. Untuk "Router = Tukang Bakso": hanya berguna bila episode itu punya shot 3D; untuk episode SVG murni, skill ini nol guna.
- **Tumpukan:** three.js → React Three Fiber → react-postprocessing. Mengadopsi skill ini tanpa `three-js` tidak mungkin.
