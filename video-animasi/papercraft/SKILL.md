# papercraft — Pop-Up Papercraft Style (three.js / Canvas 2D)

> **PANDUAN SAJA — tidak jalan di VM ini untuk render. Template three.js butuh browser + WebGL/GPU, dan `capture.py` butuh Playwright + Chrome + ffmpeg. VM ini tanpa GPU, tanpa Chrome, RAM ~600 MB. Jangan coba render di VM ini; pakai laptop user. Bagian 2D (Canvas/SVG/CSS) bisa dibaca/ditulis di VM, tapi tetap butuh browser untuk melihat hasilnya.**

## Apa itu

Skill agen untuk membangun game, scene interaktif, halaman web, animasi, dan video dalam **satu gaya pop-up papercraft buatan tangan**: potongan cardstock tercetak dengan tepi potong tipis yang terlipat naik di engsel dari tanah tercetak, bayangan lembut berlapis yang warnanya diwarnai dunia, lensa macro tilt-shift yang melihat ke bawah ke dunia, gerakan engsel yang tenang, dan suara kertas yang lembut.

- Repo resmi: https://github.com/xikhar/papercraft
- Status repo (diverifikasi 2026-12-01 dari halaman GitHub): publik, dibuat 2026-11-21, ~2.181 stars, 202 forks, **hanya 4 commit**, 0 release, tidak diarsipkan. Repo **sangat baru dan berubah cepat** — SKILL.md resmi berversi 0.6.0 saat dibaca 23 Nov 2026, sudah 0.7.0 pada 28 Nov 2026 (per sulat.com). Baca ulang repo sebelum pakai.
- Commit HEAD saat diverifikasi: `30e9aaff8aa244e2237f3ea8921952dcd2e8cda8`.
- Deskripsi resmi: "Agent skill to build games, interactive scenes, web pages and animations in a handcrafted pop-up papercraft style."
- Isi skill (per README): `SKILL.md` + 16 file referensi on-demand + `assets/lib/` (plumbing) + `assets/examples/` + `assets/templates/` (popup-3d three.js, popup-2d Canvas 2D) + `assets/gallery/` (5 dunia + 16 frame arah) + `scripts/` (`capture.py`, `measure.py`, `ab_sheet.py`, `paper_textures.py`, `extract_cutouts.py`) + `tests/`. Folder skill ~6,4 MB (per sulat.com, v0.7.0).

## Lisensi

**MIT.** Gratis, boleh komersial. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

Koreksi atas klaim "semua open source/gratis": lisensinya memang MIT dan gratis — tapi **bukan tanpa biaya**: butuh laptop + browser/GPU + Playwright/Chrome untuk render, dan skill ini sangat baru (4 commit, umur ~10 hari saat diverifikasi) sehingga konten dan angkanya masih bisa berubah. Tidak ada biaya lisensi, ada biaya komputasi dan risiko versi muda.

## Kebutuhan

- Browser modern (template three.js r187 via CDN).
- Script Python: Python 3 + numpy + Pillow (`capture.py`, `measure.py`).
- Render headless: Playwright + Chrome, dan ffmpeg untuk video.
- Image generation **opsional**, hanya kalau user minta — semua bisa dibuat dengan kode, tanpa model gambar.
- Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

Install resmi (dari README):

```bash
npx skills add xikhar/papercraft
```

Atau salin `skills/papercraft/` ke folder skill agen. Berfungsi di agen apa pun yang mendukung Agent Skills (Claude Code, Codex, Cursor, Gemini CLI, OpenCode, ...).

Untuk koleksi skill Muse ini, file ini hanya panduan. Folder skill lengkap (~6,4 MB: referensi, `assets/`, `scripts/`) tinggal di repo upstream — pasang lewat perintah di atas, atau `git clone --depth 1 https://github.com/xikhar/papercraft.git` lalu salin `skills/papercraft/`.

### Contoh pemakaian (dari README resmi)

- "make our bakery landing page feel like a pop-up storybook"
- "a small three.js scene of a harbour town that folds up out of the ground"
- "a dome on Mars as a paper diorama, with a rover that pops up"
- "a 20-second paper diorama animation of a city waking up, rendered to mp4"
- "an 8-second vertical Reel of a paper lighthouse town waking up at dawn"
- "a forest shrine from this moodboard; generate a few concept frames first and let me pick one"

### Menjalankan template

```bash
# Sajikan assets lewat http, lalu buka template di browser
npx serve skills/papercraft/assets
# atau
python -m http.server -d skills/papercraft/assets 8000
# Buka /templates/popup-3d/ atau /templates/popup-2d/
# (/templates/popup-3d/structures.html = semua tipe struktur berengsel)
```

Kedua scene contoh bisa dijalani hero-nya dengan WASD / panah (`?still` untuk overview diam); harness 3D juga jalan tanpa hero (diorama/film), yang 2D butuh hero. Tambah `?size=1080x1920` (atau `?aspect=9:16`) untuk format lain.

Di proyek sendiri: salin `assets/lib/` + harness template (`harness.js` untuk 3D, `harness-2d.js` untuk 2D), tulis `scene.js` sendiri, dan arahkan `"papercraft/"` di import map halaman ke folder yang memegang `lib/`.

### Render frame & video (dari README resmi)

```bash
# Frame review headless (butuh Playwright + Chrome, ffmpeg untuk video)
python skills/papercraft/scripts/capture.py <project folder> overview "walk=x,z;x,z"
# Klip vertikal 8 detik + suara, encode MP4
python skills/papercraft/scripts/capture.py <project folder> --size reel "clip:timeline=8,30" --audio
```

`capture.py` melaporkan waktu build, print paling lambat, apakah kartu hero saling memotong, dan error halaman apa pun; ada flag `--verify-frames`, `--loop`, `--size reel|square|4k|...`.

## Model material — 12 hukum kertas (ringkasan SKILL.md resmi)

1. **Semua adalah lembar datar bertebal.** Bentuk hanya dari potong, lipat, lapis, dan slot — tidak pernah volume terpahat. Tebal kartu 1,5–3% tinggi hero. Yang tegak dan bulat (pohon, tiang, tenda) = dua bidang tercetak berslot 90°. Yang rendah (rumput, semak, batu) = kartu tunggal/lapis menghadap kamera.
2. **Matte mati.** Cahaya diffuse saja, terminator lembut (wrap ~0,3), tanpa specular/refleksi/gloss. Piksel clip di bawah ~1%.
3. **Satu key hangat rendah + bayangan lembut berwarna dunia.** Key dari samping 45–65° dari sumbu kamera, 45–55° ke atas; fill frontal ~1/4–1/3 key. Bayangan: amber hangat di tanah hangat, lilac-biru di salju, teal dalam di bawah air, navy di malam — **jangan pernah abu-abu/hitam**. Setiap potongan jelas menyentuh tanah (contact darkening).
4. **Setiap print adalah kolase kertas berlapis kecil.** 3–5 tinta dalam 3+ langkah nilai + satu ornamen, dilapis belakang-ke-depan di atas lembar dasar; tiap lapis menjatuhkan bayangan lembut + bibir pucat di tepi terangnya. Motif besar dan bisa dihitung (mahkota pohon: 15–25 daun, tiap daun ~1/7 lebarnya). Kit: `P.layer`, `P.parts`, `drawnPiece`, `P.marks`, `P.rim`.
5. **Tepi potong.** Garis coklat gelap tipis tepat di siluet (~1,5–2,5 px di layar) + highlight pucat di dalam tepi hanya di sisi yang menghadap cahaya. Jangan pernah pita pucat merata sekeliling (halo stiker). Lipatan bukan potongan: pangkal engsel tidak dapat tepi.
6. **Lensa macro melihat ke bawah.** FOV vertikal 24–32°, kamera 40–55° ke bawah, tanah tercetak mengalir melewati semua tepi frame (tanpa horizon/langit/latar). Satu pita fokus tajam di seberang scene hero (~36–45% frame tampak tajam; `measure.py` focusHeight ~0,55–0,75), blur membesar ke atas/bawah sampai radius 12–18 px di 1080p. Format lain menjaga lensa di sisi pendek frame.
7. **Palet dari brief, dengan cara kertas.** Jangan pernah pakai hex contoh/galeri apa adanya. Satu keluarga warna utama di atas tanah pucat redup; tiap potongan punya 1–2 aksen kontras; hijau kertas redup (bukan hijau video-game jenuh); krem ganti putih, tinta gelap ganti hitam.
8. **Padat, chunky, mudah dibaca.** 100–250 potongan ~20 jenis dalam frame, kelompok 4–8 potongan BERBEDA, maks ~3 prop identik. Hero adalah figure skala (3,6 unit di 3D, ~3,2 di 2D; 6–10% tinggi frame 16:9), model kertas ~10–20 kartu yang terbaca dari semua sisi — tidak ada kartu hero yang saling memotong, berdiri maupun berjalan.
9. **Yang dipijak/dimasuki DIBANGUN 3D, bukan kartu berdiri.** Dek di atas tiang, ramp, tangga bertingkat — jangan pernah balok padat untuk medan alami. Lantai/air/wilayah dicetak ke halaman.
10. **Kertas bergerak dengan berputar di lipatan.** Naik cepat dengan overshoot 8–15% + quiver 2–3 siklus, diam ~1 dtk; jatuh lebih lembut dengan satu tamparan kecil; stagger 0,05–0,1 dtk; **tidak ada scale, stretch, atau fade-in**.
11. **Suara, kalau ada: lembut, rendah, redup, jarang.** Flap berbasis noise, satu per gestur, minimal ~0,5 dtk berjarak.
12. **Dunia hidup dengan kehidupannya sendiri.** Pilih 3–5 jenis dari lingkungan + waktu: cuaca, penerbang, asap cerobong, bayangan awan, makhluk berperilaku (merumput, mematuk, kabur dari hero). Semua kertas, kecil, dan lambat.

## Tipe struktur (yang bisa diperluas)

Kartu, kartu berlapis, keluarga cross (full/half/quarter/V-fold), volume terlipat (box/prism di denah apa pun), relief bertingkat (tumpukan die-cut), cutout laminasi, built ground, halaman tercetak. Detail di `references/structures.md`.

## Plumbing yang dibundel (`assets/lib/` — impor apa adanya)

- `paperkit-2d.js` — lembar kertas, outline potong, ngon/roundedRect/cloud, layered print, drawing-to-cut, deck 2D.
- `paperkit-3d.js` — material kertas, kartu bertebal, imageCard laminasi, extrudedLayerStack, engsel, keluarga cross, lipatan box/prism, platform, bayangan lembut PCSS, lensa macro.
- `paper-motion.js` — pegas kertas latched, goyangan angin, jam tetap (fixed clock), walk field, glideSchedule, `checkContinuity` (potongan + sambungan loop).
- `paper-sound.js` — foley kertas prosedural (preset warm/crisp/soft), ekspor WAV.
- `paper-music.js` — piano felt prosedural, reverb wooden-hall, harp & bells.
- `paper-life.js` — cuaca, penerbang, asap, ledakan, bayangan awan, makhluk sadar medan.
- `lights.json` — preset cahaya per kondisi (key, fill, warna bayangan, haze).

## Alur kerja resmi

Spec → satu kartu tes → bangun dunia → loop ukur-dan-perbaiki (`measure.py` untuk metrik look, `ab_sheet.py` untuk lembar perbandingan). Galeri adalah patokan kualitas, **bukan konten untuk disalin**; referensi user mengarahkan, tidak pernah ditempel sebagai latar/kartu (kecuali karya user sendiri dan mereka mengizinkan). Jangan pernah salin karakter, logo, teks, atau komposisi pihak ketiga.

## Format

Dunia yang sama dirender di frame apa pun: film 16:9, Reel 9:16, square, 4:5, master 4K, still ultrawide, halaman HP. Lensa menjaga sisi pendek frame; frame vertikal mendekat dan menjaga subjek bersih dari caption platform; print dan blur mengikuti resolusi.

## Kapan cocok / tidak cocok

**Cocok:**
- Gaya visual baru untuk Shorts/video user: dunia pop-up kertas (desa, kota, stasiun Mars, pasar malam, terumbu) — satu gaya konsisten lintas format 16:9 dan Reel 9:16.
- Landing page / scene interaktif / game kecil bernuansa storybook buatan tangan.
- Video diorama kertas 8–20 detik, dibuat dengan kode (tanpa model gambar).

**Tidak cocok:**
- Instruksi melipat beneran, pola craft yang bisa dicetak, atau "kertas" sebagai dokumen — SKILL.md resmi secara eksplisit melarang pemakaian ini.
- Video penjelasan presisi/diagram (HyperFrames + GSAP tetap jalurnya) atau simulator mesin (teardown).
- Render di VM ini (butuh Chrome + GPU) — pakai laptop user.
- Proyek yang butuh stabilitas versi: repo baru 4 commit, versi naik 0.6.0 → 0.7.0 dalam 5 hari.

## Aturan video user (berlaku untuk semua video)

**SEBELUM render, kirim frame per adegan untuk dicek user. Render dan animasi HANYA setelah user mengonfirmasi SEMUA frame.** Jangan langsung render tanpa konfirmasi frame.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- `capture.py` butuh Playwright + Chrome — install di laptop, bukan di VM ini.
- Jangan kirim gambar referensi pihak ketiga sebagai aset; referensi hanya pengarahan, simpan di folder yang tidak ikut terkirim.

## Skill terkait

three.js, HyperFrames (jalur video 2D), GSAP, FFmpeg (encode/mux + QC), openverse (SFX/musik CC0), motion-design-skill (easing + timing), teardown (gaya 3D lain untuk explainer mesin).
