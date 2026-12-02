# SAM 2 — Segmentasi Gambar & Video (Meta)

> **PANDUAN SAJA — tidak jalan di VM ini, butuh GPU.**

## Apa itu

SAM 2 (Segment Anything Model 2) dari Meta adalah model segmentasi
yang bisa memotong objek apa pun dari gambar dan video — klik/beri
kotak pada objek, model mengembalikan mask-nya, dan bisa mengikuti
objek itu sepanjang video.

- **Repo resmi:** https://github.com/facebookresearch/sam2
- **Jalur:** library Python + checkpoint model. Bukan MCP, bukan API cloud.
- **Butuh GPU:** **ya** (CUDA). CPU sangat lambat / tidak praktis.
- **Butuh API key / akun:** tidak.
- **Lisensi:** Apache 2.0 (kode + model, cek LICENSE repo).

## Install (di mesin ber-GPU — BUKAN VM ini)

```bash
git clone https://github.com/facebookresearch/sam2.git
cd sam2
pip install -e .
# Download checkpoint dari repo (mis. sam2.1_hiera_large.pt)
# lalu pakai lewat Python API / demo notebook di repo
```

## Pakai — pola dasar

```python
from sam2.sam2_image_predictor import SAM2ImagePredictor
predictor = SAM2ImagePredictor.from_pretrained("facebook/sam2.1-hiera-large")
# set_image(...) lalu predict(point_coords=..., point_labels=...)
# atau predict(box=...) -> mask objek
```

Untuk video: pakai `SAM2VideoPredictor` — beri prompt di frame awal,
model mempropagasi mask ke seluruh frame.

Kegunaan praktis: potong subjek untuk thumbnail, rotoscoping sederhana,
persiapan aset animasi, masking sebelum hapus background (kombinasi
dengan `rembg`).

## SOP keamanan

- Tes di folder kosong dengan 1 gambar/video pendek dulu.
- Jangan paste secret / API key / token apa pun.
- Checkpoint hanya dari repo resmi / Hugging Face resmi Meta.
- Proses lokal; matikan telemetri bila ada; patuhi lisensi Apache 2.0
  dan ToS platform publikasi.

## Batas

- **Tidak jalan di VM ini** (tanpa GPU).
- Mask kadang butuh koreksi manual di tepi halus (rambut, transparan).
- Video panjang + resolusi tinggi butuh VRAM besar.
