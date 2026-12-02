# PANDUAN SAJA — tidak jalan di VM ini, butuh Python + browser headless (Playwright) dan, untuk mode server, Docker

# Crawl4AI

## Apa itu
Crawl4AI adalah library Python open-source untuk crawling dan mengekstrak isi website menjadi Markdown yang bersih dan siap dibaca LLM. Cocok untuk riset: ubah dokumentasi / artikel panjang jadi bahan bacaan model.

## Repo resmi
- https://github.com/unclecode/crawl4ai
- Dokumentasi: https://docs.crawl4ai.com/

## Jalur
Library Python (pip) + mode server Docker (opsional).

> **Pilih satu scraper: Scrapling ATAU Crawl4AI.** Jangan pasang keduanya — fungsinya tumpang tindih. Pilih Crawl4AI kalau mau crawling besar + ekstraksi LLM-friendly + server; pilih Scrapling kalau mau library yang lebih ringan.

## Cara install & pakai

```bash
pip install crawl4ai
crawl4ai-setup   # install browser Playwright yang dibutuhkan
```

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url="https://example.com/docs")
        print(result.markdown)

asyncio.run(main())
```

Mode server (opsional, di mesin sendiri):

```bash
docker run -d -p 11235:11235 unclecode/crawl4ai
```

## Butuh apa
- Python 3.10+ dan browser headless (Playwright/Chromium) — berat untuk VM ini (RAM ~900 MB).
- Tanpa GPU; tapi butuh RAM/disk lumayan untuk browser headless.
- API key: tidak untuk crawling dasar; fitur ekstraksi LLM butuh API key LLM sendiri.

## Lisensi & batas komersial
- Lisensi: Apache-2.0 **+ klausul atribusi wajib** — pemakaian komersial diizinkan, tapi wajib mencantumkan atribusi sesuai klausul tambahan di repo. Baca file LICENSE/NOTICE di repo sebelum dipakai komersial.
- Catatan keamanan sekunder: Docker server punya security release v0.9.3–v0.9.5 — **cek CVE terbaru** sebelum menjalankan server-nya; jangan expose server crawling ke internet publik.

## Larangan
- **Jangan pakai untuk bypass Cloudflare / CAPTCHA / login.** Kalau situs memblokir, berhenti.
- Patuhi `robots.txt` dan ToS; jangan crawl massal tanpa jeda.

## Kapan pakai
- Ubah docs / artikel panjang jadi Markdown untuk diringkas LLM.
- Bukan untuk scraping massal, bukan untuk mengambil data pribadi, bukan untuk bypass proteksi.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
