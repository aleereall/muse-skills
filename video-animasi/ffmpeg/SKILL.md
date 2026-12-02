# FFmpeg — Encoding & Delivery (Resep Baku)

> Verdict: **wajib — fondasi tahap akhir semua video.**
> Setiap workflow (HyperFrames, Remotion) bermuara ke FFmpeg: mux
> VO+SFX+musik, loudnorm, scale 1080x1920, libx264 yuv420p + faststart,
> QC ffprobe. **Sudah terinstall di VM ini (8.1.2)** — skill ini
> memformalkan resep bakunya supaya tidak ada lagi perintah ad-hoc
> yang lupa satu flag lalu gagal upload.

## Apa itu

FFmpeg adalah kumpulan library + tool command-line untuk memproses konten
multimedia (audio, video, subtitle, metadata). Tool: `ffmpeg` (konversi/
streaming), `ffprobe` (inspeksi media), `ffplay` (player minimal).
Bukan aplikasi edit video dan bukan renderer animasi — ia mengeksekusi
timing yang dihitung tool lain (WhisperX/librosa).

- **Repo resmi (mirror GitHub):** https://github.com/FFmpeg/FFmpeg
- **Upstream kanonis:** https://git.ffmpeg.org/ffmpeg.git
- **Situs resmi:** https://ffmpeg.org/
- **Lisensi:** codebase "mainly LGPL-licensed with optional components
  licensed under GPL" (README; badge GitHub menampilkan NOASSERTION —
  ikuti file LICENSE repo, bukan badge). Build Ubuntu di VM ini
  `--enable-gpl`, jadi encoder GPL seperti libx264 tersedia.
- **Butuh GPU:** tidak (encoding CPU; ada akselerasi HW opsional bila
  tersedia). **Butuh API key / akun:** tidak.

## Verifikasi di VM ini (27 Nov 2026)

```bash
ffmpeg -version   # → ffmpeg version 8.1.2
ffprobe -version  # → ffprobe version 8.1.2
ffmpeg -encoders | grep libx264   # → libx264 tersedia ✅
ffmpeg -filters | grep loudnorm   # → loudnorm tersedia ✅
```

## RESEP BAKU 1 — Shorts 9:16 (1080x1920, 30 fps)

Video bisu dari HyperFrames + VO Indonesia + SFX/musik Openverse →
MP4 siap upload. **Jangan ubah flag tanpa alasan** — tiap flag di sini
mencegah satu kegagalan upload yang umum.

```bash
ffmpeg -y \
  -i video_bisu.mp4 \
  -i vo.mp3 \
  -i sfx_musik.mp3 \
  -filter_complex "\
    [1:a]loudnorm=I=-16:TP=-1.5:LRA=11[vo]; \
    [2:a]loudnorm=I=-20:TP=-1.5:LRA=11,volume=0.5[sfx]; \
    [vo][sfx]amix=inputs=2:duration=first:dropout_transition=0[aout]" \
  -map 0:v -map "[aout]" \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease,\
       pad=1080:1920:(ow-iw)/2:(oh-ih)/2,format=yuv420p" \
  -c:v libx264 -crf 20 -preset medium \
  -pix_fmt yuv420p \
  -c:a aac -b:a 160k -ar 48000 \
  -r 30 -movflags +faststart -shortest \
  final_shorts.mp4
```

Arti tiap flag (jangan dihapus diam-diam):

| Flag | Kenapa wajib |
|---|---|
| `loudnorm=I=-16:TP=-1.5:LRA=11` | Normalisasi loudness EBU R128 — VO konsisten nyaringnya di semua video |
| `amix` | Campur VO + SFX/musik jadi satu track |
| `scale=1080:1920` + `pad` | Paksa kanvas vertikal 9:16 tanpa distorsi |
| `format=yuv420p` + `-pix_fmt yuv420p` | Kompatibilitas player — lupa ini = video tidak jalan di sebagian player |
| `-c:v libx264 -crf 20` | H.264 kualitas tinggi, ukuran wajar (CRF 18–23 aman) |
| `-movflags +faststart` | Moov atom di depan — lupa ini = Shorts buffering/lambat mulai |
| `-c:a aac -b:a 160k` | Audio standar platform |
| `-shortest` | Potong di durasi stream terpendek (video) |

Varian cepat — video sudah 1080x1920 dan audio sudah satu file:

```bash
ffmpeg -y -i video.mp4 -i audio_final.mp3 \
  -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p \
  -c:a aac -b:a 160k -movflags +faststart -shortest final.mp4
```

## RESEP BAKU 2 — Video YouTube 16:9 (1920x1080)

Sama seperti resep 1, ganti skala dan CRF sedikit lebih rendah (kualitas
lebih tinggi untuk layar besar):

```bash
ffmpeg -y -i video_bisu.mp4 -i vo.mp3 -i musik.mp3 \
  -filter_complex "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11[vo]; \
    [2:a]loudnorm=I=-22:TP=-1.5:LRA=11,volume=0.35[mus]; \
    [vo][mus]amix=inputs=2:duration=first[aout]" \
  -map 0:v -map "[aout]" \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease,\
       pad=1920:1080:(ow-iw)/2:(oh-ih)/2,format=yuv420p" \
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 \
  -r 30 -movflags +faststart -shortest \
  final_youtube.mp4
```

## RESEP TAMBAHAN (sering dipakai)

```bash
# Cek durasi / peak audio sebelum mux
ffprobe -hide_banner file.mp3
ffmpeg -i file.mp3 -af volumedetect -f null -

# Burn-in caption (SRT) — hati-hati: permanen, cek dulu tanpa burn
ffmpeg -i in.mp4 -vf "subtitles=caption.srt:force_style='Fontsize=28,PrimaryColour=&HFFFFFF&,OutlineColour=&H80000000&,BorderStyle=1,Outline=2'" \
  -c:a copy out_caption.mp4

# Ekstrak frame poster / cek visual tengah video
ffmpeg -ss 5 -i final.mp4 -frames:v 1 poster.jpg
ffmpeg -i final.mp4 -vf "select='eq(n\,150)'" -frames:v 1 frame_150.png

# Potong / gabung klip
ffmpeg -ss 00:00:02 -to 00:00:12 -i in.mp4 -c copy potong.mp4
ffmpeg -f concat -safe 0 -i daftar.txt -c copy gabung.mp4
```

## QC WAJIB — perintah ffprobe (jalankan sebelum upload)

```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt \
  -show_entries format=duration,size \
  -of default=noprint_wrappers=1 final.mp4
```

Checklist QC (semua harus ✅ sebelum upload):

- [ ] `codec_name=h264`, `width=1080 height=1920` (Shorts) atau
      `1920x1080` (YouTube)
- [ ] `pix_fmt=yuv420p`
- [ ] `r_frame_rate=30/1`
- [ ] `duration` sesuai target (mis. ~10 dtk Shorts, ~85 dtk YouTube)
- [ ] Ada stream audio (`codec_name=aac`, 48 kHz) — cek dengan
      `ffprobe -show_streams`
- [ ] `moov` di depan (faststart): `ffprobe -v trace final.mp4 2>&1 |
      grep -m1 moov` muncul sebelum data video — atau cukup pastikan
      flag `-movflags +faststart` dipakai saat encode
- [ ] Putar 5 detik pertama + terakhir, cek audio sinkron dengan gambar

## Batasan

- **GitHub BUKAN upstream.** Patch dikirim ke Forgejo code.ffmpeg.org
  atau mailing list ffmpeg-devel; GitHub PR "will be ignored". Mirror
  GitHub tidak punya Releases dan tidak menerima issue/PR.
- CLI-only, error-prone — satu flag salah bisa merusak delivery.
  Karena itu pakai resep baku di atas, bukan perintah ad-hoc.
- **Bukan alat sinkronisasi** — FFmpeg tidak tahu di mana kata/ketukan
  jatuh; ia hanya mengeksekusi timing dari WhisperX/librosa.
- **Lisensi codec:** H.264/AAC punya aspek paten/royalti di luar lisensi
  kode FFmpeg; untuk distribusi komersial skala besar, itu urusan legal
  terpisah.
- Variansi build: encoder libx264 (GPL) tidak ada di semua build —
  cek `ffmpeg -encoders | grep libx264` di mesin yang dipakai.

## SOP keamanan

- Tes resep di folder kosong / salinan file dulu; jangan overwrite file
  master (pakai `-y` hanya bila sadar, dan jangan pernah encode
  in-place ke file input yang sama).
- Jangan tulis secret/key/token apa pun di file skill atau skrip.
- Simpan perintah render final tiap proyek di `RENDER.md` di folder
  proyek itu, supaya reproducible.

## Kapan cocok / tidak cocok

**Cocok:** selalu — tahap akhir semua video kami (Shorts 10 detik
maupun YouTube 55–70+ detik).

**Tidak cocok:** sebagai pengganti HyperFrames/Remotion untuk membuat
gerakan; sebagai alat analisis audio (pakai librosa/WhisperX); sebagai
editor timeline visual.

## Alur dengan tool lain

HyperFrames/Remotion (video bisu) + VO + Openverse (SFX/musik) +
librosa/WhisperX (timing) → **FFmpeg (resep baku + QC)** → MP4 final.

## Verifikasi ulang — Fase 1 lingkungan produksi (27 Nov 2026)

Diverifikasi ulang saat penyiapan venv `~/workspace/skill-workspace/video-env/`:

```bash
ffmpeg -version   # → ffmpeg version 8.1.2 ✅ (tidak diinstall ulang)
ffprobe -version  # → ffprobe version 8.1.2 ✅
```

Bukti jalan: Manim 0.22.1 di venv yang sama berhasil me-render
`TestCircle.mp4` (480p15, 1,2 detik) memakai FFmpeg sistem ini sebagai
muxer, dan MoviePy 2.2.1 berhasil menulis MP4 tes. Tidak ada instalasi
ulang via apt — FFmpeg sistem sudah cukup dan jangan dipaksa install
ulang. Lingkungan Python produksi: venv di atas (Pillow 11.3.0,
MoviePy 2.2.1, Manim 0.22.1); jangan pakai system Python untuk produksi.
