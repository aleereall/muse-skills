# PANDUAN SAJA — tidak jalan di VM ini, butuh server + Docker + maintenance instance

# SearXNG

## Apa itu
SearXNG adalah mesin pencari open-source yang bisa di-host sendiri. Ia meneruskan query ke banyak mesin pencari (Google, Bing, DuckDuckGo, dll.), menggabungkan hasilnya, dan tidak melacak penggunanya. Dipakai untuk riset tanpa filter bubble dan tanpa profil iklan.

## Repo resmi
- https://github.com/searxng/searxng
- Dokumentasi: https://docs.searxng.org/

## Jalur
Self-host (Docker / systemd). Bukan pip, bukan MCP, bukan aplikasi desktop.

## Cara install & pakai (di server sendiri, BUKAN di VM ini)

```bash
# Cara Docker (di VPS / server sendiri)
git clone https://github.com/searxng/searxng.git
cd searxng
# edit searxng/settings.yml: ganti secret key, atur limiter
docker compose up -d
# buka http://SERVER_IP:8080
```

- Instans publik juga ada (daftar di https://searx.space/) — bisa dipakai langsung tanpa install, tapi jangan kirim query sensitif ke instans orang lain.
- Atur `settings.yml`: engine mana yang aktif, bahasa default, dan rate limit supaya instans tidak disalahgunakan.

## Butuh apa
- Server/VPS + Docker, dan kemauan maintenance: update rutin, pantau log, jaga supaya engine tidak diblokir.
- Tanpa GPU; CPU/RAM ringan untuk pemakaian pribadi.
- API key: tidak.

## Lisensi & batas komersial
- Lisensi: AGPL-3.0 — bebas dipakai, termasuk komersial, TAPI: **kalau dimodifikasi lalu di-deploy sebagai layanan network (mis. instans publik berbayar), wajib membagikan source code hasil modifikasi** ke pengguna layanan itu (klausul network use AGPL). Untuk pemakaian pribadi/internal, kewajiban ini tidak terpicu.
- Jangan jadikan instans publik tanpa membaca kewajiban AGPL dan tanpa proteksi abuse.

## Kenapa panduan saja
- Butuh server yang jalan 24/7 + maintenance (update, blokir engine, abuse). VM ini (RAM ~900 MB, bukan server) bukan tempatnya.

## Kapan pakai
- Riset tanpa tracking dan tanpa personalisasi hasil.
- Alternatif kalau mesin pencari besar memblokir / membatasi.

## SOP Keamanan (wajib dibaca sebelum memakai skill ini)

- Tes dulu di folder kosong / environment terpisah; jangan jalankan terhadap data produksi atau akun utama.
- Jangan pernah tulis secret, API key, token, atau password di file skill, chat, log, atau repo.
- Jangan expose credential atau data sensitif ke pihak ketiga; simpan kredensial hanya di password manager / secure vault.
- Patuhi Terms of Service layanan, `robots.txt`, dan rate limit target.
- Bug bounty HANYA untuk target yang in-scope dan sudah diizinkan programnya; jangan scan / scraping target di luar scope.
- Jangan bypass CAPTCHA, jangan paksa login / anti-bot, jangan scrape massal, jangan simpan data pribadi massal.
- Jangan login pakai akun utama — pakai akun burner / profil browser terpisah untuk riset.
- Kalau tool meminta akses yang tidak masuk akal untuk tugasnya, hentikan dan tanyakan ke user dulu.
