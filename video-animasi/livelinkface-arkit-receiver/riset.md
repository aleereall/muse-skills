# Riset: livelinkface-arkit-receiver (shun126/livelinkface_arkit_receiver)

Diverifikasi 2026-12-01 dari indeks GitHub + hasil pencarian (README dikutip di hasil search). **Fetch langsung halaman repo sempat timeout (RECV_TIMEOUT), jadi bintang/commit TIDAK terverifikasi — dicatat jujur di SKILL.md.**

## Yang diverifikasi

- **Fungsi:** add-on Blender satu file (`__init__.py`) — menerima data Live Link Face iPhone via UDP, menerapkan 52 blendshape ARKit ke shape key secara real-time (~60 update/detik), plus rotasi bone mata/kepala/leher; bisa multi-target; ada mirror L/R, clear values, dan timelapse recording.
- **Repo:** https://github.com/shun126/livelinkface_arkit_receiver — publik, dibuat 2025-10-01, tidak diarsipkan (dari indeks GitHub).
- **Bintang/commit:** TIDAK terverifikasi (fetch timeout). Versi add-on 0.3 (dari DeepWiki).
- **Lisensi:** GPL-3.0 (indeks GitHub + README). Gratis termasuk komersial.
- **Kompatibilitas:** Blender **4.5 dan 5.1** menurut README — **5.3.0 TIDAK tercantum**. Hanya protokol ARKit; mode MetaHuman Animator tidak didukung.
- **GPU:** tidak butuh (stream data + shape key saja). **VM:** TIDAK jalan di VM ini — butuh Blender + iPhone. Jalan di laptop user.
- **Bentuk:** add-on Blender, install dari zip di halaman Releases.

## Duplikasi — dicek terhadap skill yang sudah ada

- Grep koleksi untuk "livelink|live link face": **hanya `roblox-animation` yang menyebut** — satu baris di §4 ("LiveLinkFace iPhone + add-on GPL-3.0") sebagai salah satu dari beberapa jalur face mocap, tanpa repo, tanpa cara install, tanpa mapping. Skill ini adalah versi lengkapnya (install + setup UDP + daftar 52 nama shape key + bake + exaggeration). **Bukan duplikat.**
- `blender-skills` → `blender-facial-shapekeys`: membuat 52 shape key ARKit (prasyarat) — **melengkapi**, bukan duplikat. Tanpa key itu receiver ini tidak bisa jalan; tanpa receiver, key itu hanya bisa digerakkan manual.
- **ARKitBlendshapeHelper** (elijah-atkins, v1.0.0): membuat shape key ARKit dari facial rig — fungsinya sudah tercakup `blender-facial-shapekeys`. **Dilewati sebagai duplikat.**

## Koreksi / batasan jujur

- **Butuh iPhone TrueDepth.** Tanpa itu skill ini tidak bisa dipakai sama sekali — ditulis di header SKILL.md.
- **Wajah PNG di kepala kubus R6 tidak bisa di-drive shape key.** Untuk karakter blocky gaya capybluh yang wajahnya gambar, skill ini baru berguna kalau kepala dibuat sebagai mesh ber-shape-key. Batasan ini ditulis eksplisit — jangan sampai dikira solusi instan untuk rig R6 yang sekarang.
- Blender 5.3.0 belum terverifikasi — wajib tes 30 detik sebelum dipakai di shot.
- Bintang/commit tidak terverifikasi karena fetch timeout — kalau koordinator mau, cek ulang halaman repo sebelum mengumumkan skill ini.
