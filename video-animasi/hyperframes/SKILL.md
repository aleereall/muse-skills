# HyperFrames — HTML to Video

## Apa itu

Framework open-source HeyGen untuk mengubah **satu file HTML biasa jadi video MP4**. Slogan resmi: "Write HTML. Render video. Built for agents." / "No React required."

- Repo: https://github.com/heygen-com/hyperframes
- Docs: https://hyperframes.heygen.com/quickstart — Showcase: https://hyperframes.heygen.com/showcase — Katalog blok: https://hyperframes.heygen.com/catalog
- Lisensi: **Apache 2.0**, gratis, tanpa biaya per render, tanpa watermark untuk render lokal.
- **Stars:** ~91.754, ~8.558 fork (halaman repo GitHub, 28 Nov 2026) · dibuat 2026-03-10 (cocok dengan klaim "rilis publik Maret 2026") · CLI npm terbaru 0.9.104.
- Rilis publik Maret 2026 — proyek relatif muda, dokumentasi dan edge-case masih berkembang, sintaks/skill bisa berubah antar versi.

**Ini adalah INTI workflow video user**: semua video Shorts/penjelasan di workspace ini (Router Tukang Bakso Ep. 1/2, mesin jet turbofan, mesin AC, motion studio AZ1Z1M) memakai pola HyperFrames+GSAP: HTML + timeline GSAP yang di-seek per frame, lalu di-render jadi MP4.

## Status instalasi — KOREKSI

Sampai 27 Nov 2026, **tidak ada skill HyperFrames di koleksi** — yang ada hanya `riset.md` (bedah kritis 26 Nov 2026) di kategori video-animasi. Klaim asisten pada 27 Nov 2026 06:04 UTC bahwa "skill HyperFrames-nya sebenernya udah ada" **SALAH**: HyperFrames hanya disebut-sebut di SKILL.md skill lain (gsap, remotion, ffmpeg, dsb), tidak punya SKILL.md/skill.yaml sendiri. File ini memperbaikinya: skill ini dibangun dari `riset.md` + panduan gratis Rendi (di bawah), bukan dari produk berbayar.

## Sumber kedua: Panduan gratis Rendi

PDF "Panduan-HyperFrames-Mulaidisini.pdf" (4 halaman, Rendi — @rendileoo di X, https://drive.google.com/file/d/1N7m8iHHXc2ljsVb-tcnHQV6kLnKlypBF/view) — file tutor gratis dari Produk Motion. Diadaptasi dari panduan singkat HyperFrames oleh Arul (arul.cg). Penulisnya sendiri bilang: "Kalau lo mau ngerakit sendiri dari panduan ini, silakan."

**Yang TIDAK ada di PDF gratis itu**: file SKILL.md HyperFrames siap import — itu isi Produk Motion berbayar (Rp34.900 harga launch sampai 1 Des 2026, lalu Rp69.000, https://motionanimasi.vercel.app/, checkout Lynk.id; isi: skill 6 style, tutorial Bab 1–8, semua prompt, Bank Ide dan Hook, Thumbnail/Caption/Checklist Posting, 23 SFX CC0). Skill ini **bukan** file berbayar itu dan tidak menirunya — isinya riset kritis + workflow dari PDF gratis. Kalau user mau file jadi + tutorial lengkap, Produk Motion tetap opsi beli yang sah.

## Cara kerja — kontrak resmi

Renderer membuka halaman di headless Chrome, memindahkan tiap animasi ke waktu persis tiap frame, menangkap gambarnya, lalu FFmpeg encode + mix audio. Deterministik: input sama menghasilkan frame dan output sama.

```html
<div id="stage" data-composition-id="launch" data-start="0" data-width="1920" data-height="1080">
  <video class="clip" data-start="0" data-duration="6" data-track-index="0" src="intro.mp4" muted playsinline></video>
  <h1 id="title" class="clip" data-start="1" data-duration="4" data-track-index="1">Launch day</h1>
  <audio data-start="0" data-duration="6" data-track-index="2" data-volume="0.5" src="music.wav"></audio>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
  <script>
    const tl = gsap.timeline({ paused: true });
    tl.from("#title", { opacity: 0, y: 40, duration: 0.8 }, 1);
    window.__timelines = window.__timelines || {};
    window.__timelines.launch = tl;
  </script>
</div>
```

Atribut kunci: root `data-composition-id`, `data-width`, `data-height`, `data-duration`; tiap elemen `class="clip"`, `id`, `data-start` (detik), `data-duration`, `data-track-index`; audio/video atribut timing sama + `data-volume`.

**Aturan emas — timeline GSAP harus `paused: true` dan didaftarkan di `window.__timelines` dengan ID sama dengan `data-composition-id`.** Kalau terlewat, hasilnya frame diam tanpa gerakan. Ini penyebab klasik "video kayak slideshow" — persis yang terjadi di video AC v1 (hanya zoom + fade, diagram diam).

**Koreksi `data-enter`**: `data-enter` TIDAK ada di README resmi main saat ini. Pola itu muncul di skill komunitas lama (`<div class="sequence" data-enter="500" data-exit="2500">`, milidetik). Klaim "cukup tulis data-enter=0.5s" adalah penyederhanaan menyesatkan / bergantung versi. Pakai kontrak `data-start`/`data-duration` di atas.

Prinsip seekable: renderer tidak memutar halaman real-time. Untuk tiap frame, ia melompat ke time = frame/fps, men-seek semua animasi ke waktu itu, lalu menangkap frame. Frame lambat hanya membuat render lebih lama, tidak pernah di-skip/digandakan.

Runtime didukung via frame adapter: GSAP (default), CSS keyframes, Web Animations API, Anime.js, Lottie/dotLottie, Three.js/WebGL, TypeGPU, D3, plus peta Mapbox/MapLibre/Leaflet/Google Maps. Satu komposisi bisa campur beberapa runtime. Shader kustom: `window.addEventListener("hf-seek", (e) => draw(e.detail.time))`.

Aturan determinisme: tanpa `Date.now()`, tanpa `Math.random()` tanpa seed, tanpa requestAnimationFrame/timer yang mengabaikan timeline, tanpa fetch jaringan saat render, tanpa durasi tak berhingga, fps/width/height harus tetap. CSS animation butuh `animation-fill-mode: both` dan iterasi berhingga. Halaman tanpa timeline membuat render menunggu ~45 detik sebelum timeout (solusi: `data-no-timeline` di root). `repeat: -1` merusak capture engine; harus berhingga.

## CLI resmi (laptop / mesin dengan Chrome)

```bash
npx hyperframes init my-video   # scaffolding proyek
npx hyperframes preview         # pratinjau di browser
npx hyperframes render          # render MP4 (default 30 fps, 1920x1080)
npx hyperframes render --fps 60 # 60 fps (rentang resmi 1–240 fps, termasuk 29.97)
npx hyperframes render --resolution 4k  # 3840x2160 (square-4k / portrait-4k)
npx hyperframes doctor          # cek Node.js 22+ dan FFmpeg
```

Format lain: WebM transparan (VP9 + alpha), MOV ProRes 4444 dengan alpha, GIF, PNG sequence RGBA, HLS. HDR: `--hdr` (MP4 H.265 10-bit bila sumbernya HDR). Skala/batch: `--batch rows.json` (satu MP4 per baris data), `--docker` (output identik antar mesin), render cloud / AWS Lambda / Google Cloud Run. Katalog resmi ~450 blok/komponen via `npx hyperframes add`. 9 skills resmi (core + on-demand) via `npx skills add heygen-com/hyperframes` lalu `/hyperframes` — angka 20/21 skills di artikel/Threads sudah kedaluwarsa. Studio app (Mac/Windows/Linux, tanpa kode, paket gratis tersedia; Pro $25/bulan) sebagai alternatif tanpa CLI.

Kebutuhan: wajib **Node.js 22+ dan FFmpeg** (`npx hyperframes doctor`). Tanpa keduanya CLI lokal tidak jalan; alternatif Studio app atau cloud render (butuh akun HeyGen). Cloud render 4K ditagih 1,5x tarif 1080p.

## Jalur render di VM ini (tanpa headless Chrome)

VM ini **tidak punya headless Chrome**, jadi `npx hyperframes render` resmi TIDAK jalan di sini (sama seperti Remotion/Motion Canvas). Jalur yang terbukti jalan di VM — dipakai untuk Router Ep. 2, turbofan, dan AC v1/v2:

1. Tulis komposisi HTML + GSAP dengan kontrak di atas (timeline `paused: true`, `window.__timelines`).
2. Tangkap frame per timestamp (seek timeline ke t = frame/fps) — atau, untuk diagram statis, render frame PNG per adegan lalu animasikan elemen bergeraknya (kipas muter, titik freon mengalir, teks masuk per baris) lewat skrip Python/Pillow + MoviePy.
3. Mux dengan FFmpeg: `ffmpeg -y -i video_bisu.mp4 -i vo.mp3 -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart final.mp4`.
4. QC numerik: cek perbedaan antar frame (bukan cuma lihat) — AC v2 menang di semua adegan vs v1, terbesar di kompresor (3,7x); pastikan tidak ada frame hitam.

Lingkungan video VM: `~/workspace/skill-workspace/video-env/` — FFmpeg 8.1.2, Pillow 11.3.0, MoviePy 2.2.1, Manim 0.22.1 (semua terverifikasi jalan). RAM ~600 MB: satu renderer dalam satu waktu.

## Workflow 7 langkah Rendi (dari PDF gratis)

Urutan harian penulis panduan — ikuti supaya hasilnya gampang dikontrol:

1. **BUKA.** Chat Muse baru yang bersih, biar arah videonya jelas.
2. **TULIS.** Topik + style yang dimau, kalimat sehari-hari. Style utama: **Motion Animasi** (full motion graphics dari chat). Style lain di paket: Terang Karakter Vektor, Gelap Talking Head, 3D How-it-works, Stick Figure 3D, Style 6 (penjelasan angka/sistem 5 langkah).
3. **RASIO.** Tentukan dari awal. Konten vertikal: **9:16** (1080x1920).
4. **NASKAH.** Kunci durasi lewat jumlah kata — patokan **2,5 kata per detik**. Video 40 detik ≈ 100 kata. Jangan nulis kepanjangan lalu berharap durasinya pas sendiri.
5. **SUARA.** Narasi pakai Gemini: API key gratis dari Google AI Studio, kasih ke Muse saat diminta. Batas gratis: **10 request/hari** — matangkan naskah dulu baru generate suara. (Jangan pernah paste API key/token di chat — pakai file atau baca langsung dari file, sesuai preferensi privacy user.)
6. **RENDER.** Minta Muse render, tunggu MP4 jadi, tonton hasilnya **full**, jangan cuma awalnya.
7. **REVISI.** Revisi pakai kalimat biasa ("judulnya lebih besar", "warnanya ganti oranye", "scenenya jangan terlalu rame"). Tidak perlu bahasa teknis.

Framing penulis: HP itu remote-nya, Muse itu studionya. Semua urusan berat jalan di komputer Muse, bukan di HP.

## Aturan video user (berlaku untuk semua video)

**SEBELUM render, kirim frame per adegan untuk dicek user. Render dan animasi HANYA setelah user mengonfirmasi SEMUA frame.** Jangan langsung render tanpa konfirmasi frame. (Aturan dicatat 2026-11-27; dilanggar sekali di turbofan — frame dikirim setelah render — jangan diulang.)

## Craft rules motion graphics viral (ditambahkan 2026-11-30)

Riset lengkap: `~/workspace/skill-workspace/kategori/video-animasi/motion-graphics-claude-style/riset.md`.
Playbook siap pakai (kode + angka): `.../motion-graphics-claude-style/PLAYBOOK.md`.
Alasan: kontrak di atas sudah benar — yang membuat video "kayak slideshow"
bukan kontraknya, melainkan tidak adanya lapisan craft. Aturan di bawah ini
direstat dari file referensi resmi HyperFrames (`motion.md`, `sound.md`,
`look.md`) via vanja.io (2026-11-20), "diukur frame by frame dari film launch
resmi HyperFrames", plus tabel montagent / motion-design-craft / EffortVideo.

**Tulis LOOK dulu, sebelum satu scene pun ada** — 3 warna (ground, ink, 1
aksen) + font display + font body + ukuran, semua hex eksak. Tanpa look,
brief yang sama keluar dengan tampang yang sama terus. Font default (Inter,
Space Grotesk, Instrument Serif, Geist, JetBrains Mono) hanya kalau brand
memakainya.

**Easing per peran:** arrival `expo.out`/`power4.out` (ekor panjang); camera
move/colour flood `power2.inOut`; exit/zoom-through `power3.in`; pindah
posisi/wipe/sweep `power2.inOut`; pop overshoot ~10% `back.out(1.7)`.
`linear` HANYA untuk gerakan kontinu. Satu `power2.out` 0,5 dtk untuk semua
elemen = tanda paling jelas hasil "generated".

**Durasi (30 fps):** hit 0,07–0,13 dtk; small 0,2–0,35 dtk; standard
0,4–0,6 dtk; heavy/hero 0,7–1,0 dtk; transisi scene 0,4–0,7 dtk.
**Exit = 50–70% durasi entrance.**

**Stagger + overlap:** huruf 1 frame; kata 60–120 ms; item list 40–80 ms;
total stagger grup < 0,5 dtk. Elemen berikutnya mulai saat sebelumnya
30–50% selesai (GSAP position parameter `"-=0.35"`).

**Judul mendarat = DIAM TOTAL** — tidak ada loop napas/melayang/denyut
setelah tiba. Hold ≥1 dtk frasa pendek, ≥2 dtk hook akhir. Frame terakhir
lengkap dan diam ≥1 dtk (CTA/brand ≥1,5 dtk).

**Jam:** explainer = VO (patokan 2,5 kata/detik); motion film = beat grid.
Frame per beat = `fps × 60 / BPM`; beat ke-n = `round(n × fps × 60 / BPM)`
— hitung dari indeks, jangan akumulasi. Cut di atas beat; ganti layout di
atas bar. SFX 1 frame SETELAH gambar; hit 3–6 dB di atas bed; loudness
sosial −16 s.d. −14 LUFS, true peak ≤ −1 dBTP.

**Transisi ber-sebab:** 3–5 jenis per film, masing-masing disebabkan sesuatu
di layar. Dunia/scene berbeda jangan di-crossfade. Cut di frame tercepat
gerakan, arah + kecepatan sama di kedua sisi cut. Scene berikut mulai
menggambar sebelum scene sebelumnya selesai keluar. Objek persisten antar
scene (maskot, elemen kunci) membuat film terasa dirancang.

**Kinetic typography:** teks dipecah per kata/karakter (SplitText, butuh
GSAP 3.13+ — salinan lokal VM sudah 3.15.0, terverifikasi 30 Nov 2026) atau span per kata
untuk caption VO. Pola: masked line reveal (`mask: 'lines'`, naik dari balik
tepi terpotong), word reveal ~0,8 dtk + sedikit tilt. Lihat PLAYBOOK §5.

**Motion blur:** gerakan cepat 0,3–0,6 dtk butuh blur memuncak di frame
tercepat (6–12 px teks, 15–20 px gerakan satu frame). ✅ **Resep
terverifikasi di VM ini 30 Nov 2026** (`motion-graphics-claude-style/
test-motionblur/`, TES LULUS): animasikan `filter: blur(Npx)` via GSAP,
0 → 12 px di tengah gerakan → 0 (kotak 220 px / 800 px / 0,5 dtk:
`none` → `blur(12px)` di t=0,25 → `blur(0px)` di t=0,5; frame tengah
visibel blur, frame akhir tajam). Catatan jujur: blur-nya seragam,
bukan smear searah gerak seperti Remotion. Tanpa blur, patuhi speed
limit (langkah di frame tercepat < setengah ukuran objek; rotasi <
45°/frame; teks yang dibaca sambil bergerak ≤ 15% lebar frame/detik;
flash ≤ 3/detik).

**Self-critique sebelum kirim ke user:** render → tarik still di titik cut
+ gerakan tercepat → cek: blur di frame tercepat; arah/kecepatan sama di
kedua sisi cut; judul mendarat tidak drift/breathe; tiap cut di atas beat
atau kata VO; tidak ada font default yang menyelinap; tiap hit suara tiba
sesaat setelah gambarnya. Perbaiki yang terburuk, render ulang.

## Bisa bikin apa

Video peluncuran produk/pengumuman fitur, konten sosial dengan caption bergerak/overlay/musik, grafik hidup (chart, perbandingan angka, peta), video penjelasan dari dokumen/PDF/situs. Teks/SVG/CSS digambar ulang tajam sampai 4K; kinetic captions dan caption kata-per-kata didukung. Frame 0 dipakai sebagai thumbnail oleh pemutar sosial — kalau judul baru muncul detik ke-1, thumbnail kosong.

## Kapan TIDAK cocok

- Video generatif fotoreal / AI clip (Runway, Kling, Sora) — HyperFrames tidak menghasilkan piksel dari prompt.
- Live / real-time / streaming.
- Animasi yang tidak bisa di-seek — simulasi fisika, loop requestAnimationFrame liar, data live, animasi bergantung jam dinding.
- Editing footage panjang (podcast, vlog, film) — ini bukan NLE.
- Tim yang sudah sepenuhnya React dan butuh typed props / ekosistem Remotion / Lambda matang.
- 3D berat / GPU-intensive tanpa mesin render memadai.
- Butuh hasil identik piksel-per-piksel lintas mesin tanpa Docker.

## Keterbatasan kritis

- **"Breaks quietly"**: dokumen resmi memperingatkan HyperFrames gagal diam-diam bila aturan tidak diikuti — bukan gagal dengan pesan jelas. Timeline tidak paused/terdaftar = video diam; `repeat: -1` = capture rusak.
- Teks bukan objek yang bisa diedit pasca-render seperti layer AE — yang bisa diedit adalah source HTML, lalu render ulang.
- Audio: jangan panggil `play()` dari script — renderer yang memiliki playhead. Media remote berisiko gagal (izin/link kedaluwarsa/cross-origin); media lokal paling aman. Beberapa skill butuh Pro; fitur media AI lanjutan terikat paket berbayar.
- Font harus dideklarasikan via @font-face menunjuk file lokal atau Google Fonts, kalau tidak tampilan bisa berbeda antar mesin.
- Output lokal bisa sedikit berbeda antar sistem (GPU compositing, subpixel antialiasing, font) — reproduksibilitas eksak pakai `--docker`.
- Bukan timeline editor penuh: split/slip/slide/ripple/roll belum terekspos.
- Tidak ada simulasi fisika.

## vs Remotion (perbandingan resmi, satu eksperimen satu run — jangan digeneralisasi)

HyperFrames: HTML+CSS+JS, tanpa build step, markup deklaratif + timeline GSAP yang di-seek, materi web lama biasanya langsung bisa dipakai, Apache 2.0 tanpa batas seat, uji satu run 4 file HTML 822 baris, node_modules 0, 11 mnt 50 dtk. Remotion: React+TypeScript, bundler wajib, fungsi murni dari nomor frame, 10 file TS 1.037 baris, ~950 MB node_modules, 12 mnt 30 dtk. Yang diakui resmi lebih baik di Remotion: jauh lebih tua dan mapan — lebih banyak template, tutorial, jawaban komunitas, riwayat produksi; Remotion Lambda jauh lebih matang; tim React mendapat komponen, design system, charting library, typed validated composition inputs gratis.

## Skill terkait

GSAP (mesin animasi — pola `paused: true` + seek per frame), FFmpeg (encode/mux + QC ffprobe), Pillow, MoviePy, Manim, Remotion, Motion Canvas, Lottie, Openverse (SFX/musik CC0), librosa, WhisperX (alignment Bahasa Indonesia — model `cahya/wav2vec2-large-xlsr-indonesian` ada, akurasinya belum diuji).
