# taste-skill — Anti-Slop Frontend: Website Perusahaan Setara figma.com / x.ai

> **PANDUAN SAJA — tidak jalan penuh di VM ini. Skill ini butuh Node 22+ dan Chrome/Edge/Chromium untuk checker + finish gate di browser asli; VM ini tanpa Chrome. Panduan desainnya bisa dibaca di VM, tapi build + verifikasi browser harus di laptop.**

## Apa itu

Agent skill yang membuat coding agent membangun **website perusahaan profesional setara figma.com dan x.ai** — bukan landing page generik "AI-made". Setiap build memakai: copy polos dengan suara sendiri, satu design system, satu section per layar, tepi kiri-kanan sama rata, foto asli, UI produk asli, hero entrance + satu-dua "dealt moment" per halaman, micro-interaction tenang, dan efek shader/scroll scene **hanya** untuk halaman tech/gaming/software — semuanya diverifikasi di browser asli oleh checker + finish gate yang menegakkan aturan.

- Repo resmi: https://github.com/Leonxlnx/taste-skill
- Situs: https://tasteskill.dev
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-02-19, **~123.669 stars**, 8.359 forks, 328 commit, 9 release. Versi terakhir **2.5.1**. Aktif, tidak diarsipkan. Commit terakhir 2026-11-27 (merge PR #227).
- Isi repo: **satu skill** bernama `design-taste-frontend` (folder `skills/taste-skill/`). Skill-skill lama sudah pindah ke repo sendiri (`taste-skill-classics`, `imagegen-skills`, `unlazy`) — jangan cari di repo ini.

## Lisensi

**MIT** (file `LICENSE`, © 2026 Leonxlnx). Gratis, termasuk untuk komersial. Batasan: atribusi tetap disertakan; tidak ada garansi. Foto-foto di library skill berasal dari Wikimedia Commons dan Unsplash — foto stand-in berlisensi wajib dikreditkan di satu baris footer (skill yang mengaturnya via `scripts/photos.mjs`) dan **tidak boleh** dipassing sebagai foto asli klien (ruangan/staf/produk klien).

## Kebutuhan

- **Node 22+** dan **Chrome, Edge, atau Chromium** terinstall (set `CHROME_PATH` kalau lokasinya tidak standar). Tanpa Chrome, checker/gate tidak jalan.
- Opsional: **ffmpeg** di PATH (output WebP dan crop foto hero untuk HP di `photos.mjs`).
- Tidak install apa-apa, tidak butuh API key. Foto Commons yang di-bundle jalan offline; unduh foto/ikon/font tambahan butuh akses jaringan.
- GPU: **tidak butuh GPU khusus** — shader WebGL hanya di halaman tech/gaming/software, dibatasi 4 konteks WebGL, dengan fallback statis untuk HP dan reduced-motion.

## Cara install & pakai

Install resmi (dari README):

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
```

Atau plugin Claude Code (skill ter-namespaced `taste-skill:`, tidak bentrok dengan skill lain):

```
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill
```

Plugin Codex:

```
codex plugin marketplace add Leonxlnx/taste-skill
codex plugin add taste-skill@taste-skill
```

Dari clone (symlink, jadi `git pull` meng-update di tempat): `./install.sh` (`--codex` untuk Codex, `--all-agents` untuk keduanya).

### Cara kerja v2.5 (alurnya)

Minta agen membangun/redesain situs perusahaan; agen memuat skill, menyalin `assets/` ke proyek, mulai dari `assets/starter.html`, dan menjalankan checker sebelum menyerahkan halaman. Setiap build:

1. **Klasifikasi bisnis dulu** (`software`, `gaming`, `tech`, `product`, `service`, atau `place`) lalu rencanakan halaman layar per layar sebelum menulis markup.
2. **Deal token & layout.** `scripts/start.mjs` membagikan palet + pairing Google Fonts sesuai jenis halaman (`library/palettes.json`, `library/type.json`); `assets/layout/deal.mjs` membagikan satu dari 11 layout hero yang sudah dites (`split`, `centred`, `product`, `photo`, `place`, `collage`, `editorial`, `word`, `film`, `statement`, `triptych`).
3. **Satu sistem.** `assets/starter.html`, `assets/system.css`, `assets/layout/layout.css` menegakkan: satu section per layar di desktop (1440×900), tepi konten kiri-kanan sama, navbar tetap, footer penutup satu layar (`footer.closing`).
4. **UI produk asli + foto asli.** Halaman software/tech memakai kartu fitur berisi fragmen UI HTML (`assets/ui/`) dan diagram node-garis (`assets/diagrams/`), ikon brand/interface SVG asli diselesaikan lokal oleh `scripts/icons.mjs`. Halaman tempat/toko/hospitality/produk non-teknis mengandalkan foto kurasi (`scripts/photos.mjs`, `assets/photos/`), tipografi, dan warna datar — kredit sumber di satu baris footer yang bisa di-expand, tanpa caption di bawah gambar.
5. **Efek hanya untuk tech/gaming.** Shader ground (`scripts/effects.mjs`), scroll scene (`assets/scenes/`), dan print 3D prosedural (`assets/objects/`) hanya di halaman `software`, `tech`, dan `gaming`, dalam batas 4 konteks WebGL, dengan fallback statis. Setiap halaman dapat hero entrance + satu-dua moment dari `scripts/moments.mjs`; kafe/hotel/toko/studio/jasa hanya dapat moment foto- dan tipografi-led, **nol WebGL**.
6. **Cek di browser asli via HTTP.** `scripts/consistency.mjs`, `assets/layout/check.mjs`, `scripts/perf.mjs`, dan `scripts/shoot.mjs` me-render halaman di headless Chrome pada lebar `1440`, `1024`, `768`, dan `390` — menangkap visual kosong, shader rusak, kontras turun, kolom miring, tinggi section meleset, teks placeholder, nomor jalan hasil karangan, dan gambar lambat — sebelum build dikirim. `scripts/gate.mjs` menahan finish sampai tidak ada FAIL yang bisa diperbaiki (maksimal 3 ronde).

### Perintah utama

```bash
# Deal pertama, dari folder proyek (deal juga mengaktifkan finish gate di sana):
node scripts/start.mjs deal --page software
# jenis: software, gaming, tech, product, service, place

# Cek halaman yang sudah dibangun:
node scripts/consistency.mjs <url atau file> --page <kind>
```

### Tool di dalam skill (semua skrip Node 22+ polos, tidak ada yang install apa-apa)

| Tool | Tugasnya |
|---|---|
| `scripts/start.mjs` | Deal palet + pairing Google Fonts; cetak link `<head>` dan token `:root` |
| `assets/layout/deal.mjs` | Deal 1 dari 11 layout hero yang sudah dites; `assets/layout/check.mjs` mengeceknya dengan stress test headline panjang |
| `scripts/photos.mjs` | Deal foto tervalidasi per jenis dagang, menegakkan bobot gambar, menulis satu baris kredit footer |
| `scripts/icons.mjs` | Menyelesaikan ikon brand/interface asli ke file SVG lokal |
| `scripts/effects.mjs`, `scripts/moments.mjs` | Deal shader ground (tech/gaming/software) dan moment tiap jenis halaman |
| `scripts/gate.mjs`, `scripts/copy-lint.mjs` | Finish gate (juga Stop hook) dan copy linter yang dijalankannya |
| `scripts/consistency.mjs` | Checker: render halaman di headless Chrome pada `1440`, `1024`, `820`, `768`, `390`; cetak PASS/WARN/FAIL per aturan |
| `scripts/perf.mjs`, `scripts/shoot.mjs` | Bobot + kecepatan halaman; screenshot full-page dan per-section |

## Sembilan house rule (menang atas semua isi skill lain)

1. **Tanpa caption/deskripsi di bawah gambar, render, atau visual apa pun.** Kredit lisensi hanya di satu baris footer.
2. **Setiap visual harus me-render, tidak boleh ada ground kosong**, pada 1440, 1024, 768, dan 390.
3. **Satu section per layar:** hero sendirian di layar pertama, tiap section tepat satu-dua layar pada 1440×900, tidak ada heading section kedua yang mengintip. Pengecualian: section `photo-chapters` live, 3–4 layar, diatur oleh moment.
4. **Tepi konten kiri dan kanan sama rata.**
5. **Hover micro-animation:** kartu tertaut naik 2px, foto zoom 1.02–1.03 di dalam frame, tombol naik saat hover dan turun saat klik, underline tergambar, loop kartu berputar 2,5–4 detik, repeat dan restart saat hover. Motion layer yang melakukannya; jangan strip/override. Tanpa tilt, carousel, atau tab ber-timer. Setiap hero masuk sekali saat load (`data-enter`), tiap halaman punya satu dealt moment, dua di halaman panjang (gate menahan keduanya).
6. **Foto asli yang lebih banyak dan lebih bagus** di mana cocok; background lebih bagus; hero, layout, dan font lebih bagus.
7. **Ikon warna penuh asli** (ikon asli produk yang dikenal, bukan gambar tangan); visual diagram kecil di kartu (hub dengan cabang; satu input, satu prosesor utama, tiga jalur paralel; pulse berjalan di sepanjang garis).
8. **Scene ala award-site dan creative moment adalah bagian skill:** tiap halaman men-deal moment-nya (foto- dan type-led di luar tech), tapi shader dan scene hanya untuk subjek teknis (tech, AI, developer tool, gaming, fintech, hardware) — tidak pernah untuk kafe lokal, bakery, guesthouse, atau toko: mereka dapat foto.
9. **Alamat:** jalan + distrik saja (tanpa jalan: distriknya), tanpa nomor rumah, kode pos, atau koordinat; tanpa nomor registrasi/VAT; tanpa telepon format asli; kontak di `.example`.

## Bekerja dengan framework

Folder kosong → halaman statis dari `assets/starter.html`. Proyek React, Vue, Svelte, Astro, atau Tailwind yang sudah ada dibangun di stack-nya sendiri, kit disajikan dari folder public-nya; brief Next.js dibangun sebagai static export. Browser check jalan di halaman yang sudah di-serve/di-build.

## Kapan cocok / tidak cocok (proyek Muhammad)

**Cocok:**
- Landing page / situs portofolio untuk jasa atau produk (mis. halaman skill, halaman jasa animasi) — anti-slop, foto asli, dan checker browser mencegah halaman "AI-made".
- Desain halaman web pendukung konten (landing Shorts, halaman proyek) — sistem satu section per layar cocok untuk presentasi.
- Dipakai bersama skill video: halaman web untuk memamerkan video/Shorts yang sudah jadi.

**Tidak cocok:**
- Bukan skill video/animasi — tidak membuat MP4, tidak menganimasikan frame, dan tidak menggantikan HyperFrames/GSAP/Remotion untuk Shorts.
- Proyek yang butuh hasil cepat tanpa Chrome: checker + gate (inti skill ini) tidak jalan di VM ini; hanya panduan desainnya yang bisa dibaca di VM.
- Jangan pakai shader/scroll scene di halaman non-teknis (kafe, toko, jasa lokal) — skill ini melarangnya secara eksplisit.

## Peringatan / koreksi klaim

- **"TasteCode" bukan skill ini.** Banner README mengarah ke `tastecode.dev` — itu produk terpisah (TasteCode), jangan tertukar dengan skill `design-taste-frontend` di repo ini.
- **Foto stand-in ≠ foto klien.** Foto library dipakai untuk detail dagang/material atau ditandai eksplisit sebagai draft stand-in kalau klien belum punya foto — jangan pernah dipassing sebagai ruangan/staf/produk klien sendiri.
- **Sponsor di README** (SerpApi, Vercel, Kimi dkk.) adalah sponsor proyek, bukan dependensi — skill tidak butuh API key apa pun. Promo "bonus kredit API Kimi 10%" adalah iklan sponsor, bukan bagian skill.
- **"Tidak ada token/koin kripto resmi"** — README menegaskan Taste Skill tidak punya token/koin kripto; token apa pun yang memakai namanya tidak berafiliasi dan tidak didukung.

## SOP keamanan

- Tes di folder proyek kosong dulu; jangan tempel ke proyek yang sedang jalan sebelum checker lolos.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md — skill ini tidak butuh API key.
- Foto/ikon dari sumber luar: pakai hanya yang disediakan `scripts/photos.mjs` / `scripts/icons.mjs` (sudah tervalidasi + dikreditkan); jangan unduh aset dari sumber tak dikenal tanpa memeriksa lisensinya.
- Pin versi/commit eksak dari repo; jangan pakai `main` yang bergerak.
