# youtube-transcript-api

## Apa itu
Library Python untuk mengambil transcript (subtitle) video YouTube langsung dari halaman video — tanpa download video dan tanpa API key YouTube. Cocok untuk riset konten, membuat ringkasan, atau menyiapkan bahan naskah dari video publik.

## Repo resmi
- https://github.com/jdepoix/youtube-transcript-api
- Dokumentasi: https://github.com/jdepoix/youtube-transcript-api#readme

## Jalur
Library Python (pip) + CLI bawaan (`youtube_transcript_api`).

## Cara install & pakai

```bash
pip install youtube-transcript-api
```

CLI:

```bash
# Transcript video (ID video = bagian setelah v= di URL YouTube)
youtube_transcript_api 9bZkp7q19f0 --languages en id --format text
youtube_transcript_api 9bZkp7q19f0 --languages en --format json > transcript.json
```

Python:

```python
from youtube_transcript_api import YouTubeTranscriptApi

ytt = YouTubeTranscriptApi()
transcript = ytt.fetch("9bZkp7q19f0", languages=["en", "id"])
for seg in transcript:
    print(f"[{seg.start:.1f}] {seg.text}")

# Daftar transcript yang tersedia
for t in ytt.list("9bZkp7q19f0"):
    print(t.language, t.language_code, t.is_generated)
```

## Butuh apa
- Python 3.9+ dan `pip install youtube-transcript-api`. CPU ringan, tanpa GPU.
- API key: tidak. Akun Google/YouTube: tidak.
- Internet: ya.

## Lisensi & batas komersial
- Lisensi: MIT — bebas dipakai, termasuk komersial.
- Batasnya dari YouTube: transcript adalah konten kreator; jangan re-upload transcript mentah-mentah sebagai konten sendiri, patuhi hak cipta dan Terms of Service YouTube. Dipakai untuk riset/ringkasan pribadi itu aman; klaim sebagai karya sendiri itu tidak.

## Peringatan: risiko IP ban
- Library ini memakai bagian YouTube yang **tidak didokumentasikan** (endpoint internal `timedtext`), bukan API resmi. YouTube bisa mengubahnya sewaktu-waktu atau membatasi IP yang request terlalu sering.
- Gejala: error `TooManyRequests` / `NoTranscriptFound` mendadak padahal video punya subtitle.
- Mitigasi: jangan request massal/beruntun; beri jeda antar request; kalau kena limit, berhenti dan coba lagi besok (jangan pakai trik bypass / proxy rotasi untuk mengakali blokir). Untuk kebutuhan resmi dan skala besar, pakai YouTube Data API v3.

## Kapan pakai
- Ringkas video YouTube jadi catatan / naskah Shorts.
- Riset: apa yang dibahas kreator lain, kutipan dengan timestamp.
- Bukan untuk download video, bukan untuk bypass pembatasan YouTube.

## Batasan
- Hanya video yang punya subtitle (manual atau auto-generated). Video tanpa subtitle tidak bisa diambil.
- Bahasa transcript tergantung subtitle yang tersedia di video itu.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
