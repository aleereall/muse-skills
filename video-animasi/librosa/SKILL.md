# librosa — Deteksi Beat untuk Animasi Sinkron Musik

> Verdict: **sedang — adopsi selektif, hanya untuk video bermusik.**
> Pre-analisis offline: hasilkan `beats.json` sekali, lalu snap
> transisi/gerakan ke grid ketukan di GSAP/Remotion. Bukan renderer,
> bukan alat real-time.

## Apa itu

librosa adalah library Python standar de-facto untuk analisis audio dan
musik (Music Information Retrieval): tempo & beat, onset, chroma, MFCC,
Mel-spectrogram, pitch-shift/time-stretch, pemisahan harmonik-perkusif
(HPSS). Bukan DAW, bukan editor video, bukan beat-detector real-time.

- **Repo resmi:** https://github.com/librosa/librosa
- **Docs:** https://librosa.org/doc/
- **Lisensi:** ISC — sangat permisif, gratis termasuk komersial.
- **Stars:** ~9.200 (cek 27 Nov 2026).
- **Butuh GPU:** tidak — CPU-only, tanpa model ML yang diunduh.
- **Butuh API key / akun:** tidak.

## Hasil tes di VM ini (27 Nov 2026) ✅

Instalasi **berhasil** di venv terpisah (bukan di `/tmp` — lihat catatan
di bawah), Python 3.12:

```bash
python3 -m venv ~/workspace/.tmp-librosa-test/venv
~/workspace/.tmp-librosa-test/venv/bin/pip install librosa
~/workspace/.tmp-librosa-test/venv/bin/python -c "import librosa; print(librosa.__version__)"
# → librosa 1.0.1
```

- Ukuran venv terinstall: **~496 MB** (NumPy + SciPy + scikit-learn +
  numba + soundfile). Jangan install di sistem global; selalu venv.
- Uji beat pada audio sintetis 8 detik (klik + bass 110 Hz tiap 0,5 dtk
  = 120 BPM): `beat_track` mengembalikan **tempo 117,45 BPM** (target
  120, error ~2%) dan **15 beat** di 0,53 / 1,04 / 1,53 / 2,04 / 2,53 /
  3,04 dtk — grid ketukan benar. Waktu proses ~6–14 detik untuk 8 detik
  audio di VM ini.
- ⚠️ Catatan jujur: uji pertama pada klik murni tanpa konten spektral
  mengembalikan tempo 0,0 dan 0 beat — sinyal terlalu artifisial.
  **Uji ulang pada musik asli sebelum percaya hasilnya.**

Venv tes sudah dihapus setelah pengujian (hemat ruang); install ulang
dengan perintah di atas bila perlu — reproducible.

## Cara install (mesin yang lebih kuat / laptop)

```bash
pip install librosa
# atau: conda install -c conda-forge librosa
```

**Catatan VM ini:**
- `/tmp` di VM ini adalah tmpfs **512 MB** (terisi 76% saat tes) —
  percobaan pertama gagal dengan `No space left on device`. **Jangan
  buat venv di `/tmp`**; pakai folder di home (`~/workspace/...`).
- RAM available saat tes ~1,3 GB — install + import jalan, tapi jangan
  jalankan bersamaan dengan render berat lain.

## Cara pakai langkah-demi-langkah

```python
import json
import librosa
import numpy as np

y, sr = librosa.load("musik.mp3")   # default mono, resample 22050 Hz
tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)
tempo = float(np.atleast_1d(tempo)[0])  # ⚠️ tempo = array 1-D, bukan float!
beat_times = librosa.frames_to_time(beat_frames, sr=sr)

with open("beats.json", "w") as f:
    json.dump({"tempo_bpm": tempo,
               "beats_s": [round(float(t), 3) for t in beat_times]}, f, indent=2)
```

Lalu di GSAP/Remotion: pakai `beats_s` sebagai pemicu transisi/gerakan
(mis. potongan scene tepat di ketukan, scale pulse di tiap beat).

Modul terkait: `librosa.beat` (tempo & beat), `librosa.onset` (deteksi
onset), `librosa.feature` (chroma, MFCC, Mel-spectrogram),
`librosa.effects` (pitch-shift/time-stretch).

## Gotcha — baca sebelum percaya angka

1. **Octave error:** tempo bisa terdeteksi setengah/2x lipat (60 vs 120
   BPM). Guard: tolak BPM 0 / tidak masuk akal; koreksi ×2/÷2 terhadap
   ekspektasi genre; bandingkan dengan `start_bpm` yang diketahui.
2. **Tempo = estimasi global** (rata-rata), bukan trace per-beat untuk
   tempo yang berubah. Gagal/melemah pada rubato (klasik), perubahan tempo
   mendadak, meter non-4/4, perkusi jarang, atau sinkopasi berat.
3. **Return-type menjebak:** `tempo` dikembalikan sebagai array NumPy
   1-D — wajib `float(tempo[0])` sebelum dipakai/dibandingkan.
4. **Butuh beberapa detik audio** — bukan real-time.
5. **Tidak ada CLI** — harus dibungkus skrip Python sendiri; tidak ada
   output JSON/EDL bawaan untuk editor.

## Lisensi + batas komersial

- ISC — bebas dipakai komersial, tanpa kewajiban atribusi (cantumkan
  saja bila memungkinkan).

## SOP keamanan

- Tes di folder kosong + venv terpisah dulu; jangan install ke Python
  sistem.
- Jangan tulis secret/key/token apa pun di file skill atau skrip.
- Jangan jalankan `beat_track` pada file audio dari sumber tak dikenal
  tanpa memeriksa file-nya dulu (cukup `ffprobe` + dengarkan).

## Kapan cocok / tidak cocok

**Cocok:**
- Pre-analisis offline untuk video bermusik dengan tempo stabil — mis.
  claude-animated-shorts 55–70 detik dengan music bed: hasilkan
  `beats.json` sekali, snap transisi ke grid ketukan.
- Analisis energi musik per detik (bukan hanya ketukan) via onset/chroma.

**Tidak cocok:**
- Shorts 10 detik VO-driven (Router = Tukang Bakso) — tidak ada music
  bed yang perlu di-sync; **skip dulu**.
- Video tanpa musik; sinkronisasi real-time/interaktif; musik dengan
  tempo berubah-ubah tanpa validasi manual.

## Alur dengan tool lain

Openverse → unduh musik → librosa → `beats.json` → Remotion/GSAP memakai
timestamp itu sebagai pemicu animasi → FFmpeg mux final.
