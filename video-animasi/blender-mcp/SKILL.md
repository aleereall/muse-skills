# Blender MCP

> **PANDUAN SAJA — tidak jalan di VM ini, butuh Blender 3.0+ di laptop + Python 3.10+.**

## Apa itu

Server MCP yang menghubungkan coding agent (Claude dkk.) ke Blender: agent bisa membuat/mengedit scene, objek, material, lighting, kamera, dan merender — lewat tool MCP, bukan lewat klik manual di UI Blender.

- Repo resmi: https://github.com/ahujasid/mcp-for-blender
- Nama lama: `blender-mcp`, sekarang **`mcp-for-blender`** (repo yang sama, nama diganti Sep 2026; paket PyPI juga `mcp-for-blender`, tapi `uvx blender-mcp` lama masih jalan). Jangan tertukar dengan fork lain yang masih pakai nama lama — dan waspada repo tiruan (pernah ada `anujasid`, satu huruf beda): pastikan publisher-nya **ahujasid**.
- **Stars:** ~36.089, ~3.326 fork, **MIT** (28 Nov 2026, halaman repo GitHub) · dibuat 2025-03-07.
- Jalur: MCP server (Python) + add-on Blender. Bukan CLI mandiri, bukan API cloud.

## Cara install & pakai (di laptop)

Cara resmi saat ini (README repo, Nov 2026) — **jangan clone manual + pasang add-on dari folder `addon/`** (alur lama, sudah tidak sesuai README):

1. Install Blender 3.0+ dari https://www.blender.org/download/ dan Python 3.10+. Butuh juga package manager **`uv`**.
2. Setup otomatis (satu perintah, mengurus client MCP + add-on Blender):
   ```bash
   # macOS / Linux
   curl -LsSf https://www.mcp-for-blender.com/install.sh | sh
   # Windows (PowerShell)
   irm https://www.mcp-for-blender.com/install.ps1 | iex
   # Kalau uv sudah ada: uvx mcp-for-blender setup
   ```
   (Hati-hati: ini menjalankan script dari internet — baca dulu `install.sh`/`install.ps1` sebelum jalan; alternatif tanpa script: `winget install --id=astral-sh.uv -e` lalu `uvx mcp-for-blender setup`.)
3. Atau manual (3 langkah): install `uv` (jangan via `pip install uv`), daftarkan server ke MCP client — mis. Claude Code: `claude mcp add blender uvx mcp-for-blender` — lalu install add-on: `uvx mcp-for-blender install-addon`, kemudian di Blender aktifkan "Interface: MCP for Blender" (file add-on-nya `addon.py` di root repo, bukan folder `addon/`).
4. Di Blender, server add-on mulai otomatis saat Blender dibuka; cek lewat panel sidebar (tekan `N` → tab MCP for Blender, tombol "Start MCP Server" bila belum jalan). Minta agent buat scene sederhana dulu (mis. kubus + lampu + render) untuk memastikan koneksi hidup.
5. Pin versi/commit eksak dari repo; jangan pakai `main` yang bergerak. Bila install gagal karena Python (conda/pyenv), pin `--python 3.11` + `UV_PYTHON_PREFERENCE=only-managed` (lihat README, "Pin the Python version").

## Butuh apa

- Blender 3.0+ (belum ada di VM ini), Python 3.10+, **`uv`** (wajib — jangan `pip install uv`).
- Tanpa GPU khusus untuk scene ringan; render Cycles berat tetap butuh GPU.
- Inti (scene/objek/material/render): tanpa API key, tanpa akun. **Pengecualian:** generate model 3D via AI (Meshy, Tripo, Hunyuan3D, Hyper3D Rodin) dan World Labs butuh API key sendiri, atau paket Premium repo (tanpa bawa key sendiri) — klaim lama "tanpa API key" hanya berlaku untuk inti.

## Alternatif: rust-blender-mcp (versi Rust)

Ada versi yang ditulis ulang dalam Rust, untuk Blender 4.2+: https://github.com/EL4CTEO/rust-blender-mcp (publisher **EL4CTEO**, bukan ahujasid). Paket: npm `@el4cteo/rust-blender-mcp` atau crates.io `rust-blender-mcp`. Status saat diperiksa: **Apache-2.0**, ~716 stars, 73 commit, 44 fork.

Klaim dari repo (belum diverifikasi di sini, Blender tidak ada di VM):
- **21 tool bertipe** untuk modeling, material, UV, bake, animasi, render, dan ekspor. Postingan X menyebut 26 tool; angka itu tidak cocok dengan README.
- `batch` menjalankan sampai 200 tool dalam satu panggilan, semua atau tidak sama sekali. Tiap perubahan jadi satu langkah undo dan di-rollback bila gagal.
- Render dan pemeriksaan visual (beberapa kamera, wireframe, face orientation, diff dua gambar).
- Python lewat `exec` berjalan di bawah kebijakan `guarded` secara default; `--exec off` mematikannya.
- Klaim kecepatan (startup 19 ms vs 1,0 s; scene read 0,25 ms vs 53 ms; 100 objek 440 ms vs 5,5 s) diukur penulisnya sendiri terhadap mcp-for-blender 2.4.1 di Blender 5.3 Windows 11. Judul repo menulis "20x" di halaman About dan "30x" di README. Reproduksi lewat `docs/bench.mjs` di repo.

Pasang (dari README repo):

```sh
npm install -g @el4cteo/rust-blender-mcp   # atau: cargo install rust-blender-mcp
rust-blender-mcp install                   # pasang ekstensi ke Blender
claude mcp add --scope user blender -- rust-blender-mcp
rust-blender-mcp doctor                   # cek seluruh rantai
```

- Untuk client lain: `{"mcpServers": {"blender": {"command": "rust-blender-mcp"}}}`.
- Jangan daftarkan dua server dengan nama `blender` di client yang sama. Pilih salah satu, `blender-mcp` (ahujasid) atau versi Rust ini.
- Pilih versi Rust bila butuh tool call yang lebih cepat atau render multi-kamera. `blender-mcp` tetap pilihan yang lebih mapan: bintangnya lebih banyak dan sudah lebih lama dipakai. Repo Rust ini masih muda.

SOP tambahan untuk versi Rust:
- Pin versi npm/crates (jangan `@latest` untuk proyek sungguhan).
- Mulai dengan `--read-only` atau `--exec off` sampai tool-nya dipahami.
- Mode remote TCP (`BMCP_TCP_LISTEN`) hanya di loopback dan lewat SSH tunnel. Token-nya tidak terenkripsi.
- Token dan key jangan ditulis di chat atau di file skill.

## Lisensi & batas komersial

- **MIT** (file `LICENSE` di repo, © 2025 Siddharth Ahuja; badge + halaman repo GitHub, 28 Nov 2026) — bebas komersial. Repo ini **bukan** buatan Blender Foundation (proyek komunitas, pihak ketiga).
- Blender sendiri GPL — hasil karyamu (model/scene/render) tetap milikmu, tapi add-on/script turunan GPL perlu diperhatikan kalau didistribusikan.

## SOP keamanan

- Tes di folder/proyek Blender kosong dulu; jangan arahkan ke file `.blend` produksi sebelum paham tool-nya.
- Telemetri **opt-in, mati secara default** (README, "Telemetry Control") — jangan berasumsi ia aktif. `DISABLE_TELEMETRY=true` hanya mematikan juga rekaman anonim minimal yang tersisa; set itu bila mau nol telemetri.
- Jangan expose port/socket server MCP ke internet — hanya localhost. Socket server add-on **tanpa autentikasi/enkripsi** (peringatan README, "Limitations & Security Considerations").
- Audit kode server + add-on sebelum dipakai (ini MCP yang mengontrol aplikasi: baca dulu tool apa saja yang diekspos).
- Pin versi/commit eksak dari repo; jangan pakai `main` yang bergerak.
- Mode read-only dulu: mulai dengan tool baca/inspeksi scene; jangan auto-approve tool tulis/eksekusi/hapus.
- Jangan tulis secret/key/token/password di file konfigurasi MCP atau di chat.
- Patuhi ToS layanan apa pun yang dipakai bersama skill ini.
