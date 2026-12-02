# Camera Shakify — Camera Shake Realistis (Hasil Motion-Capture) untuk Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Add-on-nya sendiri tidak butuh GPU.**

## Apa itu

Add-on Blender untuk menambahkan **camera shake realistis dari data motion-capture asli** ke kamera — bukan noise prosedural acak. Pilih jenis shake (genggam, jalan, lari, dsb.), atur kecepatan & timing offset, tumpuk beberapa shake di satu kamera, lalu bake bila perlu. Dibuat oleh Cessen (Nathan Vegadahl) & Ian Hubert — nama yang dikenal di komunitas Blender.

- Repo resmi: https://github.com/EatTheFuture/camera_shakify
- Video demo: ada di README (tautan YouTube).
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2021-06-25, **~1.285 stars**, 120 forks, 40 commit, 0 release (4 tag), tidak diarsipkan.
- Commit terakhir: **7 Feb 2026** (Release v0.5.1).
- Versi: **0.5.1** (`blender_manifest.toml`, `blender_version_min = "4.4.0"`).

## Bukti Blender 5.x

CHANGELOG resmi v0.5.1 (2026-02-07): *"Fix bug caused by a change in **Blender 5.0's Python API** for creating drivers. It caused the location component of the shake to not animate."* — perbaikan eksplisit untuk Blender 5.0. Versi sebelumnya (0.5.0, 2025-02-10) sudah diperbarui ke slotted/layered Action API Blender 4.4. User di 5.3.0: 5.0 sudah dites lewat perbaikan ini; 5.3 belum disebut eksplisit — **uji dulu di file kosong**.

## Lisensi — dua lisensi, keduanya bebas

- **Kode add-on: GPL-3.0** (`LICENSE_CODE.md`).
- **Data camera shake: CC0** (public domain, `LICENSE_DATA.md`) — bebas dipakai, termasuk komersial, tanpa atribusi.
- Gratis, termasuk komersial, di kedua sisinya.

## Kebutuhan

- Blender 4.4+ (user: 5.3.0 — cocok, lihat bukti di atas).
- Tidak butuh GPU. Tidak butuh akun/API key/secret apa pun.
- Catatan render farm: shake tidak berfungsi tanpa add-on terinstall — ada tombol khusus untuk menyiapkan file .blend buat render farm (membuat skrip Python auto-execute kecil di dalam file agar shake tetap jalan).

## Cara install & pakai (di laptop)

1. Unduh rilis dari repo (atau dari Blender Extension Platform — add-on ini sudah berformat extension sejak 0.3.0).
2. Edit → Preferences → Get Extensions / Add-ons → Install… → pilih file → aktifkan.
3. Pilih kamera → panel Camera Shakify → pilih jenis shake → atur speed & timing offset.
4. Putar timeline — shake mengikuti kamera secara live.
5. Untuk render final di mesin lain / render farm: pakai tombol prep render-farm di add-on, atau **bake** animasi kamera ke keyframe dulu.

### Alur kerja singkat (buat Shorts gaya capybluh)

1. Kamera statis di scene dialog → tambah shake "handheld" ringan → adegan terasa hidup, tidak seperti CCTV.
2. Adegan kejar/aksi → shake lebih kuat + speed lebih tinggi.
3. Jangan over-shake di Shorts vertikal: penonton HP cepat pusing; mulai dari intensitas kecil, naikkan hanya di momen aksi.
4. Shake adalah lapisan di atas animasi kamera yang sudah ada (bukan pengganti keyframe kamera).

## Kapan cocok / tidak cocok

**Cocok:**
- Semua Shorts 3D: handheld feel instan tanpa keyframe shake manual.
- Adegan aksi/kejar yang butuh energi.

**Tidak cocok:**
- Shot yang harus stabil presisi (diagram, showcase produk diam) — matikan shake di shot itu.
- Kalau shake dibutuhkan sebagai bagian dari file .blend yang dibagikan tanpa add-on — harus di-bake dulu (lihat catatan render farm di atas).

## SOP keamanan

- Tes di file Blender kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Bake ke keyframe sebelum render final di mesin lain / sebelum membagikan file .blend.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
