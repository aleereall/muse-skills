# Malt — Renderer Real-Time NPR / Anime untuk Blender

> **PANDUAN SAJA — tidak jalan di VM ini.** Butuh Blender + OpenGL 4.5 + GPU; render jalan di laptop user. Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).

## Apa itu

Malt adalah framework rendering real-time open source untuk animasi dan ilustrasi, yang dirancang khusus untuk **stylized / non-photorealistic rendering (NPR)** — toon shading, garis outline, dan look anime — di dalam Blender lewat add-on BlenderMalt. Bukan path tracer fotoreal: ia menukar fotorealisme dengan kontrol gaya penuh lewat shader GLSL dan pipeline Python yang bisa ditulis sendiri.

- Repo resmi: https://github.com/bnpr/Malt
- Docs: https://malt3d.com
- Status repo (diverifikasi 2026-12-01, langsung dari halaman GitHub): publik, dibuat 2020-05-11, ~1.159 stars, 90 forks, 1.351 commit, 17 rilis, tidak diarsipkan, branch default Development. Rilis rolling terbaru `Release-latest` 16 November 2026 (pre-release, build otomatis dari Development).

## Kenapa skill ini ada — celah yang ditutup

User membuat konten anime dan karakter blocky bergaya toon — tapi selama ini rendernya hanya Eevee/Cycles. Eevee bisa toon lewat Shader to RGB, tapi butuh node yang dirangkai manual per material dan hasilnya terbatas. Malt menutup celah **kualitas render stilasi**: pipeline NPR bawaan (toon shading, rim light, soft edge, light groups, line rendering), real-time (preview = hasil render), dan shader yang bisa dikustom per shot. Untuk Shorts anime/blocky, ini lompatan look yang paling murah — tanpa farm render, tanpa menunggu path tracing.

## Lisensi

**MIT menurut README resmi** ("Free and Open Source. MIT License."). (Terverifikasi dari README, 2026-12-01.)

**Catatan kritis:** field lisensi di halaman GitHub tercatat `NOASSERTION` — deteksi otomatis GitHub tidak menegaskan MIT dari file `LICENSE` di repo. Sebelum memakai untuk kerja komersial, baca file `LICENSE` di repo dan pastikan isinya memang MIT. Gratis untuk dipakai; verifikasi lisensi adalah langkah wajib, bukan formalitas.

## Kebutuhan

- OpenGL 4.5, "latest Blender stable release" (per README), Windows atau Linux. **GPU diskret sangat disarankan** — RTX 3050 user memenuhi (OpenGL 4.6).
- Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

1. Buka halaman Releases GitHub (`github.com/bnpr/Malt/releases`), unduh **`BlenderMalt-Windows.zip`** dari rilis `Release-latest` (paling baru, 16 Nov 2026).
2. Di Blender: `Edit > Preferences > Add-ons > Install...`, pilih zip-nya, centang **BlenderMalt** untuk mengaktifkan.
3. Ganti Render Engine ke **Malt** di Properties > Render. Pipeline NPR bawaan langsung aktif; material dan lampu diatur lewat node Malt.
4. Pelajari pipeline lewat docs (malt3d.com), playlist tutorial di README, dan sample files repo.

### Yang bisa diatur (kenapa ini bukan sekadar "filter toon")

- **Stylized shading:** toon ramp, rim light, soft edge — per material, bukan filter global.
- **Light groups:** lampu dikelompokkan per fungsi (key/fill/rim) dan dikontrol terpisah.
- **Line rendering:** garis outline ala anime, dengan kontrol ketebalan dan gaya.
- **GLSL + Python sebagai warga kelas satu:** pipeline render ditulis sebagai kode — auto-reload saat file berubah, integrasi VSCode dengan autocompletion GLSL, node Blender digenerate otomatis dari fungsi GLSL, UI otomatis untuk parameter shader/pipeline.
- **Real-time:** viewport dan render final memakai jalur yang sama — yang terlihat di viewport adalah yang keluar di render.

### Resep look anime/blocky (titik awal)

1. Scene karakter blocky (seperti proyek Roblox user) → engine Malt → pipeline NPR bawaan.
2. Material: toon ramp 2–3 tingkat + rim light tipis untuk memisahkan karakter dari background.
3. Line rendering aktif untuk outline karakter (ketebalan kecil, warna gelap — bukan hitam pekat).
4. Light groups: key hangat, fill dingin, rim dari belakang — tiga arah, jangan satu lampu datar.
5. Render tes 1 frame, bandingkan dengan Eevee: kalau Malt terlihat "datar", naikkan kontras ramp dan perkuat rim, jangan tambah lampu.

## Peringatan versi Blender — BACA DULU

- README mensyaratkan **"latest Blender stable release"**, tapi tag rilis berversi terakhir adalah `blender-5.0-last-version` (29 Mar 2026); sebelumnya `blender-4.5` (Des 2025). Build rolling `Release-latest` (16 Nov 2026) kemungkinan mengikuti Blender terbaru, **tapi dukungan Blender 5.3.0 user belum terkonfirmasi eksplisit dari halaman rilis**.
- Semua rilis berlabel **pre-release**.
- SOP: uji di scene kosong Blender 5.3.0 dulu — install add-on, ganti engine ke Malt, render 1 frame. Kalau add-on gagal aktif/error, **jangan paksa**: fallback ke Blender 5.2 LTS (juga dipakai resmi oleh BlendLuxCore) dan uji lagi di sana. Laporkan hasil ujinya sebelum dipakai di proyek berjalan.

## Kapan cocok / tidak cocok

**Cocok:**
- Anime, toon, cel-shading, ilustrasi bergerak — semua konten stilasi user.
- Karakter blocky (Roblox-style): outline + toon ramp membuat bentuk terbaca jauh lebih baik daripada shading Eevee standar.
- Iterasi cepat: real-time berarti look bisa diutak-atik sambil menonton, bukan render-tunggu-lihat.
- Technical artist yang mau menulis shader/pipeline sendiri (GLSL + Python).

**Tidak cocok:**
- Fotorealisme, caustics, pantulan fisik akurat — itu Cycles/LuxCore (dan jauh lebih lambat).
- Scene yang butuh path tracing (interior arsitektur, produk kaca/logam).
- Pengguna yang mau "klik-render-jadi" tanpa menyentuh shader — Malt ditujukan untuk advanced user/technical artist (kata README sendiri).
- Render di VM ini — tidak bisa.

## SOP keamanan

- Unduh hanya dari rilis resmi GitHub `bnpr/Malt`; jangan pakai build dari sumber lain.
- Tes di scene kosong + Blender versi yang didukung dulu (lihat peringatan versi di atas); jangan langsung tempel ke proyek berjalan.
- Shader GLSL dari sumber tak dikenal bisa berisi kode berbahaya — periksa sebelum dipakai; tulis sendiri atau pakai sample resmi.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
