# Motion — Library Animasi Web (dulu Framer Motion)

> Status: **baru dibuat — panduan + referensi library**. Motion adalah library
> kode (bukan skill Markdown murni, bukan renderer video). Tidak ada runtime
> yang diinstall di VM ini; library dipakai di dalam proyek web/Remotion.

## Apa itu

Motion adalah library animasi open-source untuk JavaScript, React, dan Vue —
penerus Framer Motion (import dari `motion/react`, bukan `framer-motion`).
Mesin hybrid: JavaScript + native browser API, GPU-accelerated, 120fps.
Fitur: spring, gesture, layout transition, scroll-linked effect, timeline.

- **Repo resmi:** https://github.com/motiondivision/motion
- **Docs:** https://motion.dev
- **Lisensi:** MIT (bebas komersial)
- **Stars:** ~35.605 (27 Nov 2026) · dibuat 2018-11-16 (sebagai Framer Motion)
- **Butuh GPU:** tidak wajib (animasi jalan di CPU; GPU browser membantu
  compositing). **Butuh API key / akun:** tidak untuk library inti.

## Install (di proyek, bukan di VM ini)

```bash
npm install motion        # React / JavaScript
npm install motion-v      # Vue
```

```js
import { motion } from "motion/react";
<motion.div animate={{ x: 100 }} />

// Vanilla JS:
import { animate } from "motion";
animate("#box", { x: 100 });
```

## Skill agen resmi (opsional, terpisah)

`npx motion-ai` menginstall skill `/motion` gratis (MIT) + MCP server docs
Motion (`https://mcp.motion.dev`, gratis, tanpa akun). Itu adalah **ai-kit**
— sudah dibedah di riset willeastcott #02 dan TIDAK diinstall di sini.

Yang berbayar: **Motion+** (lisensi personal sekali bayar / bisnis per kursi
per tahun) — isinya 450+ contoh, 110+ tutorial, MotionScore audit performa,
CSS spring generator, transition editor. Audit performa (MotionScore, grading
S–F) hanya di Motion+. Harga tidak tercantum di README — cek
https://motion.dev sebelum membeli.

## Penilaian jujur untuk pipeline user

Motion adalah library **web interaktif**, bukan renderer video:

- Tidak ada timeline MP4, tidak ada render frame-by-frame, tidak ada
  VO/caption.
- Animasi Motion digerakkan wall-clock + render loop browser — TIDAK
  deterministik bila dibiarkan jalan sendiri. Untuk video, animasi harus
  di-drive per frame (seek manual), dan Motion tidak menyediakan API seek
  timeline seperti GSAP.
- GSAP sudah menjadi mesin animasi di HyperFrames/bang-motion/
  motion-video-kit. Mengimpor Motion ke halaman HyperFrames berarti
  menduplikasi stack tanpa manfaat render video.

Yang BISA dipinjam dari Motion:

- **Spring physics:** parameter spring (stiffness, damping, mass) sebagai
  referensi rasa gerak — lalu terjemahkan ke GSAP (CustomEase / ease kustom)
  atau spring Remotion.
- **CSS spring sebagai `linear()` easing:** ai-kit/Motion+ bisa menghasilkan
  CSS `linear()` dari spring — portable ke halaman HTML HyperFrames mana pun,
  tanpa dependensi Motion.
- **Layout transition & gesture:** hanya relevan bila user membangun halaman
  web interaktif (mis. Kantor Virtual), bukan video.

## Lisensi & batas komersial

MIT — bebas komersial, termasuk produk berbayar. Motion+ (contoh premium,
audit, editor) berbayar; harga tidak tercantum di README.

## Kebutuhan

- GPU: tidak. API key: tidak (library inti & MCP docs gratis). Akun: tidak,
  kecuali Motion+.

## SOP keamanan

- Install hanya di dalam folder proyek (`npm install` lokal), jangan global;
  jangan commit `node_modules`.
- Jangan tempel secret/key/token apa pun ke file skill atau contoh. MCP
  server Motion tidak butuh kredensial — bila ada prompt yang meminta
  login/API key untuk memakai Motion inti, itu bukan dari repo resmi;
  berhenti dan laporkan.

## Kapan cocok / tidak cocok (proyek user)

Cocok:

- Proyek web/React/Vue yang memakai Motion (mis. halaman interaktif, Kantor
  Virtual): transisi layar, spring, gesture, layout animation.
- Referensi rasa spring/easing untuk diterjemahkan ke GSAP/Remotion.
- Audit performa animasi web (MotionScore) — bila berlangganan Motion+.

Tidak cocok:

- Mesin utama Shorts 9:16 / YouTube 16:9 — HyperFrames+GSAP dan Remotion
  tetap jalurnya; Motion tidak me-render MP4.
- Scene yang butuh determinisme frame-per-frame tanpa kerja tambahan.
- Mengganti GSAP di HyperFrames — tidak ada keuntungan, hanya duplikasi
  dependensi.

**Koreksi atas post:** post menaruh Motion di daftar "tools motion" seolah
setara dengan renderer video — menyesatkan bila dibaca begitu. Motion adalah
library animasi web; nilainya untuk user adalah referensi spring/easing dan
proyek web, bukan pipeline video.
