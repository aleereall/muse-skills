# PANDUAN SAJA — tidak jalan di VM ini, butuh Python + banyak API key; jalankan di lab sendiri

# SpiderFoot

## Apa itu
SpiderFoot adalah tool OSINT otomatis: diberi satu target (domain, IP, email, username, dsb.), ia menjalankan ratusan modul yang mengumpulkan data dari banyak sumber publik — DNS, sertifikat, breach database, media sosial, sampai dark web — lalu menyajikannya dalam satu laporan. Dipakai untuk recon OSINT menyeluruh.

## Repo resmi
- https://github.com/smicallef/spiderfoot
- Dokumentasi: https://www.spiderfoot.net/documentation/

## Jalur
Aplikasi Python (CLI + web UI). Bukan pip library, bukan MCP.

## Cara install & pakai (di lab sendiri, BUKAN di VM ini)

```bash
git clone https://github.com/smicallef/spiderfoot.git
cd spiderfoot
pip install -r requirements.txt
# isi API key di konfigurasi untuk modul yang membutuhkannya (Shodan, VirusTotal, HaveIBeenPwned, dll.)
python3 sf.py -l 127.0.0.1:5001
# buka http://127.0.0.1:5001, buat scan baru: masukkan target, pilih modul
```

CLI:

```bash
python3 sf.py -s example.com -m sfp_dnsresolve,sfp_sslcert -o json
```

## Butuh apa
- Python 3.8+ dan banyak dependensi; sebagian modul butuh API key masing-masing (gratis/berbayar tergantung sumber).
- Tanpa GPU; CPU/RAM sedang (scan besar bisa lama dan berat).
- **Tidak diinstall di VM ini** — instalasi + API key + scan besar tidak cocok untuk VM ini; jalankan di laptop/lab.

## Lisensi & batas komersial
- Lisensi: cek file LICENSE di repo sebelum klaim (buka https://github.com/smicallef/spiderfoot/blob/master/LICENSE). Jangan klaim lisensi komersial tanpa membaca file itu.

## Peringatan versi
- Versi terakhir yang stabil, v4.0, berasal dari 2022 — proyek ini sudah lama tidak ada rilis besar. Modul-modulnya bisa kedaluwarsa (API sumber berubah, modul rusak). Uji modul yang mau dipakai sebelum mengandalkan hasilnya, dan pertimbangkan alternatif OSINT yang masih aktif dirawat.

## SOP wajib
- **Modul aktif hanya untuk target in-scope.** Modul pasif (query sumber publik) boleh untuk recon awal; modul yang menyentuh target secara langsung / agresif hanya kalau target jelas in-scope dan program mengizinkan.
- Jangan scan orang / perusahaan tanpa dasar yang sah (target bounty in-scope, aset sendiri, atau penugasan resmi).
- Jangan simpan / sebar data pribadi hasil scan (email, nomor telepon, alamat) secara massal.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
