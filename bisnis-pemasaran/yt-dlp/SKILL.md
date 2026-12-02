# yt-dlp

## Apa itu
`yt-dlp` adalah downloader video/audio baris perintah (fork aktif dari youtube-dl). Bisa download video, audio saja, subtitle, thumbnail, dan metadata (judul, deskripsi, tanggal) dari YouTube dan ratusan situs lain. Dipakai untuk arsip dan riset video publik.

## Repo resmi
- https://github.com/yt-dlp/yt-dlp

## Jalur
CLI mandiri (binary / pip). Bukan MCP, bukan library utama — dipakai dari terminal.

## Cara install & pakai

```bash
pip install yt-dlp
# atau binary langsung (Linux):
# curl -L https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -o ~/.local/bin/yt-dlp
# chmod +x ~/.local/bin/yt-dlp

yt-dlp --version
yt-dlp --help
```

Perintah yang sering dipakai:

```bash
# Lihat format yang tersedia (tanpa download)
yt-dlp -F "https://www.youtube.com/watch?v=VIDEO_ID"

# Download video kualitas terbaik (max 720p, hemat disk)
yt-dlp -f "bv*[height<=720]+ba/b[height<=720]" "URL"

# Audio saja (mp3) — butuh ffmpeg
yt-dlp -x --audio-format mp3 "URL"

# Subtitle saja + metadata, tanpa video
yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en,id" --write-info-json "URL"

# Playlist, batasi 5 video pertama
yt-dlp --playlist-items 1-5 "URL_PLAYLIST"
```

## Butuh apa
- Python 3.9+ (kalau install via pip) atau binary mandiri. CPU ringan, tanpa GPU.
- `ffmpeg` (opsional tapi sangat disarankan — untuk gabung audio+video dan konversi mp3).
- API key / akun: tidak untuk video publik. Video privat / age-restricted butuh cookies — pakai profil browser terpisah, jangan akun utama.

## Lisensi & batas komersial
- Lisensi: The Unlicense (domain publik) — bebas dipakai, termasuk komersial.
- Batasnya dari hukum & ToS platform: download hanya untuk arsip/riset pribadi dan konten yang haknya mengizinkan (video sendiri, lisensi terbuka, atau fair use). Jangan re-upload video orang lain, jangan download konten bajakan, jangan pakai untuk menghindari paywall.

## Kapan pakai
- Arsip video referensi untuk dianalisis (transcript, gaya editing, struktur).
- Ambil audio/subtitle video publik untuk riset.
- Bukan untuk re-upload, bukan untuk download massal kanal orang lain.

## Batasan
- Situs bisa berubah sewaktu-waktu; kalau gagal, update dulu: `yt-dlp -U`.
- Download massal membebani server situs dan bisa kena blokir IP — batasi jumlah dan beri jeda (`--sleep-interval 5`).

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
