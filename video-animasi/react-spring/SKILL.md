# react-spring — Gerakan UI Fisika Pegas (React)

## Apa itu

react-spring adalah library animasi React yang menggerakkan nilai dengan **fisika pegas** (spring physics), bukan durasi + easing. Hasilnya gerakan yang terasa natural, bisa di-interupsi dan di-target ulang di tengah jalan (re-targetable).

- Repo resmi: https://github.com/pmndrs/react-spring
- Docs: https://www.react-spring.dev
- Status (diverifikasi 2026-11-27): MIT, ~29.300 stars, paket aktif `@react-spring/web` v10.1.2, mendukung React 16.8–19. Dibuat/dimaintain kolektif pmndrs (sama dengan react-three-fiber, zustand).

## Lisensi

**MIT** — gratis termasuk komersial, tanpa paid tier, tanpa batas tim.

## Kebutuhan

- React (16.8+; v10 butuh React 19 untuk paket `react-spring` penuh — paket `@react-spring/web` adalah yang aktif dirawat).
- JavaScript/TypeScript saja. Tanpa GPU khusus, tanpa API key/akun/secret.
- Bukan renderer video — untuk video butuh Remotion atau perekam halaman.

## Cara install

```bash
npm install @react-spring/web
```

## Pola kanonik

```jsx
import { useSpring, animated, config } from '@react-spring/web';

// 1. Spring dasar (masuk/keluar, hover, toggle)
const styles = useSpring({
  from: { opacity: 0, y: 40 },
  to: { opacity: 1, y: 0 },
  config: config.gentle, // preset: default, gentle, wobbly, stiff, slow, molasses
});
return <animated.div style={styles}>Judul</animated.div>;

// 2. Banyak elemen berurutan
const trails = useTrail(3, { from: { opacity: 0, x: -20 }, to: { opacity: 1, x: 0 } });

// 3. Masuk/keluar daftar (mount/unmount)
const transitions = useTransition(items, { from: { opacity: 0 }, enter: { opacity: 1 }, leave: { opacity: 0 } });

// 4. Rantai beberapa spring
useChain([springRef1, springRef2], [0, 0.3]);
```

Parameter pegas yang penting: `mass` (berat), `tension` (kekakuan), `friction` (redaman). Overshoot terjadi bila friction rendah — pakai `config.stiff` / `config.default` untuk gerakan UI yang cepat berhenti, `config.wobbly` hanya untuk efek playful yang memang mau memantul.

## Peringatan determinisme — PENTING untuk video

react-spring menganimasikan **berbasis waktu nyata (wall-clock)**, bukan nomor frame. Di Remotion, frame di-render paralel dan tidak berurutan — spring yang jalan dengan jam dinding akan menghasilkan flicker/desync antar frame.

- Untuk render video deterministik di Remotion, **pakai `spring()` bawaan Remotion** (`interpolate`/`spring({frame, fps, ...})`) — itu fungsi murni dari nomor frame.
- react-spring hanya dipakai untuk: komponen interaktif/preview di browser, atau prototyping rasa gerak sebelum diterjemahkan ke spring Remotion (samakan `mass/tension/friction` dengan `damping/mass/stiffness` Remotion).
- Jangan pakai `useSpring` langsung di dalam komponen Composition Remotion untuk output final.

## Cocok / tidak cocok untuk proyek video user

Cocok:

- Proyek React/Remotion (claude-animated-shorts) yang butuh rasa gerak pegas natural pada elemen UI — dan hanya sebagai referensi/prototype sebelum di-drive per frame.
- Halaman web/preview interaktif di luar video.

Tidak cocok:

- HyperFrames / bang-motion / motion-video-kit — itu bukan React; GSAP + easing sudah mencakup kebutuhan, menambah React hanya untuk satu spring adalah overkill.
- Shorts SVG 10 detik ("Router = Tukang Bakso") — tidak ada React di pipeline itu.
- Gerakan yang harus 100% terkoreografi (keyframe GSAP lebih terkontrol daripada pegas).
- Satu-satunya alasan memakai ini adalah "biar terasa natural" — Remotion `spring()` sudah memberi rasa yang sama secara deterministik.

## Hubungan dengan pipeline

- claude-animated-shorts (Remotion + three.js): pelengkap opsional, posisi di bawah `spring()` bawaan Remotion. Juga berguna di `@react-spring/three` untuk animasi objek three.js di R3F (preview interaktif).
- Jangan jadikan jalur utama video — ia library UI, bukan mesin video.
