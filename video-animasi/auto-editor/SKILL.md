# auto-editor — Potong Bagian Diam Otomatis

> **PANDUAN SAJA — belum dites di VM ini. Butuh binary auto-editor (atau pip) dan ffmpeg. Jalankan di laptop bila video panjang.**

## Apa itu

auto-editor adalah command line untuk mengedit video dan audio secara otomatis. Default-nya memotong bagian hening berdasarkan loudness audio, sehingga "bagian kosong" di rekaman panjang hilang tanpa harus dipotong manual.

- **Repo resmi:** https://github.com/WyattBlue/auto-editor
- **Dokumentasi:** https://auto-editor.com/docs
- **Jalur:** CLI. Bukan MCP, bukan API cloud.
- **Lisensi:** repo ditulis di bawah Public Domain (Unlicense). Binary di halaman Release bisa memakai lisensi open source lain.
- **Butuh GPU:** tidak.
- **Butuh API key / akun:** tidak.

## Install

Ikuti panduan instalasi resmi di https://auto-editor.com/installing dan cek versinya dengan `auto-editor --version`. Jangan pasang dari sumber yang tidak jelas.

## Pakai

```bash
# Potong bagian hening (default: audio, jeda 0,2 detik di kiri-kanan)
auto-editor contoh.mp4

# Atur jeda di sekitar potongan
auto-editor contoh.mp4 --margin 0.3s,1.5sec

# Metode lain: potong bagian yang tidak bergerak
auto-editor contoh.mp4 --edit motion:threshold=0.02

# Lihat apa saja yang akan terbuang, tanpa menghapusnya
auto-editor contoh.mp4 --when-active cut --when-inactive nil

# Ekspor ke editor lain (Premiere, Resolve, Final Cut, Kdenlive, EDL)
auto-editor contoh.mp4 --export premiere
```

Untuk satu video, uji dulu dengan potongan 1 menit agar threshold audio cocok dengan rekaman.

## SOP keamanan

- Tes di folder kosong dengan satu video pendek dulu.
- Keluaran adalah file baru. Jangan timpa file sumber; tentukan nama keluaran sendiri (cek nama opsinya di `auto-editor --help`).
- Proses lokal. Rekaman suara orang lain tetap milik mereka: pastikan punya izin untuk diedit dan dipublikasikan.
- Jangan pakai layanan online pihak ketiga untuk file yang sensitif.

## Batas

- Threshold audio sensitif terhadap kebisingan latar. Ruangan bising bisa membuat potongan salah.
- Hanya memotong. Ia tidak memilih momen yang menarik, dan tidak menghasilkan caption.
- Hasil ekspor XML perlu dicek di editor tujuan.
