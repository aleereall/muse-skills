# RIFE — Interpolasi Frame AI (Slowmo Halus, 30fps → 60fps)

> **PANDUAN SAJA — tidak jalan di VM ini. RIFE butuh GPU + PyTorch/CUDA (README: 30+ FPS untuk interpolasi 2X 720p di GPU 2080Ti). VM ini tanpa GPU, RAM tersedia hanya ~452 MB, dan model pre-trained harus diunduh terpisah dari Google Drive. Jalankan di laptop/PC bergpu atau sewa GPU cloud. Jangan `pip install torch` di VM ini.**

## Apa itu

RIFE (Real-Time Intermediate Flow Estimation) adalah neural network untuk **video frame interpolation**: menebak frame di antara dua frame asli, sehingga video 30fps jadi 60fps atau gerakan lambat (slow motion) terlihat halus. Paper ECCV 2022 (Huang dkk., Megvii Research + Peking University).

- Repo resmi (paper): https://github.com/hzwer/ECCV2022-RIFE
- Repo praktis (fork yang dirawat, direkomendasikan untuk pemakaian): https://github.com/hzwer/Practical-RIFE
- Paper: https://arxiv.org/abs/2011.06294
- Status (diverifikasi 2026-11-27): MIT, ~5.740 stars (repo paper), tidak diarsipkan. Model terbaru: v4.25/v4.26 (2024), plus varian anime v4.7–v4.10.

## Lisensi

**MIT** — kode dan model di bawah lisensi MIT yang sama, gratis termasuk komersial. (README repo menyebut software turunan berbayar seperti RIFE-App/FlowFrames memakai lisensi ini secara sah.)

## Kebutuhan

- **GPU wajib** (CUDA). README: 30+ FPS untuk 2X 720p di 2080Ti. Tanpa GPU, PyTorch akan jalan di CPU dengan sangat lambat — praktis tidak usable untuk 1080p.
- Python 3 + PyTorch (`pip3 install -r requirements.txt`), FFmpeg.
- **Model pre-trained TIDAK ada di repo** — unduh dari Google Drive (link di README) lalu taruh di `train_log/`.
- Alternatif tanpa Python: **rife-ncnn-vulkan** (https://github.com/nihui/rife-ncnn-vulkan) — binary prebuilt, jalan via Vulkan (NVIDIA/AMD/Intel/Apple Silicon), tanpa Python. Ini jalur termudah di laptop.
- Tanpa API key/akun/secret.

## Cara install & pakai (di mesin bergpu)

```bash
# Jalur PyTorch (repo paper)
git clone https://github.com/hzwer/ECCV2022-RIFE.git
cd ECCV2022-RIFE
pip3 install -r requirements.txt
# Unduh model HD dari link Google Drive di README, unzip ke train_log/

# 2X frame (30fps -> 60fps)
python3 inference_video.py --exp=1 --video=video.mp4
# 4X frame
python3 inference_video.py --exp=2 --video=video.mp4
# Slow motion 60fps (PERHATIAN: audio dihapus!)
python3 inference_video.py --exp=2 --video=video.mp4 --fps=60
# Dari folder PNG (input/0.png ... input/612.png)
python3 inference_video.py --exp=2 --img=input/
# Video 4K: turunkan resolusi proses
python3 inference_video.py --exp=1 --video=video.mp4 --scale=0.5
```

Jalur ncnn-vulkan (lebih mudah, tanpa Python):

```bash
# Unduh release dari https://github.com/nihui/rife-ncnn-vulkan/releases, unzip, tambah ke PATH
rife-ncnn-vulkan -i in -o out -m rife-v4.6 -n 0
```

Atau Docker (lihat README repo — butuh `--gpus all`).

## Cocok / tidak cocok untuk proyek video user

Cocok:

- **Post-processing** video yang sudah jadi: naikkan 30fps → 60fps, atau buat slowmo halus dari klip gerakan cepat (mis. gerakan tangan, benda jatuh, transisi cepat).
- Footage/anime hasil generate AI yang frame-nya kasar — README menyebut model 4.22+ cocok untuk post-processing video diffusion.
- Varian anime (v4.7–v4.10) untuk konten bergaya anime/kartun garis.

Tidak cocok:

- Jalan di VM ini (tanpa GPU). Jangan coba-coba install torch di sini.
- Animasi SVG/GSAP yang sudah deterministik: bila mau 60fps, **render langsung 60fps dari HyperFrames** — lebih bersih daripada menginterpolasi 30fps (RIFE bisa menimbulkan artefak ghosting/halo di tepi bergerak, terutama teks dan garis tipis SVG).
- Slowmo yang butuh audio tetap sinkron — mode `--fps=60` menghapus audio; mux ulang audio asli dengan FFmpeg secara manual dan hitung ulang timing-nya.
- Gerakan sangat besar/cepat antar frame, atau video interlaced (deinterlace dulu).
- Pengganti FPS render: RIFE bukan alat membuat video, hanya menebak frame di antara frame yang ada.

## Hubungan dengan pipeline

- HyperFrames / Remotion: RIFE berada **di ujung** pipeline — setelah MP4 jadi, sebagai langkah finishing opsional. Bukan bagian dari scene.
- FFmpeg `minterpolate` adalah alternatif tanpa GPU (block-matching, kualitas jauh di bawah RIFE) — pakai itu hanya bila tidak ada GPU sama sekali.
- Untuk Shorts 10 detik "Router = Tukang Bakso": tidak perlu — 30fps dari HyperFrames sudah cukup; 60fps via RIFE hanya menambah waktu proses dan risiko artefak tanpa manfaat cerita.
