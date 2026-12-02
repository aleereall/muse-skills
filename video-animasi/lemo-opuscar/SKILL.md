# Lemo OpusCar — Produksi Film Pendek via Claude Opus

> **PANDUAN SAJA — tidak jalan di VM ini, butuh Claude (Opus 5.5 direkomendasikan), 1 film ~30–60 menit + token besar.**

## Apa itu

Lemo OpusCar adalah framework/workflow untuk memproduksi film pendek
dengan Claude (Opus) sebagai "director" — dari cerita, storyboard,
adegan, sampai perakitan akhir.

- **Repo resmi:** https://github.com/lemomo-ai/lemo-opuscar
- **Status (28 Nov 2026, halaman repo GitHub):** ~22.172 stars, ~2.889 fork,
  dibuat 2026-09-26 · **99 gaya film** dalam 15 kategori (naik dari 66 jadi
  99 pada 12 Nov 2026) · tiap gaya punya film demo yang dibuat seluruhnya
  dari kode, tanpa video model.
- **Jalur:** workflow berbasis Claude (Opus). Bukan MCP murni — baca
  README repo untuk prasyarat dan arsitektur pastinya.
- **Butuh GPU:** tidak langsung (proses lewat API Claude), tapi
  **butuh Claude** — Opus 5.5 direkomendasikan (gaya-gaya di-tune dengan
  Opus 5.5; rilis terakhir diaudit dengan Claude Fable 5.2). **Koreksi
  28 Nov 2026:** SKILL.md ini sebelumnya menulis "butuh Claude Opus 5.5"
  seolah syarat mutlak — README resmi bilang **Claude Fable, Opus, dan
  Sonnet semuanya bisa**, dengan effort di-set high (`/effort high` di
  Claude Code). Model lain belum tentu mereproduksi gaya dengan baik.
- **Butuh API key / akun:** ya — akun Anthropic / akses Claude dengan
  kuota Opus.
- **Lisensi — KOREKSI 28 Nov 2026 (file `LICENSE` repo, sistem REUSE):**
  bukan satu lisensi saja — **kode MIT** (`core/`, `tools/`, `styleboard/`,
  `plugin/`, kode tiap demo); **dokumentasi CC BY-NC 4.0** (semua file
  `*.md` + prompt image-generation); **film/picture demo CC BY 4.0**.
  SKILL.md ini sebelumnya menulis "Dokumentasi CC BY-NC 4.0 = tidak boleh
  dipakai komersial tanpa izin" — itu **menyesatkan**: `LICENSE` memberi
  **izin tambahan** untuk membaca, mengikuti, menyalin, dan mengadaptasi
  docs demi membuat film sendiri (**termasuk film komersial/klien**),
  dan "Films you make with the library are yours, commercial films
  included, and need no credit". Yang tetap butuh lisensi komersial
  terpisah (email lemomo.studio@gmail.com): menjual docs itu sendiri atau
  memasukkannya ke produk/layanan komersial. **Pengecualian tanpa lisensi
  sama sekali:** 6 track narasi demo (TTS Edge/Doubao), karakter Clawd
  (milik Anthropic), dan merek/antarmuka pihak ketiga yang digambar ulang.
  Lisensi GitHub tercatat `NOASSERTION` karena file `LICENSE`-nya kustom
  multi-lisensi — bukan berarti tanpa lisensi.

## Biaya & waktu — perkiraan kasar

- **1 film ≈ 30–60 menit** waktu proses (bukan durasi film) **+ token
  besar**. Ini bukan tool sekali klik — siapkan budget token dan
  jangan jalankan tanpa memantau pemakaian.
- Estimasi token/biaya sebelum produksi massal dengan 1 film percobaan
  pendek.

## Install (di mesin sendiri — BUKAN VM ini)

1. Baca README + docs repo sampai habis (perhatikan lisensi di atas:
   kode MIT, docs CC BY-NC 4.0 + izin tambahan untuk bikin film komersial,
   film demo CC BY 4.0).
2. Siapkan akses Claude (Opus 5.5 direkomendasikan; Fable/Sonnet bisa, effort high).
3. **Cara install yang direkomendasikan README** (bukan sekadar clone):
   `claude plugin marketplace add lemomo-ai/lemo-opuscar` lalu
   `claude plugin install lemo-opuscar@lemolab`. Alternatif: clone repo
   (`git clone https://github.com/lemomo-ai/lemo-opuscar.git`), film masuk
   ke `films/<nama>/` di dalam repo.
4. Prasyarat mesin (README, "Before you start"): **Node 20+, ffmpeg 7+,
   Python 3.11+** (atau `uv`). Ubuntu 24.04 bawa ffmpeg 6.1 — terlalu tua,
   pakai static build. Output default 1920×1080 @ 24 fps. Tiga gaya butuh
   image generator sendiri (Manga Panels, Text Flash Cuts, Comic History
   Cartoon — ditandai ✦): Codex CLI yang bisa generate image, atau tool
   image lain; tanpa itu ketiga gaya itu tidak bisa mulai.
5. Jalankan 1 proyek percobaan pendek dulu untuk mengukur token/biaya.

## SOP keamanan

- **Jangan pernah paste API key / secret / token ke chat, file skill,
  atau repo.** Simpan di environment variable / secret manager.
- Set limit pemakaian di akun Anthropic sebelum menjalankan film penuh.
- Tes di proyek kosong dulu; jangan expose kredensial di log/screenshot.
- Matikan telemetri bila ada; patuhi ToS Anthropic/Claude dan lisensi
  di atas (kode MIT; docs CC BY-NC 4.0 + izin tambahan bikin film
  komersial; film demo CC BY 4.0; 6 narasi demo, Clawd, dan merek pihak
  ketiga tidak berlisensi di sini).
- Perhatikan: hasil film yang memakai aset/lisensi pihak ketiga harus
  dicek hak pakainya sebelum dipublikasikan komersial.

## Batas

- **Tidak jalan di VM ini** (butuh Opus 5.5 + token besar).
- Butuh pengawasan manusia: naskah, kontinuitas adegan, dan kualitas
  akhir tetap perlu kurasi — jangan rilis mentah.
- Dokumentasi CC BY-NC 4.0, **tetapi** izin tambahan di `LICENSE`
  memperbolehkan mengikuti docs untuk membuat film komersial/klien —
  bedakan dengan lisensi kode (MIT) dan film demo (CC BY 4.0); menjual
  docs-nya sendiri tetap butuh lisensi komersial.
