# Wiggle Bones — Secondary Motion / Fisika Tulang untuk Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender 5.0+ di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Add-on-nya sendiri ringan (27 KB) dan tidak butuh GPU.**

## Apa itu

Add-on Blender gratis yang membuat pose bone berperilaku seperti rigid body berpegas secara real-time — tulang bergerak dengan lag, overshoot, dan settle setelah badan berhenti. Inilah **secondary motion / follow-through**: rambut, ekor, antena, tali, rantai, strap, dan aksesori bergerak mengikuti badan tanpa harus di-keyframe satu per satu.

- Repo resmi: https://github.com/Hans-xwh/wiggle-bones
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2026-05-22, **19 stars**, 2 watchers, 0 fork, 138 commit, 6 release, tidak diarsipkan.
- Ini refactor dari **Wiggle 2** (shteeve3d) — rantai fork: Wiggle 2 asli → Labhatorian → jurassicjordan → Hans-xwh. Fisika aslinya dipertahankan, yang diperbaiki: kompatibilitas Blender 5.0+, penyimpanan properti (dari ID property berantakan jadi Property Group), dan bug panel/preroll.
- Versi terakhir: **1.1.1** (27 KB). Juga terdaftar di Blender Extensions (di sana tertulis Blender 4.5 LTS+; README repo sendiri bilang 5.0+ — user di Blender 5.3.0 aman di kedua klaim itu).

## Celah kualitas yang ditutup

**Karakter kaku.** Animasi keyframe manual cenderung gerak "sekaligus berhenti sekaligus" — tidak ada overlap. Wiggle Bones memberi follow-through otomatis: rambut bacon bergoyang saat kepala menoleh, kucing di bahu / aksesori tertinggal sepersekian detik lalu menyusul, jubah/tali berayun. Ini satu-satunya skill di koleksi yang menangani secondary motion (dicek: tidak ada skill wiggle/jiggle/secondary-motion lain; `unirig` itu auto-rigging AI, `openbone` itu animasi 2D).

## Lisensi

**GPL-3.0** (file `LICENSE` di repo; halaman repo juga mencantumkan GPL-3.0). Gratis, termasuk komersial. Catatan GPL seperti biasa: add-on-nya GPL, tapi hasil karyamu (scene/render/video) tetap milikmu; yang terikat GPL hanya kalau kamu mendistribusikan ulang kode add-on yang dimodifikasi.

## Kebutuhan

- Blender **5.0 atau lebih baru** (user: 5.3.0 — cocok). Tidak butuh GPU, tidak butuh akun/API key/secret apa pun.
- **Penting:** wiggle adalah simulasi live — add-on harus aktif saat simulasi berjalan. Untuk render final / file yang dibuka tanpa add-on, **bake dulu ke keyframe** (ada tombol satu klik).

## Cara install & pakai (di laptop)

Install resmi (dari Blender Extensions, cara paling aman):

1. Di Blender: **Edit → Preferences → Get Extensions**, cari "Wiggle Bones", klik **Install**.
2. Alternatif: unduh rilis dari halaman GitHub → **Edit → Preferences → Add-ons → Install…**, pilih file `.zip`-nya, centang untuk mengaktifkan.

### Quick start (dari README resmi)

1. Aktifkan wiggle di scene: panel properties 3D Viewport → tab **Animation** → nyalakan wiggle untuk scene.
2. Pilih **Armature** → nyalakan wiggle untuk armature itu.
3. Masuk **Pose Mode**, pilih pose bone yang mau "wiggle" → nyalakan wiggle di head atau tail bone-nya. Catatan: bone yang terhubung (connected) ke parent tidak bisa pakai opsi head.
4. Atur fisika bone-nya: **Mass, Stiffness, Damp** (plus Stretch di Wiggle 2 lama). Aturan praktis: stiffness tinggi = kaku/cepat settle; damp tinggi = minim osilasi; mass tinggi = lebih lembam.
5. Mainkan timeline (Space) — simulasi jalan live saat scrub/play.
6. **Bake Wiggle** (di Global Utilities): mengubah semua simulasi wiggle yang terlihat jadi keyframe. Opsi: **Preroll** (jalankan simulasi sekian frame dulu biar settle sebelum frame 1) dan **Loop physics** (untuk animasi loop yang mulus, mis. idle/walk cycle).

### Fitur yang ada

- **Pinning:** bone wiggle bisa mengikuti target objek (pin target) — berguna mis. ujung rambut yang harus tetap menempel di bahu. Ada 4 solver: Forward (default, tercepat, tidak cocok dengan pin), Backwards (pin akurat, perilaku simulasi beda), Mixed, Dual (pin terkuat, paling berat).
- **Collision:** bone bisa bertabrakan dengan mesh/koleksi yang ditentukan — ada friction, bounce, stickiness, plus opsi Full Bone Collision (deteksi sepanjang bone, bukan cuma ujung).
- **Legacy Wiggle Cleanup:** membersihkan sisa ID Property dari Wiggle 2 lama, dengan opsi memindahkan setting lama ke struktur baru.
- **Library overrides:** aset yang di-link dari library bisa di-override wiggle-nya per scene.
- **Bone Pairs: MASIH WORK IN PROGRESS** — jangan dipakai produksi; README sendiri bilang mungkin tidak bekerja dengan benar.

## Cara pakai untuk karakter blocky Roblox R6

- **Jangan** pasang wiggle di bone lengan/kaki/torso R6 — bagian badan R6 itu kotak kaku, kalau tulangnya berpegas malah merusak siluet blocky.
- **Pasang di rantai bone aksesori/rambut:** helaian rambut bacon (kalau dibuat sebagai rantai bone kecil, bukan mesh statis), ekor/kumis kucing di bahu, ujung dasi, strap ransel, antena. Satu rantai = 2–4 bone sudah cukup untuk Shorts.
- Aturan: bone wiggle harus punya parent yang **tidak** wiggle — parent itulah yang dianimasikan, anaknya mengikuti dengan fisika.
- Selalu **bake sebelum render final** dan sebelum kirim file `.blend` ke orang lain; kalau tidak, file yang dibuka tanpa add-on akan kehilangan gerakan secondary-nya.

## Kapan cocok / tidak cocok

**Cocok:**
- Shot Roblox gaya capybluh: rambut/aksesori yang "hidup" tanpa keyframe ekstra — langsung menaikkan kualitas gerak.
- Rantai, tali, ekor, jubah, rambut karakter apa pun di Blender.
- Loop idle/walk: bake dengan preroll + loop physics untuk loop mulus.

**Tidak cocok:**
- Badan utama R6 yang harus tetap kaku/kotak.
- Simulasi kain/rambut strand yang sesungguhnya (itu ranah Cloth sim / Hair Dynamics — lihat `blender-skills` → `blender-hair-grooming` / `blender-simulation`).
- Bukan pengganti rigging: bone-nya harus sudah ada dulu (dibuat manual atau dari Rigify — lihat `blender-skills` → `blender-character-rigging`).

## Fork alternatif (tidak dipasang, dicatat saja)

README menyebut dua fork Wiggle 2 lain dengan fisika berbeda: **Jiggle Physics** (naelstrof, algoritma Verlet) dan **Wiggle 2: RTX Edition** (mayalhc, rewrite total sistem fisika). Dipilih Hans-xwh karena paling dekat dengan Wiggle 2 klasik yang sudah dikenal + eksplisit diperbaiki untuk Blender 5.0. Kalau suatu saat butuh perilaku fisika berbeda, kedua fork itu kandidat pertama — jangan pasang ketiganya sekaligus, nanti setting-nya bentrok.

## SOP keamanan

- Tes di file `.blend` kosong dulu: satu armature + rantai 3 bone, bake, cek keyframe terbentuk.
- Jangan tulis secret/key/token apa pun — add-on ini tidak membutuhkannya.
- Add-on Blender pihak ketiga bisa menjalankan kode arbitrer — unduh hanya dari repo resmi di atas atau Blender Extensions, dan pin versi 1.1.1 yang sudah diverifikasi.
- Setelah bake, simpan sebagai file baru (mis. `scene_baked.blend`) supaya versi live-wiggle tetap bisa diedit.
