# PANDUAN SAJA — tidak jalan di VM ini, butuh Python + dependensi browser (cek kebutuhan runtime di repo)

# Scrapling

## Apa itu
Scrapling adalah library Python untuk scraping website — termasuk halaman dinamis (JavaScript) — dengan output yang bersih dan siap dibaca LLM, biasanya dalam bentuk Markdown. Dipakai untuk mengambil isi artikel / dokumentasi dari halaman web untuk riset.

## Repo resmi
- https://github.com/D4Vinci/Scrapling

## Jalur
Library Python (pip).

> **Pilih satu scraper: Scrapling ATAU Crawl4AI.** Jangan pasang keduanya — fungsinya tumpang tindih. Pilih Scrapling kalau mau library Python yang ringan dan langsung dipakai dari script; pilih Crawl4AI kalau mau fitur crawling besar-besaran + server Docker.

## Cara install & pakai

```bash
pip install scrapling
```

```python
from scrapling.fetchers import Fetcher

page = Fetcher.get("https://example.com/artikel")
# Ambil teks bersih / Markdown
print(page.markdown)          # bila tersedia
print(page.css("h1::text"))   # selektor CSS
print(page.xpath("//p/text()"))
```

Cek README repo untuk API terbaru — nama fungsi bisa berubah antar versi.

## Butuh apa
- Python 3.9+ dan `pip install scrapling`; dependensi browser/headless mungkin diperlukan untuk halaman dinamis — cek `requirements` di repo sebelum install.
- Tanpa GPU; CPU/RAM ringan untuk scraping halaman satuan.
- API key: tidak.

## Lisensi & batas komersial
- Lisensi: cek file LICENSE di repo sebelum klaim (tulis di sini setelah dicek: buka https://github.com/D4Vinci/Scrapling/blob/main/LICENSE). Jangan klaim lisensi komersial tanpa membaca file itu.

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
