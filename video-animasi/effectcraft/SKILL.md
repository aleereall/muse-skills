# EffectCraft — Compositor Motion Graphics & VFX Gaya After Effects (Rust, Open Source)

> **PANDUAN SAJA — tidak jalan di VM ini.** Aplikasi desktop; render berat jalan di laptop user (Windows x64). Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).

## Apa itu

EffectCraft adalah compositor motion graphics dan visual effects open-source bergaya Adobe After Effects, ditulis dari nol dalam Rust murni. Dibangun untuk animated titles, motion graphics, dan compositing: komposisi dari layer, animasi keyframe, tumpukan efek, kamera 3D, dan render queue — plus satu hal yang tidak dimiliki pesaing gratis lain: **bisa dikendalikan agen AI lewat CLI dan MCP**.

- Repo resmi: https://github.com/storytold/effectcraft
- Situs: https://getartcraft.com/apps/effectcraft
- Status repo (diverifikasi 2026-12-01, langsung dari halaman GitHub): publik, dibuat 2026-10-01, ~9.438 stars, ~4.767 forks, 5.664 commit, 32 rilis, tidak diarsipkan. Rilis terbaru v0.23.1 (10 November 2026).
- Bagian dari keluarga ArtCraft (PhotoCraft, FilmCraft, VectorCraft, dll.) — semuanya Rust, semuanya gratis dan open source.

## Kenapa skill ini ada — celah yang ditutup

Koleksi selama ini tidak punya compositor layer-based sama sekali: motion dibuat lewat kode (GSAP/Remotion/Motion Canvas) atau Blender. Akibatnya gerak yang "kaku" dan transisi yang "kasar" sulit diperbaiki secara visual — tidak ada Graph Editor untuk mengutak-atik kurva easing, tidak ada Easy Ease satu tombol, tidak ada preview efek berlapis. EffectCraft menutup celah itu: kurva easing bisa digeser pakai mouse, transisi punya 308 efek bawaan, dan semuanya tetap bisa digerakkan agen lewat CLI/MCP (bukan cuma lewat GUI).

## Lisensi

**Dual MIT atau Apache-2.0, pilih salah satu.** Gratis untuk komersial, tanpa batas. (Terverifikasi dari README resmi, 2026-12-01.)

Catatan: nama, wordmark, dan logo ArtCraft adalah merek dagang tim ArtCraft, bukan bagian lisensi — fork dan versi modifikasi wajib menghapusnya. Font, ikon, dan aset bawaan lain punya lisensinya masing-masing, terdaftar di `ATTRIBUTION.md` repo.

## Kebutuhan

- Windows x64 (MSI atau portable zip), macOS universal, Linux (AppImage/Flatpak/deb/rpm/tar.gz), atau build web (WebAssembly). Laptop user (Ryzen 5, RTX 3050, 16 GB) lebih dari cukup; README tidak mensyaratkan GPU diskret khusus.
- Tidak butuh API key, akun, atau secret apa pun. Tanpa telemetri; tanpa akses jaringan kecuali diminta.
- Build dari source butuh Rust 1.95+ (tidak perlu — pakai installer rilis).

## Cara install & pakai

Unduh dari halaman rilis GitHub atau getartcraft.com. Windows: `effectcraft-<ver>-windows-x64.msi` (install per-user default ke `%LOCALAPPDATA%\Programs\ArtCraft\EffectCraft`, tanpa prompt admin) atau `effectcraft-<ver>-windows-x64-portable.zip`. Setiap rilis disertai `SHA256SUMS.txt` — cek checksum sebelum install.

### Alur kerja dasar (GUI)

1. Buat komposisi (mis. 1080x1920, 30 fps untuk Shorts), tambah layer: solid, shape, teks, footage, komposisi bersarang, null, adjustment layer, kamera, lampu.
2. Animasikan properti dengan keyframe: linear, Bezier, hold, auto/continuous Bezier, roving; **Easy Ease (F9)**; dialog Keyframe Velocity & Interpolation; **Graph Editor** (grafik value dan speed, handle bisa digeser) — di sinilah gerak kaku diperbaiki.
3. Tumpuk efek (308 bawaan): blur/sharpen, color correction (Curves, Levels, Hue/Saturation, panel color-grading penuh), distort (Warp, Bulge, Turbulent Displace), generate (Fractal Noise, Gradient Ramp, Write-on, Audio Spectrum), keying, matte, noise & grain, simulasi (Particle Emitter 3D, Rainfall, Shatter, Card Dance, Caustics, Wave World), stylize (Glow), time (Echo, Posterize Time, Timewarp), transisi, plus 9 Layer Style (Drop Shadow, Inner/Outer Glow, Bevel & Emboss, dst.).
4. Teks: text animator dengan range selector, panel Character/Paragraph, shaping font apa pun yang terinstall.
5. Ekspresi JavaScript: `wiggle`, `loopOut`, `thisComp.layer("…")`, matematika vektor — dengan pick-whip dan editor inline.
6. 3D klasik: layer 3D, kamera satu/dua node dengan depth of field, lampu (parallel, spot, point, ambient) dengan soft ray-traced shadow, tool orbit/pan/dolly.
7. Render lewat Render Queue: H.264 MP4, ProRes MOV (Proxy s.d. 4444 XQ + alpha), HEVC Main/Main 10, AV1 MP4, WebM (VP9/AV1 + Opus), PNG/JPEG/TIFF/Targa/EXR sequence, GIF, WAV/AIFF. Semua encoder murni Rust — **tidak ada FFmpeg di dalam**.

### Alur kerja agen (CLI / MCP) — yang membedakan skill ini

```bash
# Render satu komposisi tanpa buka GUI
effectcraft-cli render --comp Main --out main.mp4

# Ubah properti lewat satu perintah (JSON output)
effectcraft-cli set Main '#1' transform/position '[100,360]' --time 0 main.ecproj --save

# Ekspor ke Lottie
effectcraft-cli exec file.exportLottie '{"comp":"Main","path":"main.json"}' main.ecproj

# MCP server (stdio), headless atau bridge ke aplikasi yang sedang jalan
effectcraft-cli mcp
effectcraft-cli mcp --bridge 9877
```

Proyek disimpan sebagai `.ecproj` — JSON berversi yang bisa dibaca manusia dan di-diff di version control. Repo sudah membawa `.mcp.json`, `AGENTS.md`, dan `CLAUDE.md` siap pakai. Lottie bisa import dan export dua arah.

## Status kematangan — BACA DULU (alpha)

EffectCraft sangat muda dan README-nya sendiri jujur soal ini (diverifikasi 2026-12-01):

- Commit pertama 1 Oktober 2026. Status **alpha**: ~91% fitur yang dilacak sudah ada, tapi baru ~45% jalan menuju siap produksi profesional.
- **Belum direkomendasikan untuk kerja klien produksi.** Fidelity render masih disempurnakan; tes otomatis baru fokus ke komposisi kecil.
- **macOS adalah platform paling teruji.** Pengguna Linux dan Windows pernah kena bug interaksi dasar — tim menyatakan itu yang diperbaiki duluan.
- Tidak bisa membuka file `.aep`/`.aepx` dan tidak menjalankan plug-in After Effects SDK.
- Roto Brush (model MobileSAM, unduhan opsional 40 MB) dan face tracking (MediaPipe Face Landmarker, 3,8 MB) masih baru dan sedang dievaluasi.

SOP: pakai untuk eksperimen, Shorts sendiri, dan pipeline yang dikendalikan agen — bukan untuk proyek klien dengan deadline. Simpan tiap komposisi sebagai `.ecproj` dan ekspor frame tes sebelum render panjang. Kalau satu versi crash di Windows, laporkan bug dan coba rilis berikutnya (rilis datang tiap beberapa hari).

## Kapan cocok / tidak cocok

**Cocok:**
- Memperbaiki gerak kaku: Graph Editor + Easy Ease + ekspresi `wiggle`/`loopOut` untuk follow-through dan overshoot.
- Transisi dan title sequence Shorts vertikal: efek transisi, text animator, shape layer (trim paths, repeater, wiggle).
- Compositing berlapis di atas render Blender (footage + teks + glow + grading) tanpa After Effects.
- Pipeline yang digerakkan agen: tulis `.ecproj` atau perintah CLI, render headless, cek frame, iterasi — tanpa klik GUI.
- Ekspor animasi ke web/aplikasi lewat Lottie.

**Tidak cocok:**
- Proyek klien produksi yang tidak boleh gagal (masih alpha — lihat di atas).
- Membuka file After Effects lama (`.aep`) — tidak didukung.
- Compositing node-based ala Nuke (itu ranah Natron) atau render 3D fotoreal (itu ranah Blender/Cycles).
- Render di VM ini — tidak bisa.

## Jangan tertukar

- **`effectcraft-motion-skills`** (folder `video-animasi/effectcraft-motion-skills/`, hanya `riset.md`, 2026-11-26): skill Claude oleh kasfulk (43 stars) yang mengubah spec JSON menjadi video lewat `ecm` CLI di atas EffectCraft. Itu wrapper sempit untuk reel data/infografis — **bukan skill aktif** (tidak ada di `custom-skills/`). Skill ini (`effectcraft`) adalah aplikasinya sendiri: GUI + CLI + MCP + 308 efek. Keduanya komplementer, bukan duplikat.
- **`claude-motion`** (whaleyxbt): toolkit motion di atas Remotion, bukan EffectCraft.

## SOP keamanan

- Unduh hanya dari rilis resmi GitHub (`github.com/storytold/effectcraft/releases`) atau getartcraft.com; verifikasi SHA256.
- Tes di komposisi kosong dulu; jangan langsung tempel ke proyek yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- File `.ecproj` adalah JSON lokal biasa; periksa isinya sebelum membuka file dari sumber tak dikenal.
