# Friction — Aplikasi Motion Graphics 2D (Vektor + Raster, Open Source)

> **PANDUAN SAJA — tidak jalan di VM ini.** Aplikasi desktop Qt; render jalan di laptop user (Windows). Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).

## Apa itu

Friction adalah aplikasi motion graphics 2D untuk membuat animasi vektor dan raster buat web dan video — keyframe di timeline, graph editor, efek, dan ekspresi, tanpa menulis kode. Fork dari enve (Februari 2023) yang diteruskan dan dimatangkan sampai 1.0.

- Repo resmi: https://github.com/friction2d/friction
- Situs & dokumentasi: https://friction.graphics — https://friction.graphics/documentation/
- Status repo (diverifikasi 2026-12-01, langsung dari halaman GitHub): publik, dibuat 2023-03-02, ~2.142 stars, 113 forks, 5.031 commit, 18 rilis, tidak diarsipkan. v1.0.0 RC3 31 Des 2025, stabil awal Januari 2026; rilis terbaru 9 Nov 2026.

## Kenapa skill ini ada — celah yang ditutup

Sama seperti EffectCraft, Friction menutup celah "tidak ada alat motion visual" di koleksi — tapi dari sisi yang berlawanan: **ini pilihan yang stabil dan matang hari ini**. Motion 2D (logo, teks kinetik, infografis, shape) selama ini dibuat lewat kode GSAP/Remotion; di Friction, bentuk digambar, keyframe ditaruh di timeline, kurva easing digeser di graph editor, hasilnya langsung terlihat. Cocok untuk Shorts edukasi/infografis yang isinya bentuk + teks bergerak.

## Lisensi

**GPL-3.0-only.** Gratis untuk komersial, tanpa batas ukuran tim. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

Arti praktis GPL di sini: programnya bebas dipakai untuk kerja berbayar; kewajiban GPL baru muncul kalau memodifikasi dan mendistribusikan programnya sendiri. Video/animasi yang dihasilkan adalah karya user, bukan kena GPL.

## Kebutuhan

- Windows, macOS, atau Linux. Minimum: RAM 4 GB, CPU x86_64 AVX dual-core (Intel Sandy Bridge ke atas). Render memakai CPU + GPU lewat library grafis Skia.
- Laptop user (Ryzen 5, RTX 3050, 16 GB) jauh di atas minimum.
- Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

Unduh dari halaman Releases GitHub (`github.com/friction2d/friction/releases`) atau friction.graphics. Windows: `friction-<ver>-setup-win64.exe` (installer) atau `friction-<ver>-windows-x64.7z` (portabel). Setiap rilis disertai checksum SHA256 (ditandatangani PGP) — cek sebelum install.

### Alur kerja dasar

1. Buat scene (mis. 1080x1920, 30 fps), gambar atau impor bentuk vektor (SVG) / gambar raster / footage.
2. Animasikan di timeline multi-scene: keyframe per properti, **graph editor** untuk kurva easing, pivot, snapping, grid & gizmo (baru di 1.0).
3. Tambah efek (daftar lengkap di dokumentasi: Effects, Shader Effects — catatan: shader effect masih eksperimental) dan **ekspresi ECMAScript** untuk gerak prosedural (mis. osilasi, loop).
4. Atur timing antar-scene dan transisi; pakai bookmark dan render queue untuk beberapa output sekaligus.
5. Ekspor:
   - **Video:** H.264 (baseline/main/high), ProRes (proxy s.d. 4444/xq), AV1 (main/high/professional), VP9, MPEG4, VC1 — dengan profil codec yang bisa dipilih.
   - **Web:** SVG animasi (SMIL) — untuk logo/banner web.
   - Image sequence (PNG dsb.) untuk dibawa ke compositor lain.

Dokumentasi resmi mencakup: User Interface, Usage, Export, Shortcuts, Tips, Animation techniques, Expressions, Effects, Shader Effects, FAQ.

## Kapan cocok / tidak cocok

**Cocok:**
- Motion graphics 2D: teks kinetik, logo bergerak, infografis animasi, shape & ikon bergerak untuk Shorts.
- Gerak halus yang diatur visual: graph editor + ekspresi, tanpa menulis kode animasi.
- Aset web: ekspor SVG animasi (SMIL) untuk situs/aplikasi.
- Kerja harian yang butuh alat stabil — ini satu-satunya motion app gratis di koleksi yang sudah 1.0.

**Tidak cocok:**
- Compositing berlapis ala After Effects dengan 300+ efek dan kamera 3D (itu EffectCraft; Friction 2D dan efeknya lebih sedikit).
- Compositing node-based / grading film (itu Natron).
- Animasi 3D / karakter (itu Blender; Friction tidak punya rig 3D).
- Render di VM ini — tidak bisa.

## Friction vs EffectCraft — jangan dianggap duplikat

Keduanya aplikasi motion, tapi beda peran:

| | Friction | EffectCraft |
|---|---|---|
| Fokus | 2D vektor-first (bentuk, teks, SVG) | Layer-based ala AE (footage, teks, shape, 3D) |
| Kematangan | **1.0 stabil** (2026) | **Alpha** (Okt 2026) |
| Efek | Puluhan efek + shader (eksperimental) | 308 efek + 9 layer style |
| Kamera 3D | Tidak ada | Ada (kamera + lampu + DOF) |
| Dikendalikan agen | Tidak (GUI saja) | Ya (CLI + MCP + `.ecproj` JSON) |
| Ekspor web | SVG animasi (SMIL) | Lottie JSON |

Aturan praktis: **Friction untuk kerja 2D harian yang harus jadi; EffectCraft untuk compositing + pipeline agen + efek berat.** Kalau satu shot butuh keduanya, render dari Friction sebagai footage lalu comp di EffectCraft/Natron.

## Peringatan jujur

- Catatan rilis 0.9.6 menyebut "Friction is beta quality software, expect issues and missing/broken features" — itu sebelum 1.0. Di 1.0 sebagian besar sudah dibereskan, tapi tetap: simpan sering, dan uji ekspor pendek sebelum render panjang.
- Impor SVG dari Illustrator dkk. kadang bermasalah (CSS stylesheet tidak didukung saat impor; gradien SVG kadang tidak masuk dengan benar). Kalau SVG impor rusak, sederhanakan dulu di Inkscape atau gambar ulang bentuknya di Friction.
- Shader effect masih eksperimental dan bisa menimbulkan masalah — hindari untuk render final sampai teruji.

## SOP keamanan

- Unduh hanya dari rilis resmi GitHub atau friction.graphics; verifikasi checksum SHA256.
- Tes di proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
