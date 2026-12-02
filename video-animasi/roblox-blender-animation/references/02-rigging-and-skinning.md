# Gate 2 — rigging & skinning

Gate ini yang paling sering menghasilkan bug yang tidak kelihatan sampai animasi
sudah jadi. Semua pemeriksaan di sini murah; semua perbaikannya di gate 3 mahal.

## 2.1 Dua konvensi nama yang berbeda — jangan tertukar

Ini sumber kebingungan paling umum, dan gejalanya identik: "sebagian tubuh tidak
bergerak".

| Konteks | Nama root bone | Nama bone |
|---|---|---|
| **Rig di dalam game** (hasil Rig Generator, dipakai plugin Den_S/RBXMonkey) | `HumanoidRootPart` | nama **part**: `UpperTorso`, `LeftLowerArm`, `Head`, … |
| **Rig avatar ekspor** (spesifikasi karakter Roblox, jalur FBX) | `Root` → `HumanoidRootNode` | `LowerTorso`, `UpperTorso`, `Head`, `LeftUpperArm`, … |

Bedanya: jalur game tidak punya bone `Root`/`HumanoidRootNode`; jalur avatar punya
dua bone tambahan di atas `LowerTorso`.

**Peringatan: dua halaman resmi Roblox menyebut root yang berbeda di jalur avatar.**

- `avatar/character-bodies/specifications` (body avatar, skinned): `Root` →
  `HumanoidRootNode` → `LowerTorso`.
- `art/characters/export-avatar-animations-from-maya` (impor **animasi** avatar
  lewat FBX): `Root` → `HumanoidRootPart` → `LowerTorso`.

Cara menyelesaikannya, jangan menebak:

- **Animasi untuk rig R15 biasa di game** (Motor6D, dibuka Animation Editor) →
  pakai nama joint rig itu apa adanya. Root-nya `HumanoidRootPart`.
- **Body karakter yang akan diunggah sebagai avatar** → ikuti `HumanoidRootNode`
  dari halaman spesifikasi.

Yang tidak boleh: mencampur keduanya dalam satu project. `scripts/blender_validate_rig.py`
menerima ketiga nama root dan melaporkan mana yang dipakai, supaya kamu sadar
sedang di jalur mana.

Aturan ringkas: **cocokkan nama bone dengan rig yang akan memutar animasinya**, bukan
dengan contoh di internet. Den_S/RBXMonkey dan rig R15 di game → bone = nama part.
Mengunggah body avatar → ikuti hierarchy avatar di §2.2.

## 2.2 Hierarchy R15 standar

```
Root
└── HumanoidRootNode
    └── LowerTorso
        ├── UpperTorso
        │   ├── Head
        │   ├── LeftUpperArm → LeftLowerArm → LeftHand
        │   └── RightUpperArm → RightLowerArm → RightHand
        ├── LeftUpperLeg → LeftLowerLeg → LeftFoot
        └── RightUpperLeg → RightLowerLeg → RightFoot
```

Kalau yang kamu buat adalah **animasi** untuk rig game (bukan body avatar), bone di
atas `LowerTorso` di rig itu bernama `HumanoidRootPart` — bukan `HumanoidRootNode`.
Pakai nama yang ada di rig targetnya. Alasannya ada di §2.1.

Aturan posisi:
- `LowerTorso` dan `Root` berada di `0, 0, 0`. Ini wajib untuk jalur avatar FBX.
- `Root` tidak boleh punya influence sama sekali; kalau ada, akan dibuang importer.
- Transform **objek armature** harus bersih: location `0`, rotation `0`, scale `1`
  (`Object → Apply → All Transforms`). Ini sumber "karakter raksasa" yang paling umum.
- Pose bone di rest pose (`Alt+G`, `Alt+R`, `Alt+S`). Rotasi bone sendiri bukan
  "harus 0" — sumbu Y bone memang mengarah sepanjang bone; yang penting bone roll
  konsisten kiri/kanan.
- Kalau memakai rig hasil export Studio (jalur A/B), bone root-nya bernama
  `HumanoidRootPart` dan posisinya mengikuti rig aslinya, biasanya di ketinggian
  pinggul. Itu normal. Yang penting: model yang nanti memakai animasinya punya
  `HumanoidRootPart` dengan offset yang sama.

**Advanced R15** (opsional, sampai 37 bone tambahan) menambah `Spine`, `Chest`,
`HeadBase`, `RightClavicle`, `LeftClavicle`, dan sendi jari. Ini hanya berguna kalau
karakternya memang akan dijual sebagai avatar; untuk NPC game, 15 bone standar
sudah cukup dan jauh lebih murah.

## 2.3 Nama Motor6D di rig game

**Catatan sendi baru (AJU):** rig R15 yang dibuat lewat alur body avatar dengan
`Constraint Type = Joint Upgrade` memakai `AnimationConstraint`, bukan `Motor6D`.
Kelas `AnimationConstraint` ada di referensi resmi dan punya properti `Transform`,
jadi polanya sama dengan `Motor6D.Transform`. Yang **belum terverifikasi** di sini:
halaman migrasi resminya tidak bisa dibuka (404), jadi cek langsung di Studio. Kalau
rig-mu punya `AnimationConstraint`, cari itu dulu dan `Motor6D` sebagai cadangan.
Sumber klaim ini skill komunitas `muse-skills/video-animasi/roblox-animation`, lihat
`09-riset-status.md` bagian 2b.

Rig R15 di Studio punya 15 `Motor6D` (atau `AnimationConstraint` pada rig AJU). Namanya tidak sama dengan nama part — kalau
kamu menulis tooling yang membaca joint, ini daftarnya:

| Joint | Part0 → Part1 |
|---|---|
| `Root` | `HumanoidRootPart` → `LowerTorso` |
| `Waist` | `LowerTorso` → `UpperTorso` |
| `Neck` | `UpperTorso` → `Head` |
| `LeftShoulder` | `UpperTorso` → `LeftUpperArm` |
| `LeftElbow` | `LeftUpperArm` → `LeftLowerArm` |
| `LeftWrist` | `LeftLowerArm` → `LeftHand` |
| `RightShoulder` / `RightElbow` / `RightWrist` | sama, sisi kanan |
| `LeftHip` | `LowerTorso` → `LeftUpperLeg` |
| `LeftKnee` | `LeftUpperLeg` → `LeftLowerLeg` |
| `LeftAnkle` | `LeftLowerLeg` → `LeftFoot` |
| `RightHip` / `RightKnee` / `RightAnkle` | sama, sisi kanan |

Animasi Roblox pada dasarnya adalah `Motor6D.Transform` per joint per waktu. Jadi
"animasi" = kurva CFrame pada 15 sendi itu. Yang di luar itu (skin, bentuk, physics)
tidak ikut.

Untuk R6, joint-nya cuma enam: `RootJoint`, `Neck`, `Left Shoulder`, `Right Shoulder`,
`Left Hip`, `Right Hip` — dan nama part-nya **pakai spasi** (`Left Arm`, `Right Leg`).

## 2.4 Membuat armature di Blender

Urutan yang aman:

1. Import rig studio (jalur Den_S/RBXMonkey) **atau** buka template R15 dari Roblox
   (jalur avatar).
2. Masuk `Edit Mode` pada armature, aktifkan **X-Axis Mirror** supaya kiri/kanan
   simetris.
3. Posisikan tiap head bone di tengah mesh bagian tubuhnya.
4. Set **bone roll** supaya sumbu rotasi konsisten: untuk lengan dan kaki, sumbu
   tekuk harus satu sumbu lokal yang sama di kiri dan kanan. Ini yang membuat
   "putar X sebesar 20°" berarti hal yang sama di kedua sisi.
5. Parent mesh ke armature: `Object Mode → pilih semua mesh → Shift-pilih armature
   → Ctrl+P → With Empty Groups` (lalu isi manual) atau `With Automatic Weights`.

**Jangan pakai `With Automatic Weights` untuk karakter blocky bersendi.** Untuk
model bersendi (tiap bagian tubuh = satu mesh terpisah), pakai `With Empty Groups`
lalu assign 100% ke satu bone per mesh. Deformasi halus hanya perlu untuk karakter
skinned.

## 2.5 Weight / skinning

Aturan yang mengikat:

| Aturan | Detail |
|---|---|
| Maks influence | 4 bone per vertex. Lebih dari itu dipotong importer, hasilnya bisa patah |
| Root | tidak boleh ada influence ke `Root` / `HumanoidRootNode` |
| Simetri | weight kiri dan kanan sebaiknya simetris |
| Bone tambahan | hanya dipakai kalau mesh-nya memang di-skin ke bone itu |
| Bone tanpa influence | importer membuangnya secara bawaan (`Keep Zero Influence Bones` OFF). Bone yang kamu animasikan tapi lupa di-skin akan hilang, dan track-nya ikut hilang |

Cara memeriksa di Blender: `Weight Paint → Mode: Vertex Groups`, lalu klik tiap
vertex dan lihat daftar group. Atau jalankan `scripts/blender_validate_rig.py`, yang
melaporkan mesh tanpa influence dan vertex dengan lebih dari 4 group.

Catatan supaya tidak panik: pada rig R15 yang dibuat dengan `With Empty Groups`,
**setiap mesh membawa 15 vertex group** dan hanya memakai satu. Itu normal — mesh
`Head` tidak perlu influence ke `LeftFoot`. Yang bermasalah adalah mesh yang tidak
punya influence sama sekali.

## 2.6 Constraint: untuk membantu, bukan untuk dikirim

IK, `Copy Rotation`, `Limit Rotation`, `Damped Track` — semuanya berguna saat
posing. Tidak satu pun ikut ke Roblox.

Aturan kerja:

1. Pakai constraint sebanyak yang kamu mau sambil menganimasikan.
2. Sebelum ekspor: **bake**. Di Blender: `Pose → Animation → Bake Action`, centang
   `Only Selected Bones`, `Visual Keying`, `Clear Constraints`.
3. Setelah bake, hapus constraint-nya, lalu cek ulang lewat
   `scripts/blender_audit_action.py`.

Kalau tidak di-bake, yang diekspor adalah pose statis di frame terakhir. Gejalanya:
di Blender animasinya jalan, di Studio karakter diam di satu pose.

## 2.7 Cepat: ambil rig dari Studio

Kalau memakai jalur A/B (Den_S atau RBXMonkey):

1. Studio: `Avatar → Character → R15` → klik style. Model `Rig` muncul.
2. **Penting**: `HumanoidRootPart` di-anchor, dan rig-nya di origin. Rig yang
   posisinya di tengah map akan menghasilkan animasi yang "miring", dan animasinya
   tidak akan match saat dipakai model lain.
3. Jalankan plugin → `Export rig` → simpan `.obj` ke `assets/rigs/`.
4. Blender: `File → Import → Wavefront (.obj)`, `Scale = 1`, `Forward = Z`,
   `Up = Y`.
5. Panel plugin (`N`) → `Rebuild rig`.
6. Cek nama bone. Kalau ada yang meleset, perbaiki **sekarang**, sebelum animasi.

Kalau rig-nya berasal dari karakter berpakaian (banyak aksesori), export-nya akan
berat dan berantakan. Untuk animasi, pakai rig kosong.

## 2.8 Checklist gate 2

- [ ] Konvensi nama dipilih dan konsisten sepanjang project
- [ ] 15 bone ada semua, nama persis, tanpa spasi (R15)
- [ ] Root bone: `Root`/`HumanoidRootNode` di `0,0,0` (jalur FBX). Untuk
      `HumanoidRootPart` (jalur plugin), posisi mengikuti rig aslinya — yang penting
      konsisten
- [ ] Transform objek armature: location 0, rotation 0, scale 1
- [ ] Bone roll konsisten kiri/kanan
- [ ] Tiap mesh punya influence, maksimal 4 bone per vertex
- [ ] Tidak ada influence ke Root
- [ ] Constraint sudah di-bake (kalau dipakai)
- [ ] `scripts/blender_validate_rig.py` lulus tanpa error
