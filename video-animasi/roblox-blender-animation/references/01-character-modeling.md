# Gate 1 — modeling karakter untuk Roblox

Dua rute yang sangat berbeda. Pilih di awal; pindah rute di tengah hampir selalu
lebih mahal daripada mengulang.

| Rute | Kapan dipakai | Hasil di Studio |
|---|---|---|
| **A. Rig bawaan Studio** | NPC, karakter gaya Roblox, butuh cepat | 15 `MeshPart` + `Motor6D`, tanpa kerja modeling |
| **B. Model sendiri di Blender** | karakter khas, butuh bentuk sendiri | 15 mesh `*_Geo` + armature skinned (R15) atau mesh bebas (R1) |
| **C. Karakter non-humanoid** | pohon, pintu, kursi goyang | mesh + `Bone` / `Motor6D` |

Untuk NPC game yang cuma perlu bergerak wajar, **rute A sudah benar** dan selesai
dalam 30 detik. Jangan masuk Blender untuk modeling kalau tidak ada kebutuhan
bentuk. Ini bukan jalan pintas — ini pilihan yang tepat.

## 1.1 Skala: set sekali, jangan diingat-ingat

Di Blender: `Properties → Scene → Units`

| Setting | Nilai | Kenapa |
|---|---|---|
| Unit System | `None` | 1 unit Blender = 1 stud, tanpa konversi |
| Scale | `1.0` | jangan diubah |
| Rotation | `Degrees` | sama dengan Roblox (di API: `unit_settings.system_rotation`) |

Lalu `Output Properties → Frame Rate = 30`.

Jalankan `scripts/blender_setup_scene.py` untuk melakukan ini sekaligus, plus
menyetel rotation mode semua pose bone ke `QUATERNION`.

Ukuran acuan R15 (stud): tinggi total ~5, `Head` sekitar 1.2–1.5, `UpperTorso`
lebar ~2. Kalau karaktermu jauh dari ini, dia akan terlihat raksasa atau kerdil di
samping pemain.

## 1.2 Rute B — karakter R15 yang bisa dipakai sebagai avatar

Kalau nanti karakternya mau dijual atau dipakai sebagai body avatar, spesifikasi
Roblox **mengikat**, bukan saran. Ringkasannya:

**15 objek mesh, wajib, dengan nama persis:**

```
Head_Geo
UpperTorso_Geo   LowerTorso_Geo
LeftUpperArm_Geo LeftLowerArm_Geo LeftHand_Geo
RightUpperArm_Geo RightLowerArm_Geo RightHand_Geo
LeftUpperLeg_Geo LeftLowerLeg_Geo LeftFoot_Geo
RightUpperLeg_Geo RightLowerLeg_Geo RightFoot_Geo
```

**Budget triangle** (mesh object tidak boleh lebih; 1 quad ≈ 2 tri):

| Aset gabungan | Isi | Maks |
|---|---|---|
| DynamicHead | Head | 4.000 |
| Torso | UpperTorso + LowerTorso | 1.750 |
| Tiap lengan | Upper + Lower + Hand | 1.248 |
| Tiap kaki | Upper + Lower + Foot | 1.248 |
| **Total** | 15 mesh | **10.742** |

**Geometri:**
- Watertight, tanpa lubang dan tanpa backface terbuka.
- Hindari N-gon; model di quad.
- Semua translasi/rotasi/scale di-freeze, pivot di `0, 0, 0`.
- Orientasi: **menghadap +Z, berdiri di +Y**.
- Pose ekspor: I-Pose, A-Pose, atau T-Pose.
- Tiap bagian harus terisi ≥ 50% dari bounding box-nya di depan, samping, belakang.
- Bounding box total: min `1.0 × 4.0 × 0.5` stud, maks `8.0 × 10.0 × 4.0` stud.

**UV & tekstur:** tekstur maksimum 2048×2048. Untuk kulit yang bisa diwarnai user,
area kulit dibiarkan transparan (bukan diwarnai).

**Cages** (`_OuterCage`, `_InnerCage`) hanya perlu kalau karakternya harus bisa
memakai layered clothing. Untuk NPC di game sendiri: **lewati**. Cage yang tidak
benar lebih banyak merusak daripada membantu.

## 1.3 Rute B versi santai — NPC game

Kalau tidak dijual di Marketplace, sebagian aturan di atas boleh dilonggarkan
(watertight, cage, batas 10.742 tri). Yang **tetap wajib**:

1. Nama 15 objek `*_Geo` — dipakai importer untuk mengenali bagian tubuh.
2. Pose A/T-Pose saat ekspor, transform di-freeze.
3. Menghadap +Z, berdiri di +Y, skala benar.
4. Maksimum 4 bone influence per vertex, tidak ada influence ke Root.
5. Satu mesh object tidak lebih dari 20.000 triangle (batas umum mesh Roblox).

Kalau melanggar 1–4, importer akan diam-diam menghasilkan rig yang salah, dan
kamu akan menghabiskan berjam-jam mengejar bug animasi yang sebenarnya bug model.

## 1.4 Rute A — rig bawaan Studio, tanpa modeling

1. Studio → tab **Avatar** (atau Home) → **Character** → pilih **R15** → klik style.
2. Model `Rig` muncul berisi 15 `MeshPart` + `Humanoid` + `HumanoidRootPart` + 15
   `Motor6D`.
3. Rename, taruh di `Workspace/TemanNPCs`.
4. Selesai. Lanjut gate 2 kalau mau animasi sendiri.

Kalau karakternya mau beda bentuk tapi tetap murah: ganti `MeshPart.MeshId` per
part dengan mesh hasil Blender, jangan bikin rig baru. `Motor6D` yang sudah ada
tetap dipakai — animasi jadi tidak perlu diulang.

## 1.5 Material & shading

Tiga cara, dari termurah:

| Cara | Di Blender | Di Studio | Kapan |
|---|---|---|---|
| **Vertex color** | Color Attribute, domain Vertex | `MeshPart` dengan `VertexColor` | stylized, tanpa tekstur, paling ringan |
| **Texture + PBR** | Principled BSDF + image | `SurfaceAppearance` (ColorMap, NormalMap, RoughnessMap, MetalnessMap) | butuh detail |
| **Material bawaan Studio** | tidak dilakukan di Blender | `MeshPart.Material = Plastic / Wood / …` | blocky, konsisten dengan map |

Aturan praktis: satu tekstur 1024² untuk satu karakter utuh lebih baik daripada
empat tekstur 2048². Tekstur besar membuat memory naik dan load time memburuk di HP.

Di Studio, `Material` untuk karakter avatar harus `Plastic`; untuk NPC game bebas.

## 1.6 Export

FBX adalah satu-satunya format yang membawa rig + skin + animasi sekaligus.
`.obj` hanya geometri (dipakai jalur Den_S untuk rig, bukan untuk karakter jadi).

Setting FBX dari Blender (resmi dari dokumentasi Roblox):

| Setting | Nilai |
|---|---|
| Path Mode | `Copy` |
| Embed Textures | ON |
| Transform → Apply Scalings | `FBX Unit Scale` |
| Armature → Add Leaf Bones | **OFF** |
| Bake Animation | ON **hanya** kalau ada keyframe |
| Forward / Up | `Z Forward` / `Y Up` |

`Add Leaf Bones` yang menyala menambah bone palsu di ujung tiap rantai. Bone itu
tidak punya pasangan `Motor6D`, dan hasilnya sendi nyasar.

## 1.7 Import ke Studio

`File → Import` → pilih `.fbx`:

| Setting | Nilai | Kalau salah |
|---|---|---|
| Rig Type | `R15` (avatar) / `Custom` (rig sendiri; beberapa versi Studio menulisnya `Custom Humanoid`) | dideteksi sebagai mesh biasa |
| Constraint Type | `Joint Upgrade` (alur body avatar di dokumentasi Roblox) | `Legacy`; joint lama, animasi advanced bisa tidak jalan |
| Rig Scale | `Default` (Classic) / `Rthro` (Normal) / `Rthro Narrow` (Slender) | proporsi berubah |
| World Forward | `Front` | karakter menghadap ke samping |
| World Up | `Top` | karakter rebahan |
| Scale Unit | `Studs` | raksasa atau kerdil |
| Import Only As Model | ON (bawaan: ON) | pecah jadi 15 aset |
| Keep Zero Influence Bones | OFF (bawaan) | bone tanpa influence **dibuang**, track animasinya ikut hilang |

Sesudah import, cek di Explorer: 15 `MeshPart`, ada `Humanoid` + `HumanoidRootPart`,
dan `Motor6D` yang saling menyambung. Kalau `HumanoidRootPart` tidak ada, modelnya
tidak akan bisa dianimasikan sebagai karakter.

## 1.8 Checklist gate 1

- [ ] Unit `None`, degrees, fps 30
- [ ] Nama 15 mesh `*_Geo` persis (kalau rute B)
- [ ] Transform di-freeze, pivot di origin
- [ ] Menghadap +Z, berdiri +Y, pose A/T
- [ ] Skala ~5 stud tinggi untuk karakter manusia
- [ ] Triangle di bawah budget
- [ ] Tekstur ≤ 2048², jumlah tekstur seminimal mungkin
- [ ] FBX: Apply Scalings `FBX Unit Scale`, Add Leaf Bones OFF
- [ ] Import Studio: Forward `Front`, Up `Top`, Scale `Studs`
- [ ] Di Studio muncul `Humanoid` + `HumanoidRootPart` + `Motor6D`
