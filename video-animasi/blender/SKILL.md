# Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Blender tidak terinstall di VM ini (`which blender` kosong), VM tanpa GPU, RAM tersedia ~600 MB. Render di laptop/PC yang punya Blender.**

## Apa itu

Blender adalah **suite pembuatan 3D gratis dan open source** — seluruh pipeline 3D dalam satu aplikasi: modeling, rigging, animasi, simulasi, rendering, compositing, motion tracking, dan video editing.

- Situs resmi: https://www.blender.org (unduh dari sini, jangan dari mirror sembarangan)
- Repo resmi (mirror GitHub): https://github.com/blender/blender — repo ini mirror resmi; pengembangan utama di projects.blender.org
- Manual: https://docs.blender.org
- Status (diverifikasi 27 Nov 2026): ~22.597 star di mirror GitHub, 168.000+ commit.

### Koreksi klaim post: "Blender sudah ada di Muse dari awal" — TIDAK BENAR

- **Tidak ada skill Blender bawaan di Muse.** Yang ada di custom skill kami hanya `blender-mcp` — itu **bukan Blender**, melainkan server MCP (repo `ahujasid/mcp-for-blender`) yang menghubungkan agent ke Blender yang *sudah terinstall terpisah* di laptop. Tanpa Blender terinstall, `blender-mcp` tidak bisa apa-apa.
- Skill ini (`blender`) dibuat justru untuk menutup celah itu: panduan memakai **Blender itu sendiri**.
- Jangan tertukar dengan item #07 di post willeastcott (`blender-agents`): repo itu ternyata tidak ada; yang benar adalah `scenario-labs/skills` (15 skill expert Blender + ekstensi MCP Scenario, butuh akun Scenario berbayar untuk fitur AI generatif). Itu skill *tambahan di atas* Blender, bukan Blender.

## Cara install & pakai (di laptop)

1. Unduh installer dari https://www.blender.org/download/ (pilih sesuai OS; versi saat ini seri 5.x — cek nomor versi terbaru di situs, jangan mengandalkan ingatan). Install seperti aplikasi biasa.
2. Buka Blender → pelajari dasar: viewport, Edit Mode vs Object Mode, Timeline, dan Outliner. Untuk video, yang paling relevan: **rigging** (armature + weight paint), **animasi** (keyframe di Timeline / Dope Sheet / Graph Editor), dan **render** (EEVEE untuk cepat, Cycles untuk realistis).
3. Render dari UI: atur Output Properties (resolusi, fps, format FFmpeg video) → Render → Render Animation. Untuk Shorts: 1080×1920, 30 fps. Untuk YouTube: 1920×1080, 30 fps.
4. Render headless dari terminal (berguna untuk batch / tanpa buka UI):
   ```bash
   blender -b scene.blend -o //out/frame_#### -f 1        # satu frame
   blender -b scene.blend -a                               # seluruh animasi
   blender -b scene.blend --python render.py               # lewat skrip Python (bpy)
   ```
5. Otomasi dengan Python (`bpy`, sudah ter-bundle di Blender — tidak perlu install Python terpisah untuk scripting di dalam Blender):
   ```python
   import bpy
   obj = bpy.data.objects["Router"]
   obj.location = (0, 0, 1)
   obj.keyframe_insert(data_path="location", frame=1)
   obj.location = (2, 0, 1)
   obj.keyframe_insert(data_path="location", frame=30)
   ```
6. Ekspor aset untuk dipakai di web/video lain: File → Export → glTF 2.0 (`.glb`) — format ini langsung bisa dipakai di three.js / Remotion (`three-js`).

## Butuh apa

- Blender 4.x/5.x di laptop/PC. Tanpa akun, tanpa API key.
- GPU: modeling/animasi ringan bisa tanpa GPU diskret, tapi **render Cycles yang berat butuh GPU** (CUDA/OptiX/Metal/HIP). EEVEE lebih ringan dan cukup untuk banyak shot video.
- RAM: scene sederhana butuh ≥8 GB; VM ini (~600 MB tersedia) tidak layak.

## Lisensi & batas komersial

- **GNU GPL v3** (keseluruhan Blender; sebagian file individual memakai lisensi lain yang kompatibel — lihat https://www.blender.org/about/license/).
- Gratis, termasuk untuk komersial — tidak ada tier berbayar, tidak ada batas jumlah orang/tim.
- Perhatian GPL: karya yang dibuat *dengan* Blender (model, animasi, video render) adalah milik pembuatnya dan bebas dipakai komersial. Yang terikat GPL adalah kode Blender itu sendiri / add-on yang mendistribusikan ulang kode Blender — bukan output render. Add-on pihak ketiga bisa berlisensi lain; cek lisensinya sebelum dipakai komersial.

## SOP keamanan

- Tes di folder proyek kosong; jangan jalankan skrip Python (`.py`/`.blend` dari internet) tanpa membaca isinya dulu — skrip Blender bisa menjalankan kode arbitrer di mesin.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md.
- File `.blend` dari pihak ketiga bisa berisi skrip auto-run — buka dengan "Trusted Source" dimatikan bila ragu (Blender akan menanyakan).
- Render berat: mulai dari resolusi/fps rendah dulu, cek 1 frame, baru render penuh.

## Kapan cocok / tidak cocok (proyek Muhammad)

- **Cocok:** adegan 3D hero sinematik sesekali (mis. shot pembuka router 3D berputar dengan lighting studio), aset 3D reusable (model router/gerobak bakso diekspor GLB lalu dipakai di three.js/Remotion), rig & animasi karakter 3D, simulasi (kain, fluida, partikel) yang tidak bisa dilakukan GSAP.
- **Tidak cocok:** Shorts 10 detik reguler (HyperFrames/GSAP jauh lebih cepat), iterasi harian, render di VM ini, dan semua yang sudah dikerjakan HTML+GSAP dalam hitungan menit. Overkill total untuk episode "Router = Tukang Bakso" reguler.
- **Posisi yang masuk akal:** Blender hanya untuk aset/shot hero sesekali; HyperFrames tetap jalur utama Shorts, Remotion + three.js jalur kedua untuk video 16:9. Blender bukan pengganti keduanya.
- **Hubungan dengan skill lain:** `blender-mcp` = cara agent mengendalikan Blender lewat MCP (butuh skill ini terinstall dulu); `three-js` = tempat memakai hasil ekspor GLB Blender di web/Remotion.
