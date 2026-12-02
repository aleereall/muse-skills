# Marp — Slide dari Markdown

## Apa itu
Marp (Markdown Presentation Ecosystem) mengubah file Markdown jadi slide presentasi. Satu file `.md` → HTML, PDF, atau PPTX. Cocok buat slide cepat, dokumentasi yang bisa dipresentasikan, dan deck yang di-version-control pakai Git.

- **Repo resmi:** https://github.com/marp-team/marp
- **CLI:** https://github.com/marp-team/marp-cli (`@marp-team/marp-cli`)
- **Jalur:** CLI (Node.js) — bukan MCP, bukan skill bawaan editor. Ada juga ekstensi VS Code "Marp for VS Code".
- **Lisensi:** MIT — bebas dipakai, termasuk komersial.

## Butuh apa
- Node.js 18+ (CLI jalan di laptop; di VM ini sudah dites via `npx`, lihat "Hasil tes").
- **Export PDF/PPTX butuh Chromium** — di laptop install Chromium/Chrome, atau jalankan dengan `--allow-local-files` + browser yang sudah ada. Tanpa Chromium, export HTML saja yang jalan.
- Tidak butuh GPU, API key, atau akun.

## Cara pakai

### 1. Install / jalankan tanpa install
```bash
# Sekali jalan, tanpa install permanen
npx -y @marp-team/marp-cli --version

# Install global (laptop)
npm install -g @marp-team/marp-cli
```

### 2. Tulis slide
```markdown
---
marp: true
theme: default
paginate: true
---

# Judul Slide

Isi slide di sini.

---

# Slide Kedua

- Poin satu
- Poin dua
```

### 3. Export
```bash
marp slides.md                 # → slides.html (preview di browser)
marp slides.md --pdf           # butuh Chromium
marp slides.md --pptx          # butuh Chromium
marp slides.md --images png    # satu PNG per slide
marp -w slides.md              # watch mode, rebuild otomatis saat file berubah
```

### 4. Tema
- Bawaan: `default`, `gaia`, `uncover`.
- Tema custom: file CSS sendiri dengan `@theme nama-tema`, lalu `marp slides.md --theme tema.css`.

## SOP keamanan
- Tes di folder kosong dulu sebelum dipakai di repo kerja.
- Jangan taruh secret/key/token/password di file Markdown slide (slide sering di-share/di-upload).
- Jangan expose server preview Marp (`marp -s`) ke internet — jalankan lokal saja (`localhost`).
- Matikan telemetri: Marp CLI tidak mengirim telemetri.
- Jangan auto-approve tool tulis/eksekusi untuk workflow yang menjalankan Marp otomatis — periksa dulu isi `.md`-nya.

## Hasil tes (VM ini, 2026-11-27)
`npx -y @marp-team/marp-cli --version` → berhasil:
`@marp-team/marp-cli v4.5.1 (w/ @marp-team/marp-core v4.4.0)`. Export PDF/PPTX belum dites di VM (butuh Chromium, tidak ada di VM).
