# meshoptimizer — Optimasi Mesh (Kecil + Cepat di GPU) & gltfpack

> **PANDUAN SAJA — library C/C++ dan CLI, bukan add-on Blender dan bukan aplikasi. Tidak ada yang perlu di-render di VM ini; tool-nya (gltfpack) jalan di CPU dan bisa dites di VM/laptop, tapi alur utamanya adalah: ekspor dari Blender → optimasi file → pakai di game/web. Jangan unduh binary besar tanpa perlu.**

## Apa itu

Library optimasi mesh open source (C/C++) yang membuat mesh **lebih kecil dan lebih cepat dirender GPU**: mengoptimasi urutan vertex/index (vertex cache, overdraw, vertex fetch), kuantisasi vertex, kompresi mesh, simplifikasi (decimation), dan clusterisasi (meshlet/LOD). Dipakai luas di game-dev dan pipeline glTF/web.

- Repo resmi: https://github.com/zeux/meshoptimizer
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2016-09-09, **~9.007 stars**, 778 forks, **4.296 commit**, 25 release, 28 tag. Sangat aktif dan matang (berjalan sejak 2016). Versi rilis terakhir di README: **v1.3** (cek Releases page untuk yang terbaru).
- Dua proyek pendamping dikembangkan & didistribusikan bersama library ini: **`gltfpack`** (CLI yang otomatis mengoptimasi file glTF) dan **`clusterlod.h`** (single-header C/C++ untuk continuous LOD berbasis clustered simplification).
- **Bukan tool Blender.** Tidak ada add-on Blender di repo ini dan tidak ada ketergantungan versi Blender — ia bekerja pada file mesh (glTF/GLB) *setelah* diekspor dari Blender. Jadi pertanyaan "kompatibel Blender 5.3.0?" tidak berlaku; yang berlaku adalah: ekspor glTF dari Blender 5.3.0 (exporter bawaan, sudah termasuk) → optimasi dengan gltfpack.

## Lisensi

**MIT.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub + file `LICENSE.md`, 2026-12-01.)

## Bedanya dengan skill optimasi yang sudah ada

`blender-skills` sudah punya `blender-game-optimization` (budget, LOD, draw call — dikerjakan **di dalam Blender** sebelum export). meshoptimizer/gltfpack adalah pasangan **pasca-export**: mengoptimasi file glTF/GLB yang sudah keluar dari Blender, dengan algoritma yang tidak ada di dalam Blender (vertex cache optimization, overdraw optimization, mesh compression, simplifikasi attribute-aware). Keduanya melengkapi, bukan duplikat.

## Kebutuhan

- **gltfpack (jalur paling praktis):** binary pre-built dari Releases page repo, atau paket npm (`gltfpack`). Binary native direkomendasikan README karena lebih efisien dan mendukung kompresi tekstur. Tanpa GPU — murni CPU.
- **Library (jalur integrasi C/C++):** compiler C++ (GCC/Clang/MSVC) + CMake, atau tambahkan `src/*.cpp` langsung ke build system proyek. Header `src/meshoptimizer.h` kompatibel C. Ada juga binding Rust (`meshopt` crate) dan JavaScript (`meshoptimizer.js` via npm) untuk sebagian algoritma.
- **Untuk alur Blender:** Blender 5.3.0 di laptop (exporter glTF bawaan) + gltfpack. Tidak butuh akun, API key, atau secret apa pun.

## Jalur 1 (praktis, pakai ini dulu): gltfpack

Optimasi satu file glTF/GLB hasil ekspor Blender:

```bash
# Install (pilih satu):
# - Unduh binary pre-built dari Releases page meshoptimizer, atau:
npm install -g gltfpack

# Pakai:
gltfpack -i model.glb -o model-packed.glb
# Opsi yang sering dipakai (cek `gltfpack -h` untuk daftar lengkap):
#   -cc   : kompresi mesh (meshopt)
#   -tc   : kompresi tekstur (hanya binary native)
#   -si   : simplifikasi mesh (kurangi jumlah triangle)
#   -kn   : pertahankan nama node
#   -v    : verbose — lihat berapa besar penghematan
```

Alur lengkap dari Blender:

1. Di Blender 5.3.0: **File → Export → glTF 2.0 (.glb/.gltf)** (exporter bawaan Khronos, sudah aktif default — lihat catatan glTF-Blender-IO di riset).
2. Jalankan gltfpack pada file hasil ekspor.
3. Bandingkan ukuran file sebelum/sesudah + cek visual di viewer (tiga.js editor / Babylon.js sandbox / Blender import ulang) — simplifikasi agresif bisa merusak siluet.
4. Pakai file hasil optimasi di target (web/three.js, game engine, viewer).

## Jalur 2: pipeline inti meshoptimizer (C/C++)

Urutan optimasi yang dianjurkan README — **urutannya penting**:

1. **Indexing** — `meshopt_generateVertexRemap` + `meshopt_remapIndexBuffer`/`meshopt_remapVertexBuffer`: hilangkan vertex redundan (berdasarkan kesetaraan biner vertex).
2. **Vertex cache optimization** — `meshopt_optimizeVertexCache`: susun ulang triangle supaya vertex reuse maksimal di GPU (algoritma adaptif lintas GPU; varian FIFO `meshopt_optimizeVertexCacheFifo` cache 16, ~2x lebih cepat tapi hasil umumnya kurang bagus).
3. **Overdraw optimization** (opsional) — `meshopt_optimizeOverdraw(..., threshold 1.05f)`: susun ulang triangle untuk meminimalkan overdraw dari segala arah; threshold 1.05 = rasio vertex cache boleh memburuk maksimal 5%. Catatan README: GPU mobile tiled-deferred (PowerVR, Apple) tidak diuntungkan — ukur dampaknya.
4. **Vertex fetch optimization** — `meshopt_optimizeVertexFetch`: susun ulang vertex buffer mengikuti urutan pemakaian untuk lokalitas memori.
5. **Vertex quantization** — kuantisasi atribut ke tipe lebih kecil (mis. normal ke 10-10-10 SNORM, posisi/UV ke half float atau 16-bit normalized relatif terhadap AABB). Sering lebih baik dijalankan setelah optimasi lain karena sebagian butuh posisi float3.
6. **Index filtering** (opsional) + **shadow indexing** (opsional).

Setelah pipeline: kompresi (`meshopt_encodeVertexBuffer`, `meshopt_encodeIndexBuffer`, meshlet compression), simplifikasi, atau clusterisasi — lihat bagian di bawah.

```cpp
#include "meshoptimizer.h"
// Contoh minimal (dari README): indexing -> vertex cache -> vertex fetch
meshopt_generateVertexRemap(remap, NULL, index_count, vertices, vertex_count, sizeof(Vertex));
meshopt_remapIndexBuffer(indices, NULL, index_count, remap);
meshopt_remapVertexBuffer(vertices, vertices, vertex_count, sizeof(Vertex), remap);
meshopt_optimizeVertexCache(indices, indices, index_count, vertex_count);
meshopt_optimizeVertexFetch(vertices, indices, index_count, vertices, vertex_count, sizeof(Vertex));
```

## Simplifikasi & LOD

- **Simplifikasi dasar:** `meshopt_simplify` (target jumlah triangle + batas error). Varian: attribute-aware (jaga UV/normal), permissive, dengan vertex update, lanjutan, point cloud, dan **voxel remeshing**.
- **Clusterisasi:** mesh shading (meshlet), clustered raytracing, point cloud clusterization, cluster partitioning, kuantisasi posisi cluster. `clusterlod.h` untuk continuous LOD.
- **Analyzer efisiensi:** ukur cache hit ratio / overdraw sebelum-sesudah untuk membuktikan optimasi bekerja (angka, bukan kata sifat).
- Aturan praktis: simplifikasi untuk LOD jauh / aset background; jangan simplifikasi agresif pada karakter hero atau mesh yang siluetnya krusial (cek visual tiap level).

## Kapan cocok / tidak cocok (proyek Muhammad)

**Cocok:**
- Aset game-ready / web (three.js): ekspor glTF dari Blender → gltfpack → file kecil, load cepat, render efisien. Relevan dengan `blender-game-optimization` (Blender-internal) sebagai langkah lanjutan pasca-export.
- Membuat LOD / versi ringan dari mesh berat sebelum dipakai di scene (mis. environment kota untuk Shorts 3D).
- Proyek web/three.js (HyperFrames/Remotion + three.js) yang memuat model glTF.

**Tidak cocok:**
- **Proyek Roblox gaya capybluh: nilai langsungnya terbatas.** Roblox tidak memakai glTF sebagai format impor karakter (jalurnya FBX / impor Roblox sendiri); simplifikasi mesh tetap berguna sebagai konsep (decimate di Blender sebelum export), tapi jangan berharap gltfpack masuk ke pipeline Roblox.
- Shorts 2D reguler (HyperFrames/GSAP) — tidak ada mesh 3D.
- Bukan pengganti decimation/retopology di dalam Blender (`blender-retopology-uv`, `blender-game-optimization`) — optimasi file tidak memperbaiki topologi yang buruk.
- Jangan optimasi buta: selalu bandingkan ukuran + visual sebelum/sesudah; kompresi lossy (kuantisasi, simplifikasi) tidak bisa dibatalkan dari file hasil.

## SOP keamanan

- Tes di salinan file dulu; jangan timpa file `.glb` asli — simpan hasil optimasi sebagai file baru (`model-packed.glb`).
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Unduh binary gltfpack hanya dari Releases page resmi repo atau npm resmi; verifikasi checksum bila tersedia.
- Pin versi rilis eksak (mis. v1.3); jangan pakai `master` yang bergerak untuk build produksi.
