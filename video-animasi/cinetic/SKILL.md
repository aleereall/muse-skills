# cinetic — Film Launch Sinematik dari Kode, Disutradarai Agen

## Apa itu

Agent skill yang membuat coding agent menyutradarai film pendek (bukan sekadar menyusun komponen animasi). Dibangun untuk dua film yang paling sering dibuat tim produk: **launch film** dan **update video** ("v2 is out", tiga hal yang berubah). Engine default Remotion (React), alternatif HyperFrames (HTML + GSAP) — engine yang sama dengan workflow video yang sudah dipakai di workspace ini.

- Repo resmi: https://github.com/Leonxlnx/cinetic
- Docs setup: https://github.com/Leonxlnx/cinetic/blob/main/docs/setup.md — Evaluasi: `docs/evaluation.md`
- Versi saat dicek: 1.5.1 (badge release; README menyebut cinetic 1.5)
- Status repo (diverifikasi 2026-11-28): publik, dibuat 2026-09-28, ~1.410 stars, 91 forks, 1.078 commit, 10 releases. Masih muda (2 bulan) tapi sangat aktif dan terdokumentasi serius, termasuk evaluasi terukur per ronde.

Cara kerja intinya: copy dulu baru gambar. Agen menulis naskah yang dipahami orang asing dalam 5 detik (apa produknya di detik ke-3, satu hal per baris, 2–7 kata polos per baris, dicek `copy-check.py`), lalu tiap baris naskah masuk dengan animasi teksnya sendiri (23 animasi teks teruji + buku 466 device + `pick.py` menggambar dari 724 entri di 27 keluarga), dipotong mengikuti musik berlisensi, dengan quality gate yang menggagalkan motion yang patah, beku, atau gambar yang datar.

## Lisensi

**MIT** (Copyright (c) 2026 Leonxlnx). Gratis untuk komersial. Terverifikasi dari file `LICENSE`, badge README, dan halaman repo GitHub, 2026-11-28.

Tapi perhatikan lisensi komponen di sekitarnya (bukan jebakan cinetic, tapi wajib tahu):

- **Remotion** (engine default): gratis untuk individu dan perusahaan sampai 3 orang; perusahaan 4+ orang butuh company licence.
- **HyperFrames** (engine alternatif): Apache-2.0.
- **Musik:** tiap film wajib memakai track berlisensi yang ditemukan `music.mjs` dari katalog gratis yang lisensinya tidak butuh credit (Mixkit, rekaman CC0 di Wikimedia Commons, ccMixter, Openverse). Track + hasil mix-nya di-gitignore; hanya catatan lisensi, analisis, dan edit yang di-commit.
- **earshot** (sound kit, repo terpisah Leonxlnx/earshot): alat pendamping untuk desain suara — cek lisensinya sendiri sebelum dipakai komersial.

## Kebutuhan

Persyaratan resmi dari README (berat — baca sebelum mencoba):

- **macOS, Linux, atau Windows + Git Bash.** Script-nya bash 3.2+ (macOS built-in bash bisa). Dikembangkan di Linux; macOS kurang teruji; Windows via Git Bash atau WSL2 (belum teruji).
- **Node 22+** (Remotion 4).
- **ffmpeg 6+** dengan libx264, dan ffprobe.
- **Python 3.11+** dengan numpy, scipy, soundfile, pyloudnorm, opencv-python, librosa; fonttools, brotli, uharfbuzz untuk logo SVG dan font; pillow untuk gradient PNG tanpa banding. Disarankan virtual environment sendiri.
- **Headless Chromium** (Remotion mengunduh sendiri kalau diizinkan; atau set `REMOTION_BROWSER` / `CHROMIUM_PATH`).
- **earshot 0.4+** di venv sendiri, dengan `EARSHOT_PYTHON` menunjuk interpreter-nya — untuk sound kit film. Tanpa earshot atau kit yang sudah di-render, soundtrack **gagal gate** (`score.py --draft` hanya untuk cek timing, dan draft build tidak boleh di-deliver).
- **Satu track musik berlisensi per film** (lihat Lisensi di atas).
- **Lisensi Remotion** kalau tim 4+ orang (lihat Lisensi).
- **Tidak butuh GPU** — render CPU. Tapi render berat: motion blur mengalikan waktu render 3–8x; render berjalan per bagian sehingga bisa dilanjutkan kalau berhenti/crash.
- **Tidak butuh API key** untuk cinetic sendiri — tapi biaya nyatanya adalah token agen: satu launch film penuh butuh **1–2 jam dan ratusan ribu token** (evaluasi ronde 7: rata-rata 95 menit, 626 ribu token — sekitar 3x baseline tanpa cinetic). Di VM ini (RAM ~600 MB bebas, tanpa Chromium) kemungkinan besar **tidak bisa jalan penuh**; lebih realistis di laptop.

## Cara install & pakai

Cara kanonik — skills CLI (direkomendasikan):

```bash
npx skills add Leonxlnx/cinetic
# global untuk Claude Code:
npx skills add Leonxlnx/cinetic -g -a claude-code -y
# pin versi:
npx skills add Leonxlnx/cinetic#v1.5.1
```

Manual (unduh paket skill dari release):

```bash
curl -L -o cinetic.skill https://github.com/Leonxlnx/cinetic/releases/latest/download/cinetic.skill
mkdir -p ~/.claude/skills
unzip cinetic.skill -d ~/.claude/skills/
```

Atau clone lalu salin folder skill-nya:

```bash
git clone --depth 1 https://github.com/Leonxlnx/cinetic
mkdir -p ~/.claude/skills && cp -R cinetic/skills/cinetic ~/.claude/skills/
```

Setup Python (venv sendiri, jangan install global — Python Debian/Ubuntu/Homebrew modern menolak `pip install` global):

```bash
python3 -m venv ~/.venvs/cinetic
source ~/.venvs/cinetic/bin/activate
pip install numpy scipy soundfile pyloudnorm opencv-python librosa fonttools brotli uharfbuzz pillow
```

Sebelum film pertama, jalankan first test render di `docs/setup.md` untuk memverifikasi mesin.

### Memulai film

Agen men-scaffold proyek sendiri saat intake. Perintah yang dijalankannya (bisa juga dijalankan manual; `<skill>` = lokasi install skill, mis. `~/.claude/skills/cinetic`):

```bash
# launch film dari starter (ide yang jadi device-nya sendiri)
bash <skill>/scripts/new-film.sh films/acme --fps 60 --size 1920x1080

# template di atas starter
bash <skill>/scripts/new-film.sh films/acme-walk --template ui-walkthrough

# update video dengan brand kit + musik
bash <skill>/scripts/new-film.sh films/acme-2 --template update --brand ./brand \
  --music ./audio/track.mp3 --record ./audio/track.licence.json
```

Flag lain: `--type calm|bold`, `--like <clip>` (tata bahasa klip referensi), `--pace crisp`, `--engine hyperframes`, `--font <nama>`, `--link-modules <dir>`.

Template (khusus Remotion):

| Template | Durasi | Pakai saat |
|---|---|---|
| (starter, tanpa template) | 15–45 dtk | launch film yang idenya jadi device sendiri |
| `update` | 15–23 dtk | "vX is out": 2–4 perubahan, masing-masing jadi product moment |
| `ui-walkthrough` | 25–40 dtk | alur produk adalah ceritanya |
| `capability-reel` | 15–25 dtk | keluasan produk adalah ceritanya |
| `camera-teaser` | 20–25 dtk | teaser gelap & cepat, kamera yang bergerak |
| `prompt-run` | 18–20 dtk | produk bekerja dari satu permintaan lalu mengembalikan hasil |
| `social-ad` | 15 dtk | iklan feed dari foto produk sendiri |
| `type-explainer` | 20–30 dtk | ide sederhana, kata-kata yang membawa |

Contoh brief ke agen (dari README):

```text
Make a 25-second launch film with music for our database branching tool, for the announcement on X. Invent the brand.
```

```text
Branchly 2.0 is out. Make a 15-second update video with music: offline mode, a command palette and shared branches. Use our brand kit in ./brand.
```

```text
Make 9:16 and 1:1 versions of the launch film for Reels and LinkedIn.
```

Alur kerja agen (11 langkah, tiap langkah menulis file dan berakhir di gate yang benar-benar dijalankan): Brief → Direction (deck 35 arah) → Script (`copy-check.py`) → Brand & look → Music → Pictures (opsional) → Beat sheet & timeline (`pick.py`, `grid-check`) → Build → Checks (`look-audit.py`, `forensics.py`, `grammar-score.mjs`) → Sound (master −14 LUFS) → Render (motion blur, resumable) → Review (contact sheet, audit A/V, ship gate) → Deliver (`out/deliver/` + `CREDITS.md` + poster + varian sosial).

## Batasan — baca dulu

- **Sangat berat untuk VM ini.** Node 22+, ffmpeg 6+, Python 3.11+ dengan librosa/opencv, Chromium headless, earshot, plus render CPU motion blur — VM ini (RAM ~600 MB bebas, tanpa Chromium) hampir pasti tidak kuat. Jalankan di laptop; VM hanya untuk baca skill-nya.
- **Biaya token besar.** ~626 ribu token dan ~95 menit per launch film penuh (data evaluasi ronde 7). Jangan pakai untuk video pendek sederhana — HyperFrames langsung jauh lebih murah.
- **Masih muda (Sep 2026, v1.5.1).** Evaluasi jujur di README: di semua ronde cinetic memenuhi ekspektasi tertulis lebih baik dari baseline (95–100% vs 70–80%), tapi juri netral terbelah (cinetic menang 0–2 dari 4 per ronde) — juri mencatat film baseline kadang terasa lebih hangat/kaya secara visual. Versi 1.1.0 dan 1.5.0 belum punya ronde juri sendiri.
- **Aturan selera yang keras dan spesifik:** tanpa kata serif, tanpa italic, tanpa warna oranye/amber/beige, tanpa ungu, tanpa neon, tanpa emoji, tanpa confetti/code rain, tanpa "Introducing…", tanpa slogan ("X, reimagined"). Brand yang disuplai user selalu menang atas aturan ini (dicatat di `BRIEF.md` + `brand/brand.json`), tapi kalau tidak ada brand kit, film akan dipaksa ke selera house cinetic — belum tentu cocok untuk semua konten (mis. konten anak/Roblox yang butuh warna ceria).
- **Musik wajib manusia + berlisensi, tidak boleh generate.** Bagus untuk keamanan hak cipta, tapi menambah langkah pencarian track per film.
- **Template hanya untuk Remotion.** Engine HyperFrames tidak dapat template; pakai starter.
- **Tanpa earshot, tidak ada soundtrack final.** Draft build tidak boleh di-deliver.
- **Klaim evaluasi adalah self-evaluation** oleh pembuatnya (juri "blind" tapi dirancang sendiri) — perlakukan sebagai sinyal, bukan bukti independen.

## Kapan cocok / tidak cocok

**Cocok:**
- Launch film / update video produk (15–45 dtk) yang butuh rasa "premiere" dengan standar sinematik, musik, dan QA gate ketat — dan ada waktu + token untuk itu.
- Proyek di laptop (bukan VM ini) dengan Node 22 + ffmpeg + Chromium.
- Belajar craft film dari kode: direction deck, device book (466 device), dan quality gate-nya adalah referensi yang bagus bahkan tanpa menjalankan full pipeline.
- Dipadukan dengan HyperFrames sebagai engine alternatif (sudah ada di workspace ini).

**Tidak cocok:**
- Video explainer pendek/ringan (mesin AC, rupiah, hujan) — overkill; HyperFrames + GSAP langsung lebih cepat dan murah.
- Render di VM ini (RAM/Chromium tidak memadai).
- Konten yang butuh palet ceria/serif/emoji (aturan house cinetic melarangnya kecuali brand disuplai).
- Deadline mepet — satu film penuh 1–2 jam agen + render blur berjam-jam.

## SOP keamanan

- Jangan commit audio/musik ke git — track dan hasil mix wajib di-gitignore; hanya catatan lisensi (JSON) yang di-commit.
- Simpan `CREDITS.md` + deskripsi credit untuk lisensi yang memintanya; credit tidak boleh muncul di dalam gambar film.
- Jangan tulis secret/API key/token apa pun di `BRIEF.md`, `TREATMENT.md`, atau file proyek.
- Sebelum render final di proyek video workspace ini, tetap patuhi aturan frame-confirmation user: kirim frame untuk dicek dulu, render hanya setelah semua frame dikonfirmasi — cinetic punya review gate sendiri, tapi itu tidak menggantikan konfirmasi user.
