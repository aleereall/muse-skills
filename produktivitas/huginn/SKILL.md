# PANDUAN SAJA — tidak jalan di VM ini, butuh server + Ruby + database

# Huginn — Agen yang Memantau & Bertindak Sendiri

## Apa itu
Huginn adalah sistem "agen pribadi": lo bikin agen-agen kecil yang memantau sesuatu (situs berubah, tweet baru, cuaca, harga) lalu bertindak sendiri (kirim email, POST webhook, simpan data). Mirip IFTTT/Zapier, tapi self-host dan bisa di-chaining antar agen.

- **Repo resmi:** https://github.com/huginn/huginn
- **Jalur:** aplikasi server (Ruby on Rails) — bukan CLI/MCP. Diakses lewat web UI.
- **Lisensi:** MIT — bebas dipakai, termasuk komersial.

## Butuh apa
- Ruby + Bundler + database (MySQL/PostgreSQL) — stack berat, jalankan di laptop/server sendiri, bukan di VM kecil.
- Akun di layanan yang dipantau (API key/OAuth disimpan di Huginn).
- Tidak butuh GPU.

## Cara pakai (server/laptop, Docker — cara paling gampang)

```bash
# Cara resmi termudah: Docker (cek README repo untuk perintah terbaru)
docker run -it -p 3000:3000 huginn/huginn
# Buka http://localhost:3000 — login default admin / password (lihat README repo)
```

- **⚠️ Ganti login default sebelum expose** — jangan biarkan kredensial default aktif kalau instance bisa diakses orang lain.
- Buat agen: pilih tipe (WebsiteAgent, TwitterStreamAgent, EmailAgent, WebhookAgent, dll.) → atur sumber & jadwal → sambung ke agen aksi (EmailAgent, PostAgent).
- Agen bisa di-chaining: output satu agen jadi input agen lain.

## SOP keamanan
- Tes di server/laptop kosong dulu; jangan install di mesin yang nyimpen secret.
- **Ganti login default (admin/password) segera setelah install** — sebelum expose ke jaringan apa pun.
- Jangan taruh secret/key/token/password mentah di konfigurasi agen — pakai credential bawaan Huginn.
- Jangan expose instance ke internet tanpa login kuat + HTTPS.
- Matikan telemetri: Huginn tidak mengirim telemetri by-default.
- Jangan auto-approve tool tulis/eksekusi untuk agen yang bisa kirim email/POST ke layanan eksternal — review tiap agen sebelum diaktifkan.
