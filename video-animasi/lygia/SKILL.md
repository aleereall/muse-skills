# LYGIA — Library Shader Granular Multi-Bahasa

> **PANDUAN SAJA — ini library berupa file teks shader, bukan aplikasi. Tidak ada yang bisa "dijalankan" di VM ini (shader butuh GPU/browser dengan WebGL/WebGPU untuk dieksekusi; VM ini tanpa GPU, tanpa Chrome, RAM ~600 MB). Yang bisa dilakukan di VM: membaca, me-resolve `#include`, dan membundle kode shader sebagai teks untuk dipakai di laptop.**

## Apa itu

LYGIA adalah library shader granular multi-bahasa — diklaim sebagai "the biggest shader library". Satu fungsi = satu file, tersedia dalam GLSL, HLSL, Metal (MSL), WGSL, WESL, dan CUDA (sebagian juga TSL/OSL). Fungsi-fungsinya bisa dipakai ulang untuk prototyping, porting antar engine, dan shipping — tinggal `#include` fungsi yang dibutuhkan, lalu pakai.

- Repo resmi: https://github.com/patriciogonzalezvivo/lygia
- Website / browser fungsi: https://lygia.xyz — Contoh: lihat `EXAMPLES.md` di repo
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2021-04-06, ~3.544 stars, 229 forks, 1.813 commit, 12 release, 19 tag. Rilis terbaru 1.4.1 (7 Feb 2026); commit terakhir 24 Okt 2026 ("marble"). Aktif dan dirawat bertahun-tahun.
- Dibuat dan dirawat Patricio Gonzalez Vivo, dibangun di atas karya Inigo Quilez, Morgan McGuire, Alan Wolfe, Matt DesLauriers, dan lainnya.

## Lisensi — BACA INI DULU, KOREKSI PALING PENTING

**LYGIA BUKAN gratis untuk komersial.** Dual-licensed:

- **Prosperity Public License 3.0.0** (file `LICENSE.md`, terverifikasi langsung): boleh dipakai dan dibagikan **untuk tujuan nonkomersial secara gratis**, dan **untuk tujuan komersial hanya dalam masa trial 30 hari** ("Limit your use of this software for commercial purposes to a thirty-day trial period" — satu masa trial per perusahaan, bukan per orang). Penggunaan personal untuk riset/eksperimen/hobi tanpa aplikasi komersial yang diantisipasi tidak dihitung komersial; begitu juga pemakaian organisasi nirlaba/pendidikan/pemerintah.
- **Patron License** (https://lygia.xyz): sponsor dan kontributor otomatis masuk Patron License dan boleh mengabaikan aturan nonkomersial di atas. Jalan pintasnya: buat PR atau berlangganan GitHub Sponsors.
- **Lisensi komersial permanen** per versi spesifik juga bisa dibeli (tanya langsung ke patriciogonzalezvivo@gmail.com).

**Artinya buat user: video Shorts yang dimonetisasi = penggunaan komersial.** Pakai fungsi LYGIA di shader untuk video yang diupload ke channel monetisasi berarti melewati masa trial 30 hari = butuh Patron License (jadi sponsor/kontributor) atau lisensi komersial permanen. Jangan anggap "open source = gratis dipakai di video monetisasi" — klaim itu SALAH untuk LYGIA. Untuk belajar, eksperimen, dan video non-monetisasi, gratis tanpa batas.

GitHub sendiri menandai lisensinya "Other (NOASSERTION)" — bukan MIT/Apache, jangan disamakan.

## Kebutuhan

- **GPU:** shader dieksekusi di GPU — di browser (WebGL/WebGPU), di engine (Unity, Unreal, three.js, TouchDesigner, ComfyUI, p5, openFrameworks, dsb), atau via `glslViewer`. Tanpa GPU, shader tidak bisa dites visual; yang bisa dites di VM hanya resolve/bundling teks.
- **Tidak butuh API key, akun, atau secret apa pun.** Library-nya file teks biasa (~9 MB+ dengan history git; `degit` tanpa history lebih kecil).
- Environment harus bisa me-resolve `#include` — atau pakai server LYGIA (lihat bawah).

## Cara install & pakai

### Opsi A — Lokal (clone / submodule / degit)

```bash
git clone https://github.com/patriciogonzalezvivo/lygia.git
# atau sebagai submodule:
git submodule add https://github.com/patriciogonzalezvivo/lygia.git
# atau tanpa history git (lebih kecil):
npx degit https://github.com/patriciogonzalezvivo/lygia.git lygia
```

Pangkas library ke satu bahasa saja kalau ukurannya mengganggu:

```bash
python prune.py --all --keep glsl
```

Ada juga bundle npm untuk proyek npm, dan plugin bundler: vite glsl plugin, esbuild glsl plugin, webpack glsl plugin (tautan di README resmi).

### Opsi B — Server LYGIA (tanpa install, buat CodePen/Observable)

```html
<script src="https://lygia.xyz/resolve.js"></script>
<!-- atau sebagai ES module -->
<script type="module">
    import resolveLygia from "https://lygia.xyz/resolve.esm.js"
</script>
```

```js
// Sync, satu include per panggilan:
vertSource = resolveLygia(vertSource);
fragSource = resolveLygia(fragSource);

// ATAU async, semua include paralel:
vertSource = resolveLygiaAsync(vertSource);
fragSource = resolveLygiaAsync(fragSource);

// Lalu pakai source yang sudah ter-resolve:
shdr = createShader(vertSource, fragSource);
```

Bisa pin versi lama: `#include "lygia/v1.0/math/decimation.glsl"` atau `lygia/v1.2.1/...`.

### Pola kanonik — pakai fungsi di shader (dari README resmi)

```glsl
#ifdef GL_ES
precision mediump float;
#endif

uniform vec2    u_resolution;
uniform float   u_time;

#include "lygia/space/ratio.glsl"
#include "lygia/math/decimate.glsl"
#include "lygia/draw/circle.glsl"

void main(void) {
    vec3 color = vec3(0.0);

    vec2 st = gl_FragCoord.xy/u_resolution.xy;

    st = ratio(st, u_resolution);

    color = vec3(st.x,st.y,abs(sin(u_time)));

    color = decimate(color, 20.);

    color += circle(st, .5, .1);

    gl_FragColor = vec4(color, 1.0);
}
```

Aturannya sederhana: `#include` fungsi yang dibutuhkan, lalu panggil seperti fungsi biasa.

### Katalog fungsi (kategori di repo)

| Kategori | Isi |
| --- | --- |
| `math/` | Fungsi & konstanta matematika umum: `PI`, `SqrtLength()`, dsb. |
| `space/` | Operasi spasial: `scale()`, `rotate()`, `ratio()`, dsb. |
| `color/` | Operasi warna: `luma()`, `saturation()`, blend mode, palet, konversi color space, tonemap |
| `animation/` | Operasi animasi: easing |
| `generative/` | Fungsi generatif: `random()`, `noise()`, `fbm()`, `voronoi`, dsb. |
| `sdf/` | Signed Distance Field: bentuk, operasi boolean SDF |
| `draw/` | Fungsi gambar: `digits()`, `stroke()`, `fill()`, `circle()`, dsb. |
| `sample/` | Operasi sampling tekstur |
| `filter/` | Filter: berbagai blur, mean & median filter |
| `distort/` | Operasi distort sampling |
| `lighting/` | Model pencahayaan forward/deferred/raymarching |
| `geometry/` | Geometri: intersection, struktur akselerasi AABB |
| `morphological/` | Filter morfologi: dilasi, erosi, alpha & poisson fill |
| `simulate/` | Simulasi (mis. `marble`, `RayleightTaylor` — commit terbaru) |

### Perilaku bisa diubah dengan `#define` (desain granular)

Contoh dari README — gaussian blur default 1D dua pass; mau kernel 2D satu pass:

```glsl
#define GAUSSIANBLUR_2D
#include "filter/gaussianBlur.glsl"

void main(void) {
    ...
    vec2 pixel = 1./u_resolution;
    color = gaussianBlur(u_tex0, uv, pixel, 9);
    ...
}
```

Bahkan fungsi sampling-nya bisa diganti:

```glsl
#include "lygia/sample/clamp2edges.glsl"
#define GAUSSIANBLUR_SAMPLER_FNC(TEX, UV) sampleClamp2edge(TEX, UV)
```

Detail prinsip desain: `DESIGN.md`. Aturan kontribusi: `CONTRIBUTE.md`.

### Fungsi yang paling relevan buat video user

- **`generative/` — noise, fbm, voronoi:** tekstur awan, asap, air, grain film, latar organik bergerak. (Ingat aturan user: awan digambar sebagai bentuk utuh ber-outline gelombang, bukan lingkaran bertumpuk — SDF + fbm LYGIA bisa membentuk gumpalan awan organik yang tepat.)
- **`sdf/` + `draw/` — bentuk & teks:** gambar bentuk prosedural (lingkaran, kotak, garis, digit) langsung di shader — cocok untuk diagram dan elemen motion graphics yang tajam di resolusi berapa pun.
- **`animation/` — easing:** easing siap pakai di dalam shader, konsisten dengan easing GSAP di playbook motion graphics.
- **`color/` — palet, blend, tonemap:** samakan look (3 warna + 1 aksen) di semua shot; tonemap untuk hasil akhir yang sinematik.
- **`filter/` — blur dkk:** gaussian blur untuk motion blur / depth of field di dalam shader.

## Cara pakai di workflow video user

1. **HyperFrames + WebGL:** shader kustom didukung HyperFrames via adapter Three.js/WebGL dan event `hf-seek` — `window.addEventListener("hf-seek", (e) => draw(e.detail.time))`. Tulis shader dengan `#include` LYGIA, resolve jadi satu source string (server `lygia.xyz` atau bundle lokal), lalu gambar per frame di waktu `e.detail.time`. Ini membuat shader **seekable dan deterministik** (waktu dari playhead, bukan `Date.now()`).
2. **three.js / React Three Fiber:** pakai sebagai `ShaderMaterial` / `RawShaderMaterial` dengan source yang sudah ter-resolve.
3. **glslViewer / glsl.app / Shadertoy-style:** prototyping cepat sebelum masuk video.
4. **Blender:** shader GLSL LYGIA tidak langsung dipakai di Blender (Blender pakai node/OSL) — jangan paksa; LYGIA untuk jalur web/GPU, bukan jalur Blender.

**Peringatan determinisme:** fungsi `random()`/`noise()` LYGIA berbasis hash dari koordinat/waktu — deterministik untuk input yang sama, bagus untuk video. Tapi jangan pakai `u_time` dari jam dinding; selalu dorong waktu dari playhead/timeline (HyperFrames `hf-seek`, atau uniform `u_time` yang dihitung dari nomor frame: `t = frame / fps`).

## Kapan cocok / tidak cocok

**Cocok:**
- Latar prosedural bergerak (awan fbm, asap, air, grain) untuk Shorts — tajam di 4K, ringan, tanpa aset gambar.
- Bentuk SDF + teks prosedural untuk diagram motion graphics.
- Easing, palet, dan tonemap yang konsisten antar shot.
- Porting shader antar engine/bahasa (GLSL → WGSL → HLSL) tanpa tulis ulang.

**Tidak cocok:**
- Video 2D SVG/DOM murni tanpa WebGL — menambah shader hanya menambah beban tanpa nilai.
- VM ini: tidak bisa mengeksekusi/melihat hasil shader (tanpa GPU/Chrome).
- Video monetisasi tanpa lisensi yang benar — ingat batasan Prosperity License di atas (trial komersial 30 hari, lalu butuh Patron/lisensi komersial).
- Blender: bukan jalur LYGIA.

## Integrasi yang sudah ada (klaim README)

Unity, Unreal, Minecraft, three.js, npm, Max/MSP, TouchDesigner, ComfyUI, p5.js, openFrameworks, Figma, Observable, glslViewer, OGL, React Three Fiber, Fabric, OSSIA, LaForge, Synesthesia, glsl.app, Shader App. Integrasi = lingkungan yang bisa me-resolve `#include` LYGIA, bukan dukungan resmi yang dijamin — cek integrasi masing-masing sebelum mengandalkan.

## SOP keamanan

- Tes shader di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Jangan resolve `#include` dari server yang tidak dikenal — pakai clone lokal atau `lygia.xyz` resmi saja (resolve server = kode shader diunduh dan dieksekusi di GPU; sumber tak dikenal = risiko).
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Kalau shader dipakai di video monetisasi, urus dulu Patron License / lisensi komersial — jangan tunggu setelah publish.
