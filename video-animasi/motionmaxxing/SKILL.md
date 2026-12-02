# motionmaxxing — Audit Kualitas Film Motion: dari "Mid" ke "Maxxed"

> **PANDUAN + SCRIPT AUDIT — render butuh Chrome + ffmpeg, jadi jalan di laptop user, bukan di VM ini (tanpa Chrome). Script gate (`look.py`, `lint.mjs`) jalan di mana saja ada Node/Python + ffmpeg.**

## Apa itu

Agent skill yang mengubah video motion "AI slop" (tampilannya seperti slide deck yang bergerak) menjadi film yang terlihat dibuat motion designer — dengan cara yang **terukur**, bukan opini. Metodenya berangkat dari pengukuran: 53 momen profesional di-decode frame-by-frame oleh 6 agen analis (direview manusia) menjadi ~150 aturan WHEN/DO/BECAUSE, plus autopsi 25 pola default yang bikin video AI terlihat murahan.

- Repo resmi: https://github.com/Tejashmakwana/motionmaxxing
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-06, ~1.944 stars, 195 forks, **hanya 2 commit — early release**. Isinya substansial (docs, library, references, runtime, scripts, studies, taste, templates), tapi riwayat commit-nya tipis: perlakukan sebagai rilis awal yang masih berkembang.

## Lisensi

**Apache-2.0.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Kebutuhan

- Node 22+ + Chrome/ffmpeg untuk render (jalur HTML seperti HyperFrames).
- Gate otomatis: `look.py` (cek frame) + `lint.mjs` (cek page chrome).
- Voice/musik opsional butuh ElevenLabs key — film tanpa suara tetap bisa dibuat.
- Tidak butuh GPU, tidak butuh API key untuk inti skill.

## Cara install & pakai

```bash
# Ikuti install.sh / SKILL.md di repo. Intinya: salin folder skill ke agen,
# lalu minta: "Motionmaxx this film" / "Buat launch film dengan motionmaxxing".
```

Protokol 10 langkah (dari README resmi): kenali brand → satu ide benar + PAGE (problem, audience, goal, emotion) → cari ide → dunia + waktu + STORYBOARD.md → (opsional) naskah + voice → kerjakan beat tersulit dulu → lihat jujur (render, look.py, lint.mjs) → perbaiki sampai gate lolos → sound to picture → deliver (`final.mp4`, `index.html`, `NOTE.md`).

### Angka-angka yang bisa langsung dipakai (hasil ukur repo, bukan opini)

| Temuan | Angka |
|---|---|
| Gerakan median | **10 frame (0,33 dtk)**; entry 11–12 f, opacity 6 f, blur 7–8 f |
| Landing vs leaving | Landing **deselerasi** (ease out 58%); leaving **akselerasi** (ease in 37%) |
| Overshoot | **Di bawah 9%** gerakan, dan lambat (lean pelan melewati target, bukan spring cepat) |
| Kedatangan | Deselerasi **dari oversize** (logo masuk dari ~3,5x). **Tidak ada yang tumbuh dari nol** |
| Fade | Pro memakai **3.392 transform entry vs 584 opacity fade** — elemen datang dengan bergerak, bukan memudar |
| Cut | Pro **cut on motion** (96% momen pakai hard cut, ~20 per momen), bukan cut saat diam |
| Dead frame | Di momen pro 3–7 dtk, ada gerakan di **~99% frame** (median still run: 1 frame) |
| Ending | End hold 0,6–1,4 dtk; ending biasanya mengecil |

### Gate "Mog check" (gate gagal = perbaiki, bukan diperdebatkan)

| Gate | Syarat lolos |
|---|---|
| G0 render exists | Bisa di-decode, tidak blank, gambar bergerak, durasi sesuai rencana |
| G1 proof readable | Teks UI ≥ 0,04 H; fragmen ≥ 0,55 W atau di-crop frame; terang, di dalam dunia |
| G2 no empty frame | Tidak ada >3 frame datar berurutan (`look.py`) |
| G3 end card short | End hold ≤ 1,4 dtk; shot terakhir ≤ 25% film |
| G4 one hero per frame | Dua panel hanya jika satu luasnya 2x yang lain, atau kamera bergerak di antaranya |
| G5 no page chrome | Tanpa label pojok, counter, timecode, header/footer bar, kicker di atas headline, blok headline kiri + device kanan (`lint.mjs`) |

### Tanda-tanda "slop" yang paling keras (autopsi repo)

Page chrome (label pojok, counter "02 / SPEAK", timecode, progress bar) adalah sinyal #1. Lalu: layout deck (headline kiri + card kanan yang ditahan), headline diketik huruf per huruf dengan caret, kartu UI vibe-coded (rounded card + status dot + "label . value"), flat swatch (tiap scene warna datar berbeda), dead frame, dan fade di mana-mana.

## Kapan cocok / tidak cocok

**Cocok:**
- Ini skill **paling langsung menutup keluhan "hasil animasi kurang memuaskan / motion kaku"**: aturannya terukur (durasi gerakan, easing, cut on motion, tanpa dead frame) dan ada gate otomatis yang memaksa perbaikan.
- Launch film, product promo, brand sting, kinetic type — format yang memang target skill ini.
- Dipakai sebagai **auditor** untuk film yang sudah jadi: render → jalankan gate → perbaiki yang gagal, tanpa harus mengikuti seluruh protokol 10 langkah.

**Tidak cocok:**
- Animasi karakter 3D / Roblox / cerita berdialog — skill ini untuk motion graphics launch/promo, bukan character acting.
- Jangan jadikan satu-satunya penilai: dua gate (G1, G4) "by eye" — tetap butuh mata manusia di contact sheet.
- Early release: ekspektasikan perubahan besar di versi berikut; jangan jadikan fondasi yang tidak bisa diganti.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret yang terlibat kecuali ElevenLabs key opsional — **jangan tulis key apa pun di file proyek**.
- Angka-angka di atas adalah hasil ukur repo terhadap 53 momen pro — pakai sebagai target awal, bukan hukum alam; genre (mis. Shorts cerita anak) boleh menyimpang dengan alasan yang dicatat di NOTE.md.
