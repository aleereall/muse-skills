# Mermaid CLI — Diagram dari Teks

## Apa itu
Mermaid CLI (`@mermaid-js/mermaid-cli`, perintah `mmdc`) mengubah definisi diagram berbasis teks (Mermaid) jadi SVG, PNG, atau PDF. Flowchart, sequence diagram, class diagram, ERD, Gantt, dan lainnya — semuanya dari teks biasa yang bisa di-version-control.

- **Repo resmi:** https://github.com/mermaid-js/mermaid-cli
- **Jalur:** CLI (Node.js) — bukan MCP. Ada juga live editor di https://mermaid.live dan integrasi di Markdown (GitHub/GitLab render Mermaid langsung).
- **Lisensi:** MIT — bebas dipakai, termasuk komersial.

## Butuh apa
- Node.js 18+.
- **Render butuh headless Chromium** (paket `puppeteer` ikut terinstall bersama CLI). Di laptop/CI pastikan Chromium bisa jalan; di VM tanpa Chrome render akan gagal.
- Tidak butuh GPU, API key, atau akun.

## Cara pakai

### 1. Install / jalankan tanpa install
```bash
# Sekali jalan, tanpa install permanen
npx -y @mermaid-js/mermaid-cli --version

# Install global (laptop)
npm install -g @mermaid-js/mermaid-cli
```

### 2. Tulis diagram
```mermaid
flowchart TD
    A[Mulai] --> B{Login berhasil?}
    B -->|Ya| C[Dashboard]
    B -->|Tidak| D[Tampilkan error]
    D --> A
```
Simpan sebagai `diagram.mmd`.

### 3. Render
```bash
mmdc -i diagram.mmd -o diagram.svg
mmdc -i diagram.mmd -o diagram.png
mmdc -i diagram.mmd -o diagram.pdf
mmdc -i diagram.mmd -o diagram.svg -t dark -b transparent   # tema gelap, background transparan
mmdc -i diagram.mmd -o diagram.svg -w 1600 -H 900           # ukuran custom
```

### 4. Tips
- Validasi sintaks dulu di https://mermaid.live sebelum render massal.
- Untuk banyak diagram sekaligus, loop file `.mmd` di shell script.
- Mermaid juga bisa di-embed langsung di file Markdown Marp/Slidev.

## SOP keamanan
- Tes di folder kosong dulu sebelum dipakai di repo kerja.
- Jangan taruh secret/key/token/password di file `.mmd` (diagram sering di-share/di-commit).
- Jangan expose service render Mermaid ke internet — jalankan lokal saja.
- Matikan telemetri: Mermaid CLI tidak mengirim telemetri.
- Jangan auto-approve tool tulis/eksekusi untuk workflow yang menjalankan `mmdc` otomatis — periksa dulu isi file inputnya.

## Hasil tes (VM ini, 2026-11-27)
`npx -y @mermaid-js/mermaid-cli --version` → berhasil: `12.2.0` (exit 0). Render diagram belum dites di VM (butuh headless Chromium).
