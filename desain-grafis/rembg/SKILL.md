# rembg — Hapus Background Gambar via CLI (CPU)

> Status: **bisa jalan di VM ini (CPU)** — dites ringan, lihat bagian "Tes di VM".

## Apa itu

`rembg` adalah tool CLI + library Python untuk menghapus background gambar
secara otomatis. Cocok untuk foto produk, thumbnail, aset Shorts/Reels, dan
persiapan gambar sebelum diolah di Motion Canvas / editor lain.

- **Repo resmi:** https://github.com/danielgatis/rembg
- **Jalur:** CLI (`rembg`) dan library Python. Bukan skill MCP, bukan API cloud.
- **Butuh GPU:** tidak. Jalan di CPU (ONNX Runtime).
- **Butuh API key / akun:** tidak.

## ⚠️ Lisensi model — WAJIB dibaca sebelum pakai

Model **default baru** diklaim turunan **BRIA RMBG-2.0 (CC BY-NC)** — lisensi
**non-komersial**. Jangan pakai model default untuk konten komersial.

Pakai salah satu model ini (aman komersial):

| Model | Lisensi | Ukuran | Perintah |
|---|---|---|---|
| `u2netp` | MIT | ~4,6 MB | `rembg i -m u2netp foto.png foto-nobg.png` |
| `isnet-general-use` | Apache 2.0 | ~170 MB | `rembg i -m isnet-general-use foto.png foto-nobg.png` |

Aturan praktis: **selalu tulis `-m` eksplisit.** Jangan pernah mengandalkan
model default. Untuk foto produk yang hasilnya harus rapi,
`isnet-general-use` biasanya lebih bersih dari `u2netp` (yang ringan tapi
kadang kasar di tepi rambut/bulu).

## Install (mesin CPU / laptop biasa)

```bash
python3 -m venv ~/.venvs/rembg
source ~/.venvs/rembg/bin/activate
# PENTING (rembg 2.x): 'pip install rembg' saja TIDAK cukup — tanpa
# extra [cpu] tidak ada onnxruntime, tanpa [cli] tidak ada perintah CLI.
pip install "rembg[cpu,cli]"
rembg --version   # terverifikasi di VM ini: rembg, version 2.0.88
```

Model diunduh otomatis saat pertama dipakai ke `~/.rembg/models/`
(cache). `u2netp` hanya ~4,6 MB — aman untuk disk kecil.

## Pakai

```bash
# Satu file (model aman komersial!) — perhatikan urutan: -m SETELAH 'i'
rembg i -m u2netp foto.png foto-nobg.png

# Satu folder sekaligus
rembg p -m u2netp ./input ./output

# Dari Python
from rembg import remove
from PIL import Image
inp = Image.open("foto.png")
out = remove(inp, session=None)  # atau pakai new_session("u2netp")
out.save("foto-nobg.png")
```

Tips kualitas:

- Input PNG/JPG resolusi wajar (≤2000 px sisi panjang) sudah cukup; gambar
  raksasa hanya bikin lambat tanpa hasil lebih baik.
- Kalau tepi hasil kasar, coba `isnet-general-use`, atau naikkan resolusi
  input sedikit.
- Untuk batch produk: samakan pencahayaan/latar dulu supaya hasil konsisten.

## SOP keamanan

- Tes di folder kosong / salinan gambar dulu, jangan timpa file asli
  (pakai folder output terpisah).
- Jangan paste secret / API key / token apa pun ke perintah atau file.
- Model diunduh dari cache resmi `rembg` (GitHub releases) — jangan pakai
  URL model dari sumber tak dikenal.
- Matikan telemetri: `rembg` tidak mengirim data ke server; semua proses
  lokal. Jangan upload gambar sensitif ke layanan hapus-background online
  sebagai alternatif.
- Patuhi ToS dan lisensi model di atas — hasil dari model CC BY-NC
  (mis. model default) **tidak boleh** dipakai komersial.

## Batas

- Hasil bukan potongan sempurna: rambut halus, kaca, asap, dan objek
  transparan sering butuh retouch manual (Krita/GIMP).
- `u2netp` cepat tapi kasar; `isnet-general-use` lebih rapi tapi lebih berat.
