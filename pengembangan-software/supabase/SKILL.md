# Supabase — Backend: Database, Auth, Storage

- Pakai skill ini saat user minta backend cepat: database Postgres, login/auth, storage file, atau API otomatis — tanpa nulis server sendiri.
- Supabase adalah platform backend open source di atas Postgres: database + auth + storage + realtime + Edge Functions, dengan API REST otomatis dari tabel.

> ⚠️ **PILIH SATU BACKEND: Supabase ATAU PocketBase.** Jangan pasang keduanya untuk proyek yang sama. Supabase cocok untuk proyek yang butuh Postgres penuh dan skala cloud; PocketBase cocok untuk proyek kecil single-file. Pilih satu, konsisten.

## Repo resmi

- [supabase/supabase](https://github.com/supabase/supabase) — repo resmi, baca README dan dokumentasi di [supabase.com/docs](https://supabase.com/docs).
- Jalur: **cloud dulu** (dashboard web + JS/Python client), atau CLI (`supabase` CLI) untuk migrasi lokal. Bukan MCP bawaan.

## Install / pakai — Cloud dulu (yang dianjurkan)

1. Daftar di [supabase.com](https://supabase.com) (akun gratis tersedia), buat project baru, simpan password database di tempat aman.
2. Di dashboard: buat tabel lewat Table Editor atau SQL Editor.
3. Install client di proyek:

```bash
npm install @supabase/supabase-js
# atau
pip install supabase
```

4. Di kode, pakai dua kunci ini dari dashboard → Settings → API:
   - `SUPABASE_URL` — URL project (boleh tampil di client).
   - `SUPABASE_ANON_KEY` — kunci publik untuk client (aman tampil di frontend, **selama RLS aktif**).
   - `SUPABASE_SERVICE_ROLE_KEY` — **RAHASIA MUTLAK. Jangan pernah tulis di file, chat, repo, atau frontend.** Kunci ini melewati RLS dan punya akses penuh. Simpan hanya di server/environment variable yang aman.

```js
import { createClient } from '@supabase/supabase-js'
const supabase = createClient(process.env.SUPABASE_URL, process.env.SUPABASE_ANON_KEY)
```

## Kenapa BUKAN self-host di VM ini

- Self-host Supabase = Postgres + PostgREST + GoTrue + Realtime + Storage + Kong + dll. — berat, butuh Docker dan RAM besar, **tidak cocok untuk VM ini (~900 MB RAM)**.
- Kalau suatu saat butuh self-host, pakai mesin/laptop dengan RAM ≥ 4 GB dan ikuti panduan resmi Docker di repo — jangan coba di VM ini.

## Row Level Security (RLS) — aktif dari hari pertama

- **Aktifkan RLS di setiap tabel sejak tabel dibuat.** Tanpa RLS + anon key, semua data bisa dibaca/ditulis siapa saja.
- Di SQL Editor:

```sql
alter table nama_tabel enable row level security;
create policy "baca milik sendiri" on nama_tabel
  for select using (auth.uid() = user_id);
```

- Uji policy dengan user berbeda sebelum deploy. Kebocoran paling umum di Supabase adalah RLS lupa diaktifkan.

## Butuh apa

- Akun Supabase (gratis ada limit: 500 MB database, 1 GB storage, 50 ribu user auth/bulan — cek harga terbaru di situs resmi).
- Tidak butuh GPU. Tidak butuh install server di VM ini.
- API key: anon key (publik, dengan RLS) dan service_role key (rahasia server saja).

## Lisensi + batas komersial

- Lisensi Apache-2.0 untuk kode open source-nya — bebas dipakai komersial.
- Layanan cloud Supabase berbayar di atas paket gratis — baca harga dan batas paket di situs resmi sebelum produksi.

## SOP keamanan

- **JANGAN PERNAH menulis `service_role` key di file, chat, repo, screenshot, atau frontend.** Kunci ini = akses penuh tanpa RLS. Kalau bocor, rotate segera di dashboard.
- Jangan commit file `.env` berisi kunci. Pakai environment variable di server/hosting.
- Aktifkan RLS dari hari pertama di semua tabel, termasuk tabel baru.
- Jangan expose URL dashboard admin ke publik; batasi akses project ke anggota tim saja.
- Tes dulu di project Supabase gratis / folder proyek kosong, jangan langsung sambung ke database produksi.
- Matikan telemetri bila ada opsi di CLI; jangan kirim data produksi ke project percobaan.

## Skill terkait

- `pocketbase` (PANDUAN SAJA) — alternatif backend; pilih satu, jangan dua-duanya.
- `duckdb` — analisis data lokal; `qdrant` — vector search kalau butuh RAG di atas Supabase.
