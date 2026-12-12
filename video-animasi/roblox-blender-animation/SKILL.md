---
name: roblox-blender-animation
description: >
  Pipeline produksi animasi karakter Roblox lewat Blender, end to end: story/beat
  sheet, modeling karakter R15, rigging & skinning, animasi (blocking sampai polish),
  export balik ke Studio (.rbxanim atau FBX), publish asset ID, sampai playback
  AnimationTrack di Luau. Pakai skill ini kalau tugasnya menyentuh animasi Roblox,
  Blender untuk Roblox, rbxanim, RBXMonkey, rig R15/R6, walk/idle/run cycle, emote,
  cutscene, animation priority, KeyframeSequence, atau NPC yang bergerak.
  Use for any end-to-end Roblox character animation work built in Blender.
---

# Animasi Roblox di Blender — skill produksi

Skill ini dipakai untuk mengerjakan **satu rangkaian penuh**: dari ide cerita sampai
animasi yang jalan di game. Bukan kumpulan tips — di dalamnya ada urutan gate,
angka, setting persis, dan script pemeriksa supaya kesalahan ketahuan **sebelum**
masuk Studio.

Anggap dokumen ini peta. Detailnya ada di `references/`, alatnya di `scripts/`.

## Cara pakai skill ini

1. Baca gate di bawah, tentukan kamu ada di gate berapa. Jangan lompat gate.
2. Buka satu file `references/` yang relevan dengan gate itu — bukan semuanya.
3. Jalankan script pemeriksa di `scripts/` sebelum pindah gate.
4. Jangan pernah bilang "selesai" untuk sebuah animasi sebelum gate 7 lulus.

| Gate | Pertanyaan yang harus terjawab | Referensi |
|---|---|---|
| 0. Cerita | Animasi ini menceritakan apa, dalam berapa detik? | `00-story-to-shotlist.md` |
| 1. Model | Karakternya ada, skala & proporsinya benar? | `01-character-modeling.md` |
| 2. Rig | Bone-nya bisa dipakai dan namanya cocok dengan Roblox? | `02-rigging-and-skinning.md` |
| 3. Animasi | Geraknya enak dilihat dan ceritanya kebaca? | `03-animation-craft.md` |
| 4. Cek Blender | Loop, root motion, dan keyframe-nya bersih? | `04-preflight-checks.md` |
| 5. Transport | Datanya masuk Studio tanpa rusak? | `05-export-import-pipeline.md` |
| 6. Runtime | Asset ID kepanggil, priority benar, tidak tabrakan? | `06-roblox-runtime.md` |
| 7. QA | Kelihatan benar di kamera jauh dan di HP? | `07-qa-checklist.md` |

Kalau ada gejala aneh di gate mana pun: `08-troubleshooting.md`.

Berkas pendukungnya: `templates/animation-brief.md` (formulir brief, ada contoh
terisi untuk Teman), `templates/shot-list.md` (tabel shot cutscene),
`templates/anim-playback.luau` (modul playback untuk NPC).

## Tiga jalur transport — pilih satu di awal, jangan campur

| Jalur | Cocok untuk | Kelebihan | Kekurangan |
|---|---|---|---|
| **A. Den_S** (plugin Studio + addon Blender) | R15/R6 standar, Blender 2.8–3.x | Paling banyak tutorial, tanpa server | Data lewat clipboard, tidak ada live sync, **tidak bisa skinned mesh** |
| **B. RBXMonkey** (fork Den_S, GPL-3.0) | Blender 4.x, kerja iteratif | Live sync via port 31337, bone sync → Motor6D, easing ikut | Perlu dua sisi jalan bersamaan |
| **C. FBX resmi** | Karakter skinned/advanced, atau kalau A/B rewel | Jalur resmi Roblox, tanpa plugin pihak ketiga | Satu file = satu animasi, lebih banyak setting yang bisa salah |

Aturan pemilihannya: **R15 blocky/standar → A atau B. Karakter mesh skinned → C.**
Jangan pakai C untuk R15 standar hanya karena "kelihatan lebih resmi" — hasilnya
`KeyframeSequence` yang lebih kotor dan lebih susah dirapikan.

## Aturan yang tidak bisa ditawar

1. **30 fps, unit = stud.** Scene Blender: `Unit System = None`, `Rotation = Degrees`,
   `FPS = 30`. 1 unit Blender = 1 stud. Set sekali per file, bukan per animasi.
2. **Root tidak boleh jalan.** Roblox tidak punya root motion. Locomotion digerakkan
   script (`Humanoid:MoveTo`, `AlignPosition`), bukan animasi. Root yang bergeser di
   animasi = kaki selip. (Channel lokasi statis di root tidak masalah.)
3. **Loop harus dijahit.** Roblox tidak menginterpolasi dari frame terakhir ke frame
   pertama. Pose terakhir wajib identik dengan pose pertama.
4. **Nama bone harus sama persis dengan nama part.** Meleset satu huruf = bagian
   tubuh itu diam, tanpa error apa pun. Ini penyebab #1 "animasi hilang separuh".
5. **Yang terbawa ke Roblox cuma rotasi & translasi per joint.** Constraint, IK,
   shape key, physics, driver tidak ikut. Pakai constraint untuk membantu posing,
   lalu **bake** jadi keyframe sebelum export.
6. **Transform objek harus bersih.** Armature: location 0, rotation 0, scale 1.
   Skala yang "sedikit off" tidak terlihat di Blender dan jadi karakter raksasa di
   Studio.
7. **Priority ditentukan per animasi, bukan perasaan.** Idle/Movement/Action sudah
   ada di tabel `06-roblox-runtime.md`. Salah priority = animasi jalan tapi tidak
   kelihatan.
8. **Yang dipakai game adalah asset ID hasil publish**, bukan `KeyframeSequence`
   lokal di `ServerStorage`. Publish dulu, baru sambungkan ke script.
9. **Uji di ukuran kecil.** Kalau pose tidak kebaca saat viewport dikecilkan jadi
   ~200px, pemain juga tidak akan kebaca dari jarak 10 stud.

## Character locking / face memo

Adaptasi dari workflow AI-video artikel @kodama_aiojisan "Muse 動画制作の教科書"
(4 Des 2026, via quote-post @niramayo2096). Aslinya buat menjaga wajah karakter
tetap sama antar cut di video AI; di sini diadaptasi ke pipeline Blender →
Studio. **Ini adaptasi — belum terbukti di render Blender user**, jadi
perlakukan angkanya sebagai spesifikasi yang harus lolos frame-confirmation,
bukan fakta.

- **Face memo = satu spesifikasi wajah yang dikunci per karakter.** Simpan di
  satu file per tokoh (mis. `characters/pak-ali.md` di folder proyek): ukuran
  kotak mata/mulut/alis + nilai rotasi sumbu Y per ekspresi (aturan AGENTS.md:
  rotasi wajah sumbu Y `rot=(0,angle,0)`, BUKAN sumbu Z; smile MouthL
  `(0,+25,0)`, MouthR `(0,-25,0)`; mata happy EyeA `(0,-35,0)`, EyeB
  `(0,+35,0)`). Tiap animasi/episode memakai angka yang sama — jangan
  kira-kira ulang.
- **Character sheet = 4 render still dari Blender** (depan / samping / jalan /
  close-up wajah) sebagai acuan visual per karakter, sekali per tokoh.
- **Tes pendek dulu: 6 detik, 1 gerakan** (mis. angguk pelan 1x). Konfirmasi
  wajah + proporsi sebelum bangun animasi/episode penuh.
- **1 perbaikan per iterasi.** Kalau ada yang salah, ubah 1 hal saja, cek
  ulang. Jangan ubah wajah + rig + timing sekaligus — tidak ketahuan mana
  yang memperbaikinya.
- **Catatan cakupan:** untuk animasi in-game, wajah hampir tidak terlihat
  dari jarak main — locking di sini lebih penting untuk konsistensi model
  (proporsi, outfit, aksesori) antar animasi; untuk video/series, wajahnya
  sendiri yang dikunci. Jebakan dari uji penulis artikel: aksesori
  (kacamata) yang melorot di tengah adegan — parent aksesori ke bone kepala
  dan cek di tiap shot, bukan cuma di awal.

## Struktur paket

```
.claude/skills/roblox-blender-animation/
├── SKILL.md                        ← kamu di sini
├── references/
│   ├── 00-story-to-shotlist.md     cerita → beat → shot list → timing
│   ├── 01-character-modeling.md    modeling R15, budget, material, export
│   ├── 02-rigging-and-skinning.md  armature, hierarchy, weight, Motor6D
│   ├── 03-animation-craft.md       prinsip yang benar-benar kelihatan di R15
│   ├── 04-preflight-checks.md      menjalankan & membaca script pemeriksa
│   ├── 05-export-import-pipeline.md tiga jalur, setting persis, publish
│   ├── 06-roblox-runtime.md        AnimationTrack, priority, marker, NPC, cutscene
│   ├── 07-qa-checklist.md          gate 7, daftar centang
│   ├── 08-troubleshooting.md       gejala → sebab → solusi
│   └── 09-riset-status.md          apa yang terverifikasi, apa yang inferensi
├── templates/
│   ├── animation-brief.md          formulir brief (contoh terisi: Teman)
│   ├── shot-list.md                tabel shot untuk cutscene
│   └── anim-playback.luau          modul playback AnimationTrack untuk NPC
└── scripts/
    ├── blender_setup_scene.py      set unit/fps + rotation_mode bone ke quaternion
    ├── blender_validate_rig.py     cek nama bone, hierarchy, root, skala, influence, nama vertex group
    └── blender_audit_action.py     cek loop seam, root motion, kepadatan key
```

## Cara menjalankan script pemeriksa

Ketiganya dijalankan **di dalam Blender**, bukan di terminal: workspace `Scripting`
→ `Open` → pilih file `.py` → `Run Script`. Output di `Window → Toggle System
Console` (Windows/Linux) atau terminal tempat Blender dijalankan (macOS).

`[!!]` memblokir export, `[~]` hanya informasi, `[--]` dilewati. Ketiganya hanya
melaporkan, tidak mengubah apa pun. Kalau belum dijalankan, jangan bilang rig atau
animasinya sudah terverifikasi.

Saklar yang perlu disetel: di atas `blender_audit_action.py`,
`LOOPED_ANIMATION = True/False`. Set `False` untuk wave, emote, dan shot cutscene —
kalau tidak, script akan terus melaporkan "loop seam" pada animasi yang memang
tidak loop. Detail cara membaca output ada di `04-preflight-checks.md`.

## Alur kerja yang dipakai skill ini

```
brief (gate 0)
   ↓
model + rig  →  scripts/blender_validate_rig.py   ← wajib lulus
   ↓
blocking → spline → polish
   ↓
scripts/blender_audit_action.py (gate 4)          ← wajib lulus
   ↓
transport (A / B / C) → Publish to Roblox → asset ID
   ↓
Config.Animations di project → QA di game (gate 7)
```

## Konvensi project ini (TemanTown)

Kalau kamu mengerjakan animasi untuk **project ini**, ikuti yang sudah ada, jangan
bikin konvensi baru:

- Folder kerja: `assets/rigs/`, `assets/animations/`, `assets/exports/`,
  `assets/references/` (binernya di-`.gitignore`).
- Nama file: `{npc}_{animasi}_{nomor}` — `teman_walk_01`, huruf kecil untuk file di
  disk. Judul aset di Studio dan nama action di Blender pakai bentuk judul:
  `Teman_Walk_01`. Versi baru = nomor baru, **jangan timpa**, karena asset ID lama
  masih dipakai build yang sudah live.
- Asset ID dicatat di `assets/asset-ids.md`, baru disalin ke
  `src/ReplicatedStorage/TemanTown/Config.luau`.
- Angka keyframe per frame untuk Idle/Walk/Wave sudah ada di
  `docs/02-resep-animasi-teman.md` — pakai itu, jangan bikin tabel baru.
- Playback NPC sudah ditangani `NpcController.luau`. Tambah animasi = tambah entri
  di `Config`, bukan script baru.

## Batas kejujuran skill ini

- Script di `scripts/` ditulis untuk dijalankan **di dalam Blender**, bukan di sini.
  Kalau belum dijalankan, jangan bilang sudah terverifikasi.
- Status tool berubah cepat. Varian Den_S untuk Blender 4.x dan RBXMonkey terus
  bergerak — cek halaman rilisnya sebelum menyalahkan rig sendiri.
- Angka derajat di `docs/02` adalah titik awal yang wajar, bukan hasil render.
- Nama menu Studio bergeser antar versi — contohnya `Rig Type: Custom` vs
  `Custom Humanoid`, `Scale Unit: Stud` vs `Studs`. Kalau tidak ketemu di UI,
  percayai UI-nya; dokumen ini yang ketinggalan.
- Pembatasan apa yang klaim resmi dan apa yang inferensi ada di
  `references/09-riset-status.md`. Kalau ada klaim yang terasa mencurigakan, cek
  di sana dulu sebelum menghabiskan satu jam mengejar bug yang tidak ada.

## Sumber

**Dokumentasi resmi Roblox** (yang dipakai untuk semua angka & setting di sini)
- Blender ↔ Studio, unit, sumbu, skala FBX — https://create.roblox.com/docs/art/blender
- Spesifikasi karakter: 15 mesh, budget tri, hierarchy, skinning, attachment —
  https://create.roblox.com/docs/avatar/character-bodies/specifications
- Spesifikasi mesh umum, budget 20k tri, rigging, animasi —
  https://create.roblox.com/docs/art/modeling/specifications
- Export settings (FBX, `FBX Unit Scale`, `Add Leaf Bones`) —
  https://create.roblox.com/docs/art/modeling/export-requirements
- Importer & seluruh setting import — https://create.roblox.com/docs/studio/importer
- Import body karakter (`Rig Type`, `Constraint Type`, `Rig Scale`) —
  https://create.roblox.com/docs/avatar/character-bodies/import
- Rig a humanoid model (template R15 + urutan rigging) —
  https://create.roblox.com/docs/art/modeling/rig-a-humanoid-model
- Rigging & skinning (R1/R15, Bone) — https://create.roblox.com/docs/art/modeling/rigging
- Animation Editor (priority, loop, publish, optimize) —
  https://create.roblox.com/docs/animation/editor
- Pakai animasi & animasi katalog — https://create.roblox.com/docs/animation/using
- Animation events / marker — https://create.roblox.com/docs/animation/events
- Curve Editor (Euler vs quaternion, tangent) —
  https://create.roblox.com/docs/animation/curve-editor
- Animation capture (face & body dari video) — https://create.roblox.com/docs/animation/capture
- Ekspor animasi avatar dari Maya (checklist hierarchy yang sama berlaku untuk FBX) —
  https://create.roblox.com/docs/art/characters/export-avatar-animations-from-maya
- `AnimationPriority` — https://create.roblox.com/docs/reference/engine/enums/AnimationPriority
- `AnimationTrack`, `Animator`, `KeyframeSequence`, `Motor6D`, `AnimationConstraint` — di bawah
  https://create.roblox.com/docs/reference/engine/classes/
- Dynamic head FACS & validasi — https://create.roblox.com/docs/avatar/dynamic-heads/specifications
- Character bodies (ikhtisar komponen, termasuk rigging armature) —
  https://create.roblox.com/docs/avatar/character-bodies

**Komunitas (cek dulu sebelum dipakai)**
- `aleereall/muse-skills` → `video-animasi/roblox-animation` — skill Shorts R6 gaya
  Blender. Dipakai di sini hanya untuk klaim yang sudah diverifikasi di
  `references/09-riset-status.md` §2b.


**Tool**
- Den_S, Blender rig exporter/animation importer —
  https://devforum.roblox.com/t/blender-rig-exporteranimation-importer/34729
  (plugin Studio: library `716953901`; addon: tautan pastebin di post pertama)
- RBXMonkey (fork Den_S, GPL-3.0, untuk Blender 4.x; live sync port 31337) —
  https://github.com/Cautioned/Blender-Animations-Plugin
  (plugin Studio: Creator Store asset `16708835782`)
- Plugin resmi Roblox untuk upload mesh (bukan animasi) —
  https://github.com/Roblox/roblox-blender-plugin
- Blender manual, animation — https://docs.blender.org/manual/en/latest/animation/index.html

Angka spesifikasi (budget triangle, batas bounding box, daftar attachment) berasal
dari halaman `character-bodies/specifications`. Daftar nama `Motor6D` dan prioritas
enum berasal dari halaman referensi engine. Kalau salah satu halaman berubah,
halaman itulah yang benar — bukan dokumen ini.

