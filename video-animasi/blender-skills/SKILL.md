# blender-skills — 28 Workflow Blender 5.3 sebagai Skill Agen AI

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender 5.2 LTS+ di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Skrip-skripnya jalan di laptop lewat Blender headless atau lewat MCP di Blender yang sedang terbuka.**

## Apa itu

Kumpulan **28 skill agen AI untuk Blender 5.3** (EL4CTEO): seluruh pipeline 3D sebagai panduan + skrip Python (`bpy`) yang sudah dites di Blender asli — modeling, UV, PBR, baking, rigging, animasi, pakaian, rambut, environment, toon, optimasi game, export, rendering, video, cuaca, simulasi, dan QA. Bukan aplikasi Blender itu sendiri dan bukan server MCP — ini lapisan workflow di atas Blender.

- Repo resmi: https://github.com/EL4CTEO/blender-skills
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-14, **~3.615 stars**, 337 forks, 22 commit, 8 release. Versi terakhir **1.3.4 (2026-11-27)**. Aktif, tidak diarsipkan. Commit terakhir 2026-11-27 ("README: working Trendshift badge").
- Setiap skrip dites di Blender asli (79 tes headless menurut README; CI menguji Blender 5.2.3 dan 5.3.0).

## Lisensi

**MIT** (file `LICENSE`, © 2026 EL4CTEO). Gratis, termasuk untuk komersial. Batasan: atribusi tetap disertakan; tidak ada garansi. Blender sendiri berlisensi GPL — hasil karyamu (model/scene/render) tetap milikmu, tapi perhatikan GPL kalau mendistribusikan ulang add-on/skrip turunan kode Blender.

## Bedanya dengan skill Blender yang sudah ada

| Skill | Isinya |
|---|---|
| `blender` (sudah ada) | Panduan memakai **aplikasi Blender itu sendiri**: install, UI, render, `bpy` dasar |
| `blender-mcp` (sudah ada) | **Server MCP** (`ahujasid/mcp-for-blender`) yang menghubungkan agen ke Blender yang sedang terbuka — konektor, bukan workflow |
| `blender-skills` (**ini**) | **Kumpulan 28 workflow spesialis + skrip `bpy` teruji** yang jalan di atas Blender, lewat MCP (live) atau headless CLI. Tidak mengulang panduan Blender umum — fokusnya isi kumpulan ini: routing tugas → skill spesialis → skrip → verifikasi QA |

Ketiganya saling melengkapi, bukan duplikat: `blender` = aplikasinya, `blender-mcp` = kabelnya, `blender-skills` = resep kerjanya. Kalau mau render Roblox gaya capybluh, resepnya ada di sini (`blender-workflow-recipes`, `blender-export-pipelines` → preset Roblox).

## Kebutuhan

- Blender **5.2 LTS atau lebih baru** (diverifikasi di 5.3; user sudah pakai Blender 5.3.0 di laptop).
- Opsional: server MCP Blender (skill `blender-mcp`) untuk sesi live di Blender yang sedang terbuka; tanpa MCP, skrip jalan headless di background.
- GPU: modeling/animasi ringan bisa tanpa GPU diskret; **render Cycles yang berat butuh GPU** (CUDA/OptiX/Metal/HIP). EEVEE lebih ringan.
- Tanpa akun, tanpa API key, tanpa secret apa pun.

## Cara install & pakai (di laptop)

Install resmi (dari README):

```bash
git clone https://github.com/EL4CTEO/blender-skills
./blender-skills/install/install.sh        # macOS / Linux
.\blender-skills\install\install.ps1       # Windows
```

Install ke `~/.claude/skills` dan `~/.agents/skills` (dibaca Codex, OpenCode, Gemini CLI, Copilot, Cursor). Opsi: `--agent claude|codex|opencode|gemini|copilot|cursor|all`, `--project DIR`, `--skills a,b`, `--uninstall`. Atau plugin Claude Code:

```
/plugin marketplace add EL4CTEO/blender-skills
/plugin install blender-agent-skills@blender-agent-skills
```

### 28 skill di dalam repo

| Skill | Tugasnya |
|---|---|
| `blender-core` | **Mulai di sini**: menjalankan kode, routing tugas, aturan API 5.x |
| `blender-scene-setup` | Units, naming, collections, asset libraries |
| `blender-hardsurface-modeling` | Bevel, boolean, weighted normals |
| `blender-sculpting` | Sculpting organik |
| `blender-retopology-uv` | Retopology, UV, texel density |
| `blender-pbr-materials` | Material PBR yang benar dari tekstur |
| `blender-texturing` | Edge wear, grime, decal, trim sheets |
| `blender-texture-baking` | Normal, AO, curvature, ORM |
| `blender-geometry-nodes` | Procedural modeling dari JSON |
| `blender-character-rigging` | Rigify, skinning, skeleton game |
| `blender-facial-shapekeys` | ARKit 52 blendshape, viseme |
| `blender-animation` | Action, mocap retarget, loop check, root motion |
| `blender-clothing` | Pakaian yang mengikuti badan tanpa clipping |
| `blender-hair-grooming` | Rambut, fur, hair card game |
| `blender-game-optimization` | Budget, LOD, draw call |
| `blender-export-pipelines` | **Roblox, Unity, Unreal, Godot, web, USD** |
| `blender-rendering` | Cycles, EEVEE, batch rendering |
| `blender-lighting-lookdev` | Studio lighting, HDRI, turntable |
| `blender-stylized-npr` | Toon/anime shading, outline |
| `blender-environment-kits` | Terrain, hutan, modular kit |
| `blender-video-editing` | Video editing, camera tracking |
| `blender-simulation` | Rigid body, cloth, fluid |
| `blender-time-of-day` | Golden hour, malam, kabut, mood |
| `blender-weather-fx` | Hujan, salju, jalan basah, petir |
| `blender-addon-development` | Menulis ekstensi Blender |
| `blender-pipeline-automation` | Batch job, konversi file |
| `blender-asset-qa` | Cek Z-fighting, part melayang, normal, weight, tekstur |
| `blender-workflow-recipes` | Playbook lengkap (prop, karakter, Roblox, product shot) |

### Cara menjalankan skrip (pola resmi dari `blender-core`)

**Live lewat MCP** (`execute_blender_code`) — kerja langkah kecil; setiap panggilan MCP berjalan di namespace baru, jadi `import` ulang tiap panggilan:

```python
import sys, importlib; sys.path.insert(0, r"<skills_dir>/blender-asset-qa/scripts")
import qa_check; importlib.reload(qa_check); print(qa_check.run(objects=["Chair"]))
```

**Headless (agen dengan shell)** — hanya mencetak JSON (`@@JSON@@`):

```bash
python <skills_dir>/blender-core/scripts/run_in_blender.py --blend in.blend <script.py> -- --objects Chair --save out.blend
python <skills_dir>/blender-core/scripts/run_in_blender.py --expr "import bpy; print(len(bpy.data.objects))"
```

Bentuk mentah: `blender -b in.blend --factory-startup --python-exit-code 1 -P x.py -- args`. Setiap skrip mengekspos `run(**kw) -> dict` dan flag yang sama setelah `--`. **Panggilan pertama tiap sesi:** `scripts/env_report.py` (versi, engine, GPU, add-on, unit, color management, jumlah scene).

**Windows + Git Bash:** MSYS menulis ulang `//out.png` jadi `/out.png`. Awali dengan `MSYS_NO_PATHCONV=1` dan pakai path `$(cygpath -m ~/.claude/skills)/...` (atau pakai PowerShell).

## Aturan inti dari `blender-core` (wajib dipatuhi)

- **Data API di atas operator:** pakai `bpy.data`, `bmesh`, `mesh.attributes`, `foreach_get/set` dengan numpy. Operator bergantung konteks/seleksi dan banyak yang butuh 3D View (tidak ada di background mode). Kalau operator tak terhindarkan: `bpy.context.temp_override(...)` dan cek hasilnya `{'FINISHED'}`.
- **Node dicari dari `type`** (`n.type == "BSDF_PRINCIPLED"`), bukan dari nama — nama terlokalisasi.
- **Enum:** baca nilai valid via `[i.identifier for i in T.bl_rna.properties[p].enum_items]`; enum dinamis (`render.engine`, `view_transform`) bisa under-report — assign di dalam `try/except TypeError`.
- **Skala:** 1 unit = 1 m. Apply rotation/scale (`transform_apply`) sebelum bevel, modifier, rigging, physics, baking, dan export.
- **Jangan percaya nama default** ("Cube.001"). Simpan referensi objek, rename eksplisit, cari via `bpy.data.objects[name]`.
- **Sesi live adalah kerja user:** jangan `read_factory_settings`, jangan hapus data yang bukan buatanmu, simpan backup sebelum edit destruktif batch.
- **Mesh besar:** jangan `bpy.ops` per vertex — pakai numpy `foreach_get`.

## Perubahan API 5.x yang merusak tutorial lama

`action.fcurves` → channelbags · `scene.node_tree` → `scene.compositing_node_group` · `material.use_nodes` deprecated (material baru sudah punya node) · `mod["Socket_2"]` → `mod.properties.inputs.Socket_2.value` (5.2) · `BLENDER_EEVEE_NEXT` → `BLENDER_EEVEE` · Boolean `FAST` → `FLOAT` · bone layers → bone collections · `bl_info` add-on → extensions (`blender_manifest.toml`) · `bpy.props` tidak lagi bisa diakses dict (`scene["cycles"]`) · 5.3: compositor effects stack, glTF WebP → compressed-image options, VSE `EXPAND` → `RIPPLE`. Tabel lengkap: `references/api-changes-5x.md` di repo.

## Verifikasi (wajib sebelum bilang "selesai")

1. Angka, bukan kata sifat: laporkan tris, jumlah objek, material, dimensi (`ob.dimensions`), dan file output yang ditulis.
2. Jalankan `blender-asset-qa` sebelum delivery (Z-fighting, part melayang, normal, weight, tekstur).
3. Tes di repo: `python tools/validate_skills.py` (cek spec + budget token), `python tools/run_tests.py` (79 tes headless Blender; `BLENDER_EXE` untuk override path Blender).

## Kapan cocok / tidak cocok (proyek Muhammad)

**Cocok:**
- Proyek Roblox gaya capybluh ("In This Town, Everyone Has a Number"): rigging karakter R6 + export Roblox (`blender-export-pipelines`), animasi + loop check (`blender-animation`), QA sebelum render (`blender-asset-qa`), playbook end-to-end (`blender-workflow-recipes`).
- Rambut bacon: `blender-hair-grooming` (hair card) sebagai alternatif kalau import GLB Sketchfab terus gagal.
- Shot hero 3D / aset game-ready / environment (hujan, malam, kabut) untuk Shorts.
- Perhatian: aturan frame-by-frame tetap berlaku — skrip animasi dibuat dulu, frame dicek user, baru render penuh.

**Tidak cocok:**
- Shorts 10 detik reguler (HyperFrames/GSAP jauh lebih cepat).
- Render di VM ini — Blender tidak ada di VM.
- Bukan pengganti skill `blender` (dasar aplikasi) atau `blender-mcp` (koneksi live); ketiganya dipakai bersama.

## SOP keamanan

- Tes di folder/proyek Blender kosong dulu; jangan arahkan skrip ke file `.blend` produksi sebelum paham isinya — skrip Blender bisa menjalankan kode arbitrer.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md.
- File `.blend` pihak ketiga bisa berisi skrip auto-run — buka dengan "Trusted Source" dimatikan bila ragu.
- Pin versi/commit eksak dari repo; jangan pakai `main` yang bergerak.
- Render berat: mulai dari resolusi/fps rendah dulu, cek 1 frame, baru render penuh.
