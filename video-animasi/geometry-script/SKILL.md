# geometry-script — API Python untuk Geometry Nodes, Shader & Compositor Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender 5.2 atau lebih baru di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Tool-nya sendiri tidak butuh GPU; render tetap ikut kebutuhan scene seperti biasa.**

## Apa itu

**Geometry Script** adalah API Python untuk membuat Geometry Nodes — plus shader, material, world, dan compositor — dengan kode, bukan dengan menyeret node satu per satu di editor. Fungsi Python ber-decorator diubah menjadi node group sungguhan di Blender, jadi tree besar yang sudah tidak manageable di editor bisa ditulis, diedit, dan diorganisir sebagai kode — lalu tetap bisa di-tweak manual oleh orang lain karena hasilnya adalah node tree biasa.

- Repo resmi: https://github.com/carson-katri/geometry-script
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2022-11-13, **396 stars**, 35 forks, 76 commit, 4 rilis. Aktif, tidak diarsipkan.
- Lisensi: **GPL-3.0** (file `LICENSE`). Gratis, termasuk untuk komersial. Batasan: kalau mendistribusikan ulang kode turunan, harus tetap GPL-3.0 + menyertakan lisensi; hasil karyamu (model/scene/render) tetap milikmu.
- Syarat versi: **Blender 5.2 atau lebih baru** (tertulis eksplisit di README) — jadi **Blender 5.3.0 user terpenuhi**. Skill resmi di repo (`skills/geometry-script/SKILL.md`) punya seksi khusus "Blender 5.x scene snippets".
- Repo ini juga membawa **skill Claude Code resmi** (plugin marketplace) — skill ini adalah adaptasi Indonesianya untuk koleksi Muse.

## Bedanya dengan skill Blender yang sudah ada

| Skill | Isinya |
|---|---|
| `blender` (sudah ada) | Panduan memakai aplikasi Blender itu sendiri |
| `blender-mcp` (sudah ada) | Server MCP yang menghubungkan agen ke Blender yang sedang terbuka |
| `blender-skills` / EL4CTEO (sudah ada) | 28 workflow spesialis + skrip `bpy` teruji; `blender-geometry-nodes`-nya membangun tree prosedural dari JSON |
| `geometry-script` (**ini**) | **API Python bertipe yang meng-generate node tree** (geometry, shader, material, world, compositor) + loop kerja `agent.run` dengan laporan hasil dan statistik geometri. Bukan dari JSON, bukan klik node manual — tulis fungsi Python, tree-nya terbentuk |

Saling melengkapi: EL4CTEO memberi resep workflow, geometry-script memberi cara menulis tree-nya sebagai kode yang gampang diedit ulang. Untuk proyek Roblox gaya capybluh: scatter vegetasi/pohon di environment, material toon/anime lewat `geometry_script.shader`, dan glow compositor — semuanya sebagai skrip yang bisa diulang.

## Kebutuhan

- Blender **5.2+** di laptop user (5.3.0 sudah terinstall — cocok).
- Tanpa akun, tanpa API key, tanpa secret apa pun, tanpa langganan. Semua jalan lokal.
- GPU: tidak dibutuhkan oleh tool ini sendiri (hanya generate node tree). Render Cycles/EEVEE tetap ikut kebutuhan scene.
- Opsional: server MCP Blender (skill `blender-mcp`) untuk eksekusi live di Blender yang sedang terbuka; tanpa MCP, skrip jalan lewat `tools/run.py` di headless Blender.

## Cara install & pakai (di laptop)

Install resmi (dari README) — ekstensi Blender, bukan aplikasi terpisah:

1. Unduh ZIP yang cocok dengan versi Blender dari rilis `nightly` (mis. `geometry_script-1.0.0-blender-5.2.zip` — selalu ada build per versi Blender).
2. Blender > Preferences > Get Extensions > dropdown kanan atas > **Install from Disk...** > pilih ZIP. (Blender akan minta izin akses online dan menambah repositori Geometry Script.)
3. Atau lewat plugin marketplace Claude Code:
   ```
   /plugin install geometry-script --marketplace carson-katri/geometry-script
   ```
   Claude Code sebelum 2.1.275: `/plugin marketplace add carson-katri/geometry-script` dulu, lalu `/plugin install geometry-script@geometry-script`.

Dokumentasi lengkap: https://carson-katri.github.io (tautan "Documentation" di README).

## Pola kerja (loop resmi dari skill repo)

1. **Tulis skrip ke file `.py`**, bukan string inline — supaya edit berikutnya tinggal diff kecil.
2. **Jalankan lewat `agent.run`, baca laporan singkatnya.** Jangan `exec` mentah — traceback-nya ~10x lebih panjang.
   - **Blender MCP, Blender sedang terbuka:** `execute_blender_code` dengan
     ```python
     from geometry_script import agent
     agent.run("/abs/path/script.py", object="Name")
     ```
     Laporan kembali sebagai `stdout`.
   - **Blender MCP, tanpa window:** `execute_blender_code_for_cli` dengan `blend_file` + `result = agent.run("/abs/path/script.py", object="Name", echo=False)` (hanya mengembalikan `result`).
   - **Tanpa MCP:** `python3 tools/run.py script.py --object Name` (tambah `--blend file.blend` untuk mulai dari file).
3. **Perbaiki satu error yang dicetak**, lalu jalankan lagi. **Tebak, jalankan, perbaiki dari error** — lebih murah daripada membaca semua dok di depan.
4. **Cek hasil dari statistik laporan** (jumlah vertex/face/point/instance, bounds) dan peringatan node. Screenshot viewport hanya kalau yang penting adalah *kelihatannya* seperti apa.
5. **Live Edit:** kalau skrip dibuka di Text Editor Blender dengan Live Edit + auto-resolve aktif, menyimpan file langsung menjalankan ulang — lalu cukup panggil `agent.status()` untuk laporan run terakhir.

`agent.run` mencetak beberapa baris dan mengembalikan `{"ok": bool, "report": str}`: tiap tree yang dibangun (node, input, output), lalu geometri hasil evaluasi + peringatan node untuk tiap objek yang memakai tree itu. `object=` menempelkan tree terakhir ke objek itu (membuat objek kalau belum ada); `tree=` kalau mau menempel tree tertentu. Error tercetak sebagai `ERROR Type: message` + baris skrip yang gagal. `traceback=True` hanya kalau itu belum cukup.

## Menulis tree

```python
from geometry_script import *

@tree("Repeat Grid")
def repeat_grid(geometry: Geometry, width: int = 3, height: int = 3):
    mesh = grid(
        size_x=width, size_y=height,
        vertices_x=width, vertices_y=height,
    ).mesh
    points = mesh_to_points(mesh=mesh).points
    return instance_on_points(points=points, instance=geometry).instances
```

```python
@tree("Scatter Cubes")                       # nama group; dibangun ulang di tempat kalau sudah ada
def scatter_cubes(geometry: Geometry, count: int = 4, size: float = 0.3):
    mesh = grid(size_x=4.0, size_y=4.0, vertices_x=count, vertices_y=count).mesh
    points = mesh_to_points(mesh=mesh).points
    cube_mesh = cube(size=(size, size, size)).mesh     # tuple socket -> Combine XYZ
    lifted = set_position(geometry=points, offset=(0.0, 0.0, size * 2)).geometry
    return instance_on_points(points=lifted, instance=cube_mesh).instances
```

- **Input:** anotasi + default parameter menjadi input group: `Geometry`, `float`, `int`, `bool`, `str`, `Vector`, `Color`, `Rotation`, `Matrix`, `Menu`, `Object`, `Material`, `Collection`, `Image`, plus `Field[T]`, `Grid[T]`, `Vector2`. Kembalikan satu nilai, tuple, atau dict `{"Output Name": value}` untuk output bernama.
- **Fungsi node hanya menerima keyword argument** dan mengembalikan namedtuple output: `mesh_to_points(mesh=m).points`. Enum adalah string: `mode="FACES"`. Tipe (`data_type`, `input_type`) diinfer dari link — set manual hanya untuk override.
- **Aritmetika** (`+ - * / % **`, unary `-`) pada socket float/int/vector menambah node Math / Vector Math. Perbandingan (`< <= > >= == !=`) menambah node Compare dan memberi socket boolean: `z > 0.5`, `index().index % 2 == 0`. Gabungkan dengan `boolean_math`, bukan `and`/`or`/`not` atau `0 < x < 1`.
- Field seperti `position().position` dan `index().index` adalah socket biasa.
- **Memanggil fungsi `@tree` di dalam `@tree` lain** menambah group node. Yang ini menerima positional argument: `repeat_grid(geometry)`.
- **Build bersifat all-or-nothing:** kalau build gagal, tree sebelumnya (dan nilai input modifier-nya) dibiarkan utuh. Modifier mempertahankan nilai inputnya di tiap rebuild.
- **Nama yang menabrak builtin Python diberi underscore akhir:** `math_` (`math(...)` juga bisa, dan `math.pi` tetap modul math), `id_`, `object_`, `string_`.

### Zone

```python
@repeat_zone
def climb(geometry: Geometry, step: float, iteration: int):   # `iteration` = indeks
    return set_position(geometry=geometry, offset=(0.0, 0.0, step)).geometry, step * 2.0

@simulation_zone
def fall(geometry: Geometry, delta_time: float):
    return set_position(geometry=geometry, offset=(0.0, 0.0, -1.0)).geometry

@for_each_element(domain="POINT")
def per_point(index: int, radius: float):
    return ForEachResult(main={"scale": radius * 2.0},
                         generated=[{"geometry": uv_sphere(radius=radius).mesh}])

@closure_zone
def scale(x: float, factor: float = 2.0):
    return x * factor

@tree("Zones")
def zones(geometry: Geometry):
    climbed = climb(geometry, 1.0, iterations=4).geometry
    out = per_point(mesh_to_points(mesh=climbed).points, radius=0.25)
    value = scale.evaluate(scale(), 1.0, 3.0)
    return {"Geometry": fall(out.generated.geometry), "Value": value}
```

### Shader, material, world, compositor

Tiap jenis tree punya modul fungsi node sendiri; nama seperti `normal`, `mix`, atau `object_info` berarti node berbeda di tiap modul. Node yang dipakai di tree yang salah akan error dan menyebut modul yang benar.

```python
from geometry_script import *            # geometry nodes, @tree / @geometry
from geometry_script import shader as sh # @sh.shader, @sh.material, @sh.world
from geometry_script import compositor as comp

@sh.shader("Stripes")                    # shader node group: cara kerja sama seperti @tree
def stripes(color: Color = (0.9, 0.3, 0.1, 1.0), scale: float = 6.0):
    wave = sh.wave_texture(scale=scale)
    return sh.mix(data_type="RGBA", factor=wave.factor, a=color, b=(0, 0, 0, 1)).result

@sh.material("Gold")
def gold():
    return sh.principled_bsdf(base_color=(1.0, 0.77, 0.34, 1.0), metallic=1.0, roughness=0.2).bsdf

@sh.material("Striped")                  # tanpa parameter; kembalikan surface shader,
def striped():                           # atau {"surface": ..., "displacement": ...}
    return sh.principled_bsdf(base_color=stripes(scale=10.0)).bsdf

@sh.world("Studio", scene=True)          # scene=True menjadikan ini world scene
def studio():
    return sh.background(color=(0.05, 0.06, 0.08, 1.0)).background

@comp.compositor("Glow", scene=True)     # scene=True menjadikan ini compositor scene
def glow(strength: float = 0.3):
    image = comp.render_layers().image
    blurred = comp.blur(image=image, size=(20, 20)).image
    return comp.mix(data_type="RGBA", blend_type="SCREEN", factor=strength, a=image, b=blurred).result

@tree("Striped Cube")                    # memanggil @material mengembalikan Material
def striped_cube():
    return set_material(geometry=cube().mesh, material=striped()).geometry
```

`@repeat_zone` dan `@closure_zone` juga jalan di shader tree. `agent.run` melaporkan shader group, material, dan world — tapi `object=` hanya menempel geometry tree.

### Item node

Capture Attribute, Index/Menu Switch, Bundles, dan Format String menerima item sebagai keyword argument, `items=[...]`, atau `items={...}`, dan mengeksposnya by name: `capture_attribute(geometry=g, height=position().position).height`.

## Mencari node & memahami tree yang sudah ada (hemat konteks)

| Kebutuhan | Cara murah | Hindari |
|---|---|---|
| Cari node | `python3 tools/describe.py --search "points on faces"` atau `agent.search(...)` | grep `api/nodes.py` (9.000+ baris) |
| Socket sebuah node | `python3 tools/describe.py set_position mesh_to_points` atau `agent.describe(...)` | membaca source fungsi hasil generate |
| Node shader / compositor | `tools/describe.py --tree shader ...`, `agent.describe(..., tree="compositor")` | grep `api/shader_nodes.py` / `api/compositor_nodes.py` |
| Cek build | laporan `agent.run(...)` / `tools/run.py`, atau `agent.status()` setelah live-edit save | `exec` mentah dengan traceback panjang; screenshot |
| Pahami tree yang ada | `agent.describe_tree("Name")` (node group, material, atau world): mencetaknya sebagai pemanggilan Geometry Script, tanpa nilai default | dump `node_tree.nodes` / link |
| Pertanyaan API | file skill ini | buku di `book/` (lebih panjang) |
| Lihat hasil | statistik laporan dulu; lalu screenshot MCP `get_screenshot_of_area_as_image(area_ui_type="VIEW_3D", size_limit_in_bytes=200000)` | `get_screenshot_of_window_as_image` (seluruh window) |
| Pertanyaan `bpy` (bukan node) | MCP `search_api_docs` / `get_python_api_docs` | menebak, atau dump `dir()` panjang |

Jelaskan hanya node yang belum yakin, beberapa sekaligus dalam satu panggilan. Kebanyakan nama node adalah nama UI-nya dalam snake_case — dan error akan memberitahu kalau salah.

## Error dan artinya

| Error | Perbaikan |
|---|---|
| `unexpected keyword argument 'offest'. Did you mean 'offset'?` | Perbaiki nama keyword. |
| `...Outputs has no output 'geometry'; available: ['points']` | Pakai nama output yang terdaftar. |
| `has no 'vector' output with its current settings {'operation': 'DOT_PRODUCT'}; available: ['value']` | Mode itu mengeluarkan output lain; pakai output yang terdaftar atau ubah setting. |
| `Cannot set ...mode to 'VERTEX'. Expected one of [...]. Did you mean 'VERTICES'?` | Pakai nilai yang terdaftar. |
| `has no 'x' input with its current settings {...}` | Input itu hanya ada di mode/tipe lain. |
| `Invalid links ... cannot take ... Set the node's type, one of: ...` | Tipe socket salah, atau set `data_type=`/`input_type=`. |
| `takes 0 positional arguments` | Fungsi node hanya keyword. |
| `NameError: name 'foo' is not defined` | Nama node salah: jalankan `tools/describe.py --search foo`. |

Hati-hati: Blender diam-diam mengonversi sebagian tipe (float → vector, bool → float), jadi link dengan jenis yang salah tetap bisa ter-build. Cek statistik hasilnya.

## Snippet scene Blender 5.x

- Menempel manual: `mod = obj.modifiers.new("GS", "NODES"); mod.node_group = bpy.data.node_groups["Name"]` (`agent.run(..., object=...)` melakukan ini untukmu).
- Nilai input modifier: `getattr(mod.properties.inputs, socket.identifier).value = 5.0`, dengan `socket = mod.node_group.interface.items_tree["Height"]`. Bentuk lama `mod["Socket_1"]` **tidak lagi jalan di Blender 5**.

## Verifikasi (wajib sebelum bilang "selesai")

1. Laporan `agent.run`: `ok: true`, statistik geometri masuk akal (vertex/face/point/instance, bounds), nol node warning yang belum dijelaskan.
2. Tree hasil build dibuka di editor Geometry Nodes dan terlihat benar — nama node group sesuai `@tree("...")`.
3. Render 1 frame preview (EEVEE, resolusi rendah) sebelum render penuh — aturan frame-by-frame tetap berlaku.
4. Untuk proyek Roblox: jalankan `blender-asset-qa` (skill `blender-skills`) sebelum export.

## Kapan cocok / tidak cocok (proyek Muhammad)

**Cocok:**
- Scatter prosedural: pohon/vegetasi/rumput/batu di environment Shorts Roblox (ganti kerja manual menaruh objek satu per satu).
- Material prosedural via `geometry_script.shader` — mis. material toon/anime, emas, garis-garis — sebagai kode yang bisa dipakai ulang antar scene.
- Node tree besar yang sudah susah diedit manual (tree environment, efek hujan, layout kota) — tulis sebagai fungsi, rebuild kapan saja.
- Compositor glow / grade sederhana sebagai kode (`@comp.compositor`).
- Tree yang sama dipakai di banyak objek dengan parameter berbeda (input group = parameter fungsi).

**Tidak cocok:**
- Satu-dua node sederhana — lebih cepat klik manual di editor.
- Shorts 10 detik reguler (HyperFrames/GSAP jauh lebih cepat).
- Render di VM ini — Blender tidak ada di VM.
- Bukan pengganti `blender-geometry-nodes` EL4CTEO kalau yang dibutuhkan adalah resep workflow lengkap + skrip `bpy` teruji; keduanya dipakai bersama.

## SOP keamanan

- Tes di file `.blend` kosong dulu; jangan arahkan skrip ke file produksi sebelum paham isinya — skrip Blender bisa menjalankan kode arbitrer.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md.
- File `.blend` pihak ketiga bisa berisi skrip auto-run — buka dengan "Trusted Source" dimatikan bila ragu.
- Pin versi/commit eksak dari repo; jangan pakai `main` yang bergerak.
- Modul node (`api/nodes.py` dll.) di-generate dari Blender yang terinstall — kalau pindah versi Blender, regenerate (atau install ulang ZIP build untuk versi itu).
