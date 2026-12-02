# PANDUAN SAJA — tidak jalan di VM ini, butuh laptop + Node.js + Playwright-Chromium untuk export

# Slidev — Presentasi Markdown + Vue

## Apa itu
Slidev adalah framework presentasi berbasis Markdown + Vue: lo nulis slide di Markdown, tapi bisa sisipin komponen Vue, animasi, diagram, dan code highlighting. Hasilnya web app interaktif yang bisa di-export ke PDF/PNG.

- **Repo resmi:** https://github.com/slidevjs/slidev
- **Situs:** https://sli.dev
- **Jalur:** CLI (Node.js) — bukan MCP. Ada ekstensi VS Code "Slidev".
- **Lisensi:** MIT — bebas dipakai, termasuk komersial.

## Butuh apa
- Node.js 18+ (laptop).
- **Export PDF/PNG butuh Playwright-Chromium** — install via `npx playwright install chromium` (download besar, butuh disk + RAM).
- Tidak butuh GPU, API key, atau akun.

## Cara pakai (laptop)

```bash
# Buat proyek baru
npm init slidev@latest

# Jalankan dev server
npm run dev
# Buka http://localhost:3030

# Export
npx slidev export --format pdf        # butuh Playwright-Chromium
npx slidev export --format png
npx slidev build                       # build jadi situs statis (bisa di-host)
```

Contoh slide:
```markdown
---
theme: default
---

# Judul

Isi slide — bisa pakai komponen Vue, Mermaid, KaTeX, dan animasi.
```

## SOP keamanan
- Tes di folder kosong dulu (`npm init slidev` di folder baru).
- Jangan taruh secret/key/token/password di file slide (deck sering di-share/di-host).
- Jangan expose dev server (`localhost:3030`) ke internet — jalankan lokal saja.
- Matikan telemetri: Slidev tidak mengirim telemetri.
- Jangan auto-approve tool tulis/eksekusi untuk workflow yang build/export slide otomatis — periksa dulu isi `.md`-nya.
