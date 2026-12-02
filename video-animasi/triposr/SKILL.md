# TripoSR

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU 6 GB untuk jalan lokal (atau coba HF Space dulu tanpa install).**

## Apa itu

Model AI dari VAST-AI Research (Tripo) yang mengubah satu gambar menjadi model 3D (mesh) secara cepat — single-image-to-3D, fokus kecepatan inference. Cocok untuk membuat aset 3D kasar/cepat dari gambar referensi.

- Repo resmi: https://github.com/VAST-AI-Research/TripoSR
- Jalur: repo Python (PyTorch) + model weights, dijalankan lokal via CLI/Gradio. Ada juga demo HF Space (coba dulu sebelum install).
- Jangan tertukar dengan TripoSG / layanan Tripo berbayar — TripoSR adalah model open-source-nya.

## Cara install & pakai

1. **Coba dulu tanpa install:** buka HF Space TripoSR (tautan ada di README repo), upload satu gambar, lihat hasil mesh-nya.
2. Kalau hasilnya cocok dan mau jalan lokal: siapkan mesin dengan GPU NVIDIA ±6 GB VRAM + CUDA.
3. Clone repo: `git clone https://github.com/VAST-AI-Research/TripoSR.git`
4. Ikuti README repo: buat environment, install dependency, unduh weights dari Hugging Face.
5. Jalankan inference dari repo dengan gambar input; cek hasil `.obj` di viewer 3D sebelum dipakai di proyek.

## Butuh apa

- GPU: **±6 GB VRAM** untuk jalan lokal.
- Alternatif tanpa GPU: HF Space / demo online (butuh internet + akun HF kalau diminta).
- Python + PyTorch + CUDA untuk lokal. Tanpa API key untuk pemakaian lokal.

## Lisensi & batas komersial

- Cek file `LICENSE` di repo sebelum dipakai komersial (lisensi model + kode bisa berbeda; baca keduanya).
- Hasil mesh yang digenerate tetap perlu dicek kualitasnya sebelum dipakai komersial — TripoSR cepat tapi detailnya terbatas dibanding model yang lebih berat.

## SOP keamanan

- Tes di folder kosong dulu; coba HF Space dulu sebelum install apa pun.
- Unduh weights hanya dari tautan resmi di README repo / Hugging Face resmi.
- Jangan tulis secret/key/token/password di file mana pun.
- Jangan expose server demo/Gradio ke internet; jalankan di localhost.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS Hugging Face dan lisensi model.
