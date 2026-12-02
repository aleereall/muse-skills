# Hunyuan3D

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU 6 GB (shape saja) / 16 GB (shape + tekstur).**

## Apa itu

Model AI dari Tencent yang mengubah gambar (atau teks) menjadi aset 3D: pertama generate bentuk/shape 3D, lalu opsional generate tekstur di atasnya. Cocok untuk membuat aset game/produk dari satu gambar referensi.

- Repo resmi: https://github.com/Tencent-Hunyuan/Hunyuan3D-2
- Jalur: repo Python (PyTorch) + model weights, dijalankan lokal via CLI/Gradio. Bukan API cloud resmi — ada demo pihak ketiga, tapi jalur kanonik adalah repo ini.
- Versi: Hunyuan3D-2 (generasi kedua; jangan tertukar dengan Hunyuan3D-1).

## Cara install & pakai (di mesin ber-GPU)

1. Siapkan mesin Linux dengan GPU NVIDIA + CUDA (lihat kebutuhan di bawah).
2. Clone repo: `git clone https://github.com/Tencent-Hunyuan/Hunyuan3D-2.git`
3. Ikuti README repo: buat environment (conda/venv), install dependency, unduh model weights dari Hugging Face (tautan ada di README).
4. Jalankan demo Gradio atau script inference dari repo dengan satu gambar input.
5. Uji dulu dengan gambar sederhana; cek hasil mesh (`.obj`/`.glb`) di viewer 3D sebelum dipakai di proyek.
6. Tanpa GPU memadai, jangan paksakan install di VM ini — coba demo online/HF Space kalau tersedia.

## Butuh apa

- GPU: **±6 GB VRAM** untuk shape saja, **±16 GB VRAM** untuk shape + tekstur.
- Python + PyTorch + CUDA, disk besar untuk weights.
- Tanpa API key, tanpa akun (untuk pemakaian lokal).

## Lisensi & batas komersial

- **Bukan Apache/MIT.** Pakai lisensi komunitas Tencent (Tencent Hunyuan Community License) — baca file lisensi di repo sebelum dipakai komersial.
- Lisensi ini **tidak berlaku di EU/UK/Korea** (ada pengecualian wilayah).
- **Wajib lisensi komersial dari Tencent kalau produk/layananmu >1 juta MAU** (monthly active users).
- Model turunan/fine-tune ikut terikat syarat lisensi yang sama — cek ketentuannya di repo.

## SOP keamanan

- Tes di folder kosong dulu; jangan jalankan di folder proyek berisi aset penting sebelum paham output-nya.
- Unduh weights hanya dari tautan resmi di README repo / Hugging Face resmi Tencent.
- Jangan tulis secret/key/token/password di file mana pun.
- Matikan telemetri kalau ada opsi itu; jangan expose server Gradio ke internet (jalankan di localhost, pakai `--share` hanya kalau sadar risikonya).
- Patuhi ToS Hugging Face dan lisensi model.
