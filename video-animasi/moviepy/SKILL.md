# MoviePy — Edit Video dengan Kode Python

> Status: **TERVERIFIKASI jalan di VM ini (27 Nov 2026).** MoviePy 2.2.1
> (pip) di venv `~/workspace/skill-workspace/video-env/venv`; impor
> `moviepy.__version__` melaporkan 2.1.2 (ketidakcocokan metadata paket
> vs modul — yang dipakai pip: 2.2.1). Tes render klip warna 1 detik
> 320x180 berhasil jadi MP4 via `write_videofile`.

## Apa itu

MoviePy adalah library Python untuk mengedit video lewat kode: potong,
gabung, overlay teks/gambar, composite, efek sederhana, dan tulis MP4.
Dibangun di atas FFmpeg (via `imageio-ffmpeg`, yang ikut terinstall dan
membawa binary FFmpeg sendiri ~68 MB) + NumPy + Pillow.

- **Repo resmi:** https://github.com/Zulko/moviepy
- **Docs:** https://zulko.github.io/moviepy/
- **Lisensi:** MIT.
- **Butuh GPU:** tidak. **Butuh API key / akun:** tidak.

## Instalasi (terverifikasi di VM ini)

```bash
# Venv produksi video
~/workspace/skill-workspace/video-env/venv/bin/pip install moviepy
# → moviepy 2.2.1 + numpy 2.5.5 + imageio 2.38.2 + imageio_ffmpeg 0.8.1
#    + pillow 11.3.0 (27 Nov 2026)
```

Catatan: `imageio_ffmpeg` membawa binary FFmpeg sendiri. FFmpeg sistem
(8.1.2) tetap yang dipakai untuk resep delivery final (skill `ffmpeg`);
MoviePy cukup untuk komposisi/efek, hasil akhirnya di-QC dan di-mux
ulang dengan resep baku FFmpeg bila perlu.

## Verifikasi di VM ini (27 Nov 2026)

```bash
~/workspace/skill-workspace/video-env/venv/bin/python -c \
  "import moviepy; print('moviepy import OK', moviepy.__version__)"
# → moviepy import OK 2.1.2  (pip metadata: 2.2.1)

~/workspace/skill-workspace/video-env/venv/bin/python -c "
from moviepy import ColorClip
clip = ColorClip(size=(320,180), color=(255,0,0), duration=1)
clip.write_videofile('/tmp/moviepy_test.mp4', fps=24, codec='libx264', logger=None)
print('moviepy render OK')"
# → moviepy render OK, /tmp/moviepy_test.mp4 2.238 byte ✅
```

## Pakai — contoh minimal (API v2.x)

```python
from moviepy import VideoFileClip, TextClip, CompositeVideoClip, concatenate_videoclips

# 1. Potong + gabung klip
a = VideoFileClip("klip1.mp4").subclipped(0, 5)
b = VideoFileClip("klip2.mp4").subclipped(2, 7)
final = concatenate_videoclips([a, b])

# 2. Overlay teks di atas video
txt = TextClip(text="Subnetting = Gang Bakso", font_size=70,
               color="white", duration=5).with_position("center")
komposit = CompositeVideoClip([final, txt])

# 3. Tulis MP4 (pakai preset ringan di VM — lihat Batasan)
komposit.write_videofile("out.mp4", fps=30, codec="libx264",
                         audio_codec="aac", preset="medium")
```

API v2.x (yang terinstall) berbeda dari tutorial v1.x yang banyak
beredar: `subclipped()` bukan `subclip()`, `with_position()` bukan
`set_position()`, impor dari `moviepy` langsung (bukan
`moviepy.editor`). Kalau contoh dari internet gagal dengan
`AttributeError`, cek dulu apakah itu API v1.

## Batasan VM (RAM available ~600 MB, tanpa GPU)

- **Render berat = lambat / rawan OOM.** MoviePy menahan frame di RAM
  (NumPy). Di VM ini: aman untuk klip pendek (≤60 detik, ≤1080p) dan
  komposisi sederhana. Untuk video panjang/4K, render di laptop.
- `TextClip` butuh ImageMagick **atau** font + Pillow — di MoviePy 2.x,
  `TextClip` memakai Pillow (`method="label"` default) dan butuh file
  font TTF; tanpa font yang ditentukan ia memakai font default sistem.
  Belum dites render `TextClip` di VM ini (baru `ColorClip`).
- Jangan render sambil menjalankan Manim/Remotion bersamaan — RAM
  ~600 MB tidak cukup untuk dua renderer sekaligus.
- Audio: MoviePy membaca/menulis audio via FFmpeg; untuk normalisasi
  loudness tetap pakai resep FFmpeg (`loudnorm`), bukan MoviePy.

## SOP keamanan

- Jangan tulis secret/key/token di skrip edit video.
- Tes komposisi di klip pendek/resolusi kecil dulu sebelum render penuh.
- Simpan perintah render tiap proyek di `RENDER.md` di folder proyek.

## Kapan cocok / tidak cocok

**Cocok:** potong/gabung klip cepat, overlay teks/gambar sederhana,
komposit klip + VO, prototyping edit video lewat kode Python, video
pendek (Shorts ≤60 detik) di VM ini.

**Tidak cocok:** animasi prosedural/matematika (pakai Manim), animasi
SVG/HTML (pakai HyperFrames), render berat 4K/panjang di VM ini,
normalisasi loudness final (pakai resep FFmpeg), edit timeline visual
(pakai editor GUI di laptop).
