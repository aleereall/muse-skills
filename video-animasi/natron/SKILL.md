# Natron — Compositor Video Node-Based (Gaya Nuke/Fusion, Open Source)

> **PANDUAN SAJA — tidak jalan di VM ini.** Aplikasi desktop Qt + OpenGL; render jalan di laptop user (Windows 10+). Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).

## Apa itu

Natron adalah compositor video node-based gratis dan open source — sekelas Foundry Nuke dan Blackmagic Fusion, bukan editor timeline. Footage dan render disambung sebagai node dalam graph: keying, tracking, rotoscoping, merge, color grading, dan finishing, lalu di-render. Satu-satunya compositor node-based gratis yang masih hidup di koleksi ini.

- Repo resmi: https://github.com/NatronGitHub/Natron
- Situs: https://natrongithub.github.io — Dokumentasi: https://natron.readthedocs.io
- Status repo (diverifikasi 2026-12-01, langsung dari halaman GitHub): publik, ~5.789 stars, 463 forks, 16.816 commit, 28 rilis, tidak diarsipkan, branch default RB-2.6.

## Kenapa skill ini ada — celah yang ditutup

Ini penutup celah **compositing dan color grading** yang paling besar. Selama ini finishing video hanya mengandalkan FFmpeg filter dan color tool bawaan Blender — tidak ada pipeline warna linear 32-bit float, tidak ada manajemen warna OCIO/ACES, tidak ada node graph untuk menggabungkan render 3D + teks + glow + grain secara terkontrol. Natron membawa ketiganya, plus render headless lewat CLI sehingga bisa dipanggil dari script (termasuk dari agen).

## Lisensi

**GPL-2.0.** Gratis untuk komersial, tanpa batas. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

Output video yang dihasilkan bukan kena GPL — GPL mengikat programnya, bukan karyanya.

## Kebutuhan

- Windows 10 atau lebih baru (64-bit), macOS 14+, atau Linux (glibc 2.34+, mis. Ubuntu 22.04+). Laptop user (Windows, RTX 3050) memenuhi dengan longgar.
- Viewer butuh OpenGL 2.0 (hampir semua GPU 15 tahun terakhir punya); ada mode software OpenGL kalau driver tidak memadai (jauh lebih lambat).
- Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

Binary di halaman Releases GitHub atau situs Natron: Linux `.tar.xz` portabel, Windows `Setup.exe` atau `.zip` portabel, macOS `.dmg`. Alternatif Linux: `flatpak install fr.natron.Natron`.

### Alur kerja dasar (node graph)

1. **Read** footage/render (PNG/EXR sequence dari Blender, MP4, dsb.) → **Merge** di atas background → **Grade** → **Write**.
2. **Color:** pipeline linear float 32-bit; manajemen warna via **OpenColorIO** (config ACES dsb. — lihat skill `video-encoding-quality` untuk konteks warna; Natron memuat config OCIO yang sama). Node Color: Grade, ColorLookup, HueCorrect, dan plugin G'MIC.
3. **Keying & matte:** Keyer, ChromaKey, dan rotoscoping/rotopaint dengan tracker 2D bawaan.
4. **Efek & finishing:** plugin OpenFX bawaan — OpenFX-IO, OpenFX-Misc, OpenFX-G'MIC, OpenFX-Arena — plus dukungan plugin OpenFX komersial (RE:Vision Effects, Boris FX Sapphire, Neat Video denoiser). Glow, blur, grain, vignette, dan sharpen untuk finishing Shorts.
5. **Animasi:** keyframe dengan **Curve Editor** dan **Dope Sheet** — kurva easing bisa diedit visual, sama pentingnya dengan Graph Editor di EffectCraft/Friction.
6. **Render:** GUI dengan RAM/disk cache dan playback real-time, atau **headless lewat command line** untuk batch/render farm:
   ```bash
   Natron -b -w Write1 project.ntp  # contoh pola; cek `Natron --help` untuk flag persis di versi terpasang
   ```
   Project tersimpan sebagai XML (`.ntp`) yang bisa dibaca/diedit manusia.
7. **Python scripting:** ekspresi parameter, user parameter, node group sebagai script Python, callback, dan PySide untuk ekstensi GUI. PyPlug komunitas tersedia di `github.com/NatronGitHub/natron-plugins`.

### Resep finishing Shorts (Blender → Natron)

1. Render dari Blender sebagai **EXR multi-layer** (atau PNG 16-bit) — jangan MP4 dulu, supaya grading tidak mengolah warna yang sudah dikompres.
2. Di Natron: Read EXR → Grade (lift/gamma/gain, saturasi) lewat view OCIO → Glow tipis + grain halus → Sharp ringan → Write ke ProRes/H.264 master.
3. Bandingkan sebelum/sesudah dengan node Switch; cek histogram/scope di viewer.
4. Master final diukur kualitasnya dengan VMAF (lihat `video-encoding-quality`) sebelum upload.

## Status kematangan — BACA DULU

Jujur, Natron bukan proyek yang melesat — tapi juga bukan mati:

- **Rilis stabil terakhir 2.5.0 (November 2022)** di situs resmi. Cabang 2.6 aktif: snapshot `natron_testing` 27 November 2026 (di GitHub terbaru saat itu Linux; build Windows/macOS mengikuti lewat situs/rilis).
- README resmi menyatakan **"Natron is looking for developers and maintainers!"** — tim kecil, rilis lambat, dukungan Qt6 (cabang RB-2.7) masih in progress.
- Meski begitu: commit masuk sampai akhir November 2026, 2.6 memperbaiki banyak hal dari 2.5, dan tidak ada pengganti gratis lain di kelasnya (Nuke/Fusion berbayar; EffectCraft layer-based, bukan node-based).

SOP: pakai **snapshot 2.6** terbaru untuk Windows 10+; kalau menemui crash, jatuh kembali ke **2.5.0 stabil**. Simpan sering (auto-save ada, tapi jangan mengandalkannya buta). Untuk proyek klien, uji dulu satu shot penuh end-to-end sebelum komit.

## Kapan cocok / tidak cocok

**Cocok:**
- Finishing & grading: menyatukan render Blender + teks + efek jadi satu gambar yang konsisten warnanya (OCIO/ACES, float 32-bit).
- Compositing node-based: keying, rotoscoping, tracking, multi-layer EXR (pass diffuse/gloss/AO dari Cycles digabung manual).
- Render batch/headless dari script atau agen.
- Belajar workflow ala Nuke tanpa biaya — skill node graph-nya transferable.

**Tidak cocok:**
- Motion graphics layer-based dan animasi teks cepat (itu EffectCraft/Friction — lebih langsung).
- Editing video multi-track (itu editor NLE; Natron compositor, bukan editor).
- Proyek yang butuh dukungan vendor cepat kalau ada bug (tim kecil, rilis lambat — lihat di atas).
- Render di VM ini — tidak bisa.

## Jangan tertukar

Repo Natron membawa folder `skills/natron-maintainer` — itu skill untuk **maintainer C++** proyek Natron, bukan skill pemakaian Natron. Abaikan folder itu saat memakai Natron sebagai artis.

## SOP keamanan

- Unduh hanya dari rilis resmi GitHub atau natrongithub.github.io (atau Flatpak resmi `fr.natron.Natron`).
- Tes di proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Plugin OpenFX pihak ketiga (terutama komersial/bajakan) bisa membawa lisensi dan risiko sendiri — pakai hanya plugin dari sumber resmi.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
