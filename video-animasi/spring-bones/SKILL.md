# Spring Bones — Efek Pegas / Bouncy di Tulang untuk Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Add-on-nya sendiri satu file Python ringan dan tidak butuh GPU.**

## Apa itu

Add-on Blender yang memberi efek pegas / bouncy dinamis ke pose bone: saat parent bone bergerak, child bone tertinggal lalu menyusul dengan osilasi — rambut, ekor, antena, tali, dan aksesori bergerak mengikuti badan tanpa di-keyframe satu per satu. Efeknya bisa ke posisi dan rotasi, dengan parameter Bouncy, Speed, gravitasi, dan collision.

- Repo resmi: https://github.com/artellblender/springbones
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2019-09-12, **~835 stars**, 130 forks, 50 commit, 0 release, tidak diarsipkan.
- Commit terakhir: **29 Mar 2026 — "Updated to Blender 5x"** (PR #6, dari Likkkez). Ini bukti 5.x-nya.
- Versi: **1.10.10**, satu file `spring_bones.py`. `bl_info` masih mendeklarasikan `blender (2, 80, 0)` — angka minimum lama yang tidak ikut dinaikkan saat update 5.x, jadi jangan kaget membacanya.

## Peringatan keras dari author (baca dulu)

README resmi bilang sendiri: *"Warning, it's currently in a very early state, alpha-proof of concept"* dan *"It's not production ready, it's mainly a toy to play with :)"* — *"User support is not granted for it considering this early state, it may be buggy but still fun to play with."* Perlakukan sebagai mainan eksperimen, bukan tulang punggung produksi.

## Lisensi

**TIDAK ADA LISENSI.** Halaman GitHub tidak mencantumkan lisensi apa pun dan repo tidak punya file `LICENSE`. Artinya: secara hukum jangan anggap bebas pakai / bebas komersial / bebas distribusi ulang. Pakai sendiri untuk belajar dan produksi video sendiri masih dalam area abu-abu yang umum ditoleransi untuk add-on tanpa lisensi, tapi **jangan redistribusikan, jangan jual, jangan klaim sebagai milikmu**. Kalau butuh yang lisensinya jelas, pakai skill `wiggle-bones` (GPL-3.0, terawat, Blender 5.0+).

## Spring Bones vs Wiggle Bones (skill yang sudah ada)

Keduanya secondary motion tulang. Bedanya:

- **Wiggle Bones** (sudah ada di koleksi): refactor modern dari Wiggle 2, GPL-3.0, terawat aktif, Blender 5.0+, simpan properti rapi (Property Group), ada tombol bake satu klik. **Ini pilihan default.**
- **Spring Bones**: lebih tua dan alpha, tapi punya dua hal yang Wiggle Bones tidak sebut: **collision** (bone-bone collision dan mesh collision — tulang bisa didorong menjauh dari collider) dan **axis locking** (kunci sumbu gerak pegas). Pakai Spring Bones hanya kalau butuh collision / axis lock itu, dan siap menghadapi bug alpha.

## Kebutuhan

- Blender 5.x (user: 5.3.0 — commit "Updated to Blender 5x" 29 Mar 2026 adalah buktinya; tapi karena `bl_info` masih (2,80,0) dan tidak ada test suite, **uji dulu di file kosong** sebelum dipakai di proyek).
- Tidak butuh GPU, tidak butuh akun/API key/secret apa pun. Butuh `numpy` (sudah bawaan Blender).

## Cara install & pakai (di laptop)

1. Unduh `spring_bones.py` dari repo (tombol file → Raw → Save, atau clone repo).
2. Di Blender: **Edit → Preferences → Add-ons → Install…**, pilih `spring_bones.py`, centang untuk mengaktifkan.
3. Masuk **Pose Mode**, pilih armature → panel **Spring Bones** di sidebar (Bone tools, sebelah kanan).
4. Pilih child bone → klik **Enable Bone** (harus child bone, bukan root).
5. Atur **Bouncy**, **Speed**, gravitasi, dan collision bila perlu.
6. Klik **Start** untuk efek interaktif, atau **Start - Animation Mode** untuk efek yang jalan per frame change (mendukung baking).
7. Baking: tekan F3 → ketik "bake" → NLA Bake. **Wajib bake sebelum render final / sebelum file dibuka tanpa add-on**, karena simulasi live tidak tersimpan sebagai keyframe.

## Kapan cocok / tidak cocok

**Cocok:**
- Eksperimen secondary motion cepat di satu-dua bone (rambut bacon bergoyang, ekor, antena).
- Butuh collision tulang-vs-mesh atau axis locking — yang tidak ada di Wiggle Bones.

**Tidak cocok:**
- Produksi utama / deadline — ini alpha tanpa support; pakai `wiggle-bones`.
- Karakter yang butuh hasil deterministik dan stabil di semua scene — tidak ada test suite, perilaku di 5.3 belum terverifikasi di VM ini (tidak ada Blender di VM).

## SOP keamanan

- Tes di file Blender kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Bake ke keyframe sebelum render final dan sebelum membagikan file .blend ke orang lain.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
