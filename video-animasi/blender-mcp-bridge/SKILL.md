# blender-mcp-bridge — MCP Bridge Blender Alternatif (3D-Print, Arsitektur, Record/Replay)

> **PANDUAN SAJA — tidak jalan di VM ini, butuh Blender 4.2+ di laptop + Python + `uv`. Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).**

## Apa itu

Server MCP alternatif yang menghubungkan coding agent / n8n / Claude ke Blender lewat **HTTP streamable** (bukan stdio). Terdiri dari dua komponen: add-on di dalam Blender (mesin eksekusi) + server bridge Python mandiri yang meneruskan perintah MCP ke add-on lewat socket TCP lokal.

- Repo resmi: https://github.com/seehiong/blender-mcp-bridge
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-02-13, **~146 stars**, 28 forks, **hanya 5 commit**, 5 release. Versi terakhir **v0.1.4 (13 Sep 2026)** — commit terakhir juga 13 Sep 2026, jadi sudah ~2,5 bulan tanpa update. Repo kecil dan muda; perlakukan sebagai alat eksperimental, bukan pengganti `blender-mcp` yang mapan.
- Jumlah tool: **106 menurut `docs/tools.md`** (103 diteruskan ke Blender + 3 dijawab lokal dari design rules). Catatan: deskripsi repo bilang 93, intro README bilang 98 — angkanya tidak konsisten antar halaman; yang paling rinci (tabel tool) bilang 106.

## Lisensi

**MIT.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Bedanya dengan `blender-mcp` (ahujasid) yang sudah ada

Bukan duplikat — ini server MCP yang berbeda dengan fokus berbeda:

| | `blender-mcp` (sudah ada) | `blender-mcp-bridge` (ini) |
|---|---|---|
| Transport | stdio (`uvx mcp-for-blender`) | **HTTP streamable** (`http://127.0.0.1:8008/mcp/`) — cocok untuk n8n |
| Fokus utama | Scene/objek/material/render umum + generate model AI (Meshy, Tripo, dsb.) | **Modeling, sculpting, arsitektur/MEP, material, dan persiapan 3D-print** |
| Fitur unik | AI model generation, World Labs | **Record/replay sesi** (`serve --record`, `play`), **Blender Studio** (editor visual Vite+React untuk mengedit & replay sesi), **design rules 3D-print** (`check_design`, `get_design_rules`), **cek & repair mesh printable** (`check_mesh_for_printing`, `repair_mesh`), **ekspor 3MF** multi-material, **reference-guided mesh coloring** untuk print multi-warna (Bambu AMS / Prusa MMU), AI Assistant panel dengan vision-verified loop |
| Setup | `uvx mcp-for-blender setup` (otomatis) | Manual: install add-on dari zip + `uvx blender-mcp-bridge serve` |
| Komunitas | ~36.089 stars | ~146 stars, 5 commit — jauh lebih kecil |

Pakai `blender-mcp` untuk kerja sehari-hari (scene, animasi, render). Pakai `blender-mcp-bridge` kalau butuh: rekam & replay sesi modeling sebagai makro parametrik, persiapan model untuk 3D-print (cek manifold, repair, 3MF), atau integrasi n8n lewat HTTP.

## Kebutuhan & kompatibilitas Blender 5.3.0

- Blender **4.0 minimum** menurut `bl_info`, tapi tool STL (`wm.stl_import` / `wm.stl_export`) butuh **4.2+** — jadi praktisnya **4.2+**.
- **Dikembangkan di Blender 5.0** (README, "Developed against 5.0"). **Belum ada klaim tes di 5.3.0** — keluarga 5.x yang sama dan API yang dipakai standar `bpy`, tapi verifikasi di laptop user sebelum dipakai di proyek; kalau ada error API 5.3, laporkan dan kembali ke `blender-mcp`.
- Python + package manager **`uv`** (server dijalankan lewat `uvx blender-mcp-bridge serve`, tanpa clone/virtualenv).
- Node.js + npm hanya kalau mau menjalankan Blender Studio dari source (`studio/`); server bridge sendiri sudah menyajikan Studio yang ter-build di `http://localhost:8008/studio/`.
- GPU: modeling/animasi ringan bisa tanpa GPU diskret; **render Cycles berat tetap butuh GPU**. AI Assistant panel butuh API key provider (Anthropic/Gemini/OpenRouter) — opsional, hanya untuk panel itu.
- Tanpa akun untuk inti; API key hanya untuk AI Assistant panel (opsional).

## Cara install & pakai (di laptop)

### 1. Install add-on Blender

1. Clone repo (atau unduh zip), zip folder `blender_mcp_addon` menjadi `blender_mcp_addon.zip`.
2. Di Blender: **Edit → Preferences → Get Extensions → Install from Disk...** (Blender 4.2+; di 4.0/4.1 lewat **Add-ons → Install...**), pilih zip, lalu aktifkan "Blender MCP".
3. Di viewport tekan `N` → tab **Blender MCP** → **Start MCP Server**.

### 2. Jalankan bridge

```bash
uvx blender-mcp-bridge serve
# Server di http://127.0.0.1:8008/mcp/
# Rekam sesi: uvx blender-mcp-bridge serve --record my_session.json --name "Building My House"
# Replay:    uvx blender-mcp-bridge play my_session.json
# Replay 1 branch + override parameter: uvx blender-mcp-bridge play my_session.json --branch sail_rig --param box_height=40
```

### 3. Arahkan client ke bridge (transport HTTP, bukan stdio)

```bash
# Claude Code
claude mcp add --transport http blender http://127.0.0.1:8008/mcp/
```

Claude Desktop (di `claude_desktop_config.json`, lewat shim `mcp-remote` karena Desktop hanya bisa stdio):

```json
{ "mcpServers": { "blender": {
  "command": "npx",
  "args": ["-y", "mcp-remote", "http://127.0.0.1:8008/mcp/", "--allow-http"]
} } }
```

n8n: node **MCP Client Tool** → HTTP Streamable Endpoint `http://localhost:8008/mcp`, Authentication: None, Tools: All.

### 4. Cek koneksi hidup

Minta agent: *"create a 20 mm cube and check whether it is printable"*. Kubus harus muncul di viewport Blender — kalau hanya muncul file STL tanpa apa pun di Blender, client tidak mencapai bridge.

## Tool yang tersedia (106, ringkas dari `docs/tools.md`)

| Kategori | Jumlah | Sorotan |
|---|---|---|
| Modeling | 48 | Primitif, boolean, modifier (BEVEL dengan kontrol edge, SCREW/lathe, SIMPLE_DEFORM twist/bend/taper), `create_curve` drafting 2D (garis + arc asli), `create_watertight_plate`, room shells |
| Reference Coloring & Texturing | 7 | `import_model_with_reference`, `setup_reference_camera`, `color_faces_by_rule` (assign material AMS/MMU), `project_and_bake_texture` (Cycles bake), `get_viewport_screenshot` |
| 3D-Print Preparation | 7 | `check_mesh_for_printing` (cek manifold), `repair_mesh`, `apply_voxel_remesh`, `add_model_base` (plinths/stands), import STL/OBJ/FBX/GLB, export STL/3MF/GLB |
| Materials | 7 | Material PBR, warna hex, assign tekstur |
| Collections | 7 | Buat/pindah/organisasi collection |
| Sculpting | 7 | Brush sculpt strokes + remeshing |
| Scene & Diagnostics | 4 | Info scene/objek, screenshot viewport, jarak |
| Animation | 4 | Keyframe, playback range |
| Lighting & World | 3 | Lampu, edit lampu, HDRI/sky/world |
| Camera | 3 | Kamera, look-at, kamera aktif |
| Rendering | 4 | Setup engine, render frame, `generate_views` (preview top/front/side/iso sekali panggil) |
| History / Undo | 2 | Undo / redo |
| Design Rules | 3 | `check_design`, `get_design_rules`, `list_design_topics` — dijawab lokal dari `data/design-rules.json`, tidak diteruskan ke Blender |

## Design rules 3D-print (sebelum modeling, bukan sesudah)

`data/design-rules.json` berisi aturan desain print (batas overhang, ketebalan dinding minimum, clearance) yang diekstrak dari video (tiap aturan mengutip video + detiknya). Tiga tool membacanya tanpa LLM/network:

- `check_design` — deskripsikan part dalam prosa, dapatkan aturan yang relevan.
- `get_design_rules` — filter berdasarkan keyword/topik/unit.
- `list_design_topics` — lihat dulu cakupan knowledge base-nya.

Perintah agent dengan benar: *"Call `check_design` for a snap-fit enclosure lid in PLA with a 0.4 mm nozzle, tell me the clearances it returns, then model to those numbers."* Tanpa instruksi eksplisit, agent akan melewatkannya.

Catatan jujur dari README: tiap aturan punya `value_source` — `source` (angka memang disebut di video yang dikutip) vs `default` (nilai FDM konvensional yang diisi karena sumber tidak menyebut angka). **Hanya ~10% aturan yang teruji sumbernya**; tool hanya mengembalikan yang teruji kecuali `allow_defaults=true`, dan melaporkan jumlah yang ditahan (`withheld`). Aturan ini bersifat advisory — tidak mengecek geometrimu; `check_mesh_for_printing` hanya memverifikasi mesh manifold, bukan apakah dua part saling pas; untuk itu ukur mating face-nya langsung.

## Blender Studio (editor visual sesi)

Studio adalah app Vite + React untuk memeriksa, mengedit, dan me-replay rekaman sesi — filter command per nama tool, tambah/edit command dengan validasi skema, edit argumen di JSON editor, reorder/delete, replay dari ActionBar (Play All / Play / Play to Active / Stop / Undo / Redo / Reset / Clear Scene), parameter global (`${nama}` + ekspresi aritmetika, mis. `${box_height} / 2`), branches (rentang command bernama yang bisa dijalankan terpisah), Command Timeline (diagram urutan command), dan Export JSON.

- Dari source: `cd studio && npm install && npm run dev` (http://localhost:5173) atau `npm run build` untuk production.
- Setelah build, bridge menyajikan Studio langsung di `http://localhost:8008/studio/` (tanpa `npm run dev`).
- **Demo mode tanpa bridge:** ada live demo di GitHub Pages; connection check selalu berjalan di browser user melawan `localhost` — tidak pernah melawan mesin pembuat halaman. Kalau tidak ada bridge, tampil "Offline" + tombol "Try Demo Mode" (opt-in, simulasi eksekusi, AI Assistant panel nonaktif).

## AI Assistant Panel (alternatif tanpa n8n)

Chat drawer di Studio (tombol 🤖) yang menggerakkan Blender dengan bahasa natural tanpa n8n. Multi-provider: Anthropic (Claude), Google (Gemini), OpenRouter. API key dibaca dari environment bridge (atau ditempel di panel, hanya tersimpan di browser). Fitur: upload STL langsung dari panel (disimpan di `BLENDER_ASSETS_DIR/uploads/` lalu diimpor otomatis), **vision-verified agent loop** (screenshot/render dilampirkan ke percakapan supaya model bisa melihat hasil editnya sendiri — menangkap geometri melayang/misalign yang verifikasi numerik saja lewatkan), dan semua tool call-nya tetap terekam (`serve --record`) sehingga percakapan AI menghasilkan `session.json` yang bisa di-replay.

## Kapan cocok / tidak cocok (proyek Muhammad)

**Cocok:**
- Rekam sesi modeling sebagai makro parametrik yang bisa di-replay/di-branch (mis. varian prop Roblox dengan `${param}` berbeda) — ini yang tidak dimiliki `blender-mcp`.
- Persiapan model untuk 3D-print: cek manifold, repair, 3MF multi-material, design rules.
- Integrasi n8n (transport HTTP) atau Studio visual untuk mengedit urutan command tanpa menulis ulang skrip.
- Reference-guided coloring untuk model multi-warna.

**Tidak cocok:**
- Kerja animasi Roblox sehari-hari — tetap pakai `blender-mcp` + `blender-skills` (repo ini animasinya minimal: 4 tool keyframe/playback saja, tanpa rigging/retarget/export Roblox).
- Shorts 10 detik reguler (HyperFrames/GSAP jauh lebih cepat).
- Render di VM ini — Blender tidak ada di VM.
- Jangan jadikan ini satu-satunya MCP Blender sebelum terverifikasi di 5.3.0 — komunitas kecil (146 stars, 5 commit, terakhir update Sep 2026).

## SOP keamanan

- Tes di folder/proyek Blender kosong dulu; jangan arahkan ke file `.blend` produksi sebelum paham tool-nya.
- Server bridge mendengarkan di `127.0.0.1:8008` dan add-on di socket TCP lokal `8888` **tanpa autentikasi** — jangan expose ke internet, hanya localhost.
- API key (Anthropic/Gemini/OpenRouter) hanya untuk AI Assistant panel — simpan di `.env` lokal, **jangan tulis secret/key/token apa pun di file proyek atau SKILL.md**.
- Pin versi/commit eksak dari repo (`v0.1.4` / commit `e1cdb2c`); jangan pakai `main` yang bergerak.
- Kalau mengubah kode add-on/server: di Blender `F3` → "Reload Scripts", restart server add-on (Stop → Start di N-Panel), restart bridge.
- Blender sendiri GPL — hasil karyamu (model/scene/render) tetap milikmu, tapi perhatikan GPL kalau mendistribusikan ulang add-on/skrip turunan kode Blender.
