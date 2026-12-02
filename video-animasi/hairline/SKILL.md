# Hairline — Figur Garis Isometrik Interaktif

> Status: **baru dibuat — library ringan, bisa dipakai; validasi screenshot
> skill-nya butuh browser (tidak ada Chrome di VM ini, cek visual di
> laptop).**

## Apa itu

Library 33 figur garis isometrik yang merespons pointer (SVG, React, dan apa
pun yang punya DOM), plus dua skill agen untuk membuat figur baru. Bukan tool
video — ilustrasi web interaktif.

- **Repo resmi:** https://github.com/lucasmarkes/hairline
- **Situs (demo + skill):** https://hairline.lucasmarkes.com/skills
- **Lisensi:** MIT © Lucas Marques (bebas komersial)
- **Stars:** ~4.138 (27 Nov 2026) · dibuat 2026-10-01 · 6 release
- **Butuh GPU:** tidak. **Butuh API key / akun:** tidak.
- **Dependensi:** tidak ada (ESM-only; React 18+ hanya peer opsional untuk
  `@lucasmarkes/hairline/react`).

## Install

```bash
npm i @lucasmarkes/hairline
# shadcn: npx shadcn@latest add https://hairline.lucasmarkes.com/r/hairline.json
# skill agen: npx skills add lucasmarkes/hairline
```

```js
import { Terrain } from "@lucasmarkes/hairline/react";

// atau vanilla:
import { terrain } from "@lucasmarkes/hairline";
const figure = terrain(document.getElementById("figure"), { play: true });
```

## Figur bawaan (33)

Riffle, Terrain, Exploded, Phosphor, Slow, Turntable, Keyboard, Elevator,
Phone, Laptop, Terminal, Cabinet, Branches, Vault, Lockers, Padlock, Patch,
Dish, **Router** (router berantena yang condong ke pointer), Loupe, Sieve,
Rail, Plug, Query, Drawer, Basket, Plot, Hub, Relay, Settle, Format, Rebuild,
Stack. Tiap figur: rasio 5:4, satu requestAnimationFrame loop bersama,
hormat `prefers-reduced-motion`, dukung Shadow DOM.

Opsi (5, semua opsional): `intensity` (0–1, default 0,5), `theme`
(auto/light/dark), `label`, `onRead`, `play` (tour otomatis berulang sampai
pointer datang).

## Dua skill agen

- `/hairline-create <ide>` — agen menawarkan 2–3 konsep, menggambar yang
  dipilih mengikuti 10 aturan, validasi dengan script + screenshot browser;
  output satu file `hairline-<nama>.html` mandiri (tanpa dependensi, bisa
  dibuka dari disk).
- `/hairline-adopt <file.svg>` — membaca satu SVG, mengukur bentuknya,
  membangun ulang sebagai figur Hairline. Tidak men-trace SVG dan tidak
  menganimasikan SVG aslinya.

## Cara pakai untuk proyek user

1. Nilai sebagai aset, bukan pipeline: figur dipakai sebagai still/thumbnail,
   atau direkam mode `play` lalu dipotong jadi klip di HyperFrames/Remotion.
2. `hairline-adopt` bisa membaca SVG router/gerobak bakso yang sudah ada →
   bangun ulang sebagai figur garis isometrik → still/thumbnail.
3. Figur bawaan `router` bisa jadi referensi/inspirasi visual (bukan aset
   final — gaya garis monokrom, bukan kartun SVG user).
4. Validasi screenshot butuh browser — di VM ini tidak ada Chrome; jalankan
   `/hairline-create`/`/hairline-adopt` di laptop, atau terima output tanpa
   cek screenshot.

## Lisensi & batas komersial

MIT — bebas komersial. Sponsor opsional ($25–$250/bulan) hanya untuk logo di
situs, bukan syarat pakai.

## Kebutuhan

- GPU: tidak. API key: tidak. Akun: tidak.
- Node/npm: hanya untuk install paket/skill; file HTML hasil
  `hairline-create` jalan tanpa server.

## SOP keamanan

- Tes di folder kosong; file output HTML mandiri — buka dari disk, jangan
  serve dengan secret apa pun.
- Jangan tempel secret/key/token apa pun ke file skill atau contoh.

## Kapan cocok / tidak cocok (proyek user)

Cocok:

- Hero/empty-state/section illustration di web/docs; satu figur penjelasan
  interaktif dari ide/SVG.
- Aset still/thumbnail untuk Shorts/YouTube; referensi visual figur
  `router`.

Tidak cocok:

- Mesin utama Shorts — bukan video: tanpa timeline, narasi, VO, atau ekspor
  MP4. Interaktivitas butuh pointer; di video tidak ada.
- Karakter/orang, peta akurat, chart data, gaya kartun SVG (estetika
  terkunci: satu stroke garis, monokrom/isometrik).
