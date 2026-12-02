# Web-Check

## Apa itu
Web-Check adalah tool open-source untuk memeriksa "sidik jari" sebuah website: DNS record, sertifikat SSL, server/hosting, header keamanan (HSTS, CSP, dll.), cookie, dan teknologi yang dipakai. Dipakai untuk recon awal sebuah domain — melihat permukaan serangannya sebelum pengujian lebih dalam.

## Repo resmi
- https://github.com/lissy93/web-check
- Demo hosted: https://web-check.xyz

## Jalur
Web app (self-host via Docker) atau layanan hosted. **Pakai yang hosted** (web-check.xyz) — jangan self-host terbuka ke internet.

## Cara install & pakai

Tidak perlu install — buka https://web-check.xyz, masukkan domain, baca hasilnya.

Kalau tetap mau jalan lokal (mis. untuk dipakai offline di lab sendiri, bukan diekspos):

```bash
git clone https://github.com/lissy93/web-check.git
cd web-check
docker compose up -d
# buka http://localhost:3000
```

Yang dicek (contoh output):
- DNS: A/AAAA, MX, TXT (SPF/DKIM/DMARC), nameserver.
- SSL: issuer, masa berlaku, TLS version.
- Header: `strict-transport-security`, `content-security-policy`, `x-frame-options`, `x-content-type-options`.
- Server: IP, ASN, lokasi hosting, teknologi terdeteksi.

## Butuh apa
- Mode hosted: browser saja, tanpa install, tanpa API key, tanpa GPU.
- Mode self-host: Docker. Jangan expose port-nya ke internet publik — jalankan di localhost / jaringan lab saja.

## Lisensi & batas komersial
- Lisensi: MIT — bebas dipakai, termasuk komersial.
- Batasnya dari etika recon: cek hanya domain yang kamu punya izin untuk periksa (milik sendiri, atau target bug bounty yang in-scope). Cek domain acak tanpa izin = recon tanpa otorisasi.

## Kapan pakai
- Recon awal sebelum audit / bug bounty: header keamanan apa yang hilang, SSL sudah benar atau belum, DNS bocor info apa.
- Cek website sendiri setelah deploy: apakah header keamanan sudah lengkap.

## Batasan
- Ini cek permukaan saja — tidak menemukan vuln aplikasi (SQLi, XSS, dsb.).
- Hasil hosted bergantung pada layanan web-check.xyz yang up dan akurat.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
