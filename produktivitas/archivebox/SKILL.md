# PANDUAN SAJA — tidak jalan di VM ini, butuh Docker + disk besar (arsip membengkak kalau massal)

# ArchiveBox

## Apa itu
ArchiveBox adalah tool open-source untuk mengarsip halaman web: menyimpan salinan HTML, screenshot, PDF, dan konten halaman supaya bisa dibuka lagi nanti walau halaman aslinya sudah berubah / hilang. Dipakai untuk arsip referensi riset jangka panjang.

## Repo resmi
- https://github.com/ArchiveBox/ArchiveBox
- Dokumentasi: https://docs.archivebox.io/

## Jalur
Self-host (Docker / pip). Bukan MCP.

## Cara install & pakai (di mesin sendiri, BUKAN di VM ini)

```bash
# Cara Docker (disarankan)
docker run -v $PWD/data:/data -p 8000:8000 archivebox/archivebox
# buka http://localhost:8000

# Tambah URL untuk diarsip:
archivebox add https://example.com/artikel-penting
archivebox add --depth=1 https://example.com/blog  # arsip + link sedalam 1 level
```

## Butuh apa
- Docker (atau Python + banyak dependensi: Chromium, wget, ffmpeg, dll.).
- **Disk besar** — tiap halaman yang diarsip menyimpan HTML + screenshot + PDF + media. Arsip massal = disk bloat. Pantau ukuran folder data secara berkala dan arsip hanya halaman yang benar-benar penting.
- Tanpa GPU; CPU/RAM sedang saat mengarsip.
- API key: tidak.

## Lisensi & batas komersial
- Lisensi: cek file LICENSE di repo sebelum klaim (buka https://github.com/ArchiveBox/ArchiveBox/blob/dev/LICENSE). Jangan klaim lisensi komersial tanpa membaca file itu.

## Kapan pakai
- Arsip halaman referensi penting (docs, artikel, halaman bounty) supaya tetap bisa dibaca walau aslinya berubah.
- Arsip bukti (mis. halaman program bounty pada tanggal tertentu).

## Batasan
- Jangan arsip massal / seluruh situs tanpa izin — itu scraping massal berkedok arsip.
- Jangan arsip halaman yang butuh login dengan akun utama; jangan arsip data pribadi orang lain.
- Patuhi `robots.txt` dan ToS situs yang diarsip.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
