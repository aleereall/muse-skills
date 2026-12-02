# color-grade-ai — LUT Koreksi Warna (.cube) yang Diukur, Bukan Ditebak

> **Bisa jalan di VM ini (Python + Ruby + ffmpeg, tanpa GPU, tanpa API key). Repo kecil (46 stars) dan sepi sejak Agustus 2026 — pakai metodenya, jangan jadikan dependensi yang tidak bisa diganti.**

## Apa itu

Claude Code skill untuk color correction video: tunjukkan satu frame (atau klip), ia mengukur apa yang salah dengan warnanya — memakai **classical color science, tanpa machine learning** — lalu menulis koreksinya sebagai LUT **`.cube`** yang bisa dimuat DaVinci Resolve, Adobe Premiere Pro, dan `ffmpeg -vf lut3d`. Koreksi di-fit dengan mengukur ulang tiap kandidat; pada set evaluasi 11 defect, rata-rata **81% defect terhapus** (kasus terburuk 60%).

- Repo resmi: https://github.com/isaacrowntree/color-grade-ai
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-02-04, **hanya ~46 stars**, 4 forks, update terakhir 2026-08-03 (sepi ~4 bulan). MIT.

## Lisensi

**MIT.** Gratis untuk komersial. (Terverifikasi dari ulasan + halaman repo, 2026-12-01.)

## Kebutuhan

- Ruby 2.7+ (untuk generate LUT) dan Python 3 + Pillow, NumPy, PyYAML (untuk analisis frame).
- ffmpeg (ekstrak frame + sampling klip).
- Tanpa GPU, tanpa API key.

## Cara install & pakai

```bash
git clone https://github.com/isaacrowntree/color-grade-ai.git
cd color-grade-ai

# Analisis satu frame → rekomendasi koreksi + LUT:
python3 auto_grade.py <frame.png> [--emit fix.cube] [--transfer log|display]

# Generate LUT koreksi dari preset (definisi di presets.yml):
ruby generate_lut.rb <type> <output_path> [--strength=0.0-1.0]
ruby generate_chain_lut.rb studio_balanced.cube <preset@strength> ...

# Preview interaktif di browser (preview.html, Preact + HTM):
# LUT di-generate live dari presets.json pada strength yang diminta — yang dilihat = yang diekspor.
```

`auto_grade.py` menganalisis frame Rec.709 dan merekomendasikan nilai koreksi per node. `generate_lut.rb` membakar rantai preset menjadi satu `.cube` (grid 33) yang dimuat sebagai satu LUT di editor mana pun. 27 LUT siap pakai sudah di-commit di `correction_luts/` untuk yang tidak mau menjalankan tool.

### LUT koreksi yang tersedia (contoh)

| Tipe | Yang diperbaiki |
|---|---|
| `night_warm_fix` | Scene hangat/merah underexposed: lift ~1 stop + geser hue kulit + black crush |
| `night_purple_fix` | Cahaya panggung ungu/magenta: rebalance RGB + lift + desaturasi + skin fix |
| `yellow_fix` | Cast kuning/amber dari lampu panggung (H=10–60, desaturasi 55%) |
| `red_skin_fix` | Kulit merah/merona dari lampu hangat: geser hue merah → peach, hanya target kulit |

### Blok pembangun node chain (di `presets.yml`)

`exposure`, `highlight_protect`, `black_crush`, `hue_desat`, `skin_correction`, `shadow_sat_boost`, `skin_highlight`, `skin_rolloff`, `global_highlight_desat`, `rgb_rebalance`, `global_sat`. Preset baru ditambah dengan mengedit YAML — tanpa ubah kode Ruby.

## Kapan cocok / tidak cocok

**Cocok:**
- Menutup celah **rendering/compositing kurang** di sisi warna: render Blender Eevee yang terlihat "flat"/cast warna aneh bisa dikoreksi terukur (bukan geser slider asal-asalan) — ukur frame → fit LUT → terapkan via `ffmpeg -vf lut3d` atau node Resolve.
- Dipakai bersama **davinci-mcp**: LUT `.cube` dari sini bisa dipakai sebagai node/look di Resolve, dan `color_match` davinci-mcp bisa memvalidasi hasil akhirnya (ΔE).
- Semua asumsi repo: **display-referred Rec.709, dipakai SETELAH conversion LUT kamera**. `auto_grade.py` menyatakan dulu apakah footage log atau display sebelum menyentuh exposure.

**Tidak cocok:**
- Footage log (S-Log, dsb.) harus dikonversi ke Rec.709 dulu dengan conversion LUT kamera (tidak termasuk di repo).
- Repo kecil dan sepi sejak Agustus 2026 — tidak ada yang bisa ditanya kalau ada bug; dan jangan jadikan satu-satunya alat grading. Alternatif yang lebih besar: skill `scenario-video-color-grade` (Scenario, MIT, 21 look + LUT `.cube` via ffmpeg) — tapi butuh Scenario MCP.
- Bukan creative look generator utama: ini alat **koreksi** (memperbaiki yang salah), bukan alat menciptakan look sinematik dari nol.

## SOP keamanan

- Tes di folder/proyek kosong dulu; uji LUT pada satu frame sebelum diterapkan ke seluruh film.
- Periksa hasil di mata sendiri: angka 81% adalah rata-rata evaluasi repo, bukan jaminan untuk footage user.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
