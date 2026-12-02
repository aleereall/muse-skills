# Wan2.1 — Text/Image-to-Video AI (Alibaba Wan)

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU NVIDIA + CUDA (laptop user) atau layanan cloud. Jangan coba install atau generate di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).**

## Apa itu

Model AI video open-source dari tim Wan (Alibaba): mengubah teks atau gambar menjadi klip video. Satu keluarga model untuk banyak tugas — bukan satu model saja:

- **Text-to-Video (T2V):** `T2V-1.3B` dan `T2V-14B` — teks jadi video 480P / 720P, durasi ~5 detik.
- **Image-to-Video (I2V):** `I2V-14B-480P` / `I2V-14B-720P` — satu gambar jadi video bergerak.
- **First-Last-Frame-to-Video (FLF2V-14B):** video yang berawal dan berakhir di dua frame yang lo tentukan.
- **VACE:** `VACE-1.3B` / `VACE-14B` — model all-in-one untuk membuat DAN mengedit video (inpainting, outpainting, referensi, kontrol).
- **Text-to-Image:** bonus, model yang sama bisa generate gambar diam.

Kualitasnya termasuk yang terbaik di antara model video open-source (klaim README: mengungguli model open-source lain dan sebanding dengan beberapa solusi closed-source di benchmark internal mereka — anggap sebagai klaim vendor, bukan fakta independen).

- Repo resmi: https://github.com/Wan-Video/Wan2.1
- Paper: arXiv 2503.20314 — "Wan: Open and Advanced Large-Scale Video Generative Models"
- Bobot model: Hugging Face `Wan-AI/Wan2.1-T2V-14B` dkk. / ModelScope
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2025-02-25, ~17.536 stars, ~4.137 forks, 53 commit, 0 release. Commit terakhir 2026-03-05 (update README proyek komunitas) — repo sudah jarang disentuh sejak rilis VACE (Mei 2025), tapi modelnya tetap dipakai luas lewat ComfyUI dan Wan2GP. **Jangan tertukar dengan Wan 2.2** — penerusnya yang sudah ditolak untuk laptop ini karena butuh ~80 GB VRAM (FP16 penuh).

## Lisensi

**Apache License 2.0 — untuk kode DAN bobot model.** Ini yang paling permisif di antara model video open-source: gratis, boleh komersial, boleh modifikasi/distribusi. README menegaskan tim Wan tidak mengklaim hak atas konten yang lo hasilkan.

Batasan yang tetap berlaku (dari bagian License Agreement README):
- Lo sepenuhnya bertanggung jawab atas pemakaian model.
- Dilarang memakai untuk konten yang melanggar hukum, merugikan individu/kelompok, menyebar info pribadi untuk tujuan jahat, menyebar misinformasi, atau menarget kelompok rentan.
- Baca teks lisensi lengkap di repo sebelum dipakai komersial.

## Kebutuhan — BACA DULU, INI PENENTU

Angka resmi README: **model T2V-1.3B butuh 8,19 GB VRAM**. Video 5 detik 480P di RTX 4090 makan waktu ~4 menit (tanpa optimasi). Angka lengkap per varian:

| Model | VRAM resmi / FP16 penuh | Dengan optimasi (kuantisasi + offload) | Cocok RTX 3050 8 GB? |
| --- | --- | --- | --- |
| T2V-1.3B (480P) | **8,19 GB** | GGUF Q4/Q5 + T5 offload ke CPU: ~4–6 GB | ✅ **Ya — satu-satunya varian yang realistis**, dan itu pun mepet |
| VACE-1.3B (480P) | ~8–9 GB | GGUF + offload: ~5–7 GB | ⚠️ Mungkin, sama mepetnya dengan 1.3B |
| T2V/I2V/FLF2V-14B | **~54–65 GB** (720P FP16) | FP8 + T5 offload: ~12–16 GB; GGUF Q4/Q5 + T5 offload: ~6–8 GB di 480P | ❌ **Tidak, kecuali lewat Wan2GP/GGUF 480P — sangat lambat** |

Catatan penting soal RAM:
- Text encoder T5-XXL (~9,4 GB) adalah beban VRAM terbesar; trik utamanya adalah memindahkannya ke CPU (`--t5_cpu`), tapi itu memakan **RAM sistem** — dengan RAM laptop 16 GB, offload T5 + sistem operasi + browser akan sangat mepet. Panduan komunitas menyarankan 32 GB RAM untuk setup offload yang nyaman.
- Model 14B via GGUF/Wan2GP di 8 GB VRAM itu **bisa jalan tapi lambat sekali** (orde belasan menit per klip 5 detik 480P, tergantung profil memori). Jangan harap real-time.

**Keputusan untuk laptop user (RTX 3050 8 GB, RAM 16 GB): pakai T2V-1.3B atau VACE-1.3B, 480P, klip pendek (±5 detik). Model 14B hanya untuk coba-coba via Wan2GP, bukan jalur produksi.**

## Cara install & pakai (di laptop ber-GPU)

### Jalur A — repo resmi (CLI, paling kanonik)

```bash
git clone https://github.com/Wan-Video/Wan2.1.git
cd Wan2.1
pip install -r requirements.txt   # butuh torch >= 2.4.0, Python + CUDA

# Unduh bobot (pilih SALAH SATU varian 1.3B dulu):
pip install "huggingface_hub[cli]"
huggingface-cli download Wan-AI/Wan2.1-T2V-1.3B --local-dir ./Wan2.1-T2V-1.3B

# Text-to-video, 1.3B, 480P — dengan offload (WAJIB di 8 GB VRAM):
python generate.py --task t2v-1.3B --size 832*480 \
  --ckpt_dir ./Wan2.1-T2V-1.3B \
  --offload_model True --t5_cpu \
  --sample_shift 8 --sample_guide_scale 6 \
  --prompt "Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage."

# Image-to-video — PERHATIAN: I2V resmi hanya ada varian 14B
# (tidak ada I2V-1.3B). Di RTX 3050 8 GB jalurnya HANYA via
# ComfyUI-GGUF / Wan2GP (480P, lambat), bukan CLI resmi di bawah ini:
python generate.py --task i2v-14B --size 832*480 \
  --ckpt_dir ./Wan2.1-I2V-14B --image ./gambar.png \
  --offload_model True --t5_cpu \
  --prompt "The cat slowly turns its head toward the camera."
```

Catatan dari README:
- Untuk 1.3B, pakai `--sample_guide_scale 6` dan `--sample_shift` 8–12.
- Kalau OOM: tambah `--offload_model True --t5_cpu` (sudah di contoh di atas).
- 1.3B sebenarnya bisa 720P, tapi hasilnya kurang stabil (minim training di resolusi itu) — README menyarankan 480P.
- Untuk FLF2V, prompt Bahasa Mandarin memberi hasil lebih baik (model dilatih dominan pasangan teks-video Mandarin).
- Ada juga demo Gradio lokal (`gradio/` di repo) kalau mau UI browser, bukan CLI.

### Jalur B — Diffusers (paling gampang kalau sudah pakai Python)

Wan2.1 T2V dan I2V sudah terintegrasi ke Hugging Face Diffusers (sejak Mar 2025). Cocok kalau mau dipanggil dari script sendiri. Lihat docs Diffusers `WanPipeline` — bobot `Wan-AI/Wan2.1-T2V-1.3B`.

### Jalur C — ComfyUI (direkomendasikan kalau sudah pakai ComfyUI)

Wan2.1 terintegrasi native ke ComfyUI (sejak Feb 2025). Di ComfyUI ada node GGUF + offload yang bikin 1.3B — dan bahkan 14B 480P — bisa jalan di 8 GB VRAM. Skill `comfyui` di koleksi sudah membahas ComfyUI; pakai workflow Wan2.1 resmi dari repo ComfyUI.

### Jalur D — Wan2GP (jalur low-VRAM, paling ramah untuk RTX 3050)

[Wan2GP](https://github.com/deepbeepmeep/Wan2GP) (oleh DeepBeepMeep) adalah wrapper + UI web yang memang dibuat untuk GPU pas-pasan: block swapping GPU↔RAM, profil memori 1–5, kuantisasi. Klaimnya: Wan 2.1 14B bisa jalan di 8 GB VRAM (480P, lambat), 1.3B di 6 GB. Install via Pinokio (satu klik) atau manual `git clone` + `python wgp.py`. Pilih Memory Profile 4 (low VRAM) untuk RTX 3050. **Ini jalur pertama yang dicoba kalau Jalur A OOM.**

### Jalur E — Cloud (kalau lokal terlalu lambat)

Sewa GPU cloud per jam (mis. RunPod) dengan VRAM 24 GB+ untuk model 14B 720P, atau cari layanan inference yang menyediakan Wan2.1. Hitung biaya per klip sebelum generate massal — 14B di cloud jauh lebih cepat daripada memaksa 14B di laptop 8 GB.

## Prompting

- Tulis prompt deskriptif dalam Bahasa Inggris (atau Mandarin untuk FLF2V).
- Ada opsi **prompt extension** (`--use_prompt_extend`) — model akan memperluas prompt pendek lo jadi deskripsi sinematik. Berguna kalau prompt lo pendek.
- Struktur yang bekerja: subjek + aksi + setting + gerakan kamera + pencahayaan, satu paragraf mengalir.

## Kapan cocok / tidak cocok

**Cocok:**
- Generate klip B-roll / establishing shot / latar bergerak untuk Shorts (5 detik, 480P, model 1.3B).
- Image-to-video: menghidupkan satu frame/ilustrasi (mis. gambar karakter jadi klip bergerak pendek).
- VACE-1.3B: edit video sederhana (inpaint/outpaint) di laptop.
- Dijadikan bahan mentah yang nanti diedit/di-composite di jalur HyperFrames/Remotion/Blender — BUKAN sebagai pengganti animasi manual shape-by-shape.

**Tidak cocok:**
- Animasi karakter presisi / lip-sync / konsistensi karakter antar shot — model video generatif tidak deterministik; karakter akan berubah-ubah tiap generate.
- Shorts yang butuh kontrol frame-per-frame (aturan frame-confirmation user tidak berlaku di sini — output AI tidak bisa di-"koreksi frame"-kan, hanya regenerate).
- Model 14B 720P di laptop ini — jangan buang waktu; pakai cloud kalau butuh kualitas itu.
- VM ini — sama sekali tidak bisa jalan.

## SOP keamanan

- Unduh bobot **hanya** dari Hugging Face resmi `Wan-AI/*` atau ModelScope resmi — jangan dari mirror tak dikenal (bobot bisa disisipi kode jahat).
- Jangan tulis secret/API key/token di file proyek mana pun; Wan2.1 lokal tidak butuh API key sama sekali.
- Model video generatif bisa dipakai untuk deepfake/misinformasi — jangan generate figur publik nyata atau konten menyesatkan.
- Tes di folder kosong dulu; bobot 1.3B ~beberapa GB, 14B puluhan GB — cek ruang disk sebelum unduh.
- Kalau pakai Gradio, jalankan di `localhost` saja; jangan `--share` ke internet tanpa sadar risikonya.
