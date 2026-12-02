# Motion Design Skill — Prinsip Motion untuk Agen AI

> Status: **siap dipakai di VM ini** — Markdown saja, tanpa runtime, tanpa install berat.

## Apa itu

Skill dari LottieFiles yang mengajari agen berpikir seperti motion director
sebelum menulis kode animasi: timing, easing, koreografi, dan 12 prinsip
animasi Disney yang diadaptasi untuk UI. Philosophy-first,
implementation-agnostic — berlaku untuk CSS, Framer Motion/Motion, GSAP,
Lottie, Spring.

- **Repo resmi:** https://github.com/LottieFiles/motion-design-skill
- **Lisensi:** MIT (bebas komersial)
- **Dibuat:** 2026-03-12 · **Stars:** ~3.755 (27 Nov 2026) · 9 commit
- **Butuh GPU:** tidak. **Butuh API key / akun:** tidak.
- **Dependensi:** tidak ada (Markdown saja).

## Isi skill (upstream)

- `SKILL.md` — checklist 8 langkah, 4 arketipe personality, tabel
  durasi/easing, pola umum, aturan kualitas.
- `director/` — 3 pilar, 12 prinsip Disney adaptasi UI, emotion-mapping,
  koreografi, struktur narasi, adaptasi konteks.
- `patterns/` — entrance/exit, state feedback (sukses/error/loading/hover),
  ambient, multi-elemen.
- `reference/` — tabel timing/easing, panduan pemilihan properti, checklist
  kualitas, troubleshooting.

## Install

```bash
npx skills add LottieFiles/motion-design-skill
```

Di workspace ini skill sudah disalin ke
`~/workspace/custom-skills/motion-design-skill/` — tidak perlu install ulang.
Opsional, bila butuh ekspor MP4/GIF/WebM/dotLottie: sambungkan Creator MCP
(`https://creator.mcp.lottiefiles.com/mcp`) — itu layanan LottieFiles
terpisah, bukan bagian skill ini; lihat README repo.

## Cara pakai

1. Tentukan dulu personality gerak scene (tabel di bawah) SEBELUM menulis
   timeline.
2. Pakai checklist 8 langkah di SKILL.md upstream sebagai audit sebelum
   render.
3. Rescale durasi: angka di skill ini skala UI (milidetik). Untuk video,
   kalikan kira-kira 3–5x (lihat tabel konversi).

### Personality (dari skill upstream)

| Arketipe | Durasi UI | Easing / ciri |
| --- | --- | --- |
| Playful | 150–300 ms | ease-out-back, overshoot 10–20% |
| Premium | 350–600 ms | halus, tanpa overshoot |
| Corporate | 200–400 ms | netral, terkendali |
| Energetic | 100–250 ms | cepat, snappy |

### Konversi durasi UI → video (panduan, bukan rumus kaku)

| Durasi UI (skill) | Padanan video |
| --- | --- |
| tooltip 80–120 ms | micro-beat ~0,3–0,5 dtk |
| button 120–180 ms | entrance elemen kecil ~0,4–0,6 dtk |
| page transition 400–600 ms | transisi scene ~1,0–1,5 dtk |

### Aturan keras (dari skill upstream)

- Tanpa linear easing untuk gerakan spasial.
- Tanpa opacity-only untuk perubahan state penting.
- Tidak ada yang bergerak >1/3 layar tanpa keyframe.

## Pola video selevel motion graphics viral (ditambahkan 2026-11-30)

Riset lengkap: `~/workspace/skill-workspace/kategori/video-animasi/motion-graphics-claude-style/riset.md`.
Playbook siap pakai (kode + angka): `.../motion-graphics-claude-style/PLAYBOOK.md`.
Alasan: skill ini aslinya skala UI (ms). Video butuh angka skala detik dan
aturan craft yang membedakan hasil "designed" dari "generated" — itulah yang
membuat video viral buatan Claude terlihat bagus, bukan engine-nya.

**Easing per peran** (bukan satu ease untuk semua — satu `power2.out` 0,5 dtk
untuk semua elemen adalah tanda paling jelas hasil "generated"):
arrival `expo.out`/`power4.out` (ekor panjang); camera move/colour flood
`power2.inOut`; exit/zoom-through `power3.in`; pindah posisi/wipe/sweep
`power2.inOut`; pop overshoot ~10% `back.out(1.7)`. `linear` HANYA untuk
gerakan kontinu (rotasi, drift, progress). Springs: damping 1,0 tanpa pantul;
0,7–0,85 premium; 0,4–0,6 playful; < 0,3 kartun. Posisi/ukuran boleh
memantul; opacity dan warna TIDAK BOLEH.

**Durasi video (30 fps):** hit 0,07–0,13 dtk; small move 0,2–0,35 dtk;
standard 0,4–0,6 dtk; heavy/hero 0,7–1,0 dtk; transisi scene 0,4–0,7 dtk.
**Exit = 50–70% durasi entrance.** Lebih dari 1 dtk terasa lambat kecuali
reveal yang disengaja.

**Stagger + overlap:** huruf selisih 1 frame; kata 60–120 ms; item list
40–80 ms; chip/kartu besar ~0,2 dtk; total stagger satu grup < 0,5 dtk.
Elemen berikutnya mulai saat elemen sebelumnya 30–50% selesai (di GSAP:
position parameter `"-=0.35"`). Sequential penuh = robotik; semua serentak
= murahan.

**Judul mendarat = DIAM TOTAL.** Tidak ada loop napas/melayang/denyut di
atas judul yang sudah tiba; tidak ada drift atau breathe. Hold setelah
settle: ≥1 dtk frasa pendek, tambah ~0,25 dtk per kata di atas tiga kata,
≥2 dtk hook akhir. Frame terakhir video lengkap dan diam ≥1 dtk (CTA/brand
≥1,5 dtk). Frame tanpa gerakan > ~7 dtk terasa macet.

**Jam:** explainer = VO; motion film = beat grid musik. Frame per beat =
`fps × 60 / BPM`; beat ke-n = `round(n × fps × 60 / BPM)` — hitung dari
indeks, jangan akumulasi (di 128 BPM/30 fps, beat = 14,0625 frame).
Cut di atas beat; ganti layout di atas bar. SFX mendarat 1 frame SETELAH
gambar; hit SFX 3–6 dB di atas bed musik.

**Transisi ber-sebab:** 3–5 jenis per film, masing-masing disebabkan sesuatu
di layar (wipe = lompat waktu, push = langkah berikut, crossfade HANYA
pergantian topik lembut). Dunia/scene berbeda jangan di-crossfade. Cut di
frame tercepat gerakan, arah + kecepatan sama di kedua sisi cut. Scene
berikut mulai menggambar sebelum scene sebelumnya selesai keluar.

**Look dulu, sebelum scene:** tulis 3 warna (ground, ink, 1 aksen) + font +
ukuran dalam hex eksak. Font default (Inter, Space Grotesk, Instrument
Serif, Geist, JetBrains Mono) hanya kalau brand memakainya. Type 9:16:
display 7–12% short side, headline 5–7%, body 5–6,7%, label 3,5–4,5%;
tidak ada teks yang dimaksudkan dibaca di bawah 3%. Safe area 9:16:
title-safe x 54–1026, y 240–1680 (1080×1920).

**Self-critique:** render → tarik still di titik cut + gerakan tercepat →
nilai tiap shot → perbaiki yang terburuk → render ulang. "One prompt jadi"
adalah marketing — anggaran iterasi.

## Lisensi & batas komersial

MIT — bebas dipakai komersial, tanpa atribusi wajib (cantumkan lisensi bila
mendistribusikan ulang). Creator MCP opsional adalah layanan terpisah dengan
syarat sendiri.

## Kebutuhan

- GPU: tidak. API key: tidak. Akun: tidak.
- Node: hanya bila menjalankan `npx skills add`.

## SOP keamanan

- Skill ini hanya Markdown — tidak ada script yang dieksekusi, tidak ada
  secret yang dibutuhkan.
- Tes di folder kosong bila mengimpor contoh; jangan tempel secret/key/token
  apa pun ke file skill atau contoh.

## Kapan cocok / tidak cocok (proyek user)

Cocok:

- Lapisan penilai timing/easing di SEMUA jalur: HyperFrames/GSAP
  (Shorts 9:16), Remotion (YouTube 16:9), Motion Canvas.
- Menentukan personality episode "Router = Tukang Bakso"
  (Playful/Energetic), durasi entrance SVG, stagger/koreografi multi-elemen.
- Audit sebelum render: cek tiap scene lolos aturan keras (easing,
  opacity-only, jarak gerak).

Tidak cocok:

- Bukan renderer — tidak menghasilkan MP4 sendiri; selalu dipasangkan dengan
  HyperFrames/Remotion/Motion Canvas.
- Bukan pengganti storyboard/narasi/VO; prinsipnya UI-scale, jadi angka ms
  wajib dikonversi ke detik video.
- Untuk video mesin jet turbofan (16:9, 85 dtk): pakai untuk pacing transisi
  diagram & entrance label, bukan untuk fisika gerak bilah fan (itu
  keyframe/rotasi).

Prioritas: **#1 di kelompok ini** — paling murah, paling universal.
