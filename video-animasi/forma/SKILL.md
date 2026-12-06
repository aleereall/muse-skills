# Forma — Prototyping Prop/Set 3D Tanpa Blender

## Apa itu

**Forma** adalah engine modeling 3D headless berbasis Rust murni, dibuat untuk AI agent — pengganti ringan workflow `bpy` (headless Blender) untuk modeling mesh, boolean, dan preview.

- Repo: https://github.com/wrong-nebula/forma
- npm: `forma-3d` (https://www.npmjs.com/package/forma-3d) — build WASM + CLI + MCP server
- Lisensi: **GPL-3.0-or-later** (terverifikasi dari halaman repo + bagian License README, 5 Des 2026)
- **Stars: 8.539, 687 fork, 122 commit, 5 rilis** (halaman repo GitHub, 5 Des 2026) · dibuat **2026-12-02** — proyek SANGAT baru (3 hari saat skill ini ditulis), API/grammar masih bisa berubah antar versi
- Versi engine: `forma-core 0.4` (terbaca dari string generator file `.glb` hasil tes VM, 5 Des 2026)
- Biner native ~1,7 MB, WASM ~0,8 MB, tanpa GPU, RAM ~6–14 MB — bandingkan Blender headless ~953 MB (angka per README upstream, klaim proyek sendiri)

**Bahasa model: `Forma-Pipe`** — satu ekspresi deklaratif per part, misal `box(4, 2, 0.4) | bevel(vertical, 0.2) | shell(0.15)`, dengan semantic selector (`top_rim`, `outer_rim`, `vertical`) — bukan indeks vertex yang rapuh. Output: mesh watertight (manifold) dengan boolean CSG, plus render preview PNG 4-view dan blueprint SVG berdimensi — semuanya tanpa GPU.

**Yang dibawa skill ini ke pipeline user:** prototyping cepat prop/set blocky (pos ronda, warung, papan nama, furnitur) dalam bentuk script `.forma` yang pendek, dievaluasi dalam hitungan milidetik di VM ini, lalu diekspor `.glb` dan diimpor ke Blender 5.3.0 di laptop user untuk dirangkai dengan karakter R15 + animasi. Forma BUKAN pengganti Blender — ia hanya menggantikan langkah "tulis `bpy` panjang untuk bikin satu prop".

## Status verifikasi — baca dulu

**SUDAH dites di VM ini (5 Des 2026, `npx -y forma-3d`, Node v24.22.1):**

- Tes 1 — flange contoh README: `eval --strict --out flange.glb --render flange.png --draw flange.svg` → OK, `WT=ok NM=0`, `.glb` 21 KB valid (magic `glTF`, versi 2, generator `forma-core 0.4`), PNG 512×512 valid, SVG blueprint 77 KB. Waktu eval 91,70 ms.
- Tes 2 — pos ronda blocky (5 part: lantai, tiang ×4, atap, bangku, papan `text3d("RONDA")`): `eval --strict --scene` → semua part `WT=ok NM=0`, `.glb` 95 KB valid (5 mesh, 6 node), PNG 512×512 valid. Script + hasil ada di `examples/`.
- Detail lengkap: `references/TEST_LOG.md`.
- **Cargo native build: rustup + cargo 1.100.1 berhasil di-install di VM 5 Des 2026; `cargo build --release` LULUS (1 mnt 9 dtk, forma 0.4.5, biner 3,49 MB — lebih besar dari klaim README ~1,7 MB karena build lokal tidak di-strip/LTO; output flange byte-identik dengan WASM).**

**BELUM terverifikasi (jangan klaim sudah):**

- **Impor `.glb` hasil Forma ke Blender 5.3.0 di laptop user** — VM ini tidak punya Blender. glTF 2.0 adalah format impor native Blender, dan file hasil tes sudah divalidasi strukturnya (magic + chunk JSON ter-parse), tapi tampilan akhir di Blender + skala + material tetap harus dicek di laptop.
- **Semua angka benchmark di README upstream** (77× lebih cepat, token 3,49× lebih hemat, pass rate 95,5% vs 79,1% `bpy`, 12 model / 9 lab) — itu klaim proyek sendiri (self-reported), bukan hasil tes independen. Jangan dikutip sebagai fakta teruji.
- **MCP server** (`forma-3d-mcp`) — tidak dites di VM ini; Muse di sini tidak memakai MCP client. Jalur yang terverifikasi di sini hanya CLI via `npx`.

## Cara install / jalan

### Opsi 1 — Zero-install via npm (jalur yang terverifikasi di VM)

Butuh Node.js (VM ini: v24.22.1; README minta Node 22+ — tidak dites di bawah itu).

```bash
npx -y forma-3d eval --strict --out flange.glb --render flange.png --draw flange.svg flange.forma
```

Tidak ada install permanen; `npx` mengunduh paket `forma-3d` (WASM) saat pertama kali. Untuk pemakaian berulang:

```bash
npm install -g forma-3d   # atau: npm install forma-3d (lokal proyek)
forma-3d eval --strict --out part.glb script.forma
```

### Opsi 2 — Build biner native (Rust)

```bash
git clone https://github.com/wrong-nebula/forma.git
cd forma
cargo build --release
./target/release/forma eval --strict --out flange.glb --render flange.png --draw flange.svg script.forma
```

Butuh toolchain Rust (cargo). Di VM ini rustup ter-install 5 Des 2026 (cargo 1.100.1). Biner hasil build ~1,7 MB.

### Opsi 3 — MCP server (opsional, untuk Claude Code / Cursor / Codex)

```json
{ "mcpServers": { "forma": { "command": "npx", "args": ["-y", "-p", "forma-3d", "forma-3d-mcp"] } } }
```

4 tools: `eval`, `inspect`, `tx`, `export` (~900 token schema). **Tidak dipakai di workflow Muse ini** — dicatat hanya supaya tidak dikira tidak ada.

## Perintah CLI inti

```bash
forma spec                                  # referensi bahasa inti (~485 token)
forma spec --topic deform|curves|uv|remesh|scene
forma spec --gbnf                           # grammar GBNF (constrained decoding)
forma eval --strict --critique --scene --out scene.glb --render preview.png --draw blueprint.svg script.forma
forma inspect part.stl                      # invarian + fakta geometri (bidang, lubang, tebal dinding)
forma lint --json script.forma              # lint geometri + contact graph
forma render --out preview.png script.forma # render studio 4-view (~2,8 ms, tanpa GPU)
forma draw --out blueprint.svg script.forma # blueprint vektor berdimensi
```

**Aturan `--scene`:** untuk ekspor/render multi-part, SELALU pakai `--scene` (CLI) / `scene: true` (MCP). Tanpa itu, hanya part yang terakhir diubah yang diekspor. Jangan gabung part dengan `add()` hanya demi ekspor bareng — `--scene` mengekspor semua part bernama dengan materialnya utuh.

**Bacaan output `eval`:** `WT=ok NM=0` = watertight, 0 non-manifold — syarat lolos. `V`/`F` = vertex/face, `vol` = volume, `bbox`/`size` = ukuran, `g` = genus Euler. `--strict` otomatis rollback kalau hasil tidak manifold — jangan pernah menyerahkan mesh yang gagal `--strict`.

## Forma-Pipe — referensi singkat

Sintaks: `nama = expr | op | op` (multi-baris `|` didukung). **Z-up.** Angka default meter; `units("mm")` di awal script untuk mm (`.glb` di-scale ke meter saat ekspor; `.stl`/`.obj` mempertahankan unit model). Primitif berpusat di `(0,0,0)` kecuali `at=(x,y,z)` atau `z0=Z`.

**Primitif:** `box(sx, sy, sz, at=, z0=)` · `cyl(r, h, segs=32, axis=x|y|z)` (`segs=6` = segi enam) · `cone(r0, r1, h)` · `sphere(r)` · `torus(R, r)` · `pipe(ro, ri, h)` · `gear(teeth, module=, h=, bore=)` · `extrude2d([(x,y), ...], z0, z1, holes=)` · `revolve([(r,z), ...], segs=32)` · `loft([(z, [(x,y), ...]), ...], segs=24)` · `thread(r0, r1, pitch, turns)` · `arc_tube(...)` / `tube([(x,y,z), ...], r=)` · `text3d("TEKS", height=, depth=)` (teks 3D extrude — cocok untuk papan nama) · `load("file.glb|obj|stl")` (impor mesh existing).

**Operasi:** boolean `add(b, at=)` / `cut(b, at=)` / `intersect(b)` — `at=[...]` = batch CSG cepat. `bevel(edges, w, segs=)` dengan selector `vertical`, `top_rim`, `bottom_rim`, `outer_rim`, `sharp`, `all`. `shell(t, open_top=true)` · `subsurf(levels=, crease=)` (Catmull-Clark) · `extrude(faces, d)` / `inset(faces, amt, depth=)` (selector `top`, `bottom`, `sides`, `all`) · `mirror(x|y|z)` · `pattern_linear(n, step=)` / `pattern_radial(n, r=, axis=z)` · `decimate(ratio=)` (QEM, tetap watertight).

**Transform & penempatan:** `move(x, y, z)` · `rot(rx, ry, rz)` (derajat) · `scale(sx, sy, sz)` · `on(base)` (duduk rapi di atas part lain) · `align(x|y|z, min|center|max, val)` · `align_z0(z)`.

**Material & query:** `mat("nama", color=(r,g,b[,a]), metallic=, roughness=, alpha=, emissive=(r,g,b), emissive_strength=, transmission=, ior=, double_sided=)` — warna sRGB 0..1, otomatis dikonversi ke linear di `.glb`. `alpha=0.25` = tembus pandang; `transmission=0.85, ior=1.33` = kaca/air; `emissive` = lampu menyala. Query: `section(part, z)` (loop + luas penampang), `clearance(a, b)` (jarak minimum 3D), `del("nama")` (hapus part). Helper: skalar persisten, `def nama(p1, p2=default) = expr`, list comprehension `[expr for i in range(n)]`, prefix `_` untuk part sementara (tidak ikut ekspor scene).

**Topik lanjutan** (`forma spec --topic <nama>`): `deform` (bend/twist/taper), `curves` (bezier/nurbs/sweep), `uv` (unwrap/decimate), `remesh` (voxel/bisect), `scene` (ekspor multi-part).

## Workflow buat pipeline video user

Dipakai untuk **prototyping prop/set blocky** — BUKAN untuk karakter, rigging, wajah, atau animasi (semua itu tetap di Blender).

```
1. Tulis .forma untuk prop/set (angka dalam STUD — lihat skala di bawah)
2. npx -y forma-3d eval --strict --scene --out prop.glb --render prop.png prop.forma
3. Cek output: WT=ok NM=0 semua part, lalu lihat prop.png (preview 4-view)
4. Impor prop.glb ke Blender 5.3.0 di laptop → scale ×0.28 (stud→meter) → gabung ke scene
5. Lanjut pipeline biasa: frame → konfirmasi user → animasi → render
```

**Skala (penting):** Forma default meter, pipeline Roblox user pakai **stud (1 stud = 0,28 m)** dan karakter R15 setinggi 5,14 stud. Cara termudah: tulis angka Forma DALAM stud (misal lantai 4×3 stud), lalu setelah impor `.glb` ke Blender, scale objek ×0,28 — atau scale ×0,28 langsung di `bpy` saat impor. Jangan mencampur meter dan stud dalam satu script. **Skala impor ini belum dites end-to-end di Blender — verifikasi di laptop saat pertama kali pakai.**

**Sumbu:** Forma Z-up; `.glb` (glTF 2.0) Y-up. Importer glTF Blender mengonversi Y-up→Z-up otomatis — tapi cek orientasi atap/lantai di frame pertama sebelum lanjut.

**Contoh terverifikasi:** `examples/posronda.forma` — pos ronda 4,4×3,4×2,55 stud (lantai + 4 tiang + atap + bangku + papan `text3d("RONDA")`), hasil `.glb` + `.png` terlampir. `examples/flange.forma` — flange contoh README upstream.

## Kapan pakai Forma vs Blender langsung

**Pakai Forma kalau:**
- Prop/set parametrik yang diulang dengan ukuran beda (pagar, tiang, meja, rumah, papan nama) — ubah angka, eval ulang dalam milidetik.
- Part mekanis / boolean berat (lubang baut, enclosure, gear) — CSG Forma ketat-manifold + `lint` deterministik.
- Butuh preview cepat tanpa buka Blender (render PNG 4-view ~3 ms, tanpa GPU).
- Bikin aset di VM ini (tanpa Blender/GPU) untuk diimpor nanti.

**JANGAN pakai Forma, tetap Blender langsung kalau:**
- Karakter (R6/R15), rigging, armature, shape key, animasi — Forma tidak punya itu.
- Wajah/ekspresi, decal, tekstur lukis tangan — Forma hanya material warna + PBR sederhana.
- Bentuk organik / subdivision berat / sculpt — Forma polyhedral saja, tanpa NURBS (STEP ekspornya faceted, bukan analitik).
- Scene final + lighting + kamera + render Eevee — tetap Blender.

## Troubleshooting (dari SKILL.md upstream — belum semua dites di VM)

- **Through-cut:** silinder/box pemotong harus LEBIH TINGGI dari target (misal potong plat 0,4 dengan silinder tinggi 1,0) — kalau tidak, ambiguitas coplanar.
- **Sambungan `add()`:** tumpuk sedikit (~0,02 unit), jangan pas menempel di bidang nol-tebal.
- **Urutan bevel:** `bevel(vertical, w)` SEBELUM `shell(t)` supaya dinding dalam/luar bersih.
- **Banyak lubang:** satu `cut(..., at=[...])` dengan list koordinat, bukan `cut()` berantai.
- **Scene bersih:** prefix `_` untuk mesh sementara; `del("nama")` untuk hapus part basi.
- **Print-ready:** putuskan render vs print di awal; untuk print pakai `units("mm")` + `segs=64` di lubang/silinder terukur.
- **Strict:** jangan serahkan mesh gagal `--strict`; `tx(action="undo")` untuk revert.

## Batasan kritis — jujur

- **Repo umur 3 hari (dibuat 2026-12-02).** 122 commit dalam 3 hari = churn cepat; sintaks, grammar, dan nama tool bisa berubah. Kalau satu perintah di skill ini gagal di versi baru, cek `forma spec` dan README upstream dulu sebelum menganggap skill ini salah.
- **Benchmark = klaim proyek sendiri.** Semua angka "77× lebih cepat / 3,49× hemat token / 95,5% pass" berasal dari README upstream (12 model, 9 lab, vs Blender 5.3 `bpy`) — belum ada verifikasi independen. Yang terverifikasi di VM ini hanya: eval flange 91,70 ms dan pos ronda ~satu detik termasuk unduh paket, plus validitas file output.
- **Polyhedral saja.** Tidak ada NURBS, tidak ada rig/animasi, tidak ada simulasi. STEP ekspor = faceted (permukaan datar), bukan solid analitik.
- **Lisensi GPL-3.0-or-later.** Memakai Forma sebagai tool untuk menghasilkan mesh itu bebas (output karya user tetap milik user); yang kena GPL adalah kalau mendistribusikan ulang / memodifikasi kode Forma itu sendiri. Ini bukan nasihat hukum — kalau ragu, baca `LICENSE` di repo.
- **MCP server tidak dites** di VM ini; jalur terverifikasi hanya CLI `npx`.

## Skill terkait

blender (rangkaian + animasi + render final), blender-mcp / blender-mcp-bridge (otomasi Blender), roblox-animation + roblox-blender-animation + roblox-blender-video (karakter R15, proporsi stud, pipeline video), three-js / react-three-fiber (tiga dimensi web — `.glb` Forma juga bisa dipakai di Three.js), hyperframes (render motion graphics), ffmpeg (mux + QC).
