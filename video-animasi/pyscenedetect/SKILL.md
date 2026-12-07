# PySceneDetect — Deteksi Setiap Potongan (Cut) Otomatis

> **PANDUAN SAJA — bisa dipasang di VM ini sebagai Python + ffmpeg, tapi belum dites di sini. Analisis video yang panjang sebaiknya di laptop.**

## Apa itu

PySceneDetect adalah tool open-source untuk mencari batas adegan (cut dan fade) di dalam video, lalu bisa memotong video di tiap batas itu. Dipakai sebagai langkah pertama sebelum memilih momen untuk Shorts atau memecah rekaman panjang menjadi klip.

- **Repo resmi:** https://github.com/Breakthrough/PySceneDetect
- **Website dan dokumentasi:** https://www.scenedetect.com
- **Jalur:** CLI (`scenedetect`) dan library Python. Bukan MCP, bukan API cloud.
- **Versi terakhir yang diperiksa:** v0.7.4 (rilis 5 Des 2026).
- **Lisensi:** BSD-3-Clause.
- **Butuh GPU:** tidak. Butuh `ffmpeg` (atau `mkvmerge`) hanya untuk memotong file.
- **Butuh API key / akun:** tidak.

## Install

```bash
python3 -m venv ~/.venvs/scenedetect
source ~/.venvs/scenedetect/bin/activate
pip install scenedetect --upgrade
```

Alternatif tanpa instalasi: image Docker resmi `ghcr.io/breakthrough/pyscenedetect`, yang sudah membawa ffmpeg dan mkvmerge.

## Pakai

```bash
# Cari batas adegan, tampilkan daftar
scenedetect -i video.mp4 detect-content list-scenes

# Potong video di setiap batas (butuh ffmpeg di PATH)
scenedetect -i video.mp4 split-video

# Simpan beberapa frame dari tiap adegan untuk dicek
scenedetect -i video.mp4 save-images

# Lewati 10 detik pertama
scenedetect -i video.mp4 time -s 10s split-video
```

Untuk video dengan gerakan kamera cepat, coba detektor `adaptive` (sudah ada dalam library, cek opsi CLI di dokumentasi). Untuk fade hitam, pakai `threshold`.

## SOP keamanan

- Tes di folder kosong dengan satu video pendek dulu.
- Hasil potongan adalah salinan. Jangan timpa file asli: pakai `-o` ke folder keluaran.
- Proses lokal. Video sumber mungkin memuat wajah dan suara orang: jangan unggah ke layanan online sebagai jalan pintas.
- Patuhi hak cipta materi sumber. Memotong video orang lain tetap memerlukan izin pemilik.

## Batas

- Deteksi bergantung pada threshold. Adegan dengan cahaya berubah cepat bisa terpecah berlebihan; cut halus bisa terlewat. Periksa hasilnya dengan `save-images` sebelum dipakai.
- Deteksi bersifat visual saja. Ia tidak tahu mana momen yang menarik untuk ditonton.
- Video panjang butuh waktu dan RAM; pecah per bagian bila perlu.
