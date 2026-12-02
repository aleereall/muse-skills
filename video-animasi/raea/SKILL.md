# raea — Render Anything Engine: Video/3D/Game React di GPU Sendiri

> **EKSPERIMENTAL — PANDUAN SAJA. Butuh GPU (DirectX 12/Vulkan) + app/CLI-nya, jadi HANYA jalan di laptop user, TIDAK jalan di VM ini (tanpa GPU, tanpa Chrome). Repo sendiri menulis: "The app is unstable for now, especially on Linux and Windows: expect rough edges". Jangan jadikan satu-satunya jalur render.**

## Apa itu

Render Anything Engine: video, motion graphics, 3D, dan game ditulis sebagai React + TypeScript (kode yang sudah ditulis AI), lalu di-render di GPU sendiri oleh engine Rust + Bevy — lebih cepat dari realtime. Satu file yang sama bisa dimainkan live sebagai game (`raea play`), di-render satu frame untuk diperiksa agen (`-o frame.png --frame 45`), atau dicek mutunya (`raea check hello.mp4`).

- Repo resmi: https://github.com/shinyobjectz/raea
- Situs + docs: https://raea.io
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-18, ~5.573 stars, 445 forks, 1.643 commit, 32 release. Sangat aktif — tapi masih eksperimental.

## Lisensi

**Functional Source License 1.1, ALv2 Future License (FSL-1.1-ALv2). BUKAN open source penuh.** Boleh dipakai, diubah, dan dibagikan untuk apa pun **kecuali produk yang bersaing dengan raea**. Tiap versi menjadi Apache-2.0 dua tahun setelah rilis. Bagian pihak ketiga tetap di lisensinya masing-masing. Membuat video dengan raea (termasuk Shorts monetisasi) bukan "produk pesaing" — tapi jangan fork lalu jual sebagai engine pesaing. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Kebutuhan

- GPU dengan driver DirectX 12 atau Vulkan (laptop user RTX 3050 memenuhi syarat).
- App raea (Mac/Windows/Linux) atau CLI: `curl -fsSL https://raea.io/install | sh` (Linux/macOS) / `irm https://raea.io/install.ps1 | iex` (PowerShell Windows). Installer menaruh perintah `raea` + skill agen di `~/.claude/skills`.
- Build dari source butuh Rust + Bun + CMake (tidak disarankan; pakai rilis).
- App + engine gratis, tanpa akun. Pro (cloud storage, search lintas komputer, publishing) dan Team (maks. 5 orang) berbayar — tidak dibutuhkan untuk render lokal.

## Cara install & pakai

```bash
curl -fsSL https://raea.io/install | sh   # Linux/macOS
# Windows PowerShell:
# irm https://raea.io/install.ps1 | iex
```

Komposisi adalah komponen React yang menggambar satu frame untuk satu momen (mirip Remotion):

```jsx
import { AbsoluteFill, Composition, interpolate, registerRoot, useCurrentFrame } from "raea";

function Hello() {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ background: "#000", color: "#fff", fontSize: 120,
    opacity: interpolate(f, [0, 20], [0, 1]) }}>Hello</AbsoluteFill>;
}
registerRoot(() => <Composition id="hello" component={Hello} width={1920} height={1080} fps={30} durationInFrames={90} />);
```

```bash
raea render hello.tsx -o hello.mp4
raea init            # proyek baru
raea check hello.mp4 # cek mutu: teks terpotong, kontras rendah, area tak aman, freeze, loudness
raea cut <video>     # potong footage berdasarkan apa yang diucapkan di dalamnya
raea guide           # cetak standar mutu + panduan pitch/explainer/story/game/motion/musik/layout
```

### Yang bisa dilakukan

- **Video & motion graphics.** Layout, teks, Tailwind, SVG, animasi — dicomposite di GPU, encode hardware kalau mesin mendukung. `raea cut` memotong footage berdasarkan ucapan; `raea check` menangkap teks terpotong, kontras rendah, unsafe area, freeze, dan masalah loudness **sebelum** ada yang menonton.
- **Game.** Input, fisika, suara, 3D — main live (`raea play`), ekspor sebagai program sendiri (`raea export-game`).
- **3D.** Scene TypeScript di atas Bevy 0.20: kamera, cahaya, material, model glTF, Gaussian splats, plugin Bevy. Scene React Three Fiber jalan di dalam `<R3F>`; script three.js jalan di dalam `<Three program>`.
- **Suara.** Satu mixer untuk live + render offline; instrumen + efek; model lokal untuk foley dan not instrumen.
- **Dibuat untuk agen.** Semua yang digambar tetap bisa di-query sebagai data — agen bisa render satu frame, melihatnya, dan memperbaiki tanpa manusia di loop. Timeline bisa diedit tangan (trim, split, speed curve, freeze frame, key) ala CapCut; scene 3D bisa dijelajahi dan dikomentari.

## Kapan cocok / tidak cocok

**Cocok:**
- Alternatif Remotion/HyperFrames yang **jauh lebih cepat** (klaim repo: 90 frame di Apple Silicon ~1 detik) + cek mutu otomatis `raea check` — menutup celah **rendering/compositing kurang** (kecepatan + gerbang mutu).
- Shot 3D (Bevy/glTF/splat/R3F) yang berat untuk headless Chrome.
- Eksperimen: coba satu proyek kecil, bandingkan kecepatan + kualitas dengan jalur HyperFrames/Remotion yang sudah ada.

**Tidak cocok:**
- **Jangan pindahkan produksi ke raea sekarang.** Repo menyatakan sendiri masih tidak stabil, terutama Linux/Windows. Jalur utama tetap HyperFrames/Remotion; raea adalah jalur eksperimen sampai ada rilis stabil + bukti render di laptop user.
- Butuh GPU — tidak ada jalan di VM ini.
- Fitur Pro/Team (cloud, publishing) berbayar; dan ada layanan hosted opsional (Content Credentials signing) yang bukan bagian repo — build publik mematikannya.

## SOP keamanan

- Jangan jalankan installer `curl | sh` tanpa memeriksa dulu isi script installer di `https://raea.io/install` (baca sebelum eksekusi) — aturan umum untuk semua installer pipe-to-shell.
- `RAEA_OFFLINE=1` menolak semua akses jaringan (repo: raea tidak mengirim telemetri/crash report/update check sendiri; yang sampai ke jaringan hanya yang diminta: URL remote di komposisi, model yang diunduh saat pertama pakai, langkah `raea gen` pada provider yang kuncinya dipegang user).
- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret yang terlibat kecuali key provider opsional untuk `raea gen` — **jangan tulis key apa pun di file proyek**.
