# PANDUAN SAJA — tidak jalan di VM ini, butuh audit host baru + mesin yang lebih besar

> ⚠️ **JANGAN clone atau install dari host baru sebelum audit langsung.** Repo GitHub lama sudah DIARSIP dan pindah host — host baru belum diaudit, jadi jangan percaya begitu saja.

# PocketBase — Backend Single-File (SQLite + Auth + Storage)

- PocketBase adalah backend all-in-one dalam satu binary: database SQLite, auth, storage file, dan admin dashboard — cocok untuk proyek kecil dan side project.
- Satu file executable = seluruh backend, tanpa perlu Postgres atau layanan cloud.

> ⚠️ **PILIH SATU BACKEND: Supabase ATAU PocketBase.** Jangan pasang keduanya untuk proyek yang sama.

## Repo resmi — STATUS PINDAH HOST, BELUM DIAUDIT

- Repo GitHub lama: [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase) — **sudah DIARSIP (archived)**.
- Host baru: [ganigeorgiev.com/pocketbase/pocketbase](https://ganigeorgiev.com/pocketbase/pocketbase) — **BELUM diaudit. Jangan clone, download, atau install dari sana sebelum audit langsung** (cek siapa pemiliknya, riwayat commit, dan apakah binary-nya bisa dipercaya).
- Sampai audit selesai: anggap PocketBase **tunda**. Pakai Supabase (cloud) untuk kebutuhan backend saat ini.

## Kenapa panduan saja

- Host baru belum diaudit — risiko supply-chain (kode berbahaya di binary/source).
- Status proyek pre-1.0: backward compatibility tidak dijamin, API dan skema bisa berubah sewaktu-waktu.
- Bila nanti diaudit dan lolos, install-nya ringan (satu binary, tanpa Docker) dan bisa jalan di laptop.

## Cara pakai — SETELAH audit lolos (jangan jalankan sebelum itu)

```bash
# 1. Download binary resmi dari rilis yang sudah diaudit (link menyusul setelah audit)
# 2. Jalankan
./pocketbase serve
# 3. Buka admin dashboard: http://127.0.0.1:8090/_/
# 4. Buat koleksi (tabel), atur API rules, buat akun admin
```

- Client: JS SDK (`pocketbase` di npm) atau REST API langsung.
- Backup: cukup salin file `pb_data/` (database SQLite + storage).

## Butuh apa

- Satu binary, tanpa akun dan tanpa API key eksternal. Tidak butuh GPU.
- Akun admin dibuat lokal saat pertama kali jalan.

## Lisensi + batas komersial

- Lisensi MIT (berdasarkan repo lama) — bebas dipakai komersial. **Konfirmasi ulang lisensi di host baru setelah audit**, karena lisensi bisa berubah saat pindah host.
- Pre-1.0: jangan jadikan satu-satunya backend proyek produksi yang kritis tanpa rencana migrasi.

## SOP keamanan

- Jangan install dari host yang belum diaudit — ini aturan utama skill ini.
- Jangan expose admin dashboard (`/_/`) ke internet tanpa auth yang kuat dan HTTPS.
- Atur API rules per koleksi (siapa bisa baca/tulis) sejak awal; default yang terlalu terbuka = bocor.
- Jangan tulis password admin atau token di file/chat/repo. Simpan di password manager.
- Tes dulu di folder/mesin kosong dengan data contoh, jangan langsung di data produksi.
- Backup `pb_data/` secara berkala; satu file hilang = seluruh backend hilang.

## Skill terkait

- `supabase` — alternatif backend yang aktif dipakai sekarang; pilih satu, jangan dua-duanya.
