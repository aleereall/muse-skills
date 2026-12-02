# Sverchok — Parametric Node-Based Geometry untuk Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Add-on-nya sendiri tidak butuh GPU.**

## Apa itu

Add-on Blender untuk **parametric modeling / visual programming**: bangun dan ubah geometri lewat node (600+ node) — profil parametrik, kurva, permukaan, boolean, field vektor/skalar, generative art, insulasi, sampai export SVG/DXF. Ubah satu slider, seluruh model ikut berubah. Ini "Geometry Nodes versi komunitas veteran" — sudah ada sejak 2013, jauh sebelum Geometry Nodes bawaan Blender.

- Repo resmi: https://github.com/nortikin/sverchok
- Docs: https://nortikin.github.io/sverchok/
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2013-10-26, **~2.591 stars**, 250 forks, 13.193 commit, 30 release, tidak diarsipkan.
- Commit terakhir: **1 Des 2026** — repo sangat aktif (commit hampir tiap hari).
- Versi: **1.4.0** (`bl_info`, `blender (3, 5, 0)` — angka minimum lama; dukungan versi nyata ada di README, lihat bawah).

## Bukti Blender 5.x

- README resmi: *"Addon for: Blender version **5.1, 4.5, 3.6, 2.8**"*.
- Commit **6 Nov 2026: "add support for 4.5 and 5.2+ (#5471)"** — dukungan 5.2+ eksplisit, seminggu sebelum riset ini.
- User di Blender 5.3.0: masuk dalam "5.2+" — tapi karena yang diuji resmi adalah 5.1/5.2, **uji dulu di file kosong** sebelum dipakai di proyek.

## Lisensi

**GPL-3.0**. Gratis, termasuk komersial. Catatan GPL seperti biasa: add-on-nya GPL, tapi hasil karyamu (model/scene/render/video) tetap milikmu; yang terikat GPL hanya kalau kamu mendistribusikan ulang kode add-on yang dimodifikasi.

## Kebutuhan

- Blender 5.1+ / 4.5 / 3.6 (user: 5.3.0 — cocok, lihat bukti di atas).
- Tidak butuh GPU. Tidak butuh akun/API key/secret apa pun.
- Dependensi opsional untuk node tertentu: scipy, marching cubes, geomdl, SciKit-image, shapely, circlify, freecadpython3lib — lihat wiki repo untuk cara installnya. Fitur inti jalan tanpa semua itu.

## Cara install & pakai (di laptop)

1. Unduh arsip zip Sverchok dari GitHub (jangan di-unpack — Blender yang akan mengurusnya; pengguna macOS: kalau Safari otomatis mengekstrak, zip ulang foldernya).
2. Edit → Preferences → Add-ons → Install… → pilih zip → centang **Node: Sverchok**.
3. Kalau muncul error `NameError: name 'nodes' is not defined` saat enable: restart Blender lalu enable lagi (add-on butuh ~10 detik untuk inisialisasi pertama).
4. Update: tombol **Check for new version** di panel Sverchok pada Node Editor → **Update Sverchok** → tekan F8 untuk reload add-on.

### Alur kerja singkat (relevan buat pipeline karakter)

Sverchok **bukan** tool karakter — ia tool parametrik umum. Nilai pakainya di pipeline karakter 3D:

1. **Prop & set parametrik**: pagar, tangga, jendela, ornamen kota — bangun sekali sebagai node tree, variasikan lewat slider untuk tiap scene.
2. **Generative art / pola**: pola lantai, pagar, tekstur geometris untuk background Shorts.
3. **Operasi mesh massal**: CSG boolean, adaptive polygon, UV connect, list manipulator — untuk bersih-bersih mesh import sebelum rigging.
4. Untuk karakter itu sendiri, tetap pakai rig manual / `roblox-animation` / `blender-skills` — Sverchok tidak me-rig dan tidak menganimasi karakter.

## Kapan cocok / tidak cocok

**Cocok:**
- Set/lingkungan Shorts yang butuh banyak variasi prosedural dari sedikit node tree.
- Operasi geometri berulang yang membosankan bila manual.

**Tidak cocok:**
- Rigging / animasi karakter — bukan fungsinya.
- Belajar kilat: kurva belajarnya curam (600+ node); untuk satu prop sederhana, modeling manual lebih cepat.

## SOP keamanan

- Tes di file Blender kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Node tree Sverchok bisa berat di mesh high-poly — simpan dulu sebelum menjalankan node tree besar.
- Jangan install dependensi pihak ketiga dari sumber tak dikenal; ikut wiki resmi repo.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
