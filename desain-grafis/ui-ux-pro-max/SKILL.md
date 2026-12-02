# UI UX Pro Max — Mesin Penalaran Desain: 194 Aturan Industri, 80 Gaya, Generator Design System

## Apa itu

Skill desain berbasis data yang mengubah permintaan ("bikin landing page buat spa") menjadi **design system lengkap dan tailored**: pola landing, gaya visual, palet warna, pasangan font, efek, anti-pattern, dan checklist pre-delivery — semuanya dipilih oleh mesin penalaran dari katalog, bukan dari tebakan.

- Repo resmi: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Situs: https://uupm.cc
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2025-11-30, **~156.783 stars**, 16.537 forks, 334 commit, 41 releases. Sangat aktif — commit terakhir 1 Des 2026 (hari yang sama saat dicek). Bukan repo mati.
- Versi saat dicek: v2.0 (Design System Generator).

Isi katalog (dari README resmi):
- **194 reasoning rules** spesifik industri — Tech & SaaS, Finance, Healthcare, E-commerce, Services, Creative, Lifestyle, Emerging Tech (termasuk Web3/NFT)
- **80 searchable UI styles** (51 aktif, 29 supplemental, 9 deprecated) — Glassmorphism, Claymorphism, Minimalism, Brutalism, Neumorphism, Bento Grid, Dark Mode, AI-Native UI, dll.
- **194 color palettes** — sejajar 1:1 dengan 194 tipe produk
- **74 font pairings** — kombinasi tipografi kurasi + import Google Fonts
- **34 landing page patterns** — Hero-Centric, Social Proof, dll.
- **25 chart types** — rekomendasi untuk dashboard/analytics
- **22 tech stacks** — React, Next.js, Astro, Vue, Nuxt, Svelte, SwiftUI, React Native, Flutter, HTML+Tailwind, shadcn/ui, Jetpack Compose, Angular, Laravel, Three.js, JavaFX, WPF, WinUI 3, UWP, Avalonia, Uno Platform
- **141 UX guidelines** — best practice, anti-pattern, aksesibilitas, resilient text, form error handling, web maps

Cara kerjanya (v2.0): permintaan user → 5 pencarian paralel (tipe produk, gaya, palet, pola landing, tipografi) → reasoning engine (cocokkan produk → aturan kategori, ranking BM25, filter anti-pattern industri, terapkan decision rules JSON) → output design system lengkap (pola + gaya + warna + tipografi + efek + anti-pattern + checklist).

## Koreksi klaim video

Video postingan menampilkan ui-ux-pro-max dengan **★155k**. Klaim itu **benar** — jumlah bintang asli di GitHub saat diverifikasi 2026-12-01 adalah **156.783**, jadi angka video justru sedikit di bawah angka sebenarnya (kemungkinan dibulatkan dari data yang sedikit lebih lama). Bukan klaim palsu.

## Lisensi

**MIT** (file `LICENSE` + halaman repo GitHub, terverifikasi 2026-12-01). Versi Basic di repo ini gratis untuk komersial.

**Perhatian — ada versi Premium berbayar.** Repo ini adalah Basic Version (open source penuh). Premium (di uupm.cc) menambah: Brand Identity generation, Logo Design, Corporate Identity Programs (CIP), Banner, Presentation Slides, iconography custom, integrasi AI image generation untuk aset visual asli, arsitektur Design Token enterprise, dan priority support. Yang Basic sudah mencakup semua yang ada di katalog di atas (80 gaya, 194 aturan, generator design system via CLI) — Premium tidak mengunci fitur inti skill ini, hanya menambah brand/asset/enterprise. Jangan klaim Premium itu gratis.

## Kebutuhan

- **Python 3.x** untuk search script (standard library saja — script tidak install apa pun dan tidak memanggil network). Ini satu-satunya prasyarat wajib.
- **Node.js + npm** kalau mau pakai CLI `uipro` (`npm install -g ui-ux-pro-max-cli`).
- Tanpa GPU, tanpa API key, tanpa akun, tanpa secret apa pun.
- **Bagian penalaran/pencarian bisa jalan di VM ini** (Python stdlib saja). Install CLI penuh dan pemakaian di proyek React/dll. dikerjakan di laptop user.

## Cara install & pakai

### Install (pilih satu)

```bash
# CLI (direkomendasikan upstream)
npm install -g ui-ux-pro-max-cli
uipro init --ai claude      # Claude Code
uipro init --ai cursor      # Cursor
uipro init --ai windsurf    # Windsurf
uipro init --ai copilot     # GitHub Copilot
uipro init --ai codex       # Codex CLI
uipro init --ai gemini      # Gemini CLI
uipro init --ai universal   # Universal / Agent Standard (.agents/skills/)
uipro init --ai all         # Semua assistant

# Global (semua proyek)
uipro init --ai claude --global

# Perintah lain
uipro versions              # Daftar versi
uipro update                # Refresh file skill dari paket CLI
uipro uninstall             # Hapus skill
```

Atau via GitHub CLI:

```bash
gh skill install nextlevelbuilder/ui-ux-pro-max-skill .claude/skills/ui-ux-pro-max
```

Atau Claude Marketplace (Claude Code):

```
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

Catatan: paket npm lama `uipro-cli` sudah stale — pakai `ui-ux-pro-max-cli`.

### Pakai — mode skill (auto-activate)

Cukup chat natural; skill aktif otomatis saat ada permintaan UI/UX:

```
Build a landing page for my SaaS product
Create a dashboard for healthcare analytics
Design a portfolio website with dark mode
Make a mobile app UI for e-commerce
```

Alur yang benar:
1. **Minta dulu** — sebutkan produk + audiens + stack kalau ada (default: HTML + Tailwind).
2. **Design system dihasilkan** — mesin penalaran memilih pola, gaya, warna, tipografi dari katalog.
3. **Terapkan** — implementasikan UI dengan token hasil generator (warna, font, spacing, radii, shadow, state interaksi).
4. **Cek pre-delivery** — jalankan checklist bawaan: tanpa emoji sebagai ikon (pakai SVG Heroicons/Lucide), `cursor-pointer` di semua elemen klik, kontras teks minimal 4.5:1 (light mode), focus state terlihat untuk keyboard, `prefers-reduced-motion` dihormati, teks/chip/badge reflow tanpa clipping, responsif 375px / 768px / 1024px / 1440px.

### Pakai — generator design system langsung (CLI)

```bash
search.py "internal operations dashboard" --design-system --density 8 --motion 3 --variance 4
```

Output berupa design system lengkap (contoh di README: Serenity Spa → pola Hero-Centric + Social Proof, gaya Soft UI Evolution, palet pink lembut + sage + emas, tipografi Cormorant Garamond / Montserrat, efek soft shadow + transisi halus, anti-pattern: tanpa neon, tanpa animasi kasar, tanpa dark mode, tanpa gradien ungu/pink AI).

### Terapkan tema ke aplikasi yang sudah ada

```
Use the ui-ux-pro-max skill to retheme my existing React app.
Target style: Minimalism & Swiss Style.
```

Checklist migrasi: audit nilai hard-coded (`bg-blue-600`, `text-[#1e293b]`) → petakan ke token semantik (`background`, `surface`, `foreground`, `primary`, `border`, `ring`) → migrasi per batch kecil komponen → verifikasi kontras, hover/focus/disabled, responsif, dan semua mode light/dark tiap batch. Mengganti token saja tidak mengubah style yang tidak memakai token.

## Batasan — baca dulu

- **Bukan library komponen.** Skill ini menghasilkan *keputusan desain* (sistem, token, aturan) — bukan komponen siap tempel. Untuk komponen animasi siap pakai di React, pakai `magic-ui`; untuk library animasi umum, pakai `motion-lib` / `anime-js`.
- **Katalognya data, bukan selera absolut.** Rekomendasi berasal dari aturan industri + ranking BM25; tetap perlu penilaian manusia untuk konteks yang tidak biasa (mis. brand yang sengaja melanggar konvensi).
- **Premium bukan bagian repo ini.** Fitur brand/logo/AI-image/enterprise hanya ada di tier berbayar uupm.cc.
- **README tersedia dalam 10 bahasa** termasuk Bahasa Indonesia (`README.id.md`) — berguna kalau mau baca dokumentasi aslinya.
- **Repo sangat besar dan aktif** (334 commit, update hampir harian) — katalog bisa berubah; kalau ada perilaku aneh, cek versi terbaru (`uipro update`).

## Kapan cocok / tidak cocok

**Cocok:**
- Membangun landing page, dashboard, portfolio, atau UI aplikasi dari nol dengan sistem desain yang konsisten dan sesuai industri.
- Menentukan palet + font + gaya secara cepat dan beralasan, bukan asal pilih.
- Retheme aplikasi yang sudah ada ke satu gaya yang kohesif.
- Dipasangkan dengan `popular-web-designs` (kosakata visual situs nyata) dan `claude-design` (proses + taste) — ketiganya saling melengkapi, bukan saling menggantikan.

**Tidak cocok:**
- Sebagai pengganti komponen siap pakai — tetap butuh implementasi (React/Tailwind/dll.).
- Untuk spek token formal yang hidup di repo dan dikonsumsi agen dari waktu ke waktu — pakai `design-md`.
- Untuk penilaian estetika "mahal vs murahan" secara umum — pakai `taste-skill`.

## Hubungan dengan skill desain lain (cek duplikat, 2026-12-01)

- `popular-web-designs` — 54 template statis situs nyata (nilai CSS persis). Beda mekanisme: ui-ux-pro-max *menghasilkan* sistem dari aturan, bukan meniru satu situs.
- `claude-design` — proses + taste untuk artefak HTML one-off. Beda: ui-ux-pro-max adalah katalog + mesin penalaran.
- `design-md` — format spek token formal (Google). Beda output: file spek vs sistem desain yang langsung diimplementasikan.
- `taste-skill` — penilaian estetika umum. Beda: ui-ux-pro-max berbasis aturan industri yang terdokumentasi.
- Kesimpulan: **bukan duplikat** (overlap sebagian di palet/tipografi, tapi mesin generator + 194 aturan + CLI tidak dimiliki skill lain).

## SOP keamanan

- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Search script hanya memakai Python standard library dan tidak memanggil network.
- Kalau install via npm, pin versi CLI (`ui-ux-pro-max-cli`) jangan `@latest` tanpa alasan, supaya update tidak mengubah katalog diam-diam.
