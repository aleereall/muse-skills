# DuckDB — Query CSV/JSON/Parquet Pakai SQL, Tanpa Server

- Pakai skill ini saat user minta analisis data cepat: query file CSV, JSON, Parquet, atau Excel langsung dengan SQL — tanpa install database server.
- DuckDB adalah database analitik in-process (satu file/binary): lo buka file, query pakai SQL, selesai. Ringan, cocok untuk VM ini.

## Repo resmi

- [duckdb/duckdb](https://github.com/duckdb/duckdb) — repo resmi, dokumentasi lengkap di [duckdb.org/docs](https://duckdb.org/docs).
- Jalur: CLI (`duckdb`), Python (`pip install duckdb`), atau Node/R. Bukan MCP server.

## Install

```bash
pip install duckdb
python -c "import duckdb; print(duckdb.__version__)"
```

- Paket pip hanya menyediakan modul Python — tidak ada binary CLI `duckdb`. CLI (`duckdb --version`) didapat dari download binary di rilis GitHub. Ringan, jalan di VM ini (sudah dites, lihat "Hasil tes" di bawah).
- Tidak butuh akun, API key, atau server.

## Pakai — contoh cepat

```bash
# CLI interaktif
duckdb

# Query CSV langsung dari file
duckdb -c "SELECT count(*) FROM read_csv('data.csv');"
duckdb -c "SELECT kota, sum(nilai) AS total FROM read_csv('data.csv') GROUP BY kota ORDER BY total DESC LIMIT 10;"
```

```python
import duckdb
con = duckdb.connect()  # in-memory; pakai duckdb.connect('data.duckdb') untuk file persisten
print(con.execute("SELECT * FROM read_csv('data.csv') LIMIT 5").fetchall())
# Ekspor hasil ke Parquet
con.execute("COPY (SELECT * FROM read_csv('data.csv')) TO 'hasil.parquet' (FORMAT PARQUET)")
```

- Format yang didukung langsung: CSV, JSON, Parquet, Excel (via ekstensi `spatial`/`excel` — cek `INSTALL excel; LOAD excel;` di versi terbaru), dan query file di S3/HTTP.
- Untuk file besar, DuckDB streaming dan tidak memuat semua ke RAM — tapi tetap awasi RAM di VM ini (~900 MB), proses file besar bertahap.

## Butuh apa

- Tidak butuh GPU, akun, atau API key. Internet hanya untuk install dan (opsional) baca file remote.
- Cocok untuk laptop/VM kecil; untuk data skala terabyte, pakai server yang lebih besar.

## Lisensi + batas komersial

- Lisensi MIT — bebas dipakai komersial, boleh dimodifikasi dan didistribusikan.
- Ekstensi pihak ketiga bisa punya lisensi berbeda — cek sebelum dipakai di produk komersial.

## SOP keamanan

- Tes dulu di folder kosong dengan file contoh, jangan langsung query file produksi.
- Jangan query file yang berisi secret/kredensial lalu paste hasilnya ke chat atau log.
- Hati-hati dengan `read_csv`/`read_json` dari URL yang tidak dikenal — file eksternal bisa berisi data berbahaya; unduh dan periksa dulu.
- File `.duckdb` menyimpan data — jangan commit ke repo publik kalau isinya data sensitif.
- Matikan telemetri: DuckDB tidak mengirim telemetri penggunaan secara default.

## Hasil tes (VM ini, 27 Nov 2026)

- `pip install duckdb` (versi 2.0.1) di venv terpisah berhasil; query SQL `SELECT kota, sum(nilai) ... GROUP BY kota` di CSV contoh berhasil, hasil: Bandung 25, Jakarta 25, Surabaya 7.
- Catatan: paket pip tidak menyediakan binary CLI `duckdb` — `duckdb --version` hanya ada kalau install binary dari rilis GitHub. (Lihat laporan install kelompok C.)

## Skill terkait

- `qdrant` — vector database kalau butuh pencarian semantik di atas data ini.
- `supabase` — kalau data perlu jadi backend online dengan auth.
