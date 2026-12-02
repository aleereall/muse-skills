# Tweakpane — Panel Kontrol Live untuk Tuning Parameter Scene

## Apa itu

Library panel kontrol kecil untuk mengubah parameter secara live di browser dan memantau perubahan nilainya. Terinspirasi dat.GUI. **Bukan library animasi, bukan timeline, bukan renderer video** — ia hanya mengubah nilai; animasi tetap digerakkan GSAP / Remotion / kode sendiri.

- Repo resmi: https://github.com/cocopon/tweakpane
- Docs: https://tweakpane.github.io/docs/
- Status repo (diverifikasi 2026-11-27, angka diperbarui 28 Nov 2026): publik, dibuat 2016-05-10, ~4.791 stars, 149 forks, 1.623 commit, 73 releases. Matang dan terawat. Lisensi MIT tercatat di `LICENSE.txt` (bukan `LICENSE`) + `package.json` repo.

## Lisensi

**MIT.** Gratis untuk komersial, tanpa batas ukuran tim. (Terverifikasi dari halaman repo GitHub, 2026-11-27.)

## Kebutuhan

- Browser apa pun (untuk halaman preview). Tanpa dependensi runtime (zero-dependency).
- JavaScript/TypeScript, ES modules. **v4 ke atas hanya ES modules**; untuk CommonJS pakai v3.x.
- Untuk TypeScript, install juga `@tweakpane/core`.
- Tidak butuh GPU, API key, akun, atau secret apa pun.
- Berjalan di halaman preview HTML — tidak butuh Chrome di VM; preview dibuka di browser laptop.

## Cara install & pakai

```bash
npm install tweakpane
# TypeScript:
npm install tweakpane @tweakpane/core
```

Pola kanonik (dari docs resmi):

```js
import { Pane } from 'tweakpane';

const pane = new Pane();

const PARAMS = {
  count: 10,
  title: 'Hello',
  enabled: true,
  color: '#ff0055',
  point: { x: 50, y: 25 },
};

pane.addBinding(PARAMS, 'count', { min: 0, max: 100, step: 1 });
pane.addBinding(PARAMS, 'color');
pane.addBinding(PARAMS, 'point');
```

Jenis binding: Number, String, Boolean, Color, Point 2D/3D/4D. Binding readonly bisa dipakai sebagai monitor (mis. menampilkan nilai yang berubah). Komponen UI: Folder, Tab, Button, Separator, theming, plugin.

### Alur kerja yang benar untuk proyek video

1. Pasang Tweakpane di **halaman preview** scene HyperFrames / three.js — binding ke parameter yang mau di-tuning (warna, posisi, kecepatan, durasi, besar teks).
2. Geser-geser sampai visualnya pas.
3. **Ekspor state sebagai JSON** (`pane.exportState()`), simpan hasilnya.
4. Jadikan nilai final itu **konstanta hardcode** di scene final.
5. **WAJIB: lepas/cabut Tweakpane sebelum render final.** Panel ini tidak boleh ikut ter-capture ke video 1080x1920.

```js
// Contoh: kunci nilai hasil tuning, lalu hapus pane sebelum render
const FINAL_PARAMS = { count: 42, color: '#ff5500' }; // dari exportState()
pane.dispose(); // cabut panel sebelum HyperFrames render
```

## Batasan — baca dulu

- **Tidak menganimasikan apa pun.** Tweakpane hanya mengubah nilai; timeline/keyframe tetap urusan GSAP/Remotion.
- **Tidak ada timeline/keyframe/preset animasi bawaan.**
- **Tidak deterministik dengan sendirinya:** nilai yang di-tweak bersifat manual dan interaktif. Determinisme hanya didapat kalau nilai final dicatat (via `exportState()` → JSON) lalu di-hardcode — jangan render selagi nilai masih digeser manual.
- **Alat dev/preview saja.** Panel yang tertinggal di halaman final = ikut terekam di video.

## Kapan cocok / tidak cocok

**Cocok:**
- Meja tuning saat mengembangkan scene HyperFrames / three.js / Remotion Studio — mis. geser warna bakso, kecepatan gerobak, besar teks — lalu kunci nilainya sebelum render.
- Nilai hasil tuning bisa masuk ke spec JSON effectcraft/claude-motion.
- Untuk claude-animated-shorts (Remotion): Remotion Studio sudah punya kontrol props sendiri — Tweakpane hanya berguna bila ada scene three.js/HTML kustom di luar Studio.

**Tidak cocok:**
- Sebagai bagian dari video final (wajib dilepas sebelum render).
- Sebagai pengganti timeline GSAP/Remotion.
- Sebagai cara "menganimasikan" scene — geser manual bukan animasi.

## SOP keamanan

- Tes di halaman preview terpisah dulu; jangan pasang di scene produksi sebelum paham cara `dispose()`-nya.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Checklist sebelum render final: panel sudah `dispose()` / dihapus dari HTML, dan nilai parameter sudah hardcode dari hasil `exportState()`.
