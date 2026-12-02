# Remotion — Engine Video dari Kode React

> **PANDUAN SAJA — tidak jalan di VM ini, butuh Node.js + headless Chromium (~150 MB) + FFmpeg dan RAM/CPU besar untuk render per-frame. VM ini tanpa Chrome dan RAM available ~600 MB. Render di laptop/PC user atau mesin render, bukan di VM ini. Jangan coba install runtime-nya di VM.**

## Apa itu

Framework membuat video dari kode React/TypeScript: video adalah component tree; **setiap frame adalah fungsi murni dari nomor frame**; lalu di-render frame-per-frame oleh headless Chromium dan di-mux jadi MP4/WebM/GIF dengan FFmpeg. Ada Studio (preview/edit interaktif), Player (embed), Lambda/Cloud Run (render massal di cloud), dan Agent Skills resmi.

**Ini jalur kedua workflow video user** (claude-animated-shorts: Remotion + three.js, resmi 55–70 detik, tanpa caption, English only). Bukan pengganti HyperFrames — keduanya renderer berbeda untuk kebutuhan berbeda.

- Repo resmi: https://github.com/remotion-dev/remotion
- Docs (>1.200 halaman): https://www.remotion.dev/docs
- Skill resmi: https://github.com/remotion-dev/skills (`npx remotion skills add`)
- Status repo (diverifikasi 2026-11-27, angka diperbarui 28 Nov 2026): publik, dibuat 2020-06-23, ~76.255 stars, 6.545 forks, 42.564 commit, 706 releases. Versi npm terbaru 4.0.547 — sama dengan versi yang dites di VM ini.

## Lisensi — ATURAN TIM ≤3 ORANG

**Bukan open-source dengan lisensi standar.** GitHub mencatat lisensinya `NOASSERTION` (Other). README resmi memperingatkan: *"Be aware that Remotion has a special license and requires obtaining a company license in some cases."*

Aturan terverifikasi dari situs resmi (remotion.dev/license):

- **Gratis** untuk: individu, organisasi/non-profit, dan **tim/perusahaan sampai 3 orang** — termasuk komersial dan otomasi.
- **Perusahaan dengan 4 orang atau lebih wajib Company License berbayar:**
  - Remotion for Creators: $25/bulan per seat.
  - Remotion for Automators: $0,01/render, minimum $100/bulan.
  - Enterprise: mulai $500/bulan.
- **Kelayakan dihitung dari total headcount perusahaan, bukan jumlah pengguna Remotion.** Jadi perusahaan 10 orang yang hanya 1 orang pakai Remotion tetap butuh Company License.
- User saat ini: individu (Muhammad, 1 orang) → **gratis, aman dipakai**. Kalau suatu saat proyek ini jadi perusahaan/tim ≥4 orang, lisensi harus diurus dulu sebelum render komersial.

## Kebutuhan

- Node.js, React + TypeScript.
- Headless Chromium (diunduh otomatis saat render pertama, ~150 MB) + FFmpeg bawaan.
- Render lokal memakan CPU/waktu nyata per frame; render paralel memakai banyak instance Chromium → butuh RAM besar.
- Tidak butuh GPU khusus (render CPU/Chromium), tapi WebGL/3D headless rapuh di Linux/CI (perlu flag GL).
- Tidak butuh API key untuk render lokal. Lambda/Cloud Run (render cloud) butuh akun AWS/GCP + biaya cloud.

## Cara pakai (di laptop, bukan VM)

```bash
npx create-video@latest
cd <nama-proyek>
npm start        # buka Remotion Studio (preview interaktif)
```

### 1. Daftarkan Composition

```tsx
// src/Root.tsx
import { Composition } from "remotion";
import { MyVideo } from "./MyVideo";

export const RemotionRoot = () => (
  <Composition
    id="MyVideo"
    component={MyVideo}
    width={1080}
    height={1920}          // 9:16 Shorts; 1920x1080 untuk 16:9 YouTube
    fps={30}
    durationInFrames={30 * 60}  // 60 detik
    defaultProps={{ title: "Hello" }}
  />
);
```

### 2. Animasikan sebagai fungsi murni dari frame

```tsx
import { useCurrentFrame, useVideoConfig, interpolate, spring, Sequence } from "remotion";

export const MyVideo = ({ title }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const opacity = interpolate(frame, [0, 30], [0, 1]);
  const scale = spring({ frame, fps, config: { damping: 100 } });

  return (
    <div style={{ opacity, transform: `scale(${scale})` }}>
      {title}
    </div>
  );
};
```

### 3. Render

```bash
npx remotion render src/index.tsx MyVideo out/video.mp4
```

## Aturan determinisme frame (WAJIB)

Frame di-render **paralel dan tidak berurutan** — semua yang bergantung pada urutan/waktu dinding akan flicker/desync:

- **DILARANG:** `Date.now()`, `Math.random()`, `setTimeout`/`requestAnimationFrame`, CSS transition/animation untuk motion.
- Semua animasi harus diturunkan dari `frame` (`interpolate`, `spring`).
- Butuh acak? Pakai `random(seed)` bawaan Remotion (seed tetap → hasil sama tiap render).
- Aset async (gambar/font/video) wajib dibungkus `delayRender()` / `continueRender()` — kalau tidak, frame bisa ter-render sebelum aset siap.
- **Jebakan React:** `useEffect` dan state yang berubah antar frame menghasilkan flicker/desync. Komponen video harus murni fungsi dari `frame` + `props`.
- GSAP di Remotion: hanya boleh dipakai bila di-drive per-frame (paused + seek, lihat skill `gsap`), **bukan** via ticker.
- three.js di Remotion: pakai `@remotion/three` + React Three Fiber; fisika pakai manual stepping (lihat riset item 09 react-three-rapier).

## Kapan cocok / tidak cocok

**Cocok:**
- Video template massal / data-driven / personalisasi (satu template + data berbeda → puluhan/ratusan video).
- Serial konten dengan sistem desain yang sama (mis. "Router" jadi serial template 20 episode dengan props berbeda).
- Video 55–70 detik dengan struktur kompleks (jalur claude-animated-shorts).
- Tim yang sudah kuat React/TypeScript.
- Fitur bawaan: captions, transisi, elemen, peta.

**Tidak cocok:**
- Satu Short 10 detik yang sudah jadi di HTML+GSAP — **jangan migrasi**. Memindahkan scene SVG+GSAP yang sudah bekerja ke React hanya menambah boilerplate, waktu render Chromium, dan risiko desync, tanpa manfaat cerita.
- Satu video sekali jalan yang sederhana (lebih cepat di HyperFrames/GSAP).
- Tim yang tidak pakai React.
- Perusahaan >3 orang yang belum menganggarkan Company License.
- Video yang butuh presisi matematika/diagram (itu Manim — skill `manim-video`).

## Hubungan dengan workflow user

- HyperFrames = jalur utama Shorts SVG 10 detik (cepat, ringan).
- Remotion = jalur kedua untuk komposisi React terparameterisasi dan batch (55–70 detik, claude-animated-shorts).
- effectcraft/claude-motion bisa menargetkan Remotion sebagai output.
- Output Manim bisa dipakai sebagai klip aset yang diimpor ke komposisi Remotion.

## SOP keamanan

- Tes di folder/proyek kosong di laptop dulu; jangan install di VM ini.
- Proyek Remotion adalah kode Node — jangan jalankan `npm install` dari sumber tak dikenal; pakai template resmi `create-video`.
- Tidak ada secret di repo video — **jangan tulis secret/key/token apa pun di file proyek**. Kredensial cloud (AWS/GCP untuk Lambda) bila suatu saat dipakai, simpan di secret manager, bukan di kode.

---

## Verifikasi di VM ini — Fase 1 (27 Nov 2026)

> Koreksi atas klaim "jangan install di VM ini" di atas: runtime-nya
> **sudah diinstall dan dites di VM ini** — hasilnya: CLI jalan,
> bundling jalan, **render TIDAK jalan** (butuh Chromium).

Scaffold: `~/workspace/skill-workspace/video-env/remotion/`
(`src/index.ts` komposisi `HelloWorld` 90 frame 1280x720, `tsconfig.json`,
`remotion.config.ts`, script `npm run studio` / `npm run render`).

```bash
cd ~/workspace/skill-workspace/video-env/remotion
npm install remotion @remotion/cli react react-dom
# → remotion 4.0.547, @remotion/cli 4.0.547, react 19.3.1 ✅

npx remotion --version
# → @remotion/cli 4.0.547 ✅

npx remotion compositions src/index.ts
# → Bundling code 100% (5.499 detik) ✅, lalu GAGAL:
#   "Tried to download file
#    https://remotion.media/chromium-headless-shell-linux-x64-158.0.8127.2.zip?clear,
#    but the server sent no data for 20 seconds"
#   → Remotion otomatis mengunduh Chromium headless shell saat perintah
#     apa pun butuh browser; unduhan gagal (server tidak mengirim data
#     selama 20 detik). Tidak ada Chromium di VM ini
#     (`~/.cache/remotion` tidak ada, `which chromium` kosong).
```

### Kesimpulan jujur untuk VM ini

- **Bisa:** install paket, tulis komposisi React, `npx remotion --version`,
  bundling kode, `remotion studio` (belum dites — butuh browser untuk
  membuka Studio; servernya sendiri kemungkinan jalan, tapi preview
  butuh Chrome di mesin yang membuka).
- **Tidak bisa:** `compositions`, `render`, atau perintah apa pun yang
  butuh headless Chromium — sampai Chromium headless shell berhasil
  diunduh/diinstall (`npx remotion browser install`, ~150 MB, butuh
  koneksi ke remotion.media yang saat dites tidak merespons).
- **Render di laptop/PC user** (ada Chrome) atau mesin render — bukan
  di VM ini. Aturan lisensi tim ≤3 orang di atas tetap berlaku
  (user individu → gratis).
