# LTX-Video — Text/Image-to-Video AI (Lightricks)

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU NVIDIA + CUDA (laptop user) atau layanan cloud. Jangan coba install atau generate di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).**
>
> **⚠️ REPO LEGACY: Lightricks sudah tidak mengembangkan repo ini lagi.** README resmi menyatakan *"This repository is no longer under active development"* — model penerusnya **LTX-2** (Okt 2025) dan **LTX-2.5** (11 Agu 2026) ada di repo terpisah, [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2). Repo ini tetap berguna karena model **2B distilled**-nya adalah salah satu model video AI paling ringan yang ada — dan satu-satunya di riset ini yang **benar-benar jalan di RTX 3050 8 GB**.

## Apa itu

Model video generatif DiT (Diffusion Transformer) dari Lightricks — model pertama yang menggabungkan text-to-video, image-to-video, multi-keyframe, video extension, dan video-to-video dalam satu model:

- **Text-to-Video / Image-to-Video:** teks atau satu gambar jadi klip video.
- **Multi-keyframe conditioning:** beberapa gambar kunci di frame yang lo tentukan (awal, tengah, akhir) — berguna untuk mengunci komposisi antar shot.
- **Video extension:** menyambung video yang sudah ada, maju atau mundur.
- **Video-to-video:** transformasi gaya/isi video yang sudah ada.
- **Klip panjang:** model distilled v0.9.8 bisa generate sampai **60 detik** dalam satu shot (13B), jauh di atas Wan2.1/HunyuanVideo yang ~5 detik.
- **Audio:** catatan — LTX-Video v0.9.x ini **tidak** generate audio tersinkron (fitur audio+video baru ada di LTX-2). Jangan berharap ada suara dari model ini.

- Repo resmi: https://github.com/Lightricks/LTX-Video
- Paper: arXiv 2501.00103 — "LTX-Video: Realtime Video Latent Diffusion"
- Demo online: LTX-Studio (app.ltx.studio), fal.ai, Replicate
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2024-11-20, ~11.559 stars, ~1.269 forks, 91 commit. Commit terakhir 2026-11-02 (merge patch kecil) — tapi pengembangannya sudah dinyatakan berhenti; update terakhir yang substansial adalah pengumuman LTX-2.5 (Agu 2026) yang isinya justru mengarahkan ke repo baru.

## Lisensi

**Kode: Apache License 2.0. Bobot model: lisensi terpisah — dan ini titik yang harus dicek teliti.**

- Pengumuman checkpoint v0.9.5 (5 Mar 2025) di README: *"New license for commercial use (OpenRail-M)"* — bobot v0.9.x berada di bawah **OpenRail-M**, yang mengizinkan pemakaian komersial dengan batasan Acceptable Use (dilarang konten ilegal, pornografi non-konsensual, deepfake menyesatkan, dsb.).
- **TAPI:** bagian License di README saat ini hanya menyebut *LTX-2.x Community License* (untuk LTX-2.5) dan *LTX-2 Community License* (untuk LTX-2) — v0.9.x tidak disebut lagi di sana, dan ada tautan info lisensi komersial di `ltx.io/model/license`.
- **SOP sebelum pakai komersial (mis. Shorts monetisasi): buka kartu model Hugging Face `Lightricks/LTX-Video` dan baca lisensi yang tercantum di sana saat itu juga.** Jangan mengandalkan ingatan dari skill ini — Lightricks mengubah skema lisensi antar generasi.

## Kebutuhan — BACA DULU, INI PENENTU

| Model (v0.9.8) | Keterangan | Cocok RTX 3050 8 GB? |
| --- | --- | --- |
| `ltxv-2b-0.9.8-distilled` | Paling kecil, paling cepat, kualitas sedikit di bawah 13B | ✅ **Ya — varian yang ditargetkan untuk laptop ini** |
| `ltxv-2b-0.9.6` / `ltxv-2b-0.9.6-distilled` | Generasi sebelumnya, VRAM lebih rendah dari 13B | ✅ Ya |
| `ltxv-13b-0.9.8-dev` | Kualitas tertinggi | ❌ Tidak (butuh VRAM kelas 24 GB) |
| `ltxv-13b-0.9.8-distilled` | Lebih cepat dari 13B biasa, VRAM lebih rendah | ⚠️ Berat — FP8-nya masih butuh ~10 GB+ (klaim komunitas via Wan2GP); jangan jadikan jalur utama |
| Varian FP8 (`*-fp8`) | Kuantisasi 8-bit dari 13B | ⚠️ Membantu, tapi tetap di atas 8 GB untuk pemakaian nyaman |

Bukti angka untuk 2B di 8 GB VRAM — dari README resmi sendiri (bagian Community Contribution, proyek **LTX-VideoQ8**, versi 8-bit komunitas): *"Generate 720x480x121 videos in under a minute on RTX 4060 (8GB VRAM)"* — dengan speed-up sampai 3x tanpa kehilangan akurasi (klaim proyek Q8). RTX 3050 8 GB setara kelasnya dengan RTX 4060 8 GB dari sisi VRAM (performa mentah 3050 lebih rendah — ekspektasi waktu generate lebih lama, tapi tetap dalam orde menit, bukan jam).

**Keputusan untuk laptop user (RTX 3050 8 GB, RAM 16 GB): pakai `ltxv-2b-0.9.8-distilled` (atau Q8), resolusi ~720x480–1216x704, 30 fps. Model 13B bukan untuk laptop ini.**

## Cara install & pakai (di laptop ber-GPU)

### Jalur A — ComfyUI (DIREKOMENDASIKAN README)

README bilang terus terang: *"For best results, we recommend using our ComfyUI workflow."* Script `inference.py` bawaan repo belum setara kualitas workflow ComfyUI.

1. Ikuti repo [Lightricks/ComfyUI-LTXVideo](https://github.com/Lightricks/ComfyUI-LTXVideo) untuk install node + workflow resmi.
2. Unduh checkpoint `ltxv-2b-0.9.8-distilled` (atau `ltxv-2b-0.9.6-distilled`) dari Hugging Face `Lightricks/LTX-Video`.
3. Pakai workflow resmi `ltxvideo-i2v-distilled.json` (image-to-video) atau varian T2V-nya.
4. Skill `comfyui` di koleksi sudah membahas ComfyUI; workflow LTX tinggal dimuat sebagai JSON.
5. Opsional: node komunitas **ComfyUI-LTXTricks** (RF-Inversion, RF-Edit, FlowEdit, I+V2V, STG) dan **TeaCache** (percepatan sampai 2x tanpa retraining, kualitas hampir sama).

### Jalur B — repo resmi (CLI `inference.py`)

```bash
git clone https://github.com/Lightricks/LTX-Video.git
cd LTX-Video
python -m venv env
source env/bin/activate
python -m pip install -e .[inference]   # Python 3.10.5, PyTorch >= 2.1.2, CUDA 12.2 (yang dites resmi)
```

Image-to-video (ganti `--pipeline_config` ke config 2B untuk laptop ini):

```bash
python inference.py --prompt "PROMPT" \
  --conditioning_media_paths GAMBAR.png --conditioning_start_frames 0 \
  --height 480 --width 720 --num_frames 121 --seed 42 \
  --pipeline_config configs/ltxv-2b-0.9.8-distilled.yaml
```

Memperpanjang video yang sudah ada (jumlah frame input harus kelipatan 8 + 1, mis. 9/17/25; target frame kelipatan 8):

```bash
python inference.py --prompt "PROMPT" \
  --conditioning_media_paths VIDEO.mp4 --conditioning_start_frames 0 \
  --height 480 --width 720 --num_frames 121 --seed 42 \
  --pipeline_config configs/ltxv-2b-0.9.8-distilled.yaml
```

Dipakai sebagai library Python:

```python
from ltx_video.inference import infer, InferenceConfig
infer(InferenceConfig(
    pipeline_config="configs/ltxv-2b-0.9.8-distilled.yaml",
    prompt="PROMPT", height=480, width=720,
    num_frames=121, output_path="output.mp4",
))
```

### Jalur C — Diffusers

Terintegrasi ke Hugging Face Diffusers (termasuk versi 8-bit / Q8). Cocok kalau mau dipanggil dari script sendiri — lihat docs Diffusers `LTXVideoPipeline` (`enhance_prompt=True` untuk peningkatan prompt otomatis).

### Jalur D — LTX-VideoQ8 (khusus 8 GB VRAM)

**LTX-VideoQ8** — proyek komunitas 8-bit yang tercantum di bagian Community Contribution README resmi (cari tautannya di sana) — adalah versi 8-bit yang dioptimasi untuk GPU NVIDIA Ada (RTX 40xx). Di RTX 3050 (Ampere, bukan Ada) kernel FP8-nya mungkin tidak optimal, tapi bobot Q8-nya tetap bisa dipakai lewat integrasi Diffusers. Coba dulu jalur A/C standar; Q8 adalah cadangan kalau VRAM mepet.

### Jalur E — Online (tanpa install)

LTX-Studio (app.ltx.studio), fal.ai, Replicate — untuk coba kualitas 13B tanpa install. Cocok untuk satu-dua klip; untuk produksi rutin, lokal 2B lebih murah.

## Prompting & parameter (dari Model User Guide resmi)

- **Prompt:** satu paragraf mengalir, kronologis, <200 kata. Mulai langsung dari aksi utama, lalu detail gerakan, penampilan subjek, latar, sudut/gerakan kamera, pencahayaan, dan perubahan mendadak. Tulis seperti sinematografer mendeskripsikan shot list. Literal dan presisi — jangan puitis bertele-tele.
- **Guidance scale:** 3–3,5 (rekomendasi resmi).
- **Inference steps:** 40+ untuk kualitas, 20–30 untuk kecepatan. Model distilled tidak butuh classifier-free guidance / STG.
- **Resolusi:** kelipatan 32; jumlah frame kelipatan 8 + 1 (mis. 121, 257). Paling bagus di bawah 720x1280 dan frame di bawah 257. Default baru: 1216x704 @ 30 fps.
- **Seed:** simpan seed dari hasil yang lo suka untuk mereproduksi gaya.
- **Control models (ComfyUI):** ada 3 IC-LoRA resmi — Depth, Pose, Canny — untuk kontrol presisi atas gerakan/komposisi (workflow contoh `ic-lora.json` di repo ComfyUI-LTXVideo).

## Kapan cocok / tidak cocok

**Cocok:**
- Klip B-roll / latar bergerak / establishing shot untuk Shorts — terutama karena 2B jalan di laptop ini dan bisa sampai 60 detik (distilled), lebih panjang dari Wan2.1.
- Image-to-video dari satu frame ilustrasi/karakter (tapi ingat: konsistensi karakter antar generate tidak dijamin).
- Video extension: menyambung klip yang sudah ada jadi lebih panjang.
- Bahan mentah untuk diedit/di-composite di jalur HyperFrames/Remotion/Blender.

**Tidak cocok:**
- Animasi karakter presisi / lip-sync / konsistensi karakter antar shot — sama seperti semua model video generatif: tidak deterministik, karakter berubah tiap generate.
- Butuh audio tersinkron dari model — v0.9.x tidak bisa; itu fiturnya LTX-2/2.5 (repo lain, belum diriset/dipasang).
- Kontrol frame-per-frame (aturan frame-confirmation user tidak berlaku di sini — output AI hanya bisa di-regenerate, bukan dikoreksi per frame).
- Model 13B di laptop ini — jangan buang waktu.
- VM ini — sama sekali tidak bisa jalan.

## Penerus: LTX-2 / LTX-2.5 (belum dipasang)

Kalau suatu saat butuh kualitas lebih tinggi: LTX-2 (23 Okt 2025) dan LTX-2.5 (11 Agu 2026, repo [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2)) membawa audio+video tersinkron, 4K native sampai 50 fps, multi-shot, dan LoRA. Tapi keduanya di bawah **LTX Community License** (bukan OpenRail-M) dan kebutuhan hardwarenya lebih berat — riset terpisah sebelum memasang, jangan asal clone repo baru ini.

## SOP keamanan

- Unduh bobot **hanya** dari Hugging Face resmi `Lightricks/LTX-Video` atau tautan di README — jangan dari mirror tak dikenal.
- Jangan tulis secret/API key/token di file proyek mana pun; pemakaian lokal tidak butuh API key.
- Jangan generate figur publik nyata / konten menyesatkan — OpenRail-M melarangnya dan itu tetap berlaku walau lisensi berganti nama di generasi baru.
- Tes di folder kosong dulu; cek ruang disk sebelum unduh bobot (checkpoint 2B ~beberapa GB, 13B belasan GB).
- Verifikasi ulang lisensi bobot di kartu model Hugging Face sebelum dipakai untuk video monetisasi (lihat bagian Lisensi di atas).
