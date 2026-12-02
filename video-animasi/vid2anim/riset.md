# Riset: vid2anim (mehulcode12/vid2anim)

Diverifikasi 2026-12-01 langsung dari halaman GitHub repo (dibaca penuh, 628 baris) + PyPI.

## Yang diverifikasi

- **Fungsi:** video/foto → animasi 3D karakter via AI pose estimation (3 engine) + universal retargeting; add-on Blender, Web Studio lokal, CLI, API Python. Output `.glb` / `.bvh`, keyframe di-bake ke Action Blender.
- **Repo:** https://github.com/mehulcode12/vid2anim — publik, dibuat 2026-10-13, tidak diarsipkan.
- **Bintang:** **11 stars**, 0 watcher, 1 fork, 66 commit. Kecil sekali.
- **Update terakhir:** PyPI 0.1.1 rilis 19 Okt 2026; commit HEAD `d926505` (dicek dari halaman repo).
- **Lisensi:** MIT (halaman repo + PyPI). Gratis termasuk komersial. Catatan: engine GVHMR memakai SMPL-X — lisensi modelnya terpisah, dicek sendiri kalau pakai GVHMR komersial.
- **Kebutuhan:** Python 3.10–3.12; Blender 3.0–4.2+ LTS untuk bridge add-on (badge README) — **5.3.0 TIDAK tercantum**. Jalur CLI → `.glb` tidak tergantung versi Blender.
- **GPU:** MediaPipe 100% CPU (~28 MB); DWPose CPU/CUDA (~150 MB); GVHMR ~5,3 GB + CUDA. Laptop RTX 3050 (4 GB VRAM) → MediaPipe/DWPose saja, GVHMR dihindari.
- **VM:** TIDAK jalan di VM ini (RAM ~600 MB, tanpa Blender). Jalan di laptop user.

## Duplikasi — dicek terhadap skill yang sudah ada

- Grep seluruh koleksi untuk "vid2anim|video-to-animation": **tidak ada**.
- `blender-skills` → `blender-animation`: mencakup mocap/BVH/Mixamo retargeting **sebagai panduan umum + skrip bpy** — tapi bukan tool video→animasi otomatis dengan pose estimation AI. vid2anim adalah tool eksekusi (CLI/add-on), bukan panduan. **Bukan duplikat, melengkapi.**
- `roblox-animation`: menyebut jalur face mocap (MediaPipe → ARKit) sekilas untuk wajah — vid2anim adalah **body** mocap, ranah berbeda.
- `unirig`: auto-rigging, bukan mocap. Tidak overlap.

## Koreksi klaim

- Klaim "100% CPU-compatible": **benar hanya untuk engine MediaPipe** (dan DWPose CPU). GVHMR butuh GPU + 5,3 GB. SKILL.md memecah per engine supaya tidak menyesatkan.
- Klaim "57 tes lolos" (badge) dan "60–100+ FPS": **tidak diverifikasi independen** — repo terlalu muda untuk rekam jejak. Dicatat sebagai klaim README, wajib tes sampel bawaan dulu.
- Klaim "Animate any 3D character": **berlebihan** — daftar rig auto-detection tidak mencakup rig R6 Roblox. SKILL.md menulis batasan ini eksplisit + jalur kerja manual lewat Rigify/Mixamo.
- "Production-ready": **belum terbukti** — 11 stars, umur ~7 minggu. Dipasang sebagai kandidat uji, bukan fondasi. Kalau gagal di 5.3.0 / hasil jelek, alternatif berat berikutnya adalah mixamo-llm-mocap (GVHMR + SMPL-X, butuh registrasi + checkpoint 5 GB) — sengaja TIDAK dipasang karena terlalu berat untuk laptop ini.
