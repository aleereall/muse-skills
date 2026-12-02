# MusicGen — Tulis Suasana, Jadi BGM (Text-to-Music)

> **PANDUAN SAJA — tidak jalan di VM ini. AudioCraft butuh GPU (README: minimal 16 GB VRAM untuk model medium 1.5B; model small 300M butuh ~4 GB). VM ini tanpa GPU dan RAM tersedia hanya ~452 MB. Jalankan di laptop/PC bergpu, sewa GPU cloud, atau pakai demo Hugging Face. Jangan `pip install torch`/audiocraft di VM ini.**
>
> **BATAS LISENSI — BACA DULU: kode AudioCraft MIT, tapi MODEL WEIGHTS MusicGen berlisensi CC-BY-NC 4.0 = NON-KOMERSIAL. Musik yang dihasilkan TIDAK BOLEH dipakai untuk konten monetisasi/komersial (termasuk Shorts/YouTube yang dimonetisasi). Untuk BGM komersial, pakai Openverse (filter CC0) atau `ace-step` (skill sudah ada).**

## Apa itu

MusicGen adalah model text-to-music dari Meta FAIR (2023): tulis deskripsi suasana ("upbeat funky bassline, playful, 120 BPM"), jadilah musik instrumental. Bagian dari library **AudioCraft** (juga berisi AudioGen untuk SFX dari teks, EnCodec, MAGNeT, JASCO).

- Repo resmi: https://github.com/facebookresearch/audiocraft
- Docs: https://github.com/facebookresearch/audiocraft/blob/main/docs/MUSICGEN.md
- Demo online (tanpa install): https://huggingface.co/spaces/facebook/MusicGen
- Paper: https://arxiv.org/abs/2306.05284
- Status (diverifikasi 2026-11-27): kode MIT, weights CC-BY-NC 4.0, ~24.000 stars, commit terakhir Mar 2025 (repo relatif sepi sejak itu — masih usable, tapi jangan harapkan update cepat).

## Lisensi — KOREKSI PALING PENTING

- **Kode: MIT.** Bebas dipakai.
- **Model weights: CC-BY-NC 4.0 (non-komersial).** Ini yang menentukan: output musiknya **tidak boleh dipakai komersial**. Monetisasi YouTube/Shorts = komersial. Jangan klaim "MusicGen gratis jadi BGM" tanpa menyebut batas ini — klaim post X soal "gratis" menyesatkan bila dibaca sebagai bebas komersial.
- Model dilatih di 20.000 jam musik berlisensi (10K trek internal + Shutterstock + Pond5) — tapi itu tidak mengubah lisensi output menjadi komersial.

## Kebutuhan

- **GPU wajib.** README: "In order to use MusicGen locally you must have a GPU. We recommend 16GB of memory." Model small (300M) bisa jalan di GPU kecil untuk klip pendek.
- Python 3.9+, PyTorch 2.0+, FFmpeg.
- Tanpa API key (lokal) / tanpa akun (demo HF gratis, antre).

## Model (4 pre-trained)

| Model | Parameter | Kemampuan | VRAM kira-kira |
|---|---|---|---|
| `small` | 300M | text-to-music | ~4 GB |
| `medium` | 1.5B | text-to-music | ~8–16 GB |
| `melody` | 1.5B | text-to-music + ikut melodi referensi | ~8–16 GB |
| `large` | 3.3B | text-to-music, kualitas tertinggi | ~16 GB |

Trade-off terbaik kualitas/komputasi menurut README: `medium` atau `melody`. `melody` bisa mengikuti melodi yang di-hum/dimainkan sebagai referensi.

## Cara install & pakai (di mesin bergpu)

```bash
pip install -U audiocraft   # butuh torch + CUDA terinstall
```

```python
from audiocraft.models import MusicGen
from audiocraft.data.audio import audio_write

model = MusicGen.get_pretrained('melody')  # atau 'small' / 'medium' / 'large'
model.set_generation_params(duration=8)    # detik; batas native ~30 detik
wav = model.generate(['upbeat playful funk, bouncy bassline, 120 bpm'])
audio_write('bgm_ep2', wav[0].cpu(), model.sample_rate, strategy="loudness")
```

Atau demo Gradio di repo: `python demos/musicgen_app.py`.

## Batasan yang harus diketahui

- **Instrumental saja — tidak ada vokal/lirik.** Jangan minta lagu bernyanyi.
- **Durasi native maks ~30 detik** per generate. Untuk BGM 55–70 detik (claude-animated-shorts), generate beberapa segmen lalu sambung/crossfade di FFmpeg — atau loop.
- Butuh 15–60 detik waktu generate per klip 30 detik (tergantung GPU/model).
- Kualitas model `small` terasa kurang koheren — untuk BGM final pakai `medium`/`large`.
- Output 32 kHz (EnCodec tokenizer) — cukup untuk BGM Shorts, bukan kualitas studio.

## Cocok / tidak cocok untuk proyek video user

Cocok:

- Prototyping BGM / eksplorasi suasana ("coba vibe funky untuk episode bakso") di mesin bergpu atau demo HF — cepat, tanpa stok musik.
- BGM untuk konten **non-komersial / tidak dimonetisasi** (prototipe internal, demo, tugas).
- Referensi melodi (`melody`) untuk jingle pendek yang konsisten antar episode.

Tidak cocok:

- **BGM Shorts/YouTube yang dimonetisasi — DILARANG lisensi (CC-BY-NC).** Ini alasan utama jangan jadikan MusicGen jalur BGM default.
- Jalan di VM ini (tanpa GPU).
- Lagu bervokal, lagu penuh >30 detik tanpa sambung manual, musik yang butuh struktur verse-chorus presisi.
- Pengganti SFX — itu tugas AudioGen (satu repo yang sama) atau Openverse (SFX CC0).

## Alternatif BGM yang komersial-aman (sudah ada di skill kami)

- **Openverse** (`openverse` skill) — cari musik/SFX CC0, filter `license=cc0`, simpan atribusi.
- **ACE-Step** (`ace-step` skill) — generator musik lain yang sudah terinstall sebagai skill; cek lisensinya sebelum pakai komersial.
- **Tone.js** (`tone-js` skill) — synth/beat prosedural di browser, MIT, render offline ke WAV lalu mux dengan FFmpeg — cocok untuk jingle/SFX khas sendiri.

## Hubungan dengan pipeline

- BGM adalah langkah **audio pasca-render**: video MP4 jadi dari HyperFrames/Remotion → BGM (MusicGen/Openverse/Tone.js) + VO → mux dengan FFmpeg (`ffmpeg` skill).
- Jangan campur urusan lisensi: satu file BGM yang salah lisensi bisa berujung klaim monetisasi di video yang sudah publish.
