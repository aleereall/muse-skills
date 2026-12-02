# Lottie — Player Animasi Vektor (After Effects → JSON → Web)

> Verdict: **rendah / opsional** — pelengkap, bukan mesin video.
> Lottie adalah **player runtime**, bukan encoder MP4. Ia tidak menggantikan
> HyperFrames/Remotion untuk output Shorts. Satu-satunya nilai nyata di
> proyek kami: embed 1–2 animasi Lottie JSON sebagai elemen di dalam scene
> HTML/GSAP, lalu HyperFrames me-render keseluruhan halaman ke MP4.

## Apa itu

Lottie (Airbnb) mem-parse animasi Adobe After Effects yang diekspor sebagai
JSON via plugin Bodymovin, lalu me-render-nya secara native di web memakai
SVG, Canvas, atau HTML. File JSON vektor: ringan, tajam di segala resolusi,
jauh lebih kecil dari video/raster untuk animasi UI/ikon/loop sederhana.

- **Repo resmi:** https://github.com/airbnb/lottie-web
- **Docs:** http://airbnb.io/lottie/
- **Lisensi:** MIT — gratis, termasuk komersial.
- **Stars:** ~32.600 (cek 27 Nov 2026). Repo aktif, tidak diarsipkan.
- **Butuh GPU:** tidak. **Butuh API key / akun:** tidak.

## Cara pakai langkah-demi-langkah

### 1. Sumber animasi: After Effects + Bodymovin (wajib)

Tanpa ini tidak ada file JSON — Lottie tidak bisa membuat animasi sendiri.

1. Install plugin Bodymovin di After Effects (dari aescripts.com/bodymovin
   atau Adobe Exchange).
2. Di AE: Window > Extensions > Bodymovin → pilih komposisi → pilih folder
   tujuan → Render → dihasilkan `data.json` (+ folder `images/` bila ada
   layer raster/AI).
3. Aktifkan dulu di AE: Edit > Preferences > Scripting & Expressions >
   centang "Allow Scripts to Write Files and Access Network".

> Proyek kami code-first (HTML+GSAP, SVG digambar sendiri, tanpa AE).
> Kalau tidak ada yang memakai After Effects, skill ini tidak bisa dipakai —
> jangan install demi "nanti".

### 2. Pasang player di halaman HTML

```bash
npm install lottie-web
```

atau CDN: `https://cdn.jsdelivr.net/npm/lottie-web@5/build/player/lottie.min.js`
(cek nomor versi terbaru dengan `npm view lottie-web version` sebelum pakai).

### 3. Load dan kontrol

```js
import lottie from 'lottie-web';

const anim = lottie.loadAnimation({
  container: document.getElementById('lottie-slot'),
  renderer: 'svg',        // 'svg' | 'canvas' | 'html'
  loop: true,
  autoplay: true,
  path: 'data.json',       // atau animationData: <objek JSON>
});

// Kontrol frame-presisi:
anim.play();
anim.pause();
anim.stop();
anim.setSpeed(1.5);
anim.setDirection(-1);
anim.goToAndStop(30, true);          // frame 30
anim.playSegments([[0, 60], [90, 120]], true);
anim.getDuration(true);              // durasi dalam frame
anim.destroy();
```

Event: `complete`, `loopComplete`, `enterFrame`, `DOMLoaded`, `data_failed`.

### 4. Pakai di video (HyperFrames)

- Embed animasi di halaman scene seperti elemen biasa.
- Untuk render deterministik frame-by-frame: jangan biarkan autoplay jalan
  dengan wall-clock. Pause animasi, lalu tiap frame panggil
  `anim.goToAndStop(frame, true)` mengikuti clock HyperFrames — sama
  disiplinnya seperti timeline GSAP (`paused + seek(t)`).
- Sembunyikan elemen Lottie yang tidak dipakai sebelum render final.

## Lisensi + batas komersial

- MIT — bebas dipakai komersial, tanpa atribusi wajib.
- Perhatikan lisensi **aset animasinya sendiri**: file JSON dari desainer
  pihak ketiga / LottieFiles bisa punya lisensi sendiri. Cek sebelum pakai
  di video monetisasi.

## Batasan (baca sebelum memakai)

- **Bukan encoder MP4** — tidak ada timeline, VO, audio, atau ekspor video.
- **Tidak didukung:** image sequences, video, dan audio (tegas di README).
- Mask/inverted mask didukung tapi "huge performance hit"; shape besar dan
  terlalu banyak node menurunkan performa.
- **Ketergantungan After Effects** — rantai AE + Bodymovin bertentangan
  dengan arah workflow kami yang code-first.
- Build penuh mengevaluasi ekspresi AE lewat `eval` (temuan sekunder, bukan
  dari README): untuk file JSON pihak ketiga, pakai build light (SVG-only,
  tanpa ekspresi).
- Tidak bisa membaca `.lottie` (arsip ZIP multi-animasi) — butuh player
  dotLottie terpisah.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke scene produksi.
- Jangan jalankan file JSON dari sumber tak dikenal tanpa memeriksa isinya
  (JSON Lottie bisa membawa ekspresi AE).
- Jangan tulis secret/key/token apa pun di file skill atau scene.

## Kapan cocok / tidak cocok

**Cocok:**
- Animasi vektor kecil yang reusable (ikon, loader, stiker gerak, elemen UI)
  di halaman web/preview.
- Ada aset AE/Bodymovin yang sudah jadi dan mau dipakai ulang di dalam
  halaman HTML sebelum di-render HyperFrames.

**Tidak cocok:**
- Mesin utama Shorts 10 detik atau video YouTube 55–70 detik.
- Adegan naratif SVG+GSAP yang sudah ditulis sebagai kode (mis. Router =
  Tukang Bakso) — GSAP sudah mencakup kebutuhannya.
- Apa pun yang butuh audio, video, atau efek raster/3D.

## Checklist cepat

- [ ] Ada file `data.json` dari AE + Bodymovin (bukan dari tempat lain)?
- [ ] Renderer `svg` (paling tajam untuk HyperFrames)?
- [ ] Animasi di-drive per frame (`goToAndStop`), bukan autoplay wall-clock?
- [ ] Lisensi aset JSON sudah dicek?
