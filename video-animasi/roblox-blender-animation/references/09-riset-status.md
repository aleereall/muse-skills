# Riset: apa yang terverifikasi dan apa yang tidak

Dokumen ini mencatat **dasar** setiap klaim di skill ini. Tujuannya bukan
dokumentasi, tapi supaya kamu tahu kapan harus berhenti mempercayai dokumen ini
dan membaca sumbernya.

## 1. Terverifikasi dari dokumentasi resmi Roblox

Klaim-klaim ini diambil langsung dari `create.roblox.com/docs`, bukan dari tutorial
komunitas:

| Klaim | Halaman |
|---|---|
| 15 mesh `*_Geo`, nama persis, budget 10.742 tri total | `avatar/character-bodies/specifications` |
| Bounding box min `1.0 × 4.0 × 0.5`, maks `8.0 × 10.0 × 4.0` stud | sama |
| Watertight, no N-gon, freeze transform, +Z forward / +Y up, I/A/T-Pose | sama |
| Hierarchy R15: `Root → HumanoidRootNode → LowerTorso → …` | sama |
| `LowerTorso` dan `Root` di `0,0,0`; max 4 influence; no root influence | sama |
| Advanced R15 (sampai 37 bone), `HumanoidRigDescription`, `DigitsRigDescription` | sama |
| Tekstur maks 2048² untuk aset Marketplace | sama |
| Mesh umum maks 20.000 tri | `art/modeling/specifications` |
| FBX: `Apply Scalings = FBX Unit Scale`, `Add Leaf Bones` OFF, `Path Mode = Copy` | `art/modeling/export-requirements` |
| Importer: `Rig Type` R15/Custom/No Rig, `Rig Scale`, `World Forward/Up`, `Scale Unit = Studs`, `Keep Zero Influence Bones` OFF secara bawaan (bone tanpa influence dibuang) | `studio/importer` |
| Alur impor body avatar: `Constraint Type = Joint Upgrade`, Rig Type `Custom Humanoid` untuk advanced R15 | `avatar/character-bodies/import` |
| Hierarchy animasi avatar: `Root → HumanoidRootPart → LowerTorso`, translate channel root di-mute | `art/characters/export-avatar-animations-from-maya` |
| Blender ↔ Studio: unit `None`, `Forward = Z` / `Up = Y`, skala FBX | `art/blender` |
| Animation Editor: priority, loop, `Optimize Keyframes`, `Publish to Roblox`, keyframe `End` | `animation/editor` |
| Easing di editor: Linear, Constant, CubicV2, Elastic, Bounce | sama |
| Loop tidak menginterpolasi akhir → awal | sama |
| Marker: `Edit Animation Events` → `GetMarkerReachedSignal`, case-sensitive | `animation/events` |
| `AnimationPriority` = Idle 0, Movement 1, Action 2, Action2 3, Action3 4, Action4 5, Core 1000 | `reference/engine/enums/AnimationPriority` |
| Animasi tidak memindahkan karakter; muting translate channel untuk Maya/FBX | `art/characters/export-avatar-animations-from-maya` |
| Curve Editor mengubah quaternion → Euler secara permanen kalau dipilih | `animation/curve-editor` |
| Animasi bisa dibuat dari video (`Animation Capture`) | `animation/capture` |

## 2. Terverifikasi dari repo/release tool

| Klaim | Sumber |
|---|---|
| Den_S: plugin Studio `716953901`, addon dari pastebin di post DevForum `34729`, data lewat clipboard (`Export animation` → `Load large animation`), **tidak mendukung skinned mesh**, rekomendasi pindah ke FBX untuk skinning | Post pertama thread `34729` |
| Den_S menyediakan `Rebuild rig`, `Import FBX`, `map keyframes by bone name`, `Create IK constraints` | sama |
| Den_S "Common issues": versi plugin/addon harus cocok; `Motor6D` harus anak langsung `Part0` | sama |
| RBXMonkey: repo `Cautioned/Blender-Animations-Plugin`, GPL-3.0, plugin Creator Store `16708835782`, server port `31337` default, ada `Live Sync` / `Bone Sync` / `Easing Transfer` | README repo |
| RBXMonkey adalah pengembangan dari addon Den_S | README repo (menyebut Den_S sebagai asal) |
| Plugin resmi `Roblox/roblox-blender-plugin` untuk **upload mesh** lewat Open Cloud, butuh Blender 3.2+, **bukan untuk animasi** | README repo |
| Plugin resmi memakai konsep package + `PackageLink.AutoUpdate` | sama |

## 2b. Dari skill komunitas — status verifikasi

Sumber: `aleereall/muse-skills`, folder `video-animasi/roblox-animation`. Skill itu
fokus pada video Shorts R6 gaya Blender, bukan animasi NPC R15 di game, jadi cakupannya
hanya beririsan. Ini status tiap klaim yang menyentuh skill ini:

| Klaim | Status | Catatan |
|---|---|---|
| R15 rig AJU pakai `AnimationConstraint`, `Transform` sama seperti dulu | Sebagian | Kelas dan properti `Transform` ada di referensi resmi. Halaman `joint-upgrade` 404, belum dikonfirmasi penuh |
| Fase 3 migrasi paksa Joint Upgrade ditargetkan akhir 2026 | Belum | Tidak ditemukan di sumber yang saya buka |
| Forward FBX `-Y Forward` | **Bertentangan** | Resmi: `Z Forward`. Skill ini mengikuti resmi |
| Tambah keyframe ekstra di akhir agar pose terakhir tidak terpotong | Belum | Tip komunitas, belum diuji |
| Daftar 17 FACS pose dynamic head | **Berbeda** | Yang resmi: `LeftEyeClosed`, `JawDrop`, `Pucker`, `ChinRaiser`, dst. Versi komunitas memakai nama lain (`EyesLookLeft`, `LipStretcher`) |
| Classic face (Man Face, Epic Face) dihapus 24 Maret 2026 | Belum | Tidak saya cek |
| Plugin Studio (Moon Animator 2 $29,99, Apex Animator gratis) dan harganya | Belum | Tidak saya cek |
| Tool AI Roblox (Prompt to Animation, Motion Rebuilder, Animation Capture, Studio MCP) | Belum | Tidak saya cek. Pakai hanya kalau sudah dicek di halaman resmi |

## 3. Inferensi skill ini (bukan kutipan)

Bagian ini **tidak** ada di dokumentasi mana pun. Ini penilaian, dan wajar kalau
berbeda dengan pengalamanmu:

- Pembagian delapan gate dan urutannya.
- Angka yang disarankan: napas idle 4 detik, bounce walk 0.10–0.20 stud, geser
  pinggul 0.03–0.05 stud, kemiringan badan 2–5°, keyframe budget 3–8 per bone.
- Pemetaan easing Blender → Roblox (`Bezier → CubicV2`, dst.). Dokumentasi Roblox
  tidak memetakan ini; pemetaannya berasal dari perilaku umum exporter dan
  dikonfirmasi sebagian oleh RBXMonkey yang menyebut `Easing Transfer`.
- Aturan "R15 standar → jalur A/B, skinned → C". Postingan Den_S konsisten dengan
  ini, tapi tidak menyatakannya sebagai aturan pemilihan.
- Klaim bahwa NPC dengan 15 bone × ≤8 key × 20 NPC masih aman di perangkat kelas
  menengah. Ini perkiraan, bukan hasil benchmark. Uji sendiri sebelum dipakai
  sebagai patokan.
- Klaim bahwa `AnimationTrack.Looped` mengalahkan nilai loop yang tersimpan di
  asset. Dokumentasi hanya menyatakan keduanya ada, tidak menyatakan mana yang
  menang. Sikap aman: set keduanya sama.

## 4. Titik yang paling mungkin salah

Kalau kamu menemukan satu hal yang tidak jalan, kemungkinan besar di sini:

1. **Den_S di Blender 4.x.** Thread-nya menyebut 2.80–2.93+. Kompatibilitas 4.x
   tidak pernah diklaim. Kalau error, pindah jalur B — jangan mengoprek addon.
2. **Prioritas `Core`.** Nilai enum 1000, tapi halaman Animation Editor
   mencantumkannya sebagai yang terendah. Skill ini menyelesaikannya dengan
   "jangan pakai `Core` sama sekali", bukan dengan memilih salah satu sumber.
3. **Angka derajat di `docs/02-resep-animasi-teman.md`.** Itu titik awal yang
   wajar, bukan hasil render. Arah sumbu bisa terbalik tergantung rig dan bone roll
   — uji satu bone dulu sebelum mengisi semua tabel.
4. **Skrip `scripts/*.py`.** Ditulis untuk Blender 3.6/4.x dengan API Python yang
   stabil (`bpy`, `mathutils`), termasuk penanganan slotted action 4.4+. Tapi skrip
   ini **belum pernah dijalankan**. Kalau ada `AttributeError`, biasanya nama
   properti Blender yang bergeser antar versi — perbaiki di tempat, jangan
   menyerah pada idenya.
5. **Hierarchy bone di jalur avatar.** Dua halaman resmi menyebut root berbeda:
   `HumanoidRootNode` (spesifikasi body) vs `HumanoidRootPart` (ekspor animasi dari
   Maya). Skill ini menyelesaikannya dengan "ikut nama joint rig targetnya". Kalau
   impor menolak file-mu, coba nama root yang satunya sebelum menyalahkan rig.

## 5. Yang sengaja tidak dicakup

- **Facial animation / dynamic head / FACS poses.** Butuh rig khusus dan jalur
  terpisah. Untuk NPC standar R15, tidak relevan.
- **Layered clothing dan cage mesh.** Hanya perlu kalau karakternya akan dijual
  atau memakai pakaian berlapis. Menambah kompleksitas besar untuk hasil nol di
  NPC game.
- **Motion capture end-to-end.** `Animation Capture` Roblox dan impor FBX dari
  Mixamo bisa jadi titik masuk, tapi tidak dibahas detail di sini.
- **Moon Animator 2.** Ini tool animasi di dalam Studio, bukan jalur Blender.
  Berguna, tapi di luar cakupan skill ini.
