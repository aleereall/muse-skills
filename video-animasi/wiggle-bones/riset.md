# Riset: wiggle-bones (Hans-xwh/wiggle-bones)

Diverifikasi 2026-12-01 langsung dari halaman GitHub repo + halaman Blender Extensions / katalog pihak ketiga (3dxdev, CGDive, iRendering).

## Yang diverifikasi

- **Fungsi:** add-on simulasi fisika untuk pose bone Blender — bone berperilaku seperti rigid body berpegas, real-time, dengan pinning, collision, dan bake ke keyframe. Refactor Wiggle 2 untuk Blender 5.0+.
- **Repo:** https://github.com/Hans-xwh/wiggle-bones — publik, dibuat 2026-05-22, tidak diarsipkan, fork dari jurassicjordan/blender-wiggle-2 (rantai fork dari Wiggle 2 asli shteeve3d).
- **Bintang:** 19 stars, 2 watchers, 0 fork, 138 commit, 6 release, 6 tag. Kecil — tapi ini fork maintenance dari add-on yang sangat populer (Wiggle 2), bukan proyek baru tanpa rekam jejak.
- **Update terakhir:** repo aktif November 2026 (kontribusi tercatat di profil author). Versi 1.1.1, 27 KB.
- **Lisensi:** GPL-3.0 (halaman repo + file LICENSE). Gratis termasuk komersial; GPL hanya mengikat redistribusi kode add-on.
- **Kompatibilitas:** README bilang Blender 5.0+; listing Blender Extensions bilang 4.5 LTS+. User di Blender 5.3.0 — cocok di kedua klaim.
- **GPU:** tidak butuh. **VM:** TIDAK jalan di VM ini — Blender tidak terinstall di VM. Jalan di laptop user.
- **Bentuk:** add-on Blender (Python), install lewat Blender Extensions atau file zip rilis.

## Duplikasi — dicek terhadap skill yang sudah ada

- Grep seluruh `~/workspace/custom-skills/*/SKILL.md` dan `~/workspace/skill-workspace/kategori/video-animasi/*/SKILL.md` untuk "wiggle|jiggle|secondary": **tidak ada** skill secondary-motion. Yang ketemu hanya kata "secondary" dalam arti lain (warna sekunder, dsb.).
- `unirig`: auto-rigging AI (butuh CUDA ≥8 GB) — bukan secondary motion.
- `openbone`: animasi tulang **2D** — bukan 3D, bukan fisika bone.
- `blender-skills` (EL4CTEO): mencakup rigging/Rigify dan simulasi cloth/hair — tapi **tidak** mencakup jiggle/wiggle bone. Bukan duplikat.
- **Kesimpulan: benar-benar baru.**

## Koreksi klaim

- Klaim katalog "kompatibel 4.5+" vs README "5.0+": **selisih dicatat** — keduanya memuat Blender 5.3.0 user, jadi bukan blocker; uji install di 5.3.0 sebelum dipakai di shot produksi.
- Klaim "refactor, fisika tidak berubah": **benar menurut README** — ini maintenance fork, bukan solver baru. Jangan harap perilaku fisika berbeda dari Wiggle 2 klasik.
- Fitur "Bone Pairs" masih WIP dan diakui developer mungkin tidak bekerja benar — **jangan dipakai**, dicatat di SKILL.md.
- Bintang kecil (19) — risiko: proyek satu maintainer, bisa berhenti. Mitigasi: add-on kecil (27 KB), sudah diuji komunitas Wiggle 2 selama bertahun-tahun; kalau mati, Jiggle Physics / Wiggle 2: RTX Edition adalah pengganti yang sudah dicatat.
