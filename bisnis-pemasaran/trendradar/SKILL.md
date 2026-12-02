# PANDUAN SAJA — tidak jalan di VM ini, butuh Python + akun Telegram + akses ke NewsNow API

# TrendRadar

## Apa itu
TrendRadar adalah tool open-source untuk memantau topik trending di berbagai platform dan RSS feed, lalu mengirim notifikasi (mis. ke Telegram) saat ada topik baru yang relevan. Dipakai untuk riset tren dan monitoring berita.

## Repo resmi
- https://github.com/sansan0/TrendRadar
- Dokumentasi: baca README repo (bahasa utama dokumentasi: Mandarin — siapkan penerjemah).

## Jalur
Aplikasi Python (dijalankan terjadwal / cron). Bukan pip library, bukan MCP.

## Cara install & pakai

```bash
git clone https://github.com/sansan0/TrendRadar.git
cd TrendRadar
pip install -r requirements.txt
# isi config.yaml: platform yang dipantau, kata kunci, dan notifikasi Telegram (bot token + chat id)
python main.py
```

- Fokus platform: mayoritas platform China (Weibo, Zhihu, dll.) + RSS umum.
- Atur kata kunci yang mau dipantau supaya notifikasi relevan, bukan semua trending.

## Butuh apa
- Python + `pip install -r requirements.txt`; jalan terjadwal (cron / scheduler).
- Akun + bot Telegram untuk notifikasi (bot token + chat ID).
- Tanpa GPU; CPU/RAM ringan.
- **Ketergantungan: NewsNow API** — sebagian sumber trending bergantung ke NewsNow API. Ini single point of failure: kalau NewsNow berubah / mati, sebagian pemantauan ikut mati. Cek statusnya di README repo sebelum mengandalkan tool ini.

## Lisensi & batas komersial
- Lisensi: GPL-3.0 — bebas dipakai; kalau dimodifikasi dan didistribusikan, wajib membagikan source di bawah GPL-3.0 juga. Untuk pemakaian internal/pribadi tanpa distribusi, kewajiban share source tidak terpicu, tapi baca ringkasan GPL-3.0 sebelum dipakai komersial.

## Kenapa panduan saja
- Butuh jalan terjadwal terus-menerus + konfigurasi Telegram + dokumentasi berbahasa Mandarin; nilai tambah untuk user (fokus platform China) terbatas dibanding usaha setup-nya.

## Kapan pakai
- Pantau trending topik tertentu / RSS untuk riset konten.
- Bukan untuk scraping massal platform; patuhi ToS tiap platform yang dipantau.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
