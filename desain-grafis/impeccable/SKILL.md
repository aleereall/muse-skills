# Impeccable — Kosakata Desain & Umpan Balik Senior Designer untuk Coding Agent

## Apa itu

Skill desain untuk coding agent: memberi agen **kata-kata untuk yang kamu mau** ("make it pop" ditebak agen; perintah bernama seperti `bolder` atau `quieter` memuat playbook untuk satu gerakan dan satu target), plus **reviewer** (critique dan audit) dan **detektor AI slop** dengan 62 aturan deterministik — tanpa LLM, tanpa API key.

- Repo resmi: https://github.com/pbakaus/impeccable
- Docs: https://impeccable.style/docs
- Status repo (diverifikasi 2026-11-28): publik, dibuat 2025-11-16, ~118.256 stars, 7.079 forks. Sangat populer dan aktif (terakhir di-update hari yang sama).
- Dibuat oleh Paul Bakaus, berangkat dari skill `frontend-design` milik Anthropic.

Masalah yang disasar: agen tanpa arahan desain selalu menghasilkan pola yang sama — Inter untuk semua font, gradien ungu-biru, kartu di dalam kartu, teks abu-abu di atas latar berwarna, tile ikon kotak membulat di atas setiap heading. Impeccable menangkap pola itu sebelum shipping.

## Lisensi

**Apache 2.0.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub, 2026-11-28.)

## Kebutuhan

- Node hanya dibutuhkan untuk `npx`. Skill-nya sendiri menjalankan engine binary mandiri yang ikut terpasang atau diunduh sekali ke `~/.impeccable/bin/`.
- **Tidak butuh API key, GPU, atau akun berbayar** untuk perintah dan detektor.
- Live mode butuh dev server yang sedang jalan + Chrome/Edge terinstall, dan bekerja dengan Vite, Next, SvelteKit, Astro, Nuxt, dan HTML biasa.
- Scan URL (`npx impeccable detect https://...`) memakai Chrome atau Edge yang terinstall di mesin.
- Mendukung banyak harness: Claude Code, Cursor, Codex CLI, GitHub Copilot, Devin, Replit Agent, Gemini CLI, Grok Build, OpenCode, Google Antigravity, Kiro, Trae, Rovo Dev, Qoder, Mistral Vibe, Pi, Hermes Agent, DeepSeek Harness, Veto, dan **Muse**.
- **Catatan untuk Muse:** menurut README, install Muse bersifat user-scope saja (salin `workspace/custom-skills/impeccable` ke `~/workspace/custom-skills/`), dan **tanpa design hook maupun subagent native** — peran agen berjalan inline. Jadi di Muse, Impeccable berfungsi sebagai panduan + CLI detektor, bukan hook otomatis yang memindai setiap edit.

## Cara install & pakai

```bash
npx impeccable install
```

Installer mendeteksi coding tool yang ada, menanyakan instalasi project atau global, dan menawarkan design hook bila tool-nya mendukung. **Terima hook-nya** — tanpa hook, detektor hanya jalan kalau ada yang ingat menjalankannya. Setelah itu reload coding tool. Update: `npx impeccable update`. Untuk script: `npx impeccable install --providers=claude,codex,cursor --scope=project|global`.

Alur kerja kanonik:

```
/impeccable init                          # sekali per proyek: membaca kode, menulis PRODUCT.md
/impeccable document                      # menangkap sistem visual yang ada ke DESIGN.md
/impeccable critique the pricing cards    # review UX berskor, perbaikan diurutkan
/impeccable audit                         # laporan teknis: aksesibilitas, performa, theming, responsif (P0 blokir s.d. P3 polish)
/impeccable polish settings               # sentuhan akhir sebelum shipping
/impeccable bolder the pricing cards      # arahkan satu gerakan ke satu target
/impeccable live                          # pilih elemen di browser, putar-putar varian, terima lalu ditulis balik ke source
```

24 perintah: **Steer** (`bolder`, `quieter`, `distill`, `colorize`, `typeset`, `layout`, `animate`, `delight`, `overdrive`), **Review** (`critique`, `audit`), **Finish** (`polish`, `harden`, `clarify`, `adapt`, `optimize`, `onboard`), **Iterate live** (`live`, `generate`), **Plan & setup** (`shape`, `init`, `document`, `extract`). `craft` adalah alias lawas yang sudah deprecated. Target yang sempit memberi hasil lebih baik daripada satu halaman sekilas.

Detektor juga bisa jalan mandiri di terminal / CI, tanpa agen:

```bash
npx impeccable detect src/                    # pindai direktori
npx impeccable detect https://example.com     # pindai halaman render (butuh Chrome/Edge)
npx impeccable detect --json .                # output machine-readable
npx impeccable detect --sarif src/            # SARIF 2.1.0 untuk code scanning
npx impeccable detect --list-rules            # semua aturan + id + deskripsi
```

Exit code `2` = ada temuan, `1` = target tidak bisa dipindai. Aturan yang butuh halaman render (mis. kontras rendah, teks terlalu kecil) hanya jalan saat memindai URL — arahkan juga ke dev server lokal (`http://localhost:5173`).

File kerja Impeccable ditulis di bawah `.impeccable/`. Yang layak masuk repo: `config.json`, `live/config.json`, `design.json`, `surfaces/*.md`, `critique/ignore.md`, `PRODUCT.md`, `DESIGN.md`. Sisanya (screenshot, cache, state runtime) sebaiknya di-ignore — README menyediakan blok `.gitignore` siap salin.

## Batasan — baca dulu

- **Paling kuat untuk interface yang sudah ada.** Membangun halaman baru dari nol bisa, tapi itu mode yang lebih sulit — mulai dari satu komponen.
- **Hook berjalan di luar persetujuan model.** Di Claude Code, hook perintah yang terinstall jalan bahkan saat kamu menolak perintah model itu sendiri, jadi edit pertama bisa mengunduh engine. Periksa hook yang terinstall sebelum run tanpa pengawasan.
- **Live mode punya risiko keamanan yang ditulis eksplisit di README:** saat tidak ada sesi chat yang polling, Apply bisa menjalankan CLI `codex` (atau `claude` bila codex tidak ada) dari PATH **dengan approvals, permission checks, dan sandboxing dimatikan** (`--dangerously-bypass-approvals-and-sandbox` / `--permission-mode bypassPermissions`) dan environment diwariskan. Atur `IMPECCABLE_LIVE_COPY_AGENT=chat` untuk menjaga Apply tetap di sesi chat, atau `off` untuk mematikan Apply. Jangan pakai live mode di repo yang tidak dikenal tanpa memeriksa dulu script `impeccable:manual-edit-validate` di `package.json` — live mode menjalankannya dengan permission kamu.
- **Live mode hanya mengedit checkout lokal** — jangan menyuntikkannya ke situs production atau melemahkan CSP production demi live mode.
- **Telemetri:** saat desain baru dimulai, skill mengambil daftar arah visual dari katalog impeccable.style. Mematikan telemetri tidak menghentikan request itu — hanya menghentikan pencatatan anonim arah mana yang ditampilkan/dipilih. Nama proyek, file, kode, dan `PRODUCT.md` tidak pernah dikirim. Matikan dengan `npx impeccable telemetry off`, `DO_NOT_TRACK=1`, atau `"telemetry": false` di `.impeccable/config.json`.
- **Detektor web-only untuk sebagian aturan** — audit native (iOS/Android) membaca source SwiftUI/Compose/React Native/Flutter, tapi detektor dan live mode tetap web-only karena bekerja pada HTML/CSS di browser.
- **Bukan pengganti desainer.** Ini kosakata + reviewer + linter; keputusan rasa akhir tetap di manusia.

## Kapan cocok / tidak cocok

**Cocok:**
- Review dan poles halaman/komponen yang sudah dibuat agen — terutama halaman web, landing page, dan aplikasi yang diproduksi skill lain (mis. halaman daftar skill, kantor virtual).
- Gate kualitas di CI: gagalkan PR hanya untuk temuan baru (pakai `--sarif` + GitHub code scanning).
- Menangkap AI slop (font Inter di mana-mana, gradien ungu-biru, kartu bersarang) sebelum shipping.

**Tidak cocok:**
- Sebagai satu-satunya "desainer" untuk produk baru tanpa brief yang jelas — mulai dari `init` + `shape` dulu.
- Proyek native app untuk detektor/live mode (web-only).
- Lingkungan tanpa Node sama sekali — meski ada cara salin manual (ZIP dari impeccable.style), itu melewatkan hook dan subagent.

## SOP keamanan

- Periksa hook yang diinstall (`/impeccable doctor` menemukan context file basi, setting tak terpakai, dan hook rusak) sebelum run tanpa pengawasan.
- Di repo asing, periksa dulu script `impeccable:manual-edit-validate` sebelum memakai live mode; pertimbangkan `IMPECCABLE_LIVE_COPY_AGENT=off`.
- Jangan tulis secret / API key / token apa pun di `PRODUCT.md`, `DESIGN.md`, atau file proyek — Impeccable tidak membutuhkannya.
- Matikan telemetri bila tidak mau katalog arah visual mencatat pilihan (`npx impeccable telemetry off`).
