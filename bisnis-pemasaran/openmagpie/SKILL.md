# PANDUAN SAJA — tidak jalan di VM ini, butuh Docker + LLM + server yang jalan terus

# OpenMagpie

## Apa itu
OpenMagpie adalah tool open-source untuk social listening lintas platform: memantau sebutan (mention) brand / topik di berbagai media sosial, lalu merangkumnya (dengan LLM) jadi insight. Dipakai untuk riset pasar dan memantau percakapan tentang suatu topik.

## Repo resmi
- https://github.com/obris-dev/openmagpie

## Jalur
Self-host (Docker + LLM). Bukan pip library, bukan MCP.

## Cara install & pakai (di server sendiri, BUKAN di VM ini)

```bash
git clone https://github.com/obris-dev/openmagpie.git
cd openmagpie
# isi .env: kredensial platform yang dipantau + konfigurasi LLM (API key / endpoint model lokal)
docker compose up -d
# buka dashboard-nya, tambah topik/keyword yang mau dipantau
```

Cek README repo untuk langkah persisnya — proyek ini masih sangat muda dan instruksinya bisa berubah cepat.

## Butuh apa
- Docker + server yang jalan terus.
- LLM: API key layanan LLM atau model lokal (model lokal butuh GPU — VM ini tanpa GPU).
- Akun di tiap platform yang dipantau (pakai akun burner, bukan akun utama).
- Tanpa GPU kalau pakai LLM via API; dengan model lokal butuh GPU.

## Lisensi & batas komersial — PERHATIAN, CEK DULU
- **Jangan klaim lisensi komersial sebelum cek file LICENSE di repo.** Badge di README menyebut Apache, tapi metadata GitHub tercatat NOASSERTION.
- Sebelum dipakai komersial: buka https://github.com/obris-dev/openmagpie/blob/main/LICENSE (atau file LICENSE di release yang dipakai) dan baca isinya. Kalau tidak ada lisensi yang jelas, anggap **belum aman untuk komersial**.

## Peringatan kematangan
- Proyek sangat muda (sekitar 108 bintang saat riset). Artinya: fitur bisa berubah, bug bisa banyak, dan maintenance jangka panjang belum terbukti. Jangan jadikan satu-satunya andalan monitoring; evaluasi ulang sebelum dipakai serius.

## Kapan pakai
- Riset: apa yang dibicarakan orang tentang suatu topik / brand di beberapa platform sekaligus.
- Bukan untuk scraping massal data pribadi, bukan untuk memantau orang tertentu tanpa izin.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
