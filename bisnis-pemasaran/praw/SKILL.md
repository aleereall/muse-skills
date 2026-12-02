# PRAW — Python Reddit API Wrapper

## Apa itu
PRAW (Python Reddit API Wrapper) adalah library Python untuk membaca dan berinteraksi dengan Reddit lewat API resmi Reddit. Dipakai untuk riset: membaca post/komentar, memantau subreddit, dan mengumpulkan data diskusi publik secara terstruktur — tanpa scraping HTML.

## Repo resmi
- https://github.com/praw-dev/praw
- Dokumentasi: https://praw.readthedocs.io/

## Jalur
Library Python (pip). Bukan MCP, bukan CLI bawaan — dipakai dari script Python sendiri.

## Cara install & pakai

```bash
pip install praw
```

1. Buat aplikasi Reddit di https://www.reddit.com/prefs/apps/ (pilih tipe `script`).
2. Catat `client_id`, `client_secret`, username, dan password akun Reddit (pakai akun burner, bukan akun utama).
3. Simpan kredensial di environment variable / secure vault — JANGAN tulis di file skill atau di script yang di-commit.

```python
import praw

reddit = praw.Reddit(
    client_id="ISI_DARI_ENV",
    client_secret="ISI_DARI_ENV",
    user_agent="riset-pribadi:v1.0 (oleh u/username-burner)",
    username="ISI_DARI_ENV",
    password="ISI_DARI_ENV",
)

# 10 post teratas hari ini di sebuah subreddit
for post in reddit.subreddit("netsec").top(time_filter="day", limit=10):
    print(post.title, post.score, post.url)

# Komentar sebuah submission
submission = reddit.submission(url="https://www.reddit.com/r/netsec/comments/xxxx/judul/")
submission.comments.replace_more(limit=0)
for comment in submission.comments.list()[:20]:
    print(comment.author, ":", comment.body[:200])
```

## Butuh apa
- Akun Reddit + aplikasi Reddit (OAuth) — wajib; tanpa OAuth tidak bisa baca lewat API.
- Python 3.9+ dan `pip install praw`. CPU ringan, jalan di VM tanpa GPU.
- API key: ya, `client_id` + `client_secret` dari aplikasi Reddit.

## Lisensi & batas komersial
- Lisensi: Simplified BSD (2-Clause BSD) — bebas dipakai, termasuk komersial, selama menyertakan pemberitahuan lisensi.
- Batasnya bukan dari lisensi, tapi dari Reddit: patuhi Reddit API Terms, rate limit, dan aturan subreddit. Data Reddit tidak boleh dipakai untuk melatih model tanpa izin / tidak boleh dijual kembali seenaknya — cek Reddit Data API Terms terbaru sebelum dipakai komersial.

## Kapan pakai
- Riset sentimen / tren diskusi di subreddit tertentu (mis. `r/netsec`, `r/bugbounty`).
- Mengumpulkan contoh laporan, opini, atau referensi untuk konten.
- Bukan untuk spam, vote manipulation, atau scraping massal.

## Batasan
- Reddit API punya rate limit; request berlebihan dibatasi / diblokir.
- Post/komentar yang dihapus atau dari subreddit privat tidak bisa dibaca.
- Jangan simpan data pribadi massal (username + isi komentar dalam jumlah besar) tanpa tujuan jelas.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
