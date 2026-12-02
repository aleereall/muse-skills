# Ucupaint — Texture Layers untuk Eevee & Cycles di Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Add-on-nya sendiri tidak butuh GPU (baking CPU; preview Eevee lebih nyaman dengan GPU tapi tidak wajib).**

## Apa itu

Add-on Blender untuk mengelola **texture layers** (lapisan tekstur ala Photoshop/Substance) untuk renderer Eevee dan Cycles: susun base color, roughness, normal, height, mask, dan decal berlapis-lapis di atas satu material, lengkap dengan baking, UDIM, image atlas, dan VDM (Vector Displacement Map) untuk sculpt.

- Repo resmi: https://github.com/ucupumar/ucupaint
- Wiki & demo: https://ucupumar.github.io/ucupaint-wiki/
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2022-03-13, **~2.357 stars**, 85 forks, 2.685 commit, 53 release, tidak diarsipkan.
- Commit terakhir: **27 Nov 2026** — repo sangat aktif (puluhan commit di Nov 2026).
- Versi: **3.0.2** (`blender_manifest.toml`, `blender_version_min = "4.2.0"`). Tersedia juga di **Blender Extension Platform** untuk Blender 4.2+.

## Bukti Blender 5.3.0

Kuat dan spesifik — dari commit history resmi, Nov 2026:

- 12 Nov 2026: *"Fix: Cannot sculpt VDM image for object with simple subdivision **(Blender 5.3)**"*
- 8 Nov 2026: *"Properly check `flip_y` node for Blender older than 5.1"* (kode sudah sadar 5.1+)

Jadi add-on ini aktif dirawat terhadap Blender 5.3, bukan sekadar "minimum 4.2".

## Lisensi

**GPL-3.0** (file `COPYING` + manifest `SPDX:GPL-3.0-or-later`). Gratis, termasuk komersial. Catatan GPL seperti biasa: add-on-nya GPL, tapi hasil karyamu (tekstur/scene/render/video) tetap milikmu; yang terikat GPL hanya kalau kamu mendistribusikan ulang kode add-on yang dimodifikasi.

## Kebutuhan

- Blender 4.2+ (user: 5.3.0 — cocok, lihat bukti di atas).
- Tidak butuh GPU. Tidak butuh akun/API key/secret apa pun.
- Izin yang diminta add-on (dari manifest): akses **files** (load/save image) dan **network** (update add-on & ganti branch) — wajar, bukan red flag.

## Cara install & pakai (di laptop)

Install resmi — pilih salah satu:

1. **Blender Extension Platform (paling aman):** Edit → Preferences → Get Extensions → cari "Ucupaint" → Install. Catatan README: versi ini tidak ada pilihan branch (untuk testing fitur baru pakai cara kedua).
2. **Dari Releases:** buka halaman Releases repo → unduh zip sesuai versi Blender → Edit → Preferences → Add-ons → Install… → pilih zip → aktifkan.

Lokasi panel: pilih objek yang bisa punya material (mesh, curve, dsb.) → View 3D atau Node Editor → Sidebar → tab **Ucupaint**.

### Alur kerja singkat

1. Pilih objek → tab Ucupaint → tambah layer (Image, Solid Color, Decal, Mask, dsb.).
2. Atur channel per layer: Base Color, Roughness, Normal, Height, Alpha, dsb.
3. Paint langsung di viewport (Texture Paint) atau atur lewat node.
4. **Bake** layer ke image bila perlu (Bake to Layer / BakeTarget) — penting sebelum export ke game engine / Roblox.
5. Untuk karakter: decal (logo, tato, detail wajah) dan mask (kotoran, aus di tepi) adalah fitur yang paling kepakai.

## Kapan cocok / tidak cocok

**Cocok:**
- Tekstur karakter Roblox/blocky: kulit, baju, decal wajah, kotoran/aus — tanpa keluar dari Blender (alternatif Substance Painter yang berbayar).
- Baking tekstur berlapis jadi satu atlas sebelum export.
- UDIM dan VDM untuk karakter detail tinggi.

**Tidak cocok:**
- Kalau hanya butuh satu warna polos per material — overkill; pakai material Blender biasa.
- Bukan pengganti Substance Painter untuk workflow studio besar (tidak ada smart material library sebesar itu).

## SOP keamanan

- Tes di file Blender kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Baking bisa makan waktu & RAM di mesh high-poly — simpan dulu sebelum bake besar.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
