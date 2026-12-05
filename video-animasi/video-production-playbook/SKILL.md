# Video Production Playbook — Pilih Jalur, Rantai 10 Detik, Finishing

> Markdown saja, tanpa runtime. Skill ini memilih jalur dan mengatur alurnya; langkah teknis merujuk ke skill lain di kategori ini.

## Apa itu

Alur kerja untuk membuat video bersama agen AI tanpa "prompt gacha": tentukan dulu jalur produksi (generatif atau kode), pecah video per segmen pendek, ubah satu hal per iterasi, lalu selesaikan dengan upscale, interpolasi, FFmpeg, dan QC.

Sumber ide: artikel "Muse 動画制作の教科書" oleh @kodama_aiojisan (X, 4 Des 2026). Urutan langkah dan aturan kerjanya diambil dari sana. Angka, harga paket, dan pengalaman pribadi di artikel tidak dipakai sebagai fakta di sini.

## Lisensi

Teks ditulis ulang dalam Bahasa Indonesia, tidak disalin dari artikel. Ikut lisensi repo (MIT).

## Kebutuhan

- Tidak ada. Tool yang disebut punya kebutuhan sendiri di SKILL.md masing-masing (GPU, Chrome, Node, dan seterusnya).

## Langkah 1 — Lembar produksi sebelum generate apa pun

Buat `PRODUKSI.md` di folder proyek, berisi:

- Tujuan video dan durasi total.
- Shot list: tiap shot punya tujuan, durasi, dan gerak kamera.
- Kriteria lulus, satu baris per shot. Contoh: "nama produk terbaca", "wajah sama di seluruh klip", "angka tidak berubah".
- Daftar aset (gambar referensi, musik, SFX) beserta lisensinya.

Kriteria lulus ditulis sebelum generate, supaya ada patokan untuk menilai hasilnya.

## Langkah 2 — Pilih jalur per shot

| Isi shot | Jalur | Skill |
|---|---|---|
| Realisme, cahaya, gerak alami, suasana | Generatif (I2V dulu, T2V untuk eksplorasi) | wan-2-1, ltx-video |
| Teks, angka, diagram, struktur, UI yang harus tepat | Kode | hyperframes, remotion, manim-video, gsap, motion-canvas |
| Campuran | Grafis dari kode, plate dari generatif, digabung di FFmpeg | ffmpeg |

Aturan:

- Model generatif tidak bisa diandalkan untuk teks dan angka yang harus tepat. Jika dua kali gagal di hal yang sama, pindah ke jalur kode.
- Pada I2V, gaya ditentukan oleh gambar awal. Prompt setelahnya hanya mengubah gerak, jadi buat gambar awal dengan gaya final.

## Langkah 3 — Pecah per segmen 10 detik

Artikel menyebut batas sekitar 10 detik per generate. Repo wan-2-1 menyebut sekitar 5 detik untuk model open-source. Cek batas tool yang Anda pakai.

- Video panjang dibagi menjadi segmen. Segmen berikutnya mulai dari frame terakhir segmen sebelumnya.
- Ambil frame terakhir: `ffmpeg -sseof -0.1 -i segmen1.mp4 -frames:v 1 akhir1.png`
- Gabung segmen: tulis `file 'segmen1.mp4'` per baris di `daftar.txt`, lalu `ffmpeg -f concat -safe 0 -i daftar.txt -c copy gabung.mp4`. Perintah ini hanya berjalan jika semua segmen punya codec, resolusi, dan fps yang sama.

Konsistensi karakter:

- Buat satu lembar referensi (depan, samping, berjalan, close-up) dan pakai sebagai acuan di setiap segmen.
- Uji dulu 6 detik dengan satu gerakan sebelum membuat klip panjang.

## Langkah 4 — Satu perubahan per iterasi

- Saat hasil meleset, ubah satu variabel saja: prompt, seed, atau gambar awal. Jangan ubah ketiganya sekaligus.
- Catat setiap percobaan di `PRODUKSI.md`: parameter, hasil, bagian yang gagal, dan perubahan yang dilakukan.
- Log ini dipakai lagi untuk video berikutnya.

## Langkah 5 — Gerak dan ritme (jalur kode)

Angka dari skill motion-design-skill, sudah dikonversi ke detik video:

- Hit 0,07–0,13 dtk; gerak kecil 0,2–0,35 dtk; standar 0,4–0,6 dtk; hero 0,7–1,0 dtk.
- Exit 50–70% dari durasi entrance.
- Easing sesuai peran: arrival `expo.out` atau `power4.out`; pindah posisi `power2.inOut`; exit `power3.in`; pop `back.out(1.7)`. `linear` hanya untuk gerak kontinu.
- Opacity dan warna tidak memantul. Judul yang sudah mendarat diam, dan frame terakhir ditahan minimal 1 detik.
- Jika ritme mengikuti musik: frame per beat = `fps × 60 / BPM`. Hitung tiap beat dari indeksnya (`round(n × frame_per_beat)`), jangan diakumulasi. Deteksi beat dengan librosa.

## Langkah 6 — Finishing

1. Upscale (opsional): upscayl (Real-ESRGAN) di desain-grafis, atau GPU cloud.
2. Interpolasi ke 60 fps: rife, butuh GPU. Fallback `-r 60` di FFmpeg hanya menggandakan frame dan tidak membuat gerak halus.
3. Mux audio dan encode: resep baku di skill ffmpeg.
4. Ukur kualitas encode: video-encoding-quality. Target VMAF 90 ke atas.

## Langkah 7 — QC sebelum upload

- Cek setiap shot terhadap kriteria lulus di `PRODUKSI.md`, dengan mata. VMAF tidak menilai komposisi, timing, atau teks.
- Jalankan checklist ffprobe dari skill ffmpeg.
- Putar 5 detik pertama dan terakhir, dan pastikan audio sinkron.
- Simpan perintah render final di `RENDER.md`, sesuai aturan skill ffmpeg.

## Batasan

- Harga, kuota, dan lama sesi di artikel berubah dan tidak diverifikasi di sini. Cek sendiri di layanan yang Anda pakai.
- Setiap tool generatif punya batas durasi dan parameter berbeda. Ikuti dokumentasinya.
- Skill ini tidak menjalankan apa pun.

## Kapan cocok / tidak cocok

Cocok: video pendek yang memadukan klip generatif dengan grafis, dan Anda ingin hasilnya bisa diulang.

Tidak cocok: satu klip tunggal (langsung pakai tool-nya), atau editing talking head dari rekaman (pakai video-use).

## SOP keamanan

- Jangan tulis API key atau token di `PRODUKSI.md`, log, atau skrip.
- Pakai wajah dan suara hanya jika ada izin. Jangan membuat figur publik dalam konten yang menyesatkan.
- Periksa lisensi musik, SFX, dan font sendiri. Lihat skill openverse dan ffmpeg.
