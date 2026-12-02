# PANDUAN SAJA — tidak jalan di VM ini, butuh laptop/server + model ML berat

# MinerU — PDF Rumit jadi Markdown/JSON

## Apa itu
MinerU (dulu "Magic-PDF") mengubah PDF yang rumit — rumus matematika, tabel, gambar, layout multi-kolom — jadi Markdown/JSON yang rapi. Kuat buat paper ilmiah dan laporan teknis.

- **Repo resmi:** https://github.com/opendatalab/MinerU
- **Jalur:** library Python + CLI (`mineru`); ada juga API/web service kalau self-host.
- **Lisensi:** ⚠️ **bersyarat sejak versi 3.1.0** — lisensi custom berbasis Apache + syarat tambahan. Berdasarkan info sekunder: butuh lisensi komersial kalau >100 juta MAU atau >USD 20 juta revenue/bulan. **Cek file LICENSE di repo sebelum dipakai untuk produk/SaaS.** Untuk kebanyakan kasus, Docling (MIT bersih) lebih aman.

## Butuh apa
- Python 3.10+, pip, dan model ML (layout/OCR) yang di-download saat pertama jalan — butuh disk + RAM besar, idealnya GPU.
- Tidak butuh API key/akun untuk pemakaian lokal.

## Cara pakai (laptop)

```bash
pip install mineru
# Download model (sekali saja, butuh internet)
mineru --help

# Konversi PDF
mineru -p dokumen.pdf -o hasil/
```

## ⚠️ Telemetri on by-default
MinerU mengirim telemetri secara default. Matikan sebelum dipakai:
```bash
mineru telemetry disable
```
(Perintah di atas berdasarkan dokumentasi sekunder — verifikasi dengan `mineru --help` / docs repo saat install.)

## SOP keamanan
- Tes di folder kosong dulu, dengan dokumen dummy.
- **Baca file LICENSE dulu** sebelum dipakai komersial — lisensi bersyarat, bukan MIT murni.
- Matikan telemetri (`mineru telemetry disable`) sebelum proses dokumen apa pun.
- Jangan taruh secret/key/token/password di dokumen yang dikonversi atau di script.
- Jangan expose service MinerU ke internet — jalankan lokal saja.
- Jangan auto-approve tool tulis/eksekusi untuk pipeline yang memproses dokumen otomatis — periksa dulu isi dokumennya.
