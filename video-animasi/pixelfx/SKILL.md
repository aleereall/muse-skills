# pixelfx — 244 Efek Pixel Art + "Acting": Wind-up, Freeze, Recovery

> **Bisa jalan di VM ini untuk render sprite sheet (Node + canvas CPU, tanpa GPU). Preview interaktif butuh browser; render sheet-nya deterministik dan ringan.**

## Apa itu

Perpustakaan 244 efek pixel art — api, ledakan, sihir, cuaca, UI, pickup, critter, transisi — masing-masing satu file kode kecil, plus Claude Code skill yang membuat efek baru dengan cara pixel artist yang picky: draft, render, lihat, perbaiki. Yang membedakan dari sekadar kumpulan efek: **acting**.

- Repo resmi: https://github.com/patch-gg/pixelfx
- Galeri: https://patch-gg.github.io/pixelfx/
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-30, ~10.340 stars, 1.307 forks, 10 commit. Baru tapi besar dan aktif.

## Lisensi

**MIT — kode dan efek.** Boleh dipakai komersial. Pengecualian: font Patch Pixel di `gallery/fonts` bukan milik repo (lihat `NOTICE.md`); sebagian efek diadaptasi dari efek MIT milik Hugo Duprez dan Hollow Crown. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Kebutuhan

- Node.js untuk tools (`tools/render.mjs`, `tools/act.mjs`, `tools/sheets.mjs`).
- Tanpa dependensi untuk memakai efek di browser game (canvas, Phaser, PixiJS, Kaplay, three.js).
- Tanpa GPU, tanpa API key.

## Cara install & pakai

```bash
npm i github:patch-gg/pixelfx
# atau: salin src/core + efek yang dipakai saja.

# Pasang skill-nya:
# /plugin marketplace add patch-gg/pixelfx
# /plugin install pixelfx@pixelfx
# atau salin skills/pixelfx ke folder skill agen.
```

Pakai satu efek di browser (dari README resmi):

```js
import { createFrame, clearFrame, createFx, composite } from "pixelfx";
import * as frostNova from "pixelfx/fx/ice/frost-nova";

const frame = createFrame(320, 180);
const fx = createFx(frostNova, { x: 160, y: 140 }); // flip, angle, seed, palette, light...
function tick(dt) {
  fx.update(dt);
  clearFrame(frame);
  fx.draw(frame, "back");
  drawCharacters();
  fx.draw(frame, "front");
  composite(frame, img.data, backgroundColor);
  ctx.putImageData(img, 0, 0);
}
```

Ekspor sprite sheet untuk engine apa pun (Godot, Unity, GameMaker, Blender via PNG+JSON):

```bash
node tools/render.mjs ice/frost-nova --sheet   # PNG transparan + JSON gaya Aseprite
node tools/sheets.mjs                          # ekspor seluruh library ke sheets/
```

### Acting — yang menutup celah "motion kaku" pada karakter

Efek saja terlihat seperti stiker. Yang menjual pukulan adalah tubuh di sekitarnya: **wind-up** (ancang-ancang), **freeze on contact** (berhenti sepersekian detik saat kena), target **terpental**, lalu **recovery**. 61 efek berkarakter + 12 move ("arrow shot", "dash strike", "ground pound", "holy smite", ...) mendefinisikan ini sebagai data:

```js
export const act = {
  target: { x: 58 },
  poses: [
    [-0.55, GUARD], [-0.3, WIND_UP],
    [0, CUT, "snap"], [0.06, FOLLOW_THROUGH, "snap"], [0.86, GUARD],
  ],
  hits: [{ t: 0.06, stop: 0.14, shake: 0.18, amp: 2, push: 2.8, straw: 18 }],
};
```

Aturannya bisa dibaca sebagai data mentah (`slash.act`, atau `meta.pixelfx.act` di JSON sprite sheet: `windup`, `recovery`, `hits` dengan `t` dan `freeze`) — jadi bisa dipakai juga untuk menganimasikan karakter non-pixel: mulai wind-up selama itu sebelum efek, lalu **berhenti update semuanya selama `freeze` detik di tiap hit**.

### Kategori efek (244 total)

moves 12, fire 12, explosions 12, water 12, ice 10, lightning 11, sci-fi 12, melee 12, impacts 11, projectiles 13, spawn & death 10, arcane 12, holy 10, shadow 12, status 13, nature 13, weather 12, ui 12, pickups 11, transitions 10, critters 12.

### Cara kerja (penting untuk video)

- **Dua jenis efek, tanpa gambar.** Efek murni: `draw(p, t, o)` — frame pada detik `t` hanya dari `t`, jadi loop menempel tanpa seam. Efek simulasi: partikel/debris/cahaya nyata di 120 Hz.
- **Dua buffer.** `color` untuk piksel; `light` untuk glow aditif di atasnya.
- **Seeded semuanya.** Tiap angka acak berasal dari seed efek → frame 40 sama setiap saat (**deterministik**, aman untuk video).
- **Skeleton 3D beneran** untuk dummy karakter: tulang panjang tetap, bisa twist/bend/berputar; pose ditahan pada langkah 12 fps seperti sprite gambar tangan, sementara partikel jalan full rate.

## Kapan cocok / tidak cocok

**Cocok:**
- VFX untuk Shorts gaya game/Roblox/pixel: ledakan, api, sihir, hit impact, transisi — diekspor sebagai sprite sheet lalu dipakai di Blender/HTML.
- Menutup celah **ekspresi/karakter lemah** di level *gerak*: pola wind-up → freeze → recovery + hit-stop adalah obat langsung untuk pukulan/gerakan yang terasa "kaku" dan mengambang.
- Buat efek baru: `node tools/new.mjs arcane/my-spell`, render, `node tools/check.mjs` (cek spills, seams, randomness tak di-seed, frame lambat), ulangi sambil lihat contact sheet.

**Tidak cocok:**
- Gayanya pixel art — jangan dipaksa untuk look realistis/halus.
- Efek yang digambar di atas badan memakai dummy bawaan; kalau dipakai untuk karakter sendiri, regenerate dengan karakter sendiri.
- Bukan mesin video: ia menghasilkan efek/sprite sheet, MP4-nya tetap dari jalur HyperFrames/Remotion/Blender + FFmpeg.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Font Patch Pixel di `gallery/` bukan bagian lisensi MIT repo — jangan distribusikan ulang.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
