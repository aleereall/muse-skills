# Magic UI — Komponen UI Animasi Siap Tempel untuk React/Next.js

## Apa itu

Library komponen UI animasi untuk design engineer: komponen dan efek animasi yang bisa di-copy-paste ke aplikasi React/Next.js lewat registry shadcn. Gratis, open source.

- Repo resmi: https://github.com/magicuidesign/magicui
- Docs: https://magicui.design/docs (komponen: https://magicui.design/docs/components)
- Situs: https://magicui.design
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2023-06-26, **~23.765 stars**, 1.321 forks, 1.432 commit, 11 open issues. Aktif — push terakhir 30 Nov 2026, update repo 1 Des 2026.
- **Skill resmi sudah ada di repo** (`skills/magic-ui/SKILL.md` + `references/components.md` + `references/recipes.md`) — SKILL.md ini adalah adaptasi berbahasa Indonesia dari skill resmi tersebut.

## Lisensi

**MIT** (file `LICENSE.md` + halaman repo GitHub, terverifikasi 2026-12-01). Gratis untuk komersial.

## Kebutuhan

- Proyek **React/Next.js + Tailwind CSS**.
- **shadcn harus diinisialisasi dulu** sebelum menambah komponen registry.
- Beberapa komponen butuh dependensi tambahan (mis. `cobe`, `motion` untuk pola `globe`) atau keyframe CSS global (mis. varian `marquee`) — cek docs tiap komponen saat install.
- Tanpa GPU, tanpa API key, tanpa akun, tanpa secret apa pun.
- **Tidak jalan di VM ini** — komponen butuh proyek React/Next.js + browser untuk render. Skill ini berupa panduan; pemakaian dikerjakan di laptop user (atau di proyek web user).

## Cara install & pakai

### 1. Inisialisasi shadcn (sekali per proyek)

```bash
npx shadcn@latest init
```

### 2. Tambah komponen dari registry

```bash
npx shadcn@latest add @magicui/<component-slug>
```

Contoh:

```bash
npx shadcn@latest add @magicui/magic-card
npx shadcn@latest add @magicui/marquee
npx shadcn@latest add @magicui/blur-fade
```

### 3. Integrasikan ke section target

```tsx
import { MagicCard } from "@/components/ui/magic-card"
```

- Import dari path hasil generate (biasanya `@/components/ui/<component-slug>`). Kalau proyek tidak memakai alias `@/`, sesuaikan dengan konvensi import lokal.
- Jaga API komponen tetap utuh; utamakan kustomisasi prop/className daripada menulis ulang internal komponen.
- Kalau docs menyebut dependensi ekstra atau keyframe CSS, tambahkan saat integrasi.

### 4. Validasi kualitas sebelum selesai

- **Aksesibilitas:** HTML semantik, akses keyboard, label/teks bermakna.
- **Responsif:** cek layout mobile dan perilaku overflow.
- **Performa:** hindari wrapper client-only yang tidak perlu dan penumpukan animasi berat.
- **Maintainability:** jaga kode tetap modular dan konsisten dengan konvensi proyek.

## Katalog komponen (dari `references/components.md` resmi)

Pilih berdasarkan kebutuhan section — mulai dari **1 komponen inti + 1 efek pendukung**, tambah hanya kalau perlu.

| Keluarga | Komponen (slug) | Dipakai untuk |
|---|---|---|
| Layout & social proof | `marquee`, `avatar-circles`, `bento-grid` | Logo rail, gerakan testimoni, feature grid |
| Hero & visual anchor | `globe`, `warp-background`, `animated-grid-pattern`, `retro-grid` | Satu anchor visual utama per hero (jangan lebih dari satu) |
| Text motion | `blur-fade`, `text-animate`, `word-rotate`, `sparkles-text`, `typing-animation` | Penekanan gerak pada pesan produk |
| Button & CTA | `shiny-button`, `shimmer-button`, `rainbow-button`, `ripple-button` | Penekanan CTA — jaga gaya CTA konsisten dalam satu section |
| Ambient effect | `particles`, `flickering-grid`, `dot-pattern`, `grid-pattern`, `light-rays`, `dither` | Lapisan pendukung, bukan konten utama |

Heuristik cepat:
- Social proof / logo rail → `marquee`, `avatar-circles`
- Dampak visual hero → `globe`, `warp-background`, `animated-grid-pattern`
- Animasi teks → `blur-fade`, `text-animate`, `word-rotate`, `sparkles-text`
- Penekanan CTA → `shiny-button`, `shimmer-button`, `rainbow-button`
- Background ambient → `grid-pattern`, `dot-pattern`, `particles`, `flickering-grid`, `dither`

## Alur kerja yang benar

1. **Tentukan hasil UI dulu** — jenis section, tone, intensitas motion, perilaku responsif. Jaga motion tetap disengaja; jangan menumpuk banyak efek high-motion dalam satu viewport.
2. **Konfirmasi prasyarat proyek** — React/Next.js + Tailwind, shadcn sudah init.
3. **Install komponen yang dipilih** via registry (`@magicui/<slug>`).
4. **Integrasikan** ke section target dengan API utuh; kustomisasi lewat prop/className.
5. **Validasi** — aksesibilitas, responsif, performa, maintainability (lihat langkah 4 di atas).

## Troubleshooting

- **Error `components.json` atau registry init** → jalankan `npx shadcn@latest init` di root proyek.
- **Import path mismatch (alias `@/` tidak terkonfigurasi)** → pakai gaya alias proyek atau relative import.
- **Tampilan tidak cocok setelah install** → cek keyframe CSS global yang wajib ada di docs komponen.
- **Missing package errors** → install dependensi yang tercantum di langkah manual install komponen itu.
- **Background animasi mengurangi kontras teks** → kurangi intensitas atau tambah overlay; jangan korbankan readability.
- **Overflow horizontal di layar kecil** → cek komponen ambient (particles/grid) dan batasi lebarnya.

## Batasan — baca dulu

- **Hanya untuk React/Next.js + Tailwind + shadcn.** Tidak bisa dipakai di halaman HTML statis / HyperFrames / proyek non-React tanpa porting manual.
- **Bukan design system generator.** Magic UI menyediakan *komponen*; keputusan sistem desain (palet, tipografi, aturan industri) adalah urusan `ui-ux-pro-max` / `design-md`.
- **Beberapa komponen berat** (mis. `globe` butuh `cobe`, `particles`/`dither` butuh canvas/WebGL) — jangan menumpuk beberapa background animasi mahal dalam satu viewport.
- **Repo tidak punya releases/tags** (0 releases) — versi yang dipakai adalah commit main terbaru; pin commit atau catat tanggal install kalau butuh reproduksibilitas.
- **MCP setup opsional** tersedia untuk workflow AI IDE (lihat https://magicui.design/docs/mcp) — bukan kebutuhan wajib.

## Kapan cocok / tidak cocok

**Cocok:**
- Menambah animasi ke landing page / section React/Next.js yang sudah ada (hero, testimoni, CTA, feature grid) tanpa menulis animasi dari nol.
- Mengganti kode animasi custom dengan komponen registry yang terawat.
- Proyek yang sudah memakai shadcn/ui + Tailwind.

**Tidak cocok:**
- Halaman HTML statis atau proyek video HyperFrames/GSAP — komponen ini React-only.
- Sebagai pengganti sistem desain — tetap butuh keputusan palet/tipografi (pakai `ui-ux-pro-max` atau `design-md`).
- Animasi timeline/keyframe yang kompleks — pakai `motion-lib` (Framer Motion) atau `anime-js`.

## Hubungan dengan skill lain (cek duplikat, 2026-12-01)

- `motion-lib` (Framer Motion) dan `anime-js` — library animasi umum. Beda: Magic UI adalah **koleksi komponen spesifik** (marquee, bento-grid, globe, dll.) dengan registry shadcn, bukan library animasi generik.
- `ui-ux-pro-max` — mesin penalaran desain + generator design system. Beda: Magic UI menyediakan komponen implementasi, bukan keputusan desain.
- `popular-web-designs` — template sistem desain situs nyata. Beda: Magic UI adalah komponen animasi yang bisa ditempel, bukan template visual.
- Kesimpulan: **bukan duplikat** — tidak ada skill lain di koleksi yang mencakup komponen Magic UI.

## SOP keamanan

- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Komponen diinstall sebagai kode sumber ke proyek (registry shadcn) — baca diff-nya sebelum commit, seperti kode pihak ketiga lainnya.
- Pin versi/commit komponen yang dipakai kalau proyek butuh build yang reproduksibel (repo ini tanpa releases).
