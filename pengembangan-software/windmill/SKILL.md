# PANDUAN SAJA — tidak jalan di VM ini, butuh server berat (Docker + DB) + baca lisensi dulu

# Windmill — Script jadi API, Jadwal & Workflow

## Apa itu
Windmill mengubah script Python/TypeScript/Go/Bash jadi API, job terjadwal, dan workflow — lengkap dengan UI, permission, dan audit log. Cocok buat otomasi internal tim: satu script langsung bisa dipanggil lewat HTTP atau dijadwalkan.

- **Repo resmi:** https://github.com/windmill-labs/windmill
- **Situs:** https://www.windmill.dev
- **Jalur:** aplikasi server (self-host via Docker) atau cloud — bukan CLI. Ada API + SDK.
- **Lisensi:** **AGPLv3** — bebas dipakai sendiri, tapi kalau lo modifikasi dan expose sebagai layanan, source modifikasi wajib dibuka. ⚠️ **Sebagai SaaS tertutup butuh lisensi komersial** (cek windmill.dev/pricing).
- **Catatan verifikasi:** URL repo di atas terverifikasi sebagian (via direktori sekunder); sebelum install, cek dulu repo masih aktif dan rilis terbarunya di halaman GitHub tersebut.

## Butuh apa
- Docker + Docker Compose (laptop/server yang kuat) — Windmill butuh PostgreSQL + komponen pendukung, jadi berat untuk mesin kecil.
- Tidak butuh GPU. API key hanya untuk layanan eksternal yang dipanggil script lo.

## Cara pakai (server/laptop, Docker)

```bash
# Ikuti instruksi terbaru di repo (docker compose)
# Contoh ringkas — cek README repo saat install:
git clone https://github.com/windmill-labs/windmill
cd windmill
docker compose up -d
# Buka http://localhost:8000 — buat workspace + akun admin
```

- Tulis script (Python/TS) di editor web → Windmill otomatis bikin UI form dari parameternya → jalankan manual, via API, atau jadwal (cron).
- Workflow: gabung beberapa script jadi flow dengan branching dan error handling.

## SOP keamanan
- Tes di server/laptop kosong dulu; jangan install di mesin yang nyimpen secret.
- **Baca lisensi AGPLv3 dulu** — jangan jadikan SaaS tertutup tanpa lisensi komersial.
- Jangan taruh secret/key/token/password di script — pakai Variables/Secrets bawaan Windmill.
- Jangan expose instance ke internet tanpa login + HTTPS. Akun admin = kunci segalanya.
- Matikan telemetri kalau ada opsinya di pengaturan (cek docs repo saat install).
- Jangan auto-approve tool tulis/eksekusi untuk script/flow yang mengontrol komputer atau data penting — review tiap script sebelum deploy.
