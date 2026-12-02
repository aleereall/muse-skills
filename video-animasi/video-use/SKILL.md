# video-use — Edit Video dengan Coding Agent

## Apa itu

Skill editor video berbasis percakapan: taruh footage mentah di satu folder, ajak agen ngobrol, dapat `final.mp4`. Tanpa preset, tanpa menu. Untuk konten apa pun — talking head, montase, tutorial, travel, interview.

- Repo resmi: https://github.com/browser-use/video-use
- Situs: https://video-use.com (versi cloud masih coming soon — waitlist)
- Status repo (diverifikasi 2026-11-28): publik, dibuat 2026-04-12, ~31.689 stars, 3.666 forks, versi 0.1.0. Dari tim browser-use.

Yang dikerjakan: memotong kata pengisi (`umm`, `uh`, false start) dan jeda mati antar take; auto color grade tiap segmen; fade audio 30 ms di setiap cut supaya tidak ada bunyi "pop"; membakar subtitle sesuai gayamu (default potongan 2 kata HURUF KAPITAL); membuat overlay animasi via HyperFrames, Remotion, Manim, atau PIL — masing-masing di sub-agent paralel; **mengevaluasi sendiri hasil render di setiap batas cut** sebelum menunjukkannya ke kamu; dan menyimpan memori sesi di `project.md` supaya sesi minggu depan lanjut dari tempat terakhir.

## Lisensi

**MIT.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub dan `pyproject.toml`, 2026-11-28.)

## Kebutuhan

- **ElevenLabs API key — WAJIB dan BERBAYAR.** Transkripsi memakai ElevenLabs Scribe (satu panggilan per source, dengan timestamp per kata, diarization speaker, dan audio event seperti `(laughter)`). Tanpa key ini, video-use tidak bisa jalan sama sekali. Key disimpan di `.env` di root repo (`ELEVENLABS_API_KEY=...`) — biaya mengikuti tarif ElevenLabs per penggunaan.
- **ffmpeg (+ ffprobe) — wajib.** `yt-dlp` opsional, hanya bila mau mengunduh source dari URL.
- Python 3.10+, dependensi `requests`, `librosa`, `matplotlib`, `pillow`, `numpy` (install via `uv sync` atau `pip install -e .`). Animasi Manim opsional (`animations` extra).
- Agen dengan akses shell (Claude Code, Codex, Hermes, Openclaw, dsb.) — di Muse, skill ini dipakai sebagai panduan + script helper, bukan plugin native.
- **Tidak butuh GPU.** Render memakai ffmpeg (CPU). Yang berat justru `librosa`/`matplotlib` di mesin kecil — di VM ini (RAM ~600 MB) transkripsi dan render klip panjang bisa berat; kerjakan klip pendek dulu.
- Akses internet untuk panggilan Scribe ElevenLabs.

## Cara install & pakai

Prompt setup yang disarankan README (tempel ke agen): *"Set up https://github.com/browser-use/video-use for me. Read install.md first to install this repo, wire up ffmpeg, register the skill [...], and set up the ElevenLabs API key — ask me to paste it when you need it."*

Install manual (dari README):

```bash
# 1. Clone ke path stabil, lalu symlink ke folder skill agen
git clone https://github.com/browser-use/video-use ~/Developer/video-use
ln -sfn ~/Developer/video-use ~/.claude/skills/video-use        # Claude Code
# ln -sfn ~/Developer/video-use ~/.codex/skills/video-use       # Codex

# 2. Install dependensi
cd ~/Developer/video-use
uv sync                         # atau: pip install -e .
brew install ffmpeg             # wajib
brew install yt-dlp             # opsional

# 3. Tambah ElevenLabs API key
cp .env.example .env
# isi ELEVENLABS_API_KEY=... di .env (minta user menempelkannya, jangan ditebak)
```

Di Debian/Ubuntu, ffmpeg via `sudo apt-get install -y ffmpeg`. Di Muse, salin/link repo ke `~/workspace/custom-skills/video-use/` — tapi ingat: **helper dan SKILL.md upstream harus tetap bersebelahan** (`helpers/` dirujuk dengan nama telanjang seperti `transcribe.py`, `render.py`), jadi jangan memisahkan file skill dari folder repo-nya.

Pemakaian harian:

```bash
cd /path/to/your/videos
claude    # atau codex, hermes, dsb.
```

Lalu di sesi: *"edit these into a launch video"*. Agen menginventarisasi source, mengusulkan strategi, **menunggu OK kamu**, baru memproduksi `edit/final.mp4` di sebelah source. Semua output tinggal di `<videos_dir>/edit/` — direktori skill tetap bersih.

## Cara kerja (ini yang membuatnya hemat token)

LLM **tidak pernah menonton video**. Ia **membaca** video lewat dua lapis:

1. **Lapisan 1 — transkrip audio (selalu dimuat).** Satu panggilan ElevenLabs Scribe per source menghasilkan timestamp per kata, diarization, dan audio event. Semua take dipadatkan ke satu file `takes_packed.md` (~12 KB) — tampilan baca utama LLM:

```
## C0103  (duration: 43.0s, 8 phrases)
  [002.52-005.36] S0 Ninety percent of what a web agent does is completely wasted.
  [006.08-006.74] S0 We fixed this.
```

2. **Lapisan 2 — komposit visual (hanya saat dibutuhkan).** `timeline_view` menghasilkan PNG filmstrip + waveform + label kata untuk rentang waktu tertentu — hanya di titik keputusan (jeda ambigu, perbandingan retake, cek kewarasan cut-point).

Perbandingan README: pendekatan naif 30.000 frame × 1.500 token = 45 juta token noise; video-use: 12 KB teks + segenggam PNG.

Pipeline: `Transcribe → Pack → LLM Reasons → EDL → Render → Self-Eval` (bila ada masalah: perbaiki + render ulang, maksimal 3 kali). Self-eval menjalankan `timeline_view` pada hasil render di setiap batas cut — menangkap lompatan visual, pop audio, dan subtitle tersembunyi. Kamu baru melihat preview setelah lolos.

Prinsip desain: teks + visual on-demand; audio yang utama, visual mengikuti; tanya → konfirmasi → eksekusi → self-eval → simpan; nol asumsi soal jenis konten; 12 aturan keras di `SKILL.md` upstream soal kebenaran produksi, kebebasan artistik di luar itu. **Selalu baca `SKILL.md` upstream dan folder `helpers/`** — di situlah aturan produksi dan script edit tinggal.

## Batasan — baca dulu

- **Tanpa ElevenLabs API key, tidak jalan.** Ini bukan opsional — transkripsi adalah fondasi seluruh pipeline. Siapkan budget ElevenLabs sebelum memakai untuk proyek panjang.
- **Kualitas edit = kualitas transkrip.** Scribe memberi timestamp per kata; bila transkrip meleset (aksen kental, audio berisik, Bahasa Indonesia non-standar), cut bisa meleset. Periksa `takes_packed.md` sebelum menyetujui strategi.
- **Subtitle default 2 kata HURUF KAPITAL** — ubah gayanya secara eksplisit bila tidak mau gaya itu.
- **Animasi overlay (HyperFrames/Remotion/Manim) diinstall malas** (lazy) saat proyek benar-benar butuh — pertama kali bisa makan waktu dan dependensi tambahan; Manim dan Remotion punya kebutuhan sendiri (lihat skill masing-masing).
- **Self-eval maksimal 3x render ulang**, lalu berhenti — masalah yang tersisa harus diperbaiki manual.
- **Versi cloud "coming soon" (waitlist)** — jangan merencanakan workflow di atasnya sebelum rilis.
- **Bukan editor real-time / bukan pengganti editor NLE** untuk grading dan cutting yang presisi-frame manual. Kekuatannya adalah assembly kasar → halus dari footage talking head lewat percakapan.
- **Biaya tersembunyi:** setiap source ditranskripsi ulang bila belum ada cache-nya; jangan melempar folder footage besar tanpa memeriksa dulu apa yang sudah ditranskripsi.

## Kapan cocok / tidak cocok

**Cocok:**
- Mengubah rekaman talking head / tutorial / interview mentah menjadi video jadi — potong filler, rapikan jeda, beri subtitle dan grade.
- Proyek berulang dari footage yang sama (memori sesi di `project.md` membuat lanjutannya murah).
- Alur kerja yang sudah memakai HyperFrames/Remotion/Manim untuk overlay animasi.

**Tidak cocok:**
- Tanpa budget ElevenLabs, atau tanpa akses internet saat editing.
- Video yang cut-nya ditentukan visual murni (musik video, montase tanpa dialog) — pipeline ini audio-first.
- Edit presisi-frame manual atau color grading sinematik tingkat lanjut — itu kerja NLE.
- Mesin sangat kecil (VM ini) untuk footage panjang — mulai dari klip pendek.

## SOP keamanan

- **Jangan pernah paste ElevenLabs API key di chat.** Key hanya ditempel user ke file `.env` di root repo (atau ke Secure Vault). Jangan commit `.env` ke git.
- Minta user menempelkan key hanya saat dibutuhkan, dan jangan pernah menulis ulang key itu di file lain, log, atau laporan.
- Periksa `takes_packed.md` dan strategi edit sebelum menyetujui render — jangan biarkan agen memotong tanpa konfirmasi (prinsip Ask → confirm → execute).
- Verifikasi hasil dengan menonton `edit/final.mp4` sebelum mempublikasikan — self-eval menangkap cacat teknis, bukan selera.
