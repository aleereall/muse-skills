# teardown — Simulator 3D Mesin yang Bisa Dibongkar

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh laptop dengan Node.js 20+, Playwright + Chromium, dan GPU (minimal integrated GPU) untuk render video. VM ini tanpa GPU, tanpa Chrome, RAM ~600 MB. Jangan coba install atau render di VM ini.**

## Apa itu

Skill Claude Code yang mengubah mesin apa pun menjadi **simulator 3D interaktif dalam satu halaman HTML offline** yang bisa dibongkar-pasang: mesin berjalan di tengah, setiap panel di sekelilingnya membaca angka nyata dari model yang sama, tombol membuka bagian yang sedang bekerja, dan kalau tidak disentuh halaman itu memandu tur sendiri. Kode yang sama merekam tur itu frame-per-frame menjadi video 60 fps dengan skor prosedural yang tersinkron.

- Repo resmi: https://github.com/elvarofficial/teardown
- Status repo (diverifikasi 2026-12-01 dari halaman GitHub): publik, dibuat 2026-10-30, ~4.508 stars, 656 forks, **hanya 2 commit**, 0 release, tidak diarsipkan. Repo **sangat baru** — isinya bisa berubah cepat; baca ulang README/SKILL.md resmi sebelum pakai.
- Commit HEAD saat diverifikasi: `a91262ac1109051e014662d42ecb0b7bc1f113b1`.
- Deskripsi resmi: "A Claude Code skill that turns any machine into a 3D simulator you can take apart."

## Lisensi

**MIT.** Gratis, boleh komersial. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

Koreksi atas klaim "semua open source/gratis": lisensinya memang MIT dan gratis — tapi **bukan tanpa biaya**: butuh laptop + Chromium + GPU, dan kit-nya dibangun di atas `whaleyxbt/claude-motion` (MIT) dengan sampel suara rekaman CC0 dari Freesound (sumber di `sfx/samples/SOURCES.md`). Gratis lisensi ≠ gratis komputasi, dan repo baru 2 commit ini belum teruji jangka panjang.

## Kebutuhan

- Node.js 20 atau lebih baru.
- `npm install && npx playwright install chromium` sekali di folder skill yang terpasang.
- Video: `ffmpeg` di PATH. Suara: Python 3 (standard library saja).
- GPU: render 3D butuh GPU; SKILL.md resmi menyuruh **tes di integrated GPU** — halaman yang 60 fps di kartu desktop bisa jatuh ke 15 fps di GPU bawaan laptop. Ada quality tier (`TIERS` di `live.js`): tanpa AO, pixel ratio lebih rendah, shadow map lebih kecil.
- Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

Install resmi (dari README):

```bash
npx skills add elvarofficial/teardown -g -a claude-code
```

Lalu sekali di folder terpasang:

```bash
cd "$SKILL_DIR" && npm install && npx playwright install chromium
```

Untuk koleksi skill Muse ini, file ini hanya panduan. Kit lengkap (`sims/`, `sfx/`, `SKILL.md` asli) tinggal di repo upstream — pasang lewat perintah di atas, atau `git clone` repo ke folder proyek dan baca `SKILL.md` aslinya di sana.

### Contoh: jalankan 3 mesin bawaan

```bash
node sims/build.mjs v8-live          # → teardown-out/dist/v8-live.html
node sims/build.mjs cessna-live
node sims/build.mjs strandbeest-live
```

Tiga contoh bawaan (masing-masing ada varian `-shared` = mesinnya, `-live` = halaman interaktif, `-film` = tur rekaman):

| Mesin | Yang menggerakkan | Yang patut ditiru |
| --- | --- | --- |
| `v8-*` | Sudut crank; firing order 1-8-4-3-6-5-7-2, model tekanan ruang bakar | Cutaway (glass/section/solid), cylinder picker, grafik live sinkron crank |
| `cessna-*` | Stroke 0..1: rak 201 mm memutar pinion 32 gigi (modul 4 mm) tepat 180° | Satu derajat kebebasan menggerakkan seluruh mekanisme |
| `strandbeest-*` | Angin; 20 kaki di satu crankshaft (Theo Jansen, 11 panjang link) | Solver linkage eksak 67 baris, jejak kaki, grafik kontak 20 kaki |

### Rekam video + suara (dari SKILL.md resmi)

```bash
node "$SKILL_DIR/sims/build.mjs" v8-film
node "$SKILL_DIR/sims/capture.mjs" v8-film --size 1600x900 --dpr 1.2 --out teardown-out/v8-silent.mp4
python "$SKILL_DIR/run_sfx.py" "$SKILL_DIR/sims/v8-shared/score.py"
ffmpeg -y -i teardown-out/v8-silent.mp4 -i teardown-out/v8-score.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart teardown-out/v8.mp4
```

Review frame dulu sebelum klaim selesai (aturan resmi): `--stills beats` (satu tile per beat timeline), baca tiap tile, zoom `--still T` untuk satu frame, lalu `sheet.mjs --video <final.mp4>` untuk memeriksa hasil encode.

## Cara mesin dibangun (struktur resmi)

Satu folder per mesin, dibagi per tugas:

| File | Tugas |
| --- | --- |
| `kin.js` / `gear.js` / `jansen.js` | Matematika. Dimensi nyata, satu input (sudut crank, stroke, angin), semua pose + readout sebagai fungsi darinya. Tanpa three.js. |
| `engine.js` / `gear.js` / `beast.js` | Geometri dari kode (lathe, tube, instanced link). `update(input)` memposenya. |
| `stage.js` | Studio, lampu, bayangan, post (GTAO, bloom). |
| `console.js` | Overlay panel/grafik/callout 1600×900, digambar ulang dari state frame. |
| `film.js` | `SCRIPT` gerakan operator + `render(t)` murni fungsi waktu. |
| `live.js` | Halaman real-time: tombol, slider, orbit; diam 25 dtk → tur otomatis kembali. |
| `score.py` | Suara di timeline film. |

Mesin di luar folder skill: buat folder dengan `main.js`, impor `import {runSim} from 'teardown-kit/runtime.js'`, bangun dengan `node "$SKILL_DIR/sims/build.mjs" ./my-machine`.

## Aturan yang menentukan berhasil/tidak (dari SKILL.md resmi)

1. **Mulai dari referensi, jangan dari imajinasi.** Foto, gambar cutaway dari manual, klip benda aslinya. Mesin hasil karangan dari satu kalimat selalu generik.
2. **Angka nyata, satu sumber.** Semua gauge, grafik, dan label membaca fungsi yang sama dengan yang mempose part — tidak boleh ada yang saling bertentangan. Cek satu dengan tangan (Cessna: 32 gigi × modul 4 mm = diameter pitch 128 mm; setengah kelilingnya = stroke 201 mm).
3. **Satu input menggerakkan segalanya.** Tidak ada keyframe tangan — film, halaman live, dan skor tidak akan meleset.
4. **Bagian yang bekerja harus terbuka.** Isolate, potong, x-ray. Kamera yang masuk ke dalam lebih berharga dari sepuluh orbit.
5. **Studio terang, satu aksen.** Latar pucat terbaca di feed; latar gelap kehilangan detik pertama. Aksen menandai hal yang sedang berubah.
6. **Pilih kamera sesuai mekanisme.** Linkage planar dilihat dari depan runtuh jadi kisi; tampilan 3/4 sepanjang tulang punggung membuat tiap kaki terbaca.
7. **Perbaiki tabrakan dengan angka.** Kalau part menembus part lain, ubah skala/posisi di blok parameter. Jangan sembunyikan dengan kamera.

### Kontrak `render(t)`

`render(t)` harus murni: tanpa `Math.random` (pakai `rng(seed)` dari `kit/util.js`), tanpa `Date`, tanpa state antar frame. Capture memanggilnya di waktu sembarang. Frame 0 adalah thumbnail — mesin harus sudah terlihat. Setiap beat masuk ke `<nama>-film/timeline.json` (detik); skor membaca file yang sama.

### Jebakan three.js yang sudah dialami contoh

- `smoothstep(a, b, x)` dengan `a > b` mengembalikan 0 di Windows (ANGLE/D3D) — tulis `1.0 - smoothstep(b, a, x)`.
- `ShadowMaterial`/decal sepersekian mm di atas lantai kalah depth test di render target post-processing — beri `polygonOffset`.
- Satu piksel NaN menghitamkan seluruh frame lewat bloom — clamp setiap basis `pow()` di shader.
- GTAO pada model terpotong (cutaway) butuh clipping plane yang sama di `gtao.normalMaterial`.

### Suara

`sfx/` mensintesis semua suara dengan Python murni (48 kHz, reproducible) dari timeline film — suara tidak bisa meleset dari gambar. Mastering otomatis: −14 LUFS, true peak ≤ −2 dBFS. Aksen, bukan narasi: gerakan kontinu tetap diam.

### Selera, dengan angka

- Easing: masuk `cubic-bezier(0.16, 1, 0.3, 1)`, keluar `cubic-bezier(0.6, 0, 0.9, 0.35)` setengah panjang masuknya. Linear hanya untuk gerakan kontinu.
- Mesin mengisi 60–70% viewport. Label tidak di bawah 34 px di kanvas 1080.
- Satu aksen, dan aksen itu berarti sesuatu: part yang sedang bekerja saat ini.
- Tidak ada yang mati total: selalu ada satu elemen yang hidup.

## Kapan cocok / tidak cocok

**Cocok:**
- Video explainer "cara kerja mesin": mesin 4-tak, jam mekanik, pompa, gearbox, landing gear, linkage berjalan — persis brief user ("mesin jet turbofan", "mesin AC") tapi dalam bentuk simulator 3D interaktif, bukan diagram 2D.
- Halaman interaktif "bongkar mesin" yang bisa dibuka pengunjung dan ditur otomatis.
- Shorts 60 fps hasil rekaman tur film + skor prosedural.

**Tidak cocok:**
- Video 2D/penjelasan non-mesin (HyperFrames + GSAP tetap jalurnya).
- Mesin tanpa referensi/dimensi nyata — hasilnya generik.
- Render di VM ini (tanpa Chrome/GPU) — pakai laptop user.
- Proyek yang butuh stabilitas API jangka panjang: repo baru 2 commit, belum ada release.

## Aturan video user (berlaku untuk semua video)

**SEBELUM render, kirim frame per adegan untuk dicek user. Render dan animasi HANYA setelah user mengonfirmasi SEMUA frame.** Jangan langsung render tanpa konfirmasi frame.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- `npx playwright install chromium` mengunduh browser (~150 MB) — jalankan di laptop, bukan di VM ini.
- Kredit saat publikasi: kit/capture/sfx berasal dari `whaleyxbt/claude-motion` (MIT); sampel rekaman CC0 dari Freesound.

## Skill terkait

claude-motion / effectcraft-motion-skills (asal kit + aturan review), three.js, HyperFrames (jalur video 2D), FFmpeg (mux + QC), openverse (SFX/musik CC0), motion-design-skill (easing + timing).
