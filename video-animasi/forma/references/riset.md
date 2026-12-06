# Riset Forma — catatan verifikasi

Tanggal riset: 5 Des 2026. Sumber utama: repo GitHub resmi + SKILL.md upstream + tes langsung di VM ini.
Sebelumnya: disebut di riset harian 4 Des 2026 (`~/memory/2026-12-04.md` — "4.995★ per 2 Des", angka itu sudah kedaluwarsa; cek live 5 Des: 8.539★).

## Fakta terverifikasi langsung (5 Des 2026)

| Klaim | Status | Bukti |
|---|---|---|
| Repo resmi `wrong-nebula/forma` | ✅ | Halaman repo GitHub dibaca langsung |
| Dibuat 2026-12-02 | ✅ | Repo: `Created: 2026-12-02T18:09:07Z` |
| Stars 8.539, fork 687, 122 commit, 5 rilis | ✅ | Halaman repo GitHub, 5 Des 2026 11:39 UTC |
| Lisensi GPL-3.0 (GPL-3.0-or-later) | ✅ | Repo metadata + bagian License README |
| Bahasa Forma-Pipe, CLI, MCP, WASM | ✅ | README + SKILL.md upstream dibaca |
| Ekspor `.glb` (glTF 2.0 Y-up), `.obj`, `.stl`, `.step` faceted, `.3mf`, `.svg`, `.png`, `.blend` (via Blender bridge) | ✅ sebagian | `.glb`/`.png`/`.svg` dites di VM; `.obj`/`.stl`/`.step`/`.3mf`/`.blend` hanya dari docs — belum dites |
| `npx -y forma-3d` jalan di VM tanpa GPU | ✅ | 2 tes LULUS, lihat `TEST_LOG.md` |
| Node v24.22.1 + npm 10.9.4 di VM | ✅ | `node --version` / `npm --version` |
| `cargo` TIDAK ada di VM awal | ✅ | `cargo: command not found` (5 Des 11:39 WIB) |
| rustup + cargo 1.100.1 berhasil di-install | ✅ | Background install selesai, `RUSTUP_EXIT:0`, cargo 1.100.1 |
| `cargo build --release` dari clone repo | ⏳ | Dijalankan background 5 Des — hasil di `TEST_LOG.md` |
| Impor `.glb` ke Blender 5.3.0 | ❌ belum | VM tidak punya Blender; validasi hanya struktur file (magic `glTF` + JSON chunk ter-parse) |
| Angka benchmark README (77×, 3,49× token, 95,5% pass) | ❌ klaim proyek | Self-reported upstream (12 model / 9 lab vs Blender 5.3 `bpy`); tidak diverifikasi independen |
| MCP server `forma-3d-mcp` | ❌ belum dites | Muse di sini tidak pakai MCP client |

## Koreksi terhadap info lama

- **Stars "4.995 per 2 Des" (riset harian 4 Des) sudah kedaluwarsa.** Live 5 Des: 8.539. Repo naik ~3.500 star dalam 3 hari — viral, tapi juga artinya hype masih panas dan angka bisa bergerak cepat.
- **Satu sumber sekunder (draftship.dev) menyebut lisensi MIT** — itu merujuk versi sangat awal (v0.1). Repo resmi saat ini jelas GPL-3.0-or-later (dikonfirmasi 2 tempat: metadata repo + README). Yang dipakai: GPL-3.0-or-later.
- **"1,2 MB" di deskripsi repo vs "~1,7 MB native" di README** — keduanya dari proyek sendiri (deskripsi repo bilang 1,2 MB, README bilang ~1,7–1,8 MB native / ~0,8 MB WASM). Jangan kutip satu angka sebagai pasti; tulis kisaran.

## Penilaian kritis

**Bagus:**
- Beneran jalan di VM tanpa GPU via `npx`, eval milidetik, output valid — bukan vaporware. Dua tes (flange README + pos ronda buatan sendiri) lulus `WT=ok NM=0` di percobaan pertama.
- Bahasa Forma-Pipe jauh lebih pendek dari `bpy` untuk prop parametrik; `text3d` langsung berguna buat papan nama (Kampoeng Subreker, dll.).
- Ekspor `.glb` = format yang sama dipakai pipeline Blender user; tidak ada konversi aneh.

**Risiko:**
- **Umur 3 hari, 122 commit.** Churn cepat; sintaks bisa berubah. Skill ini harus dicek ulang kalau Forma rilis versi besar.
- **Benchmark klaim sendiri.** Angka "77× lebih cepat" itu vs cold-start Blender + GLB export, bukan vs render Eevee penuh — jangan dipakai buat janji performa ke user.
- **Bukan pengganti Blender.** Tidak ada rig, animasi, wajah, tekstur lukis. Nilainya hanya di prototyping prop/set + boolean.
- **GPL-3.0-or-later.** Untuk pemakaian sebagai tool tidak masalah; hati-hati kalau suatu hari mau mendistribusikan ulang kode Forma yang dimodifikasi.
- **PLATEAU / Skytree di artikel Jepang** bukan fitur Forma — itu workflow penulis artikel (data kota Jepang + Blender + AI video). Jangan dikira Forma bisa generate kota dari data.

## Sumber

- Repo: https://github.com/wrong-nebula/forma
- SKILL.md upstream: https://raw.githubusercontent.com/wrong-nebula/forma/main/SKILL.md
- npm: https://www.npmjs.com/package/forma-3d
- Docs hub: https://github.com/wrong-nebula/forma/blob/main/docs/README.md
- Artikel pemicu: X @niramayo2096 (5 Des 2026) quote-post artikel @kodama_aiojisan "Muse 動画制作の教科書" (panduan video Muse; Forma dipakai buat Skytree 634 m → orbit Three.js)
- Liputan sekunder (dipakai hanya untuk cross-check, bukan sumber utama): explainx.ai, aifrontierpost.com (hands-on npx, 3 Des 2026), yunyingai.net, gittrend.io
