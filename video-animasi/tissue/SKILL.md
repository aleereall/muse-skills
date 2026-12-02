# Tissue — Computational Design untuk Blender (Tessellate, Dual Mesh, Reaction-Diffusion)

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Add-on-nya sendiri tidak butuh GPU (akselerasi Numba opsional, CPU).**

## Apa itu

Add-on Blender untuk **computational design** oleh Alessandro Zomparelli (Co-de-iT): tessellate (menyalin komponen di atas permukaan mesh), dual mesh, lattice, polyhedra, contour curves, dan reaction-diffusion (pola organik ala koral/kulit). Dipakai untuk ornamen, pola permukaan, struktur generatif, dan detail organik di atas mesh dasar.

- Repo resmi: https://github.com/alessandro-zomparelli/tissue
- Docs & video tutorial: folder `docs` di repo + https://www.co-de-it.com/code/blender-tissue
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2015-07-01, **~1.103 stars**, 86 forks, 460 commit, 41 release, tidak diarsipkan.
- Commit terakhir: **23 Okt 2026** ("fix: fully clean up Tissue on disable").
- Versi: **0.3.76** (`blender_manifest.toml`, `blender_version_min = "4.5.0"`, lisensi `SPDX:GPL-3.0-or-later`).

## Bukti Blender 5.x

README resmi punya seksi **"Blender 5"** ("Download the latest release") dan test suite-nya (`tests/run_tests.py`, dijalankan GitHub Actions tiap push) berjalan di **Blender 4.5 LTS, 5.0, 5.1, 5.2, dan current beta**. User di 5.3.0: beta yang diuji saat itu adalah 5.3 — cakupan 5.x terverifikasi oleh test otomatis repo sendiri.

Catatan: Tissue **sudah ikut ter-bundle di Blender** secara default — tapi README menyarankan update manual ke versi terbaru dari repo untuk fitur lebih baru dan stabilitas lebih baik. Kalau aktifkan, aktifkan hanya versi terbaru (yang kedua), abaikan yang lama.

## Lisensi

**GPL-3.0-or-later** (dideklarasikan di `blender_manifest.toml`; README: *"Tissue is free and open-source"*). Gratis, termasuk komersial. Catatan GPL seperti biasa: add-on-nya GPL, tapi hasil karyamu (model/scene/render/video) tetap milikmu; yang terikat GPL hanya kalau kamu mendistribusikan ulang kode add-on yang dimodifikasi.

## Kebutuhan

- Blender 4.5+ (user: 5.3.0 — cocok, lihat bukti di atas).
- Tidak butuh GPU. Tidak butuh akun/API key/secret apa pun.
- Numba (untuk akselerasi sebagian fungsi) bersifat opsional; fungsi inti jalan tanpa itu.

## Cara install & pakai (di laptop)

1. Unduh release terbaru dari https://github.com/alessandro-zomparelli/tissue/releases
2. Edit → Preferences → Add-ons → Install… → pilih zip → aktifkan. Kalau muncul dua versi Tissue (bawaan Blender + yang baru), aktifkan **hanya yang terbaru**.
3. Jalankan test sendiri bila ragu (dari repo): `blender --background --factory-startup --python tests/run_tests.py`

### Alur kerja singkat (relevan buat pipeline karakter)

Tissue **bukan** tool rig/animasi karakter — nilainya di pipeline karakter 3D:

1. **Tessellate**: tempel komponen (sisik, duri, stud, ornamen armor) mengikuti permukaan mesh karakter — mis. sisik di punggung monster, paku di jaket.
2. **Reaction-diffusion**: pola organik (kulit koral, kamuflase, retakan) sebagai weight/texture di atas mesh.
3. **Dual mesh / polyhedra**: ubah mesh jadi struktur rangka/lattice untuk prop sci-fi atau rangka bangunan set.
4. Untuk karakter itu sendiri, tetap pakai rig manual / `roblox-animation` — Tissue hanya memperkaya permukaan & ornamennya.

## Kapan cocok / tidak cocok

**Cocok:**
- Ornamen berulang di atas permukaan karakter/prop (sisik, stud, panel armor).
- Pola organik generatif untuk tekstur/weight.

**Tidak cocok:**
- Rigging / animasi karakter — bukan fungsinya.
- Mesh yang UV-nya belum rapi — tessellate sensitif terhadap topologi; bersihkan mesh dulu.

## SOP keamanan

- Tes di file Blender kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tessellate di mesh high-poly bisa berat — simpan dulu sebelum menjalankan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
