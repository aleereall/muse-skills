# Video Encoding Quality — Ukur & Encode Video Final dengan VMAF + SVT-AV1

> **PANDUAN SAJA — pengukuran dan encode jalan di laptop user.** FFmpeg di VM ini kemungkinan tidak dikompilasi dengan `libvmaf`/`libsvtav1`; jangan andalkan VM untuk langkah ini. Render dan ukur di laptop (Ryzen 5, RTX 3050, 16 GB).

## Apa itu

Skill ini menutup ujung terakhir rantai kualitas: **master final sebelum upload**. Dua alat:

1. **VMAF** (Netflix) — metrik kualitas video perseptual: memberi skor 0–100 seberapa bagus hasil encode dibanding master aslinya, meniru penilaian mata manusia (bukan sekadar PSNR). Dipakai untuk memilih setting encode berdasarkan angka, bukan "kayaknya bagus".
2. **SVT-AV1** — encoder AV1 CPU terbaik di kelasnya (Intel + Netflix, diteruskan AOMedia): file jauh lebih kecil daripada H.264 pada kualitas visual yang sama — penting karena YouTube Shorts dikompres ulang; master yang bagus memberi bahan lebih baik untuk kompresi YouTube.

- VMAF: https://github.com/Netflix/vmaf — publik, ~5.670 stars, 855 forks, 2.358 commit, 26 rilis, tidak diarsipkan. Model **v1** baru Juni 2026; VMAF-v1 HDR 26 Oktober 2026; libvmaf v3.0.0. (Diverifikasi 2026-12-01, langsung dari halaman GitHub.)
- SVT-AV1: https://gitlab.com/AOMediaCodec/SVT-AV1 — **catat: GitLab, bukan GitHub.** v4.2.0 (14 Juli 2026), commit terakhir 8 Okt 2026. Di FFmpeg tersedia sebagai `libsvtav1`.

## Kenapa skill ini ada — celah yang ditutup

Selama ini kualitas akhir hanya dinilai dari mata saat preview — tidak ada angka. Akibatnya tidak bisa menjawab "apakah encode ini lebih bagus dari yang kemarin?" atau "bitrate berapa yang cukup?". VMAF memberi angka itu; SVT-AV1 memberi codec modern yang memeras kualitas per bit lebih baik daripada H.264 bawaan. Bersama-sama mereka mengubah finishing dari tebakan menjadi terukur.

## Lisensi

- **VMAF: BSD+Patent** (per README resmi — lisensi diubah dari Apache 2.0 ke BSD+Patent pada 27 Feb 2020; lebih permisif dari Apache dan menyertakan pemberian paten ekspres). Bebas komersial. Catatan: field lisensi di halaman GitHub tercatat `NOASSERTION` — baca file `LICENSE` di repo bila perlu kepastian formal.
- **SVT-AV1: BSD-3-Clause-Clear + AOMedia Patent License 1.0.** Bebas komersial.
- Codec AV1 sendiri bebas royalti (AOMedia). Tidak ada biaya lisensi untuk encode maupun distribusi video AV1.

## Kebutuhan

- FFmpeg build yang menyertakan `--enable-libvmaf` dan `--enable-libsvtav1` (build penuh dari gyan.dev atau BtbN untuk Windows; di Linux lewat paket distro atau build sendiri). Cek dengan `ffmpeg -hide_banner -filters | findstr vmaf` / `ffmpeg -hide_banner -encoders | findstr svtav1`.
- CPU multi-core untuk SVT-AV1 (Ryzen 5 user: cocok; encode AV1 CPU lambat — untuk Shorts 15–60 detik masih wajar, hitung menit bukan jam pada preset menengah).
- **Catatan GPU:** RTX 3050 **tidak punya encoder AV1** (NVENC AV1 baru ada di RTX 40 series). NVENC di 3050 hanya H.264/HEVC. Jadi: AV1 = CPU (SVT-AV1, kualitas tertinggi, lambat); cepat = NVENC HEVC/H.264 (kualitas per bit lebih rendah).

## Cara pakai

### 1. Ukur kualitas encode dengan VMAF (via FFmpeg)

```bash
# Bandingkan master (ref) vs hasil encode (dist); butuh resolusi & fps sama
ffmpeg -i master_1080p.mp4 -i encoded.mp4 -lavfi libvmaf -f null -
# Keluaran: skor VMAF rata-rata (0-100) + per-frame; tambah model=vmaf_v0.6.1 default
# Untuk HDR pakai model v1: libvmaf=model=version=vmaf_v1
```

Patokan skor (metodologi AOM SIWG; streaming premium menargetkan 85–95):
- **≥ 90:** sangat bagus — perbedaan dari master hampir tak terlihat.
- **80–90:** bagus — artefak hanya terlihat kalau dicari.
- **< 80:** perbaiki — naikkan bitrate/CRF lebih rendah, atau cek apakah sumbernya sudah bermasalah (upscale, denoise berlebih, banding).
- Selalu ukur terhadap **master sebelum kompresi** (EXR/PNG sequence → ProRes/master H.264 bitrate tinggi), bukan terhadap file yang sudah dikompres dua kali.

VMAF juga membawa metrik lain dalam satu paket: PSNR, PSNR-HVS, SSIM, MS-SSIM, CIEDE2000, dan **CAMBI** (detektor banding/contouring — berguna untuk langit/gradien yang sering banding di Shorts).

### 2. Encode AV1 kualitas tinggi dengan SVT-AV1 (via FFmpeg)

```bash
# Master 1080x1920 Shorts, 10-bit (lebih tahan banding), tune visual quality
ffmpeg -i master.mov -c:v libsvtav1 -preset 4 -crf 28 -pix_fmt yuv420p10le \
  -svtav1-params tune=0:enable-variance-boost=1:keyint=10s \
  -c:a libopus -b:a 160k out_av1.mp4
```

- **`-preset` 2–6** untuk kualitas (1–3 = efisiensi ekstrem, lambat; 4–6 = keseimbangan umum; 7+ = cepat). Pakai preset paling lambat yang waktunya masih masuk akal.
- **`-crf`**: 1–70, lebih kecil = lebih bagus. Titik awal 1080p: **30** (rekomendasi upstream); fidelity tinggi: 20-an rendah. Langkah seperempat diizinkan (mis. 27.25).
- **`tune=0` (VQ)** untuk video yang ditonton manusia — lebih tajam, psychovisual. Default `tune=1` (PSNR) lebih lembut dan hanya bagus di angka.
- **`-pix_fmt yuv420p10le`**: 10-bit walau sumber 8-bit — mengurangi banding di gradien/langit.
- SVT-AV1 hanya **8/10-bit 4:2:0** (tanpa 4:2:2/4:4:4/12-bit; untuk itu pakai aomenc/rav1e).
- Alternatif cepat (NVENC, RTX 3050): `-c:v hevc_nvenc -preset p7 -cq 20` — jauh lebih cepat, kualitas per bit di bawah AV1.

### 3. Alur finishing yang disarankan

1. Render master dari Blender/EffectCraft/Natron (ProRes atau H.264 bitrate tinggi, 10-bit bila bisa).
2. Encode kandidat (mis. AV1 CRF 28 preset 4 vs HEVC NVENC CQ 20).
3. Ukur keduanya dengan VMAF terhadap master; pilih yang skornya ≥ 90 dengan ukuran file terkecil.
4. Upload yang terpilih ke YouTube.

## Batas yang wajib dipahami

- **YouTube me-encode ulang semua upload.** VMAF mengukur master lokal, **bukan** hasil akhir di YouTube. Nilai VMAF berguna untuk memilih setting dan bitrate sebelum upload — bukan janji kualitas setelah YouTube memproses. Master yang bagus tetap memberi bahan lebih baik untuk kompresi YouTube, tapi tidak ada setting lokal yang bisa "mengalahkan" re-encode platform.
- VMAF adalah model perseptual yang dilatih pada konten umum; untuk animasi datar/toon dengan bidang warna rata, skor bisa kurang sensitif terhadap artefak tertentu (mis. mosquito noise di tepi garis). Tetap tonton hasil encode dengan mata — VMAF melengkapi, bukan menggantikan, QC visual frame-by-frame.
- Encode AV1 CPU lambat: preset 2 pada Ryzen 5 untuk klip 60 detik bisa makan belasan menit. Kalau deadline mepet, pakai preset 6–8 atau NVENC HEVC.

## Kapan cocok / tidak cocok

**Cocok:**
- Memilih bitrate/CRF/preset berdasarkan angka sebelum upload Shorts.
- Membandingkan dua encode (AV1 vs HEVC vs H.264) secara adil.
- Mendeteksi banding (CAMBI) dan degradasi dari pipeline yang terlalu banyak kompresi berantai.

**Tidak cocok:**
- Menilai kualitas artistik (komposisi, timing, warna) — VMAF hanya menilai degradasi teknis dari kompresi.
- Mengukur video yang referensinya tidak ada (VMAF butuh referensi/master).
- Encode real-time/streaming — SVT-AV1 CPU bukan untuk live.

## SOP keamanan

- Unduh FFmpeg hanya dari sumber resmi (gyan.dev, BtbN, atau paket distro); verifikasi checksum bila tersedia.
- Jangan upload master ProRes berukuran besar ke layanan konversi online tak dikenal — encode lokal saja.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
