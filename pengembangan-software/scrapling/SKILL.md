# PANDUAN SAJA — tidak jalan di VM ini, butuh Python 3.10+ dan `scrapling install` (browser) di laptop

# Scrapling

## Apa itu
Scrapling adalah framework Python untuk scraping: request HTTP dengan impersonasi browser, browser stealth untuk halaman JavaScript, parser CSS/XPath, dan spider untuk crawling. Halaman bisa diubah menjadi Markdown bersih yang siap dibaca LLM.

## Repo resmi
- https://github.com/D4Vinci/Scrapling (BSD-3-Clause, menurut README repo)
- Dokumentasi: https://scrapling.readthedocs.io

## Jalur
Library Python (pip) dan CLI `scrapling`. Ada juga server MCP dan Agent Skill untuk agen (`pip install "scrapling[ai]"`).

> **Pilih satu scraper: Scrapling ATAU Crawl4AI.** Jangan pasang keduanya — fungsinya tumpang tindih. Pilih Scrapling kalau mau library Python yang ringan dan langsung dipakai dari script; pilih Crawl4AI kalau mau fitur crawling besar-besaran + server Docker.

## Cara install & pakai

```bash
pip install "scrapling[fetchers]"
scrapling install    # unduh browser; hanya perlu untuk StealthyFetcher
```

`pip install scrapling` saja hanya memasang parser. Import dari `scrapling.fetchers` akan gagal tanpa `[fetchers]`.

```python
from scrapling.fetchers import Fetcher

page = Fetcher.get("https://example.com/artikel")
print(page.css("h1::text").get())
print(page.css("p::text").getall())
print(page.xpath("//p/text()").getall())
print(page.markdown())   # isi halaman sebagai Markdown bersih
```

Untuk halaman dinamis (JavaScript), pakai `StealthyFetcher.fetch(url)` dari `scrapling.fetchers`.

CLI (perlu `pip install "scrapling[shell]"`):

```bash
scrapling extract get "https://example.com/artikel" artikel.md
```

Cek README repo untuk API terbaru — nama fungsi bisa berubah antar versi.

## Butuh apa
- Python 3.10+.
- `Fetcher` (HTTP) tidak butuh browser. `StealthyFetcher` butuh `scrapling install`.
- Tanpa GPU; CPU/RAM ringan untuk satu halaman. Browser butuh RAM lebih besar.
- API key: tidak.

## Lisensi & batas komersial
- BSD-3-Clause menurut README repo. Baca file LICENSE di repo sebelum mengklaim lisensi.

## Larangan
- **Jangan pakai untuk bypass Cloudflare / CAPTCHA / login.** Kalau situs menampilkan CAPTCHA atau memblokir, berhenti — itu sinyal situs tidak mengizinkan scraping.
- Patuhi `robots.txt` dan ToS situs; jangan scrape massal; beri jeda antar request.

## Kapan pakai
- Ambil isi satu artikel / halaman docs untuk diringkas.
- Bukan untuk scraping massal, bukan untuk mengambil data pribadi, bukan untuk bypass proteksi situs.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
