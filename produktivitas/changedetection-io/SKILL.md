# changedetection.io

## Apa itu
changedetection.io adalah aplikasi open-source yang memantau halaman web dan memberi notifikasi (email, Telegram, webhook, dll.) setiap kali isi halaman berubah. Dipakai untuk memantau halaman program bug bounty, dokumentasi, changelog, atau harga — tanpa harus buka halamannya tiap hari.

## Repo resmi
- https://github.com/dgtlmoon/changedetection.io/
- Dokumentasi: https://changedetection.io/tutorials

## Jalur
Self-host (Docker) atau layanan hosted di changedetection.io. Bukan pip, bukan MCP.

## Cara install & pakai

```bash
# Self-host dengan Docker (di laptop / VPS, BUKAN di VM ini)
docker run -d --name changedetection   -p 5000:5000   -v changedetection-data:/datastore   ghcr.io/dgtlmoon/changedetection.io
# buka http://localhost:5000
```

1. Tambah URL yang mau dipantau (mis. halaman program HackerOne, docs API, halaman harga).
2. Atur filter: pantau bagian tertentu saja (CSS selector / teks tertentu) supaya notifikasi tidak berisik.
3. Atur interval cek (mis. tiap 6 jam) dan notifikasi (email / Telegram / webhook).
4. Kalau halaman berubah, cek diff-nya di dashboard, lalu tindak lanjuti.

## Butuh apa
- Docker (self-host) atau akun di layanan hosted-nya.
- **Tidak diinstall di VM ini** — butuh stack yang jalan terus-menerus (server + datastore); VM ini bukan tempat menjalankan service 24/7.
- Tanpa GPU; CPU/RAM ringan untuk beberapa puluh URL.
- API key: tidak untuk pemantauan dasar; notifikasi Telegram butuh bot token Telegram.

## Lisensi & batas komersial
- Lisensi: Apache-2.0 — bebas dipakai, termasuk komersial, dengan syarat atribusi dan pemberitahuan perubahan.
- Batasnya dari target yang dipantau: patuhi `robots.txt` dan ToS situs; jangan set interval cek terlalu rapat (membebani server target).

## Kapan pakai
- Pantau halaman program bug bounty: scope berubah? Ada program baru?
- Pantau docs/changelog tool: ada update penting?
- Pantau harga / ketersediaan suatu halaman.
- Mode HTML statis saja untuk pemakaian normal — halaman yang butuh JavaScript berat / login sebaiknya tidak dipantau dengan tool ini.

## Batasan
- Halaman yang isinya berubah tiap load (iklan, timestamp, CSRF token) akan memicu notifikasi palsu — pakai filter / ignore text.
- Jangan pantau halaman yang butuh login dengan kredensial akun utama.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
