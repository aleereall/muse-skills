# TEST_LOG — Forma di VM ini

Tanggal: 5 Des 2026. VM: Node v24.22.1, npm 10.9.4, tanpa GPU, tanpa Blender.

## Tes 1 — Flange contoh README (LULUS)

Perintah:

```bash
npx -y forma-3d eval --strict --out flange.glb --render flange.png --draw flange.svg flange.forma
```

Script (`examples/flange.forma`, dari README upstream):

```forma
flange = box(4, 2, 0.4)
  | mat("brushed_steel", color=(0.55, 0.68, 0.85), metallic=0.9, roughness=0.25)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
section(flange, 0.0)
```

Output (verbatim, dipotong):

```text
OK [91.70ms] parts=1
- flange: V=330 F=676 WT=ok NM=0 B=0 g=5 vol=2.576 bbox=[-2.00,-1.00,-0.20]..[2.00,1.00,0.20] size=[4.00,2.00,0.40]
  tags: back(2) bottom(174) front(2) left(2) right(2) side(320) top(174)
diff: +flange (vol=2.576)
query: section(flange, z=0.000): loops=6 area=6.4393 perim=21.4096 xy=[-2.000,-1.000]..[2.000,1.000] size=[4.000,2.000]
EXIT:0
```

File hasil: `flange.glb` 21.036 byte, `flange.png` 22.175 byte, `flange.svg` 77.089 byte.

## Tes 2 — Pos ronda blocky, 5 part (LULUS)

Perintah:

```bash
npx -y forma-3d eval --strict --scene --out posronda.glb --render posronda.png posronda.forma
```

Script: `examples/posronda.forma` (lantai 4×3, 4 tiang, atap, bangku, papan `text3d("RONDA")`; angka dalam stud).

Output (verbatim, dipotong):

```text
- bangku: V=8 F=6 WT=ok NM=0 B=0 g=0 vol=0.225 bbox=[-1.50,-0.25,0.50]..[1.50,0.25,0.65] size=[3.00,0.50,0.15]
- lantai: V=8 F=6 WT=ok NM=0 B=0 g=0 vol=2.400 bbox=[-2.00,-1.50,0.00]..[2.00,1.50,0.20] size=[4.00,3.00,0.20]
- papan: V=504 F=378 WT=ok NM=0 B=0 g=0 vol=0.012 bbox=[-0.72,-0.17,0.00]..[0.72,0.17,0.06] size=[1.45,0.35,0.06]
- pos: V=584 F=924 WT=ok NM=0 B=0 g=3 vol=5.233 bbox=[-2.20,-1.72,-0.00]..[2.20,1.70,2.55] size=[4.40,3.42,2.55]
- tiang: V=8 F=6 WT=ok NM=0 B=0 g=0 vol=0.088 bbox=[-0.10,-0.10,0.20]..[0.10,0.10,2.40] size=[0.20,0.20,2.20]
diff: +atap (vol=2.244); +bangku (vol=0.225); +lantai (vol=2.400); +papan (vol=0.012); +pos (vol=5.233); +tiang (vol=0.088)
EXIT:0
```

Validasi file (Python, baca header):

```text
posronda.glb magic= b'glTF' ver= 2 meshes= 5 nodes= 6 generator= forma-core 0.4
flange.glb  magic= b'glTF' ver= 2 meshes= 1 nodes= 1 generator= forma-core 0.4
posronda.png PNG OK, size= 512 x 512
flange.png   PNG OK, size= 512 x 512
```

File hasil: `posronda.glb` 95.908 byte, `posronda.png` 29.242 byte.

Catatan: part `pos` (hasil gabungan) punya genus g=3 — wajar untuk union beberapa part yang saling tumpang tindih; tetap `WT=ok NM=0`.

## Tes 3 — Install Rust + build native (cargo) — LULUS

- Awal: `cargo: command not found`, `rustc: command not found`.
- Install rustup (background, 5 Des 2026): selesai, `RUSTUP_EXIT:0`, `cargo 1.100.1`, `rustc` tersedia di `~/.cargo/bin/`.
- `git clone --depth 1 https://github.com/wrong-nebula/forma.git` + `cargo build --release`: **LULUS, 1 mnt 9 dtk, `BUILD_EXIT:0`**. Ter-compile: `forma-core v0.4.5`, `forma-lang v0.4.5`, `forma-mcp v0.4.5`, `forma-cli v0.4.5`. `./target/release/forma --version` → `forma 0.4.5`.
- Tes ulang flange dengan biner native: output IDENTIK dengan WASM — `V=330 F=676 WT=ok NM=0`, `.glb` 21.036 byte (sama persis), `.png` 22.175 byte (sama persis). Paritas native = WASM terkonfirmasi di VM ini.
- Catatan jujur: biner hasil `cargo build --release` lokal = **3.488.352 byte (~3,3 MB)**, BUKAN ~1,7 MB seperti klaim README. Build resmi proyek kemungkinan di-strip + LTO + musl static. Fungsional sama; angka ukuran biner jangan dikutip mentah-mentah.
- `--help` biner native mengonfirmasi permukaan CLI sesuai dokumentasi (`eval/lint/render/draw/inspect/spec/version`, flag `--scene/--strict/--unit/--critique/--json`, unit `m|cm|mm|um|in|ft`).

## Yang TIDAK dites

- Impor `.glb` ke Blender 5.3.0 (tidak ada Blender di VM).
- Ekspor `.obj` / `.stl` / `.step` / `.3mf` / `.blend`.
- MCP server `forma-3d-mcp`.
- Render `--view` selain default (quad 512×512).
