# Vork — Engine 3D, VFX dan Motion yang Dijalankan Agen

## Apa itu

Engine 3D dan VFX headless yang dirancang untuk dijalankan **agen AI, bukan manusia lewat editor**. Agen menulis seluruh scene sebagai kode (JSON, TypeScript, atau Python) — termasuk shader, material, kamera, dan fisika sendiri — lalu vork me-render-nya di GPU. API intinya diklaim muat dalam ~2.500 token. Tidak ada editor untuk diklik; alurnya: agen menulis scene → render preview → melihat gambarnya → merevisi kode.

- Repo resmi: https://github.com/voyager-so/vork
- Situs: https://voyager.so/vork (vork cloud)
- Status repo (diverifikasi 2026-11-28): publik, dibuat 2026-11-05, ~1.767 stars, 156 forks, 19 commit, 11 release. **Sangat muda** (baru ~3 minggu saat dicek) dan masih research preview v0.5.0.

Contoh yang dipamerkan di README: satu juta burung (murmuration) yang masing-masing punya jalur sendiri — 192 frame 1080p dalam 97 detik di satu NVIDIA L4; mobil cyber yang melaju lalu hutan berubah jadi wireframe; VFX di atas footage nyata (seed bercahaya, neon di gang hujan); lubang hitam; simulasi air (APIC/FLIP).

## Lisensi — baca dulu, ini BUKAN open source

**Vork Preview License (lisensi kustom, "Other" di GitHub), © 2026 Nullframe, Inc.** Isi kuncinya, dari file `LICENSE` resmi:

- **Source-available, bukan open source.** Gratis dipakai selama research preview, **termasuk untuk kerja komersial** dan di perusahaan segala ukuran.
- **Yang kamu buat adalah milikmu.** Nullframe tidak mengklaim hak atas scene, kode, atau media yang kamu hasilkan. Aset yang kamu pakai tetap ikut lisensi masing-masing.
- **Yang dilarang tanpa izin tertulis:** menjual / menyewakan / melisensikan ulang vork atau versi modifikasinya, mendistribusikan versi modifikasi, atau menawarkannya sebagai hosted/managed service tempat orang lain mengirim scene untuk di-render. (Me-render untuk organisasimu sendiri dan menyerahkan media jadi ke klien **diperbolehkan**.)
- **Lisensi ini hanya untuk versi ini saja.** Versi berikutnya bisa datang dengan syarat berbeda, **termasuk syarat berbayar**. Hak atas versi yang sudah kamu punya tidak dicabut oleh perubahan itu.
- Blender bridge di `integrations/blender/` punya lisensi sendiri (GPL-3.0-or-later) dan tidak tercakup lisensi ini.

Artinya: jangan membangun bisnis yang bergantung pada vork gratis selamanya, dan jangan mem-fork lalu mendistribusikan ulang hasil modifikasi.

## Kebutuhan

- **GPU adalah syarat render.** Apple Silicon (Metal), atau GPU NVIDIA/AMD dengan driver Vulkan yang mendukung **ray queries**. Mac Intel tidak didukung. macOS 15+.
- **Jebakan GPU:** GPU data-center besar seperti **A100, H100, H200, B200, B300 justru TIDAK memenuhi syarat** karena tidak punya hardware ray tracing yang dibutuhkan. Baru saja tidak berarti cocok.
- **Tanpa GPU:** authoring scene dan `vork help` tetap jalan, tapi render harus lewat **vork cloud** (GPU cloud Voyager — akun + biaya cloud, harga tidak tercantum di README) atau runtime Docker di mesin Linux NVIDIA sendiri. Ada juga mode CPU di Linux (`--gpu cpu`, Mesa Vulkan) yang diakui README sebagai **lambat** dan tidak pernah dipilih otomatis.
- Node 22.18+ (untuk authoring TypeScript) atau Python 3.11+ (untuk authoring Python). JSON scene tidak butuh keduanya.
- ffmpeg untuk output MP4 di Linux/Windows (di Mac memakai VideoToolbox).
- Tidak butuh API key LLM — vork memakai LLM dari agen yang menjalankannya.
- **Di VM ini (tanpa GPU, RAM kecil): vork TIDAK bisa render lokal.** Satu-satunya jalan adalah vork cloud, atau pindah ke laptop/mesin ber-GPU.

## Cara install & pakai

Cara kanonik menurut README (unduh paket dari halaman GitHub Releases, verifikasi SHA256SUMS-nya, lalu jalankan `vork setup`):

```sh
vork --version
vork setup          # membangun engine + pemanasan profil default; tandanya "Shader setup completed"
```

Alternatif: `npm create vork@latest my-shot` (butuh Node 22.18+) atau `pip install vork` untuk Python SDK (renderer tetap harus diinstall terpisah; jaga versi SDK dan renderer tetap sama).

Alur kerja kanonik:

```sh
vork init my-shot && cd my-shot
vork skills add
vork render scene.json --out render.png
```

Lalu ubah warna/posisi kamera di `scene.json` dan render ulang. Profil render: `std/previs` (iterasi cepat), `std/draft` (4 sampel + denoise OIDN), `std/final` (8 sampel + OIDN, profil default), `std/path` (path tracing). Contoh scene JSON minimal (dari README):

```json
{"version":2,"nodes":[
  {"type":"mesh","geometry":{"std":"rounded_box","size":[2,2,2],"radius":0.3},
   "materials":[{"inputs":{"base_color":[0.12,0.35,0.65],"specular_roughness":0.3}}]},
  {"type":"mesh","translation":[0,-1.1,0],"geometry":{"std":"rounded_box","size":[10,0.2,10],"radius":0},
   "materials":[{"inputs":{"base_color":[0.35,0.35,0.35]}}]},
  {"type":"light","shape":"rectangle","translation":[-3,5,4],"target":[0,0,0],
   "energy":700,"size":4,"color":[1,0.92,0.8]},
  {"type":"camera","translation":[3,2,5],"target":[0,0,0]}
],"render":{"resolution":[640,480]}}
```

```sh
vork render scene.json --profile std/previs --out preview.png
vork render scene.json --profile std/final --out final.png
vork render scene.json --profile std/final --frame-start 0 --frame-end 23 --out clip.mp4
vork help animation
vork help outputs
```

Prompt yang disarankan README untuk agen: *"Run `vork init my-shot`, read `vork help`, render a preview and inspect the image. Refine the camera and lighting before rendering at final quality."* Repo ini juga membawa skill agen sendiri di `skills/vork/SKILL.md` — baca itu sebelum menulis scene pertama.

## Batasan — baca dulu

- **Research preview.** Scene besar dan transparansi padat bisa gagal, termasuk di Mac; menurunkan resolusi saja belum tentu memperbaiki. Baca `vork help limits` sebelum berkomitmen pada satu shot.
- **Klaim kecepatan harus dibaca dengan kualifikasi README sendiri:** angka 1,1–2,3x vs EEVEE itu **bukan perbandingan kualitas setara** (sampel dan denoise berbeda), dan proyeksi waktu Blender untuk film burung adalah **proyeksi, bukan film yang diukur**. Path tracing vork justru **lebih lambat dari Cycles** di benchmark mereka sendiri (5,81x dan 1,99x lebih lambat pada dua scene).
- **Kompilasi shader pertama mahal.** Setup awal tercatat ~250 detik untuk satu scene, dan render pertama scene dengan program baru bisa makan waktu menit-menit; render berikutnya memakai cache. Jangan menilai kecepatan dari render pertama.
- **Kualitas di sampel rendah:** pada 4/8 sampel, fasad halus dan rambut bisa kehilangan detail, defocus bisa bergerigi, dan highlight kecil bisa berubah terang/warna. Naikkan `--set samples=32` untuk shot seperti itu (lebih lambat).
- **Bukan pengganti Blender.** Tidak ada editor, tidak ada timeline manual, tidak ada simulasi umum (simulasi airnya eksperimen grid seragam dengan budget partikel terbatas, tanpa kopling rigid-body dua arah). Cocok untuk shot yang bisa dideskripsikan sebagai kode oleh agen.
- **Aset contoh punya lisensi sendiri** (CC BY 4.0, CC BY-SA, CC0, Pexels Licence) — simpan kreditnya bersama render.

## Kapan cocok / tidak cocok

**Cocok:**
- Shot 3D/VFX sinematik yang ditulis agen sebagai kode — terutama yang butuh shader/material/kamera kustom di tengah shot.
- Render cepat di mesin ber-GPU yang memenuhi syarat, setelah setup dan cache panas.
- VFX di atas footage nyata (camera tracking, proxy geometry, relighting).

**Tidak cocok:**
- VM ini atau mesin tanpa GPU yang mendukung ray queries — render lokal mustahil, hanya cloud.
- Proyek yang butuh jaminan lisensi open source atau gratis permanen.
- Animasi 2D, motion graphics slide, atau video vertikal Shorts — itu ranah HyperFrames / Remotion / Manim, bukan vork.
- Siapa pun yang butuh editor visual / timeline.

## SOP keamanan

- Unduh hanya dari GitHub Releases resmi dan **verifikasi SHA256SUMS** sebelum install; jangan jalankan installer dari sumber lain.
- Jangan paste secret / API key / token apa pun di file scene atau chat — vork tidak membutuhkannya.
- Sebelum memakai vork cloud, cek harga dan syarat akunnya di voyager.so — README tidak mencantumkan harga.
- Simpan kredit aset contoh bersama setiap render yang memakai aset tersebut.
