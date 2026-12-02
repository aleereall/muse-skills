# UniRig

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU CUDA ≥8 GB VRAM.**

## Apa itu

Model AI dari VAST-AI Research untuk **auto-rigging karakter 3D**: dari mesh karakter (tanpa tulang), UniRig otomatis menebak skeleton + skinning weights, sehingga karakter siap dianimasikan. Menghemat pekerjaan rigging manual di Blender/dll.

- Repo resmi: https://github.com/VAST-AI-Research/UniRig
- Jalur: repo Python (PyTorch) + model weights, dijalankan lokal via CLI/demo. Bukan API cloud resmi.
- Output: skeleton + skinning weights untuk mesh input — lanjut dianimasikan di Blender/Unity/dll.

## Cara install & pakai (di mesin ber-GPU)

1. Siapkan mesin Linux/Windows dengan GPU NVIDIA CUDA ≥8 GB VRAM.
2. Clone repo: `git clone https://github.com/VAST-AI-Research/UniRig.git`
3. Ikuti README repo: buat environment, install dependency, unduh weights dari Hugging Face.
4. Jalankan inference dengan satu mesh karakter sederhana (format yang didukung repo, mis. `.obj`/`.fbx` — cek README).
5. Cek hasil rig di Blender/viewer 3D: periksa posisi tulang dan deformasi saat pose digerakkan, sebelum dipakai di proyek.

## Butuh apa

- GPU: **CUDA ≥8 GB VRAM**.
- Python + PyTorch + CUDA, disk untuk weights.
- Tanpa API key, tanpa akun (untuk pemakaian lokal).

## Lisensi & batas komersial

- Cek file `LICENSE` di repo sebelum dipakai komersial (lisensi model + kode bisa berbeda; baca keduanya).
- Rig hasil generate tetap perlu dicek manual — auto-rigging bisa salah di karakter non-manusia/pose aneh; jangan langsung pakai komersial tanpa QA.

## SOP keamanan

- Tes di folder kosong dulu; jangan jalankan di folder proyek berisi aset penting.
- Unduh weights hanya dari tautan resmi di README repo / Hugging Face resmi.
- Jangan tulis secret/key/token/password di file mana pun.
- Jangan expose server demo ke internet; jalankan di localhost.
- Matikan telemetri kalau ada opsi itu.
- Patuhi ToS Hugging Face dan lisensi model.
