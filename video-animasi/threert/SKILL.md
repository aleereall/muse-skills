# ThreeRT — Path Tracing Real-Time dengan API gaya three.js

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh GPU dengan hardware ray tracing (Metal/Vulkan) dan klien macOS 14+ Apple Silicon / iOS 17+, atau build dari source (Rust + Node 24 + Bun). Jangan coba install atau render di VM ini (tanpa GPU, tanpa Chrome, RAM ~600 MB).**

## Apa itu

Engine path tracing real-time di balik API gaya three.js. Tulis scene seperti biasa di three.js, dan setiap cahaya di dalamnya di-trace di hardware ray-tracing GPU — bayangan, bounce light, refleksi, dan permukaan bercahaya yang menerangi ruangan — tanpa shadow map, light probe, lightmap, atau baking. Klaim resmi: 60 fps di scene produksi dengan kamera bergerak, di laptop (Apple M3 Max).

- Repo resmi: https://github.com/meshy-dev/ThreeRT
- Website/docs: https://threert.dev — Aplikasi/game: https://threert.app
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-11-10 (diekstrak dari repo lain; PR #1–#139 di docs merujuk ke repo lama itu), ~778 stars, 61 forks, 291 commit, 0 release, 0 tag. Sangat muda (umur ~3 minggu) tapi sangat aktif — push terakhir akhir November 2026.
- Repo ini juga membawa skill resminya sendiri: `.claude/skills/threert-scene-authoring` (photo-referenced scene authoring dengan coding agent).

**Bukan sekadar renderer — ini game runtime.** Scene code dan game logic jalan di dalam engine, dan file scene yang sama bisa jalan sebagai three.js biasa di browser mana pun (fallback raster). Paketnya:

| Paket | Isi |
| --- | --- |
| `@threert/scene` | API scene gaya three.js: mesh, material PBR, lights, model glTF, physics, volumes |
| `@threert/gameplay` | Game: state, transactional handlers, world handlers, frame scripts; input, HUD; deterministik dan replayable |
| `@threert/voxel` | Level voxel yang bisa hancur: ledakan, potongan, dan pecahan yang jadi rigid body |

## Lisensi

**MIT untuk kode engine.** Gratis untuk komersial, tanpa batas ukuran tim. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

**KOREKSI — "semua open source" itu SALAH untuk proyek ini:**
- Klien macOS/iOS-nya **gratis tapi closed source** (README bilang "Download ThreeRT" — kliennya bukan open source).
- Aset demo (Bistro Amazon Lumberyard, Beeple's Zero-Day) berlisensi **CC BY 4.0** dengan syarat atribusi sendiri — bukan MIT, dan tidak boleh dipakai tanpa atribusi.
- Jadi yang MIT hanyalah kode engine + paket npm-nya. Kalau pakai scene demo Bistro/Zero-Day di video, cantumkan atribusi CC BY 4.0.

## Kebutuhan

- **GPU dengan hardware ray tracing WAJIB untuk real-time:** ray query hardware di Metal (Apple Silicon) atau Vulkan (NVIDIA RTX / AMD RDNA). Di GPU tanpa itu, engine pakai software BVH — jalan, tapi jauh lebih lambat dan bukan 60 fps.
- **Klien siap pakai hanya macOS 14+ (Apple Silicon) dan iOS 17+. Belum ada klien Windows/Linux.** Laptop user (RTX 3050, Windows) tidak bisa pakai klien unduhan — jalurnya build dari source (lihat bawah) atau pakai paket npm untuk types/test saja.
- Build dari source: Rust, Node 24, dan Bun.
- Tidak butuh API key, akun, atau secret apa pun.

## Cara install & pakai

### 1. Main dan bikin game (macOS / iOS)

```bash
threert create my-game
cd my-game
threert dev        # bundle tiap save, sajikan ke semua klien di jaringan, cetak QR code untuk HP
```

`threert` CLI ikut di dalam aplikasi Mac. Alamat yang sama di browser mana pun menampilkan game sebagai three.js biasa.

### 2. Pakai paket npm (types, test, atau build pipeline sendiri)

```bash
npm install @threert/scene @threert/gameplay
```

### 3. Pola kanonik — hello world (dari README resmi)

```ts
import { Scene, PerspectiveCamera, Mesh, BoxGeometry, MeshStandardMaterial, DirectionalLight, SkyAtmosphere } from "@threert/scene";

export default function build() {
  const scene = new Scene();

  const sun = new DirectionalLight(0xffffff, 90000).setSunAngles(28, 100); // lux
  scene.add(sun);

  scene.environment = new SkyAtmosphere({ sun });

  const plaster = new MeshStandardMaterial({ color: 0xd9d4cc, roughness: 0.92 });

  const wall = new Mesh(new BoxGeometry(6.6, 3, 0.3), plaster);
  wall.position.set(0, 1.5, -3.15);
  scene.add(wall);

  // ... sisa ruangan: lantai, jendela, sofa, lampu

  const camera = new PerspectiveCamera(58, 16 / 9, 0.05, 200);
  camera.position.set(-2.3, 1.45, 2.4);
  camera.lookAt(1.0, 0.9, -1.2);
  scene.add(camera);

  return { scene, camera };
}
```

File lengkapnya: `scenes/sun-room.ts` di repo. Perhatikan: cahaya pakai **satuan fisik** — matahari 90.000 lux, permukaan emissive adalah sumber cahaya. Tidak ada lagi "atur intensitas sampai kelihatan bagus".

### 4. Build engine dari source + render still

```bash
npm install && bun scripts/setup.ts      # aset -> asset store mesin, lalu unduh yang kurang
node tools/build-scenes.ts                # scenes/*.ts + games -> out/bundles/<id>.js
bun renderer/build.ts                     # -> renderer/target/release/threert-render

# Mainkan game di jendela:
renderer/target/release/threert-render play out/bundles/light-room.js

# Render SATU scene jadi gambar (ini jalur yang relevan buat video!):
renderer/target/release/threert-render render out/bundles/cornell-box.js -o out/cornell.png --spp 32

# Scene yang sama di three.js, di browser:
node tools/open.ts scenes/bistro.ts
```

Di jendela: drag = orbit, klik kanan drag = pan, scroll = zoom, WASD/QE = terbang, `R` = reset, `P` = snapshot.

Opsi `play`/`live`: `--quality` (`auto`, `native`, `quality`, `balanced`, `performance`, `ultra-performance`), `--reconstruction` (`builtin`, `auto`, upscaler `fsr` / `metalfx` / `dlss`, denoiser gabungan `metalfx-denoised` / `dlss-rr`), `--latency`. FSR 1 juga jalan di WebGPU; **DLSS butuh build SDK NVIDIA opt-in; MetalFX butuh hardware Apple yang didukung.**

### 5. Demo yang ada di repo

| Demo | Isi | Jalankan |
| --- | --- | --- |
| **Light Room** | Game kecil: klik koin, lantai, bola, peti, dinding | `threert-render play out/bundles/light-room.js` |
| **Bistro** | Bistro Amazon Lumberyard di malam hari: slice, distrik, 150 pejalan + 60 van | `games/bistro-slice`, `bistro-district`, `bistro-crowd` |
| **Zero-Day** | Beeple's Zero-Day (Measure One), beranimasi | `games/zero-day` |
| **Tokyo** | Shinjuku & Shiba dari model kota PLATEAU, time-of-day live | `games/tokyo`, `tools/tokyo` |
| **Voxel level** | Kota voxel yang bisa hancur: ledakan, potongan, gedung runtuh berkeping-keping, debu & asap | `games/voxel-level`, `docs/VOXEL.md` |
| **Showreel** | Bola bercahaya menuruni tangga, wrecking ball menembus menara bata bercahaya, 400 lampion | `games/showreel` |

### 6. Perbandingan resmi vs three.js (docs/COMPARE.md)

Scene Bistro malam, 1280×720, di Mac yang sama; referensi = render offline unbiased (4.096 samples per piksel, tanpa denoiser); error diukur ΔE (lebih kecil = lebih mirip):

| | Frame cost | Error vs referensi |
| --- | --- | --- |
| **ThreeRT, live** | 15,5 ms (60 fps) | **3,4** |
| three.js, WebGPU + SSGI + SSR + TRAA | 34,7 ms (29 fps) | 10,1 |
| three.js, WebGL tuned | 15,9 ms (60 fps) | 12,1 |

Kejujuran resmi yang dicatat README sendiri: three.js menggambar scene kecil dalam ~1 ms — ThreeRT menang di kualitas cahaya scene besar, bukan di semua hal.

## Peringatan determinisme (PENTING untuk video)

- **Gameplay-nya deterministik dan replayable** (klaim paket `@threert/gameplay`) — bagus untuk game.
- **Path tracer-nya stokastik secara alami:** gambar konvergen dari sampel (`--spp`). Satu still dengan `--spp` tetap mestinya reproduksibel, tapi **tidak ada janji resmi frame-exact untuk video**. Jangan anggap render video dari ThreeRT deterministik sebelum dibuktikan.
- SOP sebelum dipakai di video: render still yang sama dua kali dengan `--spp` yang sama, bandingkan hash piksel. Kalau berbeda, pakai hanya untuk still/reference frame, bukan urutan frame video.

## Kapan cocok / tidak cocok

**Cocok:**
- Shot 3D sinematik yang butuh cahaya realistis (bounce light, refleksi, kaca, logam) tanpa baking — mis. showroom produk, visualisasi interior, establishing shot kota malam — dirender sebagai still/sequence di mesin bergpu, lalu dirakit jadi video.
- Game/interaktif 3D berbasis three.js yang mau naik kelas pencahayaan.
- Referensi lighting untuk scene Blender: render ThreeRT sebagai "ground truth cahaya" sebelum meniru di Blender.

**Tidak cocok:**
- Video 2D SVG/DOM murni (HyperFrames + GSAP) — tidak ada three.js di sana.
- VM ini: tidak ada GPU, tidak ada klien, tidak bisa build (Rust + Bun + aset besar di RAM ~600 MB).
- Laptop user saat ini: tidak ada klien Windows — harus build dari source dulu (Rust toolchain + Node 24 + Bun), dan itu proyek besar, bukan "install lalu jalan".
- Proyek yang menuntut determinisme frame tanpa uji, atau yang butuh hasil dalam hitungan menit.
- Scene kecil/sederhana: three.js biasa lebih cepat (~1 ms) dan jauh lebih ringan.

## Dokumen penting di repo

- `docs/RUNTIME.md` — cara scene code jalan di engine (setup, handler, frame script, physics)
- `docs/MATERIAL_FUNCTIONS.md` — body WGSL di material, dijalankan path tracer tiap hit
- `docs/VOXEL.md` — engine voxel, diukur di level destructible
- `docs/COMPARE.md` — three.js vs ThreeRT, frame rate + kualitas gambar
- `docs/ARCHITECTURE.md`, `docs/REPORT.md`, `docs/ROADMAP.md`
- `.claude/skills/threert-scene-authoring/` — skill resmi repo untuk authoring scene dengan coding agent

## SOP keamanan

- Proyek berumur ~3 minggu, 0 release — **pin commit SHA eksplisit** saat clone (`git clone` lalu `git checkout <sha>`), jangan pakai main yang bergerak tiap hari. API bisa berubah tanpa peringatan.
- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
- Aset demo Bistro/Zero-Day CC BY 4.0: kalau dipakai di video publik, cantumkan atribusi.
