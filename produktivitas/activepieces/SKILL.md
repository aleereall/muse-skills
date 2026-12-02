# PANDUAN SAJA — tidak jalan di VM ini, butuh server + database/queue (PostgreSQL, Redis)

# Activepieces — Automation No-Code (Zapier Open Source)

## Apa itu
Activepieces adalah platform automation open-source (mirip Zapier/Make): sambungin aplikasi (Google Sheets, Slack, Gmail, webhook, dll.) jadi workflow otomatis, plus dukungan MCP — flow bisa di-trigger/dipanggil dari agen AI.

- **Repo resmi:** https://github.com/activepieces/activepieces
- **Situs:** https://www.activepieces.com
- **Jalur:** aplikasi server (self-host via Docker) atau cloud SaaS — bukan sekadar CLI. Ada MCP server bawaan untuk integrasi agen.
- **Lisensi:** ⚠️ **cek file LICENSE di repo sebelum pakai.** Badge di repo menyebut "MIT Community", tapi status lisensi tercatat NOASSERTION di beberapa direktori — artinya status lisensinya belum terverifikasi jelas. Jangan asumsikan bebas komersial penuh sampai lo baca sendiri file LICENSE di repo.

## Butuh apa
- Docker + Docker Compose (laptop/server) — butuh PostgreSQL + Redis/queue, jadi tidak ringan.
- Akun di tiap aplikasi yang disambung (API key/OAuth disimpan di Activepieces).
- Tidak butuh GPU.

## Cara pakai (laptop/server, Docker)

```bash
git clone https://github.com/activepieces/activepieces
cd activepieces
docker compose up -d
# Buka http://localhost:8080 — buat akun admin pertama
```

- Buat flow: pilih trigger (mis. "webhook masuk" / "baris baru di Sheets") → tambah langkah (pieces) → aktifkan.
- MCP: aktifkan MCP di pengaturan untuk expose flow sebagai tool ke agen AI.

## SOP keamanan
- Tes di server/laptop kosong dulu; jangan install di mesin yang nyimpen secret.
- **Baca file LICENSE dulu** — status lisensi belum terverifikasi (badge MIT vs NOASSERTION).
- Jangan taruh secret/key/token/password mentah di flow — pakai connection/credential bawaan Activepieces.
- Jangan expose instance ke internet tanpa login + HTTPS. Akun admin pertama = kunci segalanya.
- Matikan telemetri kalau ada opsinya di pengaturan (cek docs repo saat install).
- Jangan auto-approve tool tulis/eksekusi untuk flow yang mengontrol aplikasi/browser — review tiap langkah sebelum aktifkan flow.
- Batasi permission koneksi (OAuth scope) seminimal mungkin.
