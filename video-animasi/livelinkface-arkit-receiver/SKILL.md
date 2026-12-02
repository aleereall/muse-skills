# LiveLinkFace ARKit Receiver — Face Capture iPhone ke Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh iPhone dengan kamera TrueDepth + aplikasi Live Link Face (gratis, Apple) + Blender 4.5/5.1 di laptop user. KALAU USER TIDAK PUNYA iPhone, SKILL INI TIDAK BISA DIPAKAI — jangan buang waktu install; pakai akting manual + shape key (lihat `blender-skills` → `blender-facial-shapekeys`).**

## Apa itu

Add-on Blender (satu file `__init__.py`) yang menerima data face tracking dari aplikasi **Live Link Face** di iPhone lewat UDP, lalu menerapkannya **real-time (~60 update/detik)** ke shape key karakter di Blender — 52 blendshape standar Apple ARKit — plus rotasi tulang mata/kepala/leher.

- Repo resmi: https://github.com/shun126/livelinkface_arkit_receiver
- Status repo (diverifikasi dari indeks GitHub/search, 2026-12-01 — **catatan: fetch langsung halaman repo sempat timeout, jadi jumlah bintang/commit TIDAK terverifikasi; yang terverifikasi: publik, dibuat 2025-10-01, GPL-3.0, versi 0.3, tidak diarsipkan**): add-on kecil satu file, rilis berupa zip `livelinkface_arkit_receiver-<version>.zip`.
- Mendukung Blender **4.5 dan 5.1** menurut README — **Blender 5.3.0 user belum tercantum; tes dulu di 5.3.0 sebelum dipakai di shot produksi.** Hanya protokol ARKit (mode MetaHuman Animator TIDAK didukung).

## Celah kualitas yang ditutup

**Ekspresi wajah tidak kebaca.** Selama ini ekspresi dibuat dengan menggeser mata/mulut manual per pose — lambat dan sering "datar". Dengan face capture, ekspresi direkam langsung dari wajah sendiri: kedip, senyum miring, alis naik, mulut menganga — lalu di-bake jadi keyframe dan di-exaggerate untuk gaya kartun. Ini satu-satunya jalur face mocap gratis yang ditemukan di GitHub untuk Blender (bukan langganan, bukan cloud).

## Lisensi

**GPL-3.0.** Gratis, termasuk komersial (dengan catatan GPL standar untuk redistribusi kode). Aplikasi Live Link Face (Apple) gratis; tidak ada biaya lain.

## Kebutuhan

- **iPhone dengan kamera TrueDepth** (iPhone X ke atas yang mendukung Face ID) + aplikasi **Live Link Face** (gratis di App Store).
- iPhone dan laptop **satu jaringan Wi-Fi yang sama** (data dikirim via UDP).
- Blender 4.5 / 5.1 (tercantum); 5.3.0 belum terverifikasi — tes dulu.
- **Karakter HARUS sudah punya 52 shape key bernama persis seperti ARKit** (case-sensitive): `eyeBlinkLeft`, `jawOpen`, `mouthSmileLeft`, `browInnerUp`, `cheekPuff`, `tongueOut`, dst. Shape key dengan nama lain diabaikan — jadi model yang sudah kompatibel "Perfect Sync" langsung jalan. Cara membuat ke-52 key itu: `blender-skills` → `blender-facial-shapekeys` (skrip `shapekeys.py -- --create arkit`), lalu sculpt tiap ekspresi satu per satu.
- Tanpa API key, tanpa akun, tanpa secret apa pun.

## Cara install & pakai (di laptop)

### 1. Install add-on

1. Unduh `livelinkface_arkit_receiver-<version>.zip` dari halaman **Releases** repo.
2. Blender → **Edit → Preferences → Add-ons → Install…** → pilih zip → centang untuk mengaktifkan.
3. Panel ada di **3D Viewport sidebar (N) → LiveLinkFace**.

### 2. Siapkan karakter

1. Buat 52 shape key ARKit di mesh kepala (lihat `blender-facial-shapekeys`).
2. (Opsional) siapkan bone mata/kepala/leher kalau mau rotasi kepala ikut terekam.
3. Di panel add-on, pilih **target object(s)** — bisa beberapa sekaligus (mis. wajah, bulu mata, gigi sebagai objek terpisah).

### 3. Rekam

1. Buka **Live Link Face** di iPhone, pastikan mode ARKit (bukan MetaHuman).
2. Arahkan iPhone ke wajah, jalankan receiver di Blender (panel LiveLinkFace) — nilai blendshape mengalir real-time ke shape key.
3. **Mirror Left/Right** tersedia kalau kiri-kanan terbalik (kamera depan).
4. Gunakan **Timelapse recording** / tools rekam di add-on untuk merekam take, lalu **bake jadi keyframe** — jangan biarkan hasil akhir bergantung pada stream live.
5. Tombol **Clear Shape Key Values** untuk reset semua ke 0.

### 4. Poles untuk gaya kartun (WAJIB untuk Shorts Roblox)

- Hasil mentah = ekspresi manusia realistis, skala 0–1. Untuk karakter blocky: **exaggerate** (kalikan nilai keyframe 1,3–1,8x di Graph Editor untuk punchline, mis. `mouthSmile` + `eyeSquint` saat tawa), tahan pose kunci 2–4 frame lebih lama (prinsip anticipation), dan gabungkan dengan gerakan kepala (kepala menunduk + bahu turun menjual "sedih" lebih dari mulut saja — lihat `roblox-animation` §4).
- Smoothing: bersihkan jitter kecil di Graph Editor; potong frame saat wajah keluar dari jangkauan kamera iPhone (tracking hilang = nilai loncat).
- Aturan frame-by-frame tetap berlaku: kirim frame ekspresi kunci untuk dicek sebelum render penuh.

## 52 blendshape ARKit (ringkas)

| Grup | Contoh nama shape key |
|---|---|
| Mata kiri/kanan (7+7) | `eyeBlinkLeft`, `eyeLookUpLeft`, `eyeSquintLeft`, `eyeWideLeft`, … |
| Rahang (4) | `jawForward`, `jawLeft`, `jawRight`, `jawOpen` |
| Mulut (20+) | `mouthSmileLeft/Right`, `mouthFrownLeft/Right`, `mouthPucker`, `mouthFunnel`, `mouthClose`, `mouthStretchLeft/Right`, `mouthRollUpper/Lower`, `mouthPressLeft/Right`, `mouthLowerDownLeft/Right`, `mouthUpperUpLeft/Right`, `mouthDimpleLeft/Right`, `mouthShrugLower/Upper` |
| Alis (5) | `browInnerUp`, `browDownLeft/Right`, `browOuterUpLeft/Right` |
| Pipi (3) | `cheekPuff`, `cheekSquintLeft/Right` |
| Hidung/lidah (3) | `noseSneerLeft/Right`, `tongueOut` |

Nama harus **persis** (case-sensitive) — satu huruf salah = shape key itu tidak bergerak.

## Kapan cocok / tidak cocok

**Cocok:**
- Ekspresi wajah natural yang direkam langsung — dialog, reaksi kaget, tawa, sedih.
- Karakter dengan 52 shape key ARKit yang sudah jadi (paling worth it kalau key-nya sudah dibuat sekali, dipakai untuk semua video berikutnya).

**Tidak cocok:**
- Tidak ada iPhone TrueDepth → **tidak bisa dipakai sama sekali** (webcam biasa jauh di bawah TrueDepth; `roblox-animation` sudah mencatat ini).
- Karakter blocky R6 yang wajahnya hanya gambar PNG di depan kepala kubus — shape key butuh mesh kepala yang bisa di-deform; wajah PNG tidak bisa di-drive shape key. Untuk R6 gaya capybluh, ekspresi tetap lewat **gambar wajah yang diganti per pose + mata/mulut sebagai objek terpisah** (lihat `roblox-animation` §4). Face capture ini baru berguna kalau kepala dibuat sebagai mesh dengan shape key — mis. karakter non-R6 atau versi R6 dengan kepala mesh.
- Blender 5.3.0 belum terverifikasi — tes install + stream 30 detik dulu sebelum merencanakan shot di atasnya.
- Bukan pengganti akting manual untuk punchline kartun: untuk Shorts tanpa dialog, 5–7 pose kunci manual yang di-exaggerate hampir selalu lebih lucu daripada retarget mentah.

## Alternatif yang dipertimbangkan (tidak dipasang)

- **ARKitBlendshapeHelper** (elijah-atkins, v1.0.0): add-on kecil untuk *membuat* shape key ARKit dari facial rig yang sudah ada (pose 52 frame lalu generate key). Fungsinya sudah tercakup `blender-skills` → `blender-facial-shapekeys` (skrip `shapekeys.py` + split/mirror) — duplikat, dilewati.
- **Universal Facial Mocap / MediaPipe → ARKit** (disebut di `roblox-animation`): webcam biasa, kualitas jauh di bawah TrueDepth, dan tidak ada satu repo kanonis yang terverifikasi — dilewati.

## SOP keamanan

- Tes di file `.blend` kosong + kepala uji (bukan proyek produksi) dulu; stream 30 detik, cek semua 52 key bergerak, baru bake.
- Satu jaringan Wi-Fi lokal saja — receiver ini listen UDP; jangan expose port ke internet.
- Jangan tulis secret/key/token apa pun — tidak dibutuhkan.
- Unduh hanya dari repo resmi / halaman Releases-nya; pin versi yang sudah dites.
- Catatan: `roblox-animation` sudah menyebut LiveLinkFace satu baris sebagai opsi — skill ini adalah versi lengkapnya (install + setup + mapping + bake), bukan duplikat.
