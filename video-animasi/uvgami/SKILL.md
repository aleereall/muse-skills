# UVgami — Automatic UV Unwrapping untuk Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Engine-nya CPU-only, tidak butuh GPU.**

## Apa itu

Add-on Blender untuk **automatic UV unwrapping**: buka seam dan rapikan UV island otomatis dengan tiga engine — OptCuts, xatlas, dan PartUV (AI segmentation). Ada mode Plan (preview + edit region + edit part), symmetry, proxy mode untuk high-poly, dan UV editor tools (Unwrap Island, Relax Island, Combine Islands).

- Repo resmi: https://github.com/danielboxer/UVgami
- Coba di browser (tanpa install): https://uvgami.com — ada web unwrapper + desktop app.
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2023-01-08, **~301 stars**, 22 forks, 467 commit, 3 release (40 tag), tidak diarsipkan.
- Commit terakhir: **23 Nov 2026** — repo sangat aktif.
- Versi: **2.5.0** (`blender_manifest.toml`, `blender_version_min = "4.3.0"`, platform Windows x64/ARM64, Linux x64, macOS ARM64).

## Bukti Blender 5.3.0

Dari commit history resmi: **20 Nov 2026 — "update ci blender to 5.3"** (commit `f833a79`). CI-nya diuji terhadap Blender 5.3 — ini bukti 5.3 langsung dari repo, bukan klaim postingan.

## Lisensi — baca nuansanya, ini penting

- **Add-on-nya GPL-3.0** (`SPDX:GPL-3.0-or-later` di manifest). Gratis, termasuk komersial.
- **Engine binaries** (OptCuts/xatlas/PartUV yang diunduh lewat tombol Download Engine) berada di bawah **UVgami Engine License** — README menyatakan *"free to use, including commercially, when you unwrap with the add-on"*.
- **PENGECUALIAN: PartUV AI segmentation TIDAK BOLEH dipakai komersial** (lisensi NVIDIA). README: *"PartUV AI segmentation can't be used commercially (NVIDIA license)"*. Shorts yang dimonetisasi = komersial. Jadi: **untuk video monetisasi, pakai engine OptCuts atau xatlas saja — jangan PartUV.**

## Kebutuhan

- Blender 4.3+ (user: 5.3.0 — cocok, CI 5.3, lihat bukti di atas).
- CPU only — ketiga engine berjalan di CPU, tidak butuh GPU.
- Internet saat pertama kali: engine diunduh lewat tombol **Download Engine** di N-panel (izin network di manifest memang untuk ini). Tidak butuh akun/API key/secret apa pun.

## Cara install & pakai (di laptop)

1. Unduh `UVgami.zip` terbaru dari halaman Releases repo.
2. Drag & drop file zip ke jendela Blender (atau Edit → Preferences → Add-ons → Install…).
3. Di Blender, tekan **Download Engine** di N-panel untuk mengunduh engine unwrapping.
4. (Opsional, update otomatis) Tambahkan repository URL `https://uvgami.com/index.json` di Blender.

### Alur kerja singkat

1. Pilih mesh karakter/prop → N-panel UVgami → pilih engine (**OptCuts** untuk hasil paling rapi di hard-surface/organik; **xatlas** untuk cepat dan stabil).
2. **JANGAN pilih PartUV untuk proyek monetisasi** (lihat lisensi di atas).
3. Pakai **Plan mode** untuk preview segmentasi sebelum unwrap penuh; edit region/part bila ada bagian yang salah potong.
4. Unwrap → cek di UV Editor → lanjut ke Ucupaint / baking tekstur.

## Kapan cocok / tidak cocok

**Cocok:**
- UV unwrap karakter Roblox/blocky dan prop organik/hard-surface sebelum tekstur — jauh lebih cepat dari unwrap manual.
- Mesh hasil import (PSK, FBX, scan) yang UV-nya berantakan.

**Tidak cocok:**
- UV presisi piksel-per-piksel untuk pixel art / texture atlas game yang ketat — tetap perlu sentuhan manual setelah auto-unwrap.
- Proyek komersial + engine PartUV (dilarang lisensi NVIDIA) — pakai OptCuts/xatlas.

## SOP keamanan

- Tes di file Blender kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Engine diunduh dari server UVgami — unduh hanya lewat tombol resmi di add-on, jangan dari link pihak ketiga.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
