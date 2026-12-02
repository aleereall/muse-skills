# reanimate — Tiru Animasi Web Referensi Frame-by-Frame, Lalu Buktikan Samanya

> **PANDUAN SAJA — butuh Bun + Playwright Chromium (~250 MB), jadi jalan di laptop user, bukan di VM ini (tanpa Chrome, RAM ~600 MB).**

## Apa itu

Claude Code skill yang membalik-rekayasa animasi dari situs live, screen recording, mp4, gif, atau file Lottie — lalu membangun ulang animasi itu di kode sendiri dan **membuktikan** hasil tiruannya bergerak sama dengan membandingkan frame-by-frame. Bukan sekali tebak lalu selesai: tiap ronde menunjukkan apa yang masih meleset, agen memperbaikinya, biasanya 2–5 ronde sampai angkanya cocok.

- Repo resmi: https://github.com/NiazMorshed2007/reanimate
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-29, ~3.016 stars, 288 forks, 20 commit. Aktif.

## Lisensi

**MIT.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Kebutuhan

- Bun 1.1+ (macOS atau Linux; Windows belum teruji).
- Playwright Chromium + ffmpeg statis diinstal otomatis saat pertama jalan (~250 MB).
- Tanpa API key.
- GPU: default SwiftShader (CPU, lambat tapi pikselnya sama di semua mesin); `--gpu hardware` memakai GPU asli (macOS Metal; Linux Vulkan belum teruji).

## Cara install & pakai

```bash
npx skills add NiazMorshed2007/reanimate -g
```

Lalu di agen:

```
/reanimate the hero entrance on https://example.com, into components/Hero.tsx
/reanimate this loader, 0:03 to 0:05 of ~/Downloads/loader.mov
/reanimate the card hover in this gif, match it exactly
/reanimate the logo marquee from https://example.com, with our logos and pause on hover
```

Cara kerja (dari README resmi):

1. **Record.** Rekam referensi di headless browser pada viewport + frame rate tetap: video, frame bernomor, semua animasi CSS/Web Animations API yang ditemukan, dan posisi elemen terpilih tiap frame. Untuk canvas/WebGL, lacak juga panggilan GPU (shader, uniform, draw call, scene three.js) pada virtual clock yang membuat tiap capture identik.
2. **Spec.** Satu baris per elemen per properti: start, durasi, from → to, easing, stagger. Baris bertanda "?" berarti frame-nya belum dibaca.
3. **Build.** Tulis animasi dengan stack yang sudah dipakai proyek: CSS, Framer Motion, GSAP, three.js.
4. **Verify.** Rekam tiruan dengan cara yang sama, bandingkan timing, easing, dan piksel; buat side-by-side sheet.
5. **Repeat.** Perbaiki perbedaan terbesar, rekam lagi. Yang masih tidak cocok setelah 5 ronde dicantumkan di laporan beserta alasannya.

Tingkat kecocokan (default: gerakan sama; minta lebih kalau perlu):

| Permintaan | Level | Yang harus cocok |
|---|---|---|
| "clone this animation" | Gerakan sama (default) | trigger, urutan, stagger, timing dalam 80 ms, keluarga easing, jarak |
| "match it exactly" / "pixel-perfect" | Tampilan sama | semua di atas + font, ukuran, warna, spacing, aset; ≤ 2% mean pixel mismatch |
| "clone X and add Y" | Punya kita di atas tiruan | bagian tiruan pada salah satu level di atas; tambahan dipisah |

Bukti dari repo: 18 contoh (vercel.com, nextjs.org, stripe.com, clerk.com, resend.com, dsb.) — kebanyakan 0 px berbeda atau dalam 0,6% piksel; tilt kartu Visa cocok dalam 0,4 px; globe three.js pose-nya persis.

## Kapan cocok / tidak cocok

**Cocok:**
- Menutup celah **motion kaku**: ambil gerakan yang sudah terbukti enak dari referensi (mis. entrance hero, hover card, transisi) — ukur easing/timing/stagger-nya sampai milidetik — lalu pakai angka itu di animasi sendiri, bukan menebak ease.
- Cocok untuk animasi web/HyperFrames/Remotion/three.js — jalur yang memang dipakai di koleksi ini.
- Virtual clock + `Math.random` di-seed: dua capture WebGL globe dengan arc acak keluar byte-identical — penting untuk video deterministik.

**Tidak cocok:**
- Halaman di balik login, YouTube, dan Loom tidak bisa direkam langsung — kasih screen recording.
- Spring fisika hanya di-fit dari overshoot + settle time, bukan dibaca dari source.
- Bukan untuk meniru video live-action/3D Blender — itu ranahnya rea-video.
- Windows belum teruji; laptop user Windows → coba dulu di proyek kecil, jangan langsung di proyek utama.

## SOP keamanan

- **Tiru gerakannya, bukan asetnya.** Font, gambar, dan kode dari situs lain tetap milik pemiliknya; pastikan boleh dipakai sebelum menyalin. Repo sendiri mengingatkan hal ini.
- Jangan rekam halaman yang butuh login atau berisi data pribadi.
- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
