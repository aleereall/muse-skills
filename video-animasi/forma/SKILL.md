# Forma — Modeling 3D Watertight untuk Agen

> Markdown saja. Engine ini tidak butuh GPU. Belum dijalankan di VM ini; pasang di laptop atau pakai npx.

## Apa itu

Forma adalah engine modeling 3D poligonal berbasis Rust, dibuat untuk dijalankan agen AI sebagai pengganti Blender headless (bpy) untuk pekerjaan mesh dan CAD. Agen menulis model sebagai skrip deklaratif (Forma-Pipe), lalu engine mengevaluasinya menjadi solid yang tertutup rapat (watertight) dan mengekspornya ke .glb, .step, .3mf, .stl, .obj, atau .blend. Ada juga render pratinjau empat sudut dan gambar teknik SVG.

- Repo: https://github.com/wrong-nebula/forma (GPL-3.0-or-later, sekitar 8,6 ribu bintang saat dicek)
- Angka kecepatan dan token di README upstream berasal dari penulisnya sendiri. Belum saya verifikasi.

## Lisensi

Engine dan CLI-nya di bawah GPL-3.0-or-later. Skill ini hanya panduan yang ditulis ulang, tidak menyalin SKILL.md upstream. Jika binary-nya ikut dibundel ke proyek, ikuti syarat GPL.

## Kebutuhan

- Tanpa GPU. Binary native sekitar 1,7 MB, atau paket npm `forma-3d` (WASM).
- Jalankan tanpa instal: `npx -y forma-3d eval ...`. Atau build dari repo: `cargo build --release`.
- Tanpa API key.

## Dua cara pakai

1. MCP, untuk iterasi: `npx -y -p forma-3d forma-3d-mcp`. Empat tool: `eval`, `inspect`, `tx`, `export`.
2. CLI, sekali jalan: `forma eval --strict --out bagian.glb --render bagian.png <<'EOF' ... EOF`.

Perintah lain: `forma spec` (referensi bahasa), `forma spec --topic deform|curves|uv|remesh|scene`, `forma lint --json`, `forma inspect <mesh>`, `forma draw` (SVG).

## Alur kerja

1. Tulis seluruh bagian dalam satu skrip, bukan satu primitif per giliran.
2. Atur satuan di awal dengan `units("mm")`. Default-nya meter.
3. Pakai `--strict` (default di MCP). Skrip yang tidak lolos `WT=ok NM=0` di-rollback otomatis.
4. Periksa hasil: `WT=ok NM=0`, `bbox`, `vol`, `genus`. Untuk jarak antarbagian pakai `clearance(a, b)`, untuk potongan pakai `section(part, z)`.
5. Render pratinjau sekali (`view: iso` atau `quad`), lalu ekspor.
6. Untuk banyak bagian, tambahkan `--scene` (CLI) atau `scene: true` (MCP). Tanpa itu hanya bagian terakhir yang diekspor.

## Bahasa Forma-Pipe (ringkas)

- Bentuk: `nama = ekspresi | operasi | operasi`
- Primitif: `box(sx, sy, sz)`, `cyl(r, h, segs=32)`, `cone`, `sphere`, `torus`, `pipe`, `gear(teeth, module=, h=)`, `extrude2d`, `revolve`, `loft`, `thread`, `tube`, `text3d`, `load("file.glb")`.
- Boolean: `add(b)`, `cut(b)`, `intersect(b)`. `at=[...]` menjalankan banyak posisi sekaligus.
- Fitur: `bevel(vertical, w)`, `shell(t, open_top=true)`, `subsurf`, `mirror`, `array`, `radial`, `decimate`.
- Penempatan: `at=(x,y,z)`, `z0=`, `rot=`, `move`, `rot`, `scale`, `on(base)`, `align(axis, min|center|max, val)`.
- Material: `mat("nama", color=(r,g,b), metallic=, roughness=)`. Warna sRGB 0..1.
- Nama yang diawali `_` tidak ikut ekspor. `del("nama")` menghapus bagian.
- Makro dan daftar: `def nama(p=default) = ...`, `[ekspresi for i in range(n)]`.

Aturan praktis:

- Lubang tembus: buat cutter lebih tinggi dari benda yang dipotong.
- Gabungan `add`: tumpang-tindihkan sedikit (sekitar 0,02), jangan menempel tepat di bidang yang sama.
- Pasang `bevel` sebelum `shell`.
- Banyak lubang: pakai `cut(..., at=[...])`, bukan `cut` berulang.

## Contoh (buatan sendiri, belum dijalankan)

```forma
units("mm")
tebal = 3.0
dudukan = box(40, 25, tebal)
  | cut(cyl(2.5, tebal + 2), at=[(-15, -8, 0), (15, -8, 0), (-15, 8, 0), (15, 8, 0)])
  | bevel(vertical, 1.0, segs=2)
  | mat("aluminium", color=(0.7, 0.72, 0.76), metallic=0.9, roughness=0.3)
```

## Batasan

- Untuk mesh poligonal dan CAD dasar. Bukan untuk animasi karakter, rigging, atau simulasi.
- Ekspor `.step` memakai bidang datar tanpa kurva analitis, jadi lengkungan menjadi poligon.
- Klaim benchmark di README upstream dibuat penulisnya. Hasil di mesin Anda bisa berbeda.

## Kapan cocok / tidak cocok

Cocok: bagian mekanik, gear, wadah, braket, ulir, pipa, atau model 3D yang dibuat agen dan perlu diekspor ke .glb atau .step, tanpa GPU.

Tidak cocok: sculpting, karakter animasi, atau render sinematik (pakai vork, blender, atau remotion sesuai kebutuhan).

## SOP keamanan

- Pasang hanya dari npm resmi (`forma-3d`) atau repo upstream. Jangan jalankan binary dari sumber lain.
- Jangan tulis API key atau token di skrip.
