# React Three Fiber — React Renderer untuk three.js

> **PANDUAN SAJA — tidak jalan di VM ini, butuh browser dengan WebGL/GPU (laptop) dan/atau headless Chrome untuk render frame. Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).**

## Apa itu

React Three Fiber (R3F, paket `@react-three/fiber`) adalah **React renderer untuk three.js** — ia membuat scene 3D bisa ditulis sebagai komponen React (JSX), lengkap dengan state, event, dan hooks. Bukan engine 3D baru dan bukan pengganti three.js: di balik `<mesh />` ada `new THREE.Mesh()` biasa. Yang ia ganti hanyalah cara menulisnya — dari imperatif menjadi deklaratif.

- Repo resmi: https://github.com/pmndrs/react-three-fiber
- Docs: https://docs.pmnd.rs — Contoh & tutorial: https://docs.pmnd.rs/react-three-fiber
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2019-02-25, **~34.047 stars, 2.156 forks, 2.927 commit, 140 release, 503 tag. Aktif, tidak diarsipkan.** Commit terakhir 14 Okt 2026; versi stabil **v9** (v10 masih alpha, docs prerelease di `/next`).

## Lisensi

**MIT.** Gratis untuk komersial, tanpa batas ukuran tim. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Hubungan dengan skill `three-js` (SUDAH ADA) — baca ini dulu

- **R3F bukan duplikat three.js, melainkan lapisan React DI ATAS three.js.** Skill `three-js` berisi fondasi: scene, kamera, geometri, material, renderer. Skill ini HANYA berisi cara mengekspresikan fondasi itu dalam JSX + hooks React.
- **Jangan ulangi isi `three-js` di sini** — kalau mau tahu apa itu `MeshStandardMaterial` atau `PerspectiveCamera`, baca skill `three-js`. Di sini yang dibahas: `<Canvas>`, `useFrame`, event pointer, dan pola komponen.
- **Syarat belajar (dari README resmi):** kuasai React (terutama hooks) DAN three.js dulu sebelum memakai R3F. Tanpa keduanya, R3F hanya menambah kebingungan.
- **Klaim README yang perlu diluruskan:** "tidak ada overhead" dan "tidak ada batasan" — benar untuk scene interaktif biasa, tapi untuk video ada batasan nyata: render loop memakai jam dinding dan `Math.random` (lihat "Peringatan determinisme" di bawah). Jangan anggap klaim itu berlaku untuk jalur video.
- **Perangkap versi (PENTING):** R3F harus dipasangkan dengan versi mayor React yang sama, seperti react-dom. **`@react-three/fiber@8` ↔ React 18, `@react-three/fiber@9` ↔ React 19.** Salah pasang = error instalasi/runtime. Proyek Remotion lama (React 18) pakai v8; proyek React 19 pakai v9.

## Kebutuhan

- React 18 (v8) atau React 19 (v9) + three.js.
- Browser dengan WebGL. Scene berat butuh GPU; di laptop tanpa GPU bisa lambat.
- Node.js + npm untuk install. Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

```bash
npm install three @types/three @react-three/fiber
# React 18 (mis. proyek Remotion lama) — paksa v8:
npm install three @types/three @react-three/fiber@8
```

Pola kanonik (dari README resmi — komponen Box yang bisa diklik/di-hover, ikut render loop):

```jsx
import { createRoot } from 'react-dom/client'
import React, { useRef, useState } from 'react'
import { Canvas, useFrame } from '@react-three/fiber'

function Box(props) {
  // Akses langsung ke objek THREE.Mesh
  const ref = useRef()

  // State React biasa: hover & klik
  const [hovered, hover] = useState(false)
  const [clicked, click] = useState(false)

  // Ikut render-loop: putar mesh tiap frame (delta = detik sejak frame lalu)
  useFrame((state, delta) => (ref.current.rotation.x += delta))

  // Elemen three.js ditulis sebagai JSX — semua export three tersedia
  return (
    <mesh
      {...props}
      ref={ref}
      scale={clicked ? 1.5 : 1}
      onClick={(event) => click(!clicked)}
      onPointerOver={(event) => hover(true)}
      onPointerOut={(event) => hover(false)}>
      <boxGeometry args={[1, 1, 1]} />
      <meshStandardMaterial color={hovered ? 'hotpink' : 'orange'} />
    </mesh>
  )
}

createRoot(document.getElementById('root')).render(
  <Canvas>
    <ambientLight intensity={Math.PI / 2} />
    <spotLight position={[10, 10, 10]} angle={0.15} penumbra={1} decay={0} intensity={Math.PI} />
    <pointLight position={[-10, -10, -10]} decay={0} intensity={Math.PI} />
    <Box position={[-1.2, 0, 0]} />
    <Box position={[1.2, 0, 0]} />
  </Canvas>,
)
```

Versi TypeScript (dari README resmi): tambah `@types/three`, lalu ketik props dengan `ThreeElements`:

```tsx
import { Canvas, useFrame, ThreeElements } from '@react-three/fiber'
import * as THREE from 'three'

function Box(props: ThreeElements['mesh']) {
  const ref = useRef<THREE.Mesh>(null!)
  useFrame((state, delta) => (ref.current.rotation.x += delta))
  return (
    <mesh {...props} ref={ref}>
      <boxGeometry args={[1, 1, 1]} />
      <meshStandardMaterial color="orange" />
    </mesh>
  )
}
```

### Konsep kunci (yang tidak ada di three.js vanilla)

- **`<Canvas>`** — membuat renderer + scene + kamera default, mengelola render loop. Props penting: `camera`, `dpr`, `frameloop` (`"always"` default, `"demand"` hanya render saat ada perubahan, `"never"` untuk kontrol manual — **ini yang dipakai untuk video**), `flat`, `gl`.
- **`useFrame((state, delta) => ...)`** — hook untuk kode yang jalan tiap frame (animasi, follow kamera). `delta` = detik sejak frame sebelumnya.
- **Event pointer** — `onClick`, `onPointerOver`, `onPointerOut` langsung di elemen 3D, lengkap dengan raycasting bawaan.
- **Semua export three.js jadi elemen JSX** — `<mesh>`, `<boxGeometry>`, `<meshStandardMaterial>` dst. Atribut JSX = properti objek three.js; `args={[...]}` = argumen konstruktor.
- **Ekosistem:** `@react-three/drei` (helper: OrbitControls, Text, Html, dll), `@react-three/postprocessing` (sudah ada sebagai skill `react-postprocessing`), `@react-three/gltfjsx` (ubah GLTF jadi komponen JSX), `@react-three/rapier` (fisika; ada skill `react-three-rapier`), `@react-three/xr` (VR/AR).

## Peringatan determinisme (PENTING untuk video)

**Tidak deterministik secara default.** `useFrame` memakai `delta` jam dinding dan contoh README memakai `Math.random`-friendly patterns — dua render normalnya menghasilkan frame yang berbeda. Untuk video (Remotion/HyperFrames) ini fatal kalau tidak ditangani.

SOP sebelum dipakai di video:

1. Set `frameloop="never"` pada `<Canvas>`, lalu majukan scene secara manual dengan delta tetap `1/fps` per frame (atau pakai `frameloop="demand"` + `invalidate()` per frame).
2. Jangan pakai `delta` jam dinding untuk animasi — hitung posisi dari nomor frame (`state.clock` diganti clock manual, atau `t = frame / fps`).
3. Seed `Math.random` (ganti dengan PRNG ber-seed tetap) sebelum scene dibuat.
4. **Uji determinisme dulu:** render dua kali scene yang sama, bandingkan frame demi frame (hash piksel). Kalau berbeda, jangan pakai untuk video — pakai hanya untuk preview interaktif.
5. Catatan: solusi ini **tidak dinyatakan di README resmi** — perlakukan sebagai risiko yang harus dibuktikan dengan test, bukan janji library.

## Kapan cocok / tidak cocok

**Cocok:**
- Scene 3D di proyek React/Remotion — inilah habitat aslinya; claude-animated-shorts (Remotion + three.js) memakai pola ini.
- Satu shot 3D di video: model berputar, kamera melayang — asal lolos uji determinisme di atas.
- Aplikasi web interaktif 3D (konfigurator, demo produk) di laptop.

**Tidak cocok:**
- Proyek tanpa React — pakai three.js vanilla (skill `three-js`) atau Babylon.js, jangan bawa React hanya demi R3F.
- Video 2D SVG/DOM murni (HyperFrames + GSAP) — tidak ada three.js di sana; menambah R3F hanya menambah beban dan risiko determinisme.
- Diagram, explainer presisi, atau proyek yang menuntut determinisme frame tanpa kerja seeding/fixed-clock.
- Render di VM ini — tidak ada GPU dan tidak ada Chrome.
- Bukan editor video / NLE, bukan generator video AI.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Periksa versi React proyek SEBELUM install (v8 ↔ React 18, v9 ↔ React 19); jangan paksa install dengan `--force` tanpa tahu konsekuensinya.
