# davinci-mcp — Agen Mengendalikan DaVinci Resolve (Gratis via File Interchange)

> **PANDUAN SAJA — butuh DaVinci Resolve (Free) terinstall di laptop user + Python 3.10+ + ffmpeg. Repo ini kecil (38 stars): belum teruji luas. Kontrol live butuh Resolve Studio $295 — jalur gratisnya memakai file interchange (FCPXML/EDL/LUT), bukan remote-control.**

## Apa itu

MCP server yang memberi AI assistant 37 tool untuk DaVinci Resolve: potong klip mengikuti beat, samakan warna dengan referensi, rapikan dialog, penuhi standar loudness, bangun timeline — lewat dua tier yang terdeteksi otomatis: **live** (mengendalikan Resolve Studio yang sedang jalan via Scripting API) atau **interchange** (menulis file yang diimpor ke Resolve Free dalam satu aksi).

- Repo resmi: https://github.com/wassermanproductions/unofficial-davinci-mcp
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-07-10, **hanya ~38 stars**, 7 forks, 27 commit, 0 release. Proyek satu orang, komunitas kecil — perlakukan sebagai alat yang menjanjikan tapi belum terbukti luas. (Upstream yang lebih besar, samuelgursky/davinci-resolve-mcp ~4.318 stars MIT, dipilih TIDAK dipakai karena kontrol live-nya butuh Studio; fork inilah yang jalurnya ramah edisi gratis.)

## Lisensi

**Apache-2.0.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub, 2026-12-01.) DaVinci Resolve Free sendiri gratis; Studio $295 sekali bayar (hanya untuk tier live).

## Kebutuhan

- Python 3.10+ + ffmpeg di PATH.
- DaVinci Resolve Free (di laptop user, belum terinstall saat skill ini ditulis) untuk memakai hasil interchange; Resolve Studio untuk tier live.
- Opsional: librosa (beat-tracking; tanpa itu ada fallback energy-envelope), `pip install "unofficial-davinci-mcp[beats]"`.

## Cara install & pakai

```bash
pip install "git+https://github.com/wassermanproductions/unofficial-davinci-mcp.git"
# atau: git clone https://github.com/wassermanproductions/unofficial-davinci-mcp.git
#        cd unofficial-davinci-mcp && pip install -e .

# Sambungkan ke agen (Claude Code):
claude mcp add davinci -- unofficial-davinci-mcp
```

**Panggil `resolve_capabilities` dulu** — ia melaporkan tier aktif, versi Resolve, ffmpeg, dan dependensi opsional.

### Tool-tool kunci (semua tool mutasi default `dry_run=true`: mengembalikan rencana dulu; jalankan ulang dengan `dry_run=false` + `confirm=true` untuk menerapkan)

| Tool | Tier | Fungsi |
|---|---|---|
| `resolve_capabilities` | keduanya | Lapor tier, versi Resolve, ffmpeg, deps |
| `get_editing_knowledge` | keduanya | Playbook editorial dengan angka (color, beat, dialog, musik, mixing) |
| `probe_media` / `scan_media_folder` | keduanya | ffprobe: durasi, fps, resolusi, codec, timecode |
| `beat_grid` | keduanya | Tempo (BPM), waktu beat, tebakan downbeat, onset strength |
| `cut_music` | keduanya | Potong lagu ke panjang target **di batas musikal**, akhiri dengan fade eksponensial atau "button" |
| `color_match` | keduanya | Samakan klip dengan still referensi (CIE Lab); bake **LUT `.cube` 33-point** + strip before/after + ΔE |
| `measure_loudness` | keduanya | EBU R128 integrated LUFS, loudness range, true-peak |
| `mix_plan` | keduanya | Normalisasi dialog + music bed + ducking; render premix lalu ukur ulang |
| `tighten_dialogue` | keduanya | Deteksi dead air; kembalikan rencana potong keep-range |
| `assemble_edit` | keduanya | Validasi rencana edit vs media; snap cut ke beat grid |
| `generate_fcpxml` / `generate_edl` / `generate_marker_csv` | keduanya | Timeline FCPXML 1.9 (impor bersih ke Resolve 19/20), EDL CM3600, marker CSV |
| `resolve_*` (project, render, import, timeline, markers, LUT, grade, render job) | live saja | Kendalikan Resolve Studio yang sedang jalan |

### Angka editorial dari playbook repo (langsung pakai)

- **Loudness:** dialog **−16 LUFS** untuk web / **−23 LUFS** broadcast; music bed **4–8 dB di bawah** dialog; ducking **−6 s/d −8 dB**, attack 0,3 dtk / release 0,5 dtk; limiter master −1 dBTP.
- **Cut mengikuti energi, bukan metronom.** Di 120 BPM satu beat = 12 frame — potong shot yang bergerak **1–2 frame lebih awal** supaya gerakan jatuh di beat secara persepsi; tahan **8–16 shot per 8 bar** di chorus, hanya **1–3** di intro; toleransi beat-snap mengetat ke **±2 frame** untuk drop.
- **Match, jangan ciptakan.** Untuk teal-and-orange: referensi frame warm-skin/cool-shadow, `method="lab_histogram"`, strength 0,5–0,65; selalu cek ulang skin terakhir; jangan bake exposure/white balance ke dalam look LUT.
- **Bukti color_match repo:** satu frame flat ditarik ke warm reference, ΔE **43,9 → 3,2**.

### Alur kerja satu perintah

- `auto_edit(music, media_dir, target_seconds, style)`: scan footage, beat-grid lagu, potong lagu, susun edit yang cut density-nya mengikuti energi lagu, ekspor FCPXML.
- `find_in_footage(query, ...)`: transkrip semua klip sekali (cache), cari kata yang diucapkan, potong jadi selects timeline.
- `generate_captions` / `youtube_chapters`: SRT/VTT yang waras (panjang baris, durasi, aturan orphan-word, timing nempel ke ucapan).
- `grade_timeline_to_reference`: color_match per shot + LUT.

## Kapan cocok / tidak cocok

**Cocok:**
- Menutup celah **rendering/compositing kurang** di tahap finishing: color match terukur (ΔE), loudness standar broadcast/web, potong mengikuti beat, rapikan dialog — semua deterministik (stdlib + numpy + ffmpeg), tanpa cloud render.
- Cocok dipakai BERSAMA color-grade-ai (LUT dari color-grade-ai bisa dipakai sebagai input `color_match`/node Resolve) dan video-shotcraft (film Remotion → finishing di Resolve).
- Jalur gratisnya jujur: semua engine kreatif jalan tanpa Studio; yang hilang hanya kontrol live.

**Tidak cocok:**
- Repo kecil (38 stars, 27 commit) — belum ada bukti pemakaian luas; uji dulu di proyek kecil sebelum mempercayakan finishing film utama.
- Butuh install DaVinci Resolve Free di laptop user (aplikasi besar, ~4 GB) — belum ada di laptop saat ini.
- Bukan pengganti editor: ia menyiapkan timeline/LUT/mix plan; keputusan kreatif tetap di tangan user/agen.

## SOP keamanan

- Semua tool mutasi default `dry_run=true` — baca rencananya dulu sebelum `confirm=true`.
- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
