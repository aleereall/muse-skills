# Motion Canvas — Code-to-Video (TypeScript, CPU-only)

> Status (diperbarui 27 Nov 2026 — Fase 1): **scaffold terpasang dan
> terverifikasi sebatas yang bisa dites di VM ini, tapi RENDER TIDAK
> BISA di VM ini.** Motion Canvas v3 render HANYA lewat tombol di
> editor browser — tidak ada CLI render (tidak ada binary
> `motion-canvas` di `node_modules/.bin`, hanya `vite`). VM ini tanpa
> browser/Chromium, jadi: tulis scene + cek ketik + jalankan dev server
> boleh di VM, **render video di laptop/PC yang ada browsernya.**
> Klaim lama "bisa jalan di VM ini" di bawah ini TIDAK AKURAT untuk
> render — baca seksi Verifikasi Fase 1 di akhir file.

## Apa itu

Motion Canvas adalah framework open-source untuk membuat animasi video
dengan kode TypeScript + React — gaya video 3Blue1Brown, explainer, dan
Shorts edukasi. Animasi didefinisikan sebagai kode, jadi mudah di-version
control, diulang, dan diubah parameternya.

- **Repo resmi:** https://github.com/motion-canvas/motion-canvas
- **Jalur:** npm package + editor web (live preview). Bukan MCP, bukan API.
- **Butuh GPU:** tidak. Render CPU via FFmpeg.
- **Butuh API key / akun:** tidak.

## Install

Syarat: Node.js 18+ dan FFmpeg ter-install.

```bash
# 1. Buat proyek baru
npm init @motion-canvas@latest

# 2. Masuk folder proyek, install dependensi
cd <nama-proyek>
npm install

# 3. Jalankan editor (live preview di browser)
npm run serve

# 4. Render ke video
npm run render
```

Hasil render default: MP4 (H.264) di folder output proyek.

## Pakai — pola dasar

1. Buat scene di `src/scenes/` (file `.tsx`), mis. `intro.tsx`.
2. Di scene, pakai generator `yield*` untuk menganimasikan properti
   (posisi, skala, opacity, teks) dari waktu ke waktu.
3. Daftarkan scene di `src/project.ts`.
4. Preview di editor (`npm run serve`), perbaiki timing, lalu render.

Contoh alur kerja Shorts:

- Tulis naskah → rekam/generate voice-over (VO) dulu.
- Masukkan audio VO ke scene sebagai patokan durasi.
- Sinkronkan animasi ke kata/kalimat VO (editor menampilkan waveform).
- Render, lalu gabung/kompres dengan FFmpeg bila perlu.

## Sinkronisasi voice-over

Motion Canvas punya dukungan audio di editor: taruh file audio di proyek,
tampilkan waveform di timeline, dan atur animasi mengikuti durasi audio.
Untuk Shorts narasi, cara paling rapi: VO dulu, animasi mengikuti VO —
bukan sebaliknya.

## SOP keamanan

- Tes di folder proyek kosong dulu sebelum mengotak-atik proyek lama.
- Jangan paste secret / API key / token ke kode scene atau file proyek.
- Dependensi npm: cek `package.json` sebelum `npm install` di proyek
  asing; jangan jalankan script `postinstall` dari sumber tak dikenal.
- Matikan telemetri bila ada (Motion Canvas tidak mengirim data proyek
  ke server; editor jalan lokal).
- Patuhi ToS layanan apa pun yang dipakai untuk VO/musik (mis. lisensi
  suara TTS dan musik latar).

## Batas

- Bukan editor video timeline tradisional: semua animasi lewat kode.
  Butuh nyaman dengan TypeScript dasar.
- Render video panjang / resolusi tinggi di CPU bisa lambat — untuk
  Shorts 60 detik di 1080p masih wajar di laptop biasa.
- Tidak ada AI generatif bawaan: aset (gambar, suara) disiapkan terpisah.

---

## Verifikasi di VM ini — Fase 1 (27 Nov 2026)

Scaffold: `~/workspace/skill-workspace/video-env/motion-canvas/`
(`src/project.ts`, `src/scenes/example.tsx` — lingkaran biru membesar
+ teks "Hello Motion Canvas", `vite.config.ts`, `tsconfig.json`,
script `npm run serve` / `npm run typecheck`).

```bash
cd ~/workspace/skill-workspace/video-env/motion-canvas
npm install @motion-canvas/core @motion-canvas/2d \
  @motion-canvas/vite-plugin @motion-canvas/ffmpeg @motion-canvas/ui vite
# → core 3.17.2, 2d 3.17.2, vite-plugin 3.17.2, ffmpeg 3.17.2,
#   ui 3.17.2, vite 5.4.21 ✅ (273 MB node_modules)
```

### Jebakan install yang ditemukan (jangan diulangi)

1. **Jangan install 5 paket sekaligus.** `npm install` gabungan
   (core+2d+vite-plugin+ffmpeg+vite) macet >12 menit di 100% CPU /
   ~700 MB RAM tanpa `node_modules` — npm arborist kehabisan RAM
   (available ~600 MB). Solusi: install **satu per satu** (tiap paket
   2–14 detik) + `--prefer-offline --no-audit --no-fund`.
2. **Vite HARUS 5.x, bukan latest.** `@motion-canvas/vite-plugin@3.17.2`
   mendeklarasikan peer `vite: '4.x || 5.x'`; install `vite@latest`
   (8.4.0) gagal ERESOLVE. Perintah benar: `npm install vite@5`
   → 5.4.21.
3. **`@motion-canvas/ui` wajib ada.** `motionCanvas()` di
   `vite.config.ts` melempar `Cannot find module '@motion-canvas/ui'`
   tanpa paket ini — template resmi menyertakannya, install manual
   tidak.
4. **Impor default plugin CJS rusak di ESM Node 24.** `import
   motionCanvas from '@motion-canvas/vite-plugin'` menghasilkan objek,
   bukan fungsi (`TypeError: motionCanvas is not a function` saat Vite
   memuat config). Perbaikan di `vite.config.ts` scaffold: ambil
   factory dari `.default` bila impor bukan fungsi.
5. **`tsc --noEmit` butuh 2 tambalan** (Vite/esbuild sendiri tidak
   peduli): `src/vite-env.d.ts` mendeklarasikan impor `*?scene`
   (tipe `FullSceneDescription`) + modul `@motion-canvas/2d/jsx-runtime`
   (paket tidak mengekspos subpath itu); `tsconfig.json` memakai
   `"jsxImportSource": "@motion-canvas/2d"` (JSX runtime milik 2d,
   bukan React — React TIDAK terinstall di scaffold ini).

### Tes yang jalan vs gagal

| Tes | Hasil |
|---|---|
| `npx tsc --noEmit` | ✅ 0 error (setelah 2 tambalan di atas) |
| `npx vite` (dev server) | ✅ HTTP 200, `VITE v5.4.21 ready in 308 ms`, halaman editor tersaji |
| `node -e import('@motion-canvas/core')` | ❌ GAGAL `ERR_UNSUPPORTED_DIR_IMPORT` — wajar, core hanya bisa dimuat lewat resolver Vite, bukan Node langsung |
| Render video | ❌ **TIDAK BISA di VM ini** — v3 tidak punya CLI render; render hanya lewat tombol di editor browser, dan VM ini tanpa browser/Chromium |
| `npm run serve` lalu buka editor | ❌ Butuh browser di mesin yang membuka `http://localhost:5199/` |

### Kesimpulan jujur untuk VM ini

- **Bisa:** install paket, tulis scene TSX, cek ketik (`npm run
  typecheck`), jalankan dev server (`npm run serve`).
- **Tidak bisa:** membuka editor dan me-render MP4 — butuh browser.
  Render di laptop/PC user.
- **Batasan RAM:** dev server Vite ringan (jalan di RAM ~600 MB),
  tapi jangan jalankan bersamaan dengan Manim/MoviePy/Remotion.
