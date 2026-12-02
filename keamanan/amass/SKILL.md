# OWASP Amass

## Apa itu
Amass adalah tool OWASP untuk memetakan permukaan serangan sebuah domain: enumerasi subdomain, resolusi DNS, sampai pemetaan infrastruktur (ASN, IP, sertifikat). Standar industri untuk fase recon bug bounty / pentest.

## Repo resmi
- https://github.com/owasp-amass/amass
- Dokumentasi: https://github.com/owasp-amass/amass#readme (baca bagian Usage & Configuration)

## Jalur
CLI binary (Go) — bukan pip, bukan MCP. Diinstall sebagai binary `amass`.

## Cara install & pakai

```bash
# Cara 1 — binary release (disarankan)
# Download release terbaru untuk linux/amd64 dari
# https://github.com/owasp-amass/amass/releases
# lalu:
unzip amass_linux_amd64.zip
sudo mv amass /usr/local/bin/amass
amass --version

# Cara 2 — dari source (butuh Go)
go install -v github.com/owasp-amass/amass/v4/cmd/amass@master
```

Mode pasif dulu — selalu mulai dari sini:

```bash
# Enumerasi subdomain pasif (hanya query sumber publik, tidak menyentuh target langsung)
amass enum -passive -d example.com -o subdomains.txt

# Dengan sumber data yang butuh API key (opsional, isi di ~/.config/amass/config.yaml)
amass enum -passive -d example.com -config ~/.config/amass/config.yaml

# Baru kalau target in-scope dan sudah diizinkan: mode aktif + bruteforce
amass enum -active -d example.com -brute -w /usr/share/wordlists/subdomains.txt
```

## Butuh apa
- Binary Amass (Go) — butuh download binary atau compile Go; **tidak diinstall di VM ini** (VM tanpa ruang gerak runtime yang cukup untuk toolchain Go + wordlist besar; pakai laptop / VPS lab).
- API key: opsional, tapi sangat disarankan — banyak sumber data (Shodan, VirusTotal, GitHub, dll.) butuh API key sendiri di `config.yaml`. Tanpa API key hasil pasif jauh lebih sedikit.
- Tanpa GPU; CPU + RAM sedang (mode aktif + bruteforce bisa berat).

## Lisensi & batas komersial — PERHATIAN, CEK DULU
- **Jangan klaim lisensi komersial sebelum cek file LICENSE di repo.** README menyebut Apache, tapi metadata GitHub tercatat NOASSERTION (tidak menegaskan lisensi).
- Sebelum dipakai untuk pekerjaan komersial / klien: buka https://github.com/owasp-amass/amass/blob/master/LICENSE (atau file LICENSE di release yang dipakai) dan baca isinya. Kalau file LICENSE-nya Apache-2.0, pemakaian komersial mengikuti syarat Apache-2.0. Kalau tidak ada lisensi yang jelas, anggap **belum aman untuk komersial** dan tanyakan ke user.

## Kapan pakai
- Recon bug bounty: cari subdomain target yang in-scope sebelum menguji.
- Inventaris aset: domain sendiri punya subdomain apa saja yang terlupakan / terekspos.

## SOP wajib
- **Mode pasif dulu.** Mode aktif / bruteforce hanya untuk target yang jelas in-scope dan programnya mengizinkan scanning.
- Jangan enumerasi domain yang bukan target / bukan milikmu.
- Simpan hasil di folder kerja program itu saja; jangan sebar daftar subdomain target ke publik.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
