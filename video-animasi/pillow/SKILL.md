# Pillow — Manipulasi Gambar (Python)

> Status: **TERVERIFIKASI jalan di VM ini (27 Nov 2026).** Pillow 11.3.0
> di venv `~/workspace/skill-workspace/video-env/venv`, dan Pillow 10.2.0
> di system Python. Dipakai untuk membuat/mengolah aset gambar video:
> thumbnail, frame, overlay teks, resize/crop, komposit PNG ber-alpha.

## Apa itu

Pillow (PIL Fork) adalah library Python untuk membuka, memanipulasi, dan
menyimpan gambar (PNG, JPEG, WebP, GIF, dsb). Bukan editor gambar dan
bukan renderer video — ia menyiapkan aset statis yang nanti dianimasikan
oleh HyperFrames/Manim/MoviePy atau di-mux oleh FFmpeg.

- **Repo resmi:** https://github.com/python-pillow/Pillow
- **Docs:** https://pillow.readthedocs.io/
- **Lisensi:** HPND (permissive, mirip MIT/BSD).
- **Butuh GPU:** tidak. **Butuh API key / akun:** tidak.

## Instalasi (terverifikasi di VM ini)

```bash
# Venv produksi video (WAJIB pakai ini, bukan system Python)
~/workspace/skill-workspace/video-env/venv/bin/pip install pillow
# → pillow 11.3.0 (27 Nov 2026)

# System Python sudah punya Pillow 10.2.0, tapi JANGAN andalkan:
# system Python dipakai apt; venv di atas yang jadi lingkungan produksi.
```

## Verifikasi di VM ini (27 Nov 2026)

```bash
~/workspace/skill-workspace/video-env/venv/bin/python -c \
  "from PIL import Image; im=Image.new('RGB',(320,180),'red'); \
   im.save('/tmp/pillow_test.png'); print('Pillow OK', im.size)"
# → Pillow OK (320, 180), file /tmp/pillow_test.png 604 byte ✅
```

## Pakai — contoh minimal

```python
from PIL import Image, ImageDraw, ImageFont

# 1. Kanvas 1080x1920 (Shorts) + teks overlay
im = Image.new("RGB", (1080, 1920), "#0f172a")
d = ImageDraw.Draw(im)
d.text((80, 900), "Subnetting = Gang Bakso", fill="white")

# 2. Resize aset + simpan
logo = Image.open("logo.png").convert("RGBA")
logo.thumbnail((400, 400))          # jaga rasio aspek
im.paste(logo, (340, 400), logo)    # mask = alpha channel

im.save("frame.png")                # PNG lossless untuk frame
im.convert("RGB").save("thumb.jpg", quality=88)  # JPEG untuk thumbnail
```

Pola yang sering dipakai di pipeline video:

| Kebutuhan | Pillow |
|---|---|
| Frame diam dari SVG/HTML | Render dulu (browser/HyperFrames), olah lanjut di Pillow |
| Thumbnail 1080x1920 | `Image.new` + `ImageDraw.text` + `paste` logo |
| Overlay teks di frame | `ImageDraw` + font TTF (`ImageFont.truetype`) |
| Resize/crop batch aset | `thumbnail()` / `crop()` / `resize(..., Image.LANCZOS)` |
| Gabung gambar jadi grid | `Image.new` + `paste` berulang |
| Konversi format | `save("x.webp")`, `save("x.jpg", quality=...)` |

## Batasan VM (RAM available ~600 MB, tanpa GPU)

- Pillow ringan (CPU-only, RAM kecil) — **aman untuk batch ratusan gambar**,
  asal jangan buka puluhan gambar 4K sekaligus di memori; proses satu per
  satu dan `close()` tiap file.
- Font: Pillow butuh file font TTF/OTF sendiri (`ImageFont.truetype`).
  Font DejaVu bawaan sistem biasanya ada di `/usr/share/fonts/truetype/`;
  font default `ImageFont.load_default()` kecil dan jelek untuk thumbnail.
- Tidak bisa menganimasikan apa pun — untuk gerak pakai MoviePy/Manim/
  HyperFrames; Pillow hanya menyiapkan frame/aset.

## SOP keamanan

- Jangan buka gambar dari sumber tak dikenal dengan plugin Pillow yang
  mengeksekusi kode (hindari format eksotis; PNG/JPEG/WebP aman).
- Jangan tulis secret/key/token di skrip pengolahan gambar.
- Simpan aset sumber di folder proyek, hasil olahan di subfolder `assets/`
  atau `frames/` supaya reproducible.

## Kapan cocok / tidak cocok

**Cocok:** menyiapkan thumbnail, overlay teks, resize/crop/komposit aset,
frame diam untuk HyperFrames/MoviePy.

**Tidak cocok:** animasi (pakai MoviePy/Manim/HyperFrames), editing video
(pakai FFmpeg/MoviePy), render SVG (pakai browser/Resvg — Pillow tidak
membaca SVG).
