# Troubleshooting — gejala, sebab, perbaikan

Dibaca dari gejala, bukan dari teori. Kalau gejalanya tidak ada di sini, cek
`scripts/` dulu: ketiga script itu menangkap mayoritas masalah sebelum terlihat.

## 8.1 Blender — rig dan import

| Gejala | Sebab paling mungkin | Perbaikan |
|---|---|---|
| Bone tidak muncul setelah `Rebuild rig` | `.obj` diimpor tanpa setting sumbu yang benar | Import ulang: Scale `1`, Forward `Z`, Up `Y` |
| `object.name = partnames[-index]` error | Addon versi lama | Pakai addon terbaru dari thread, atau pindah ke RBXMonkey |
| Sebagian tubuh tidak bergerak di Studio | nama bone ≠ nama part | Cocokkan persis; R6 pakai spasi (`Left Arm`) |
| Bagian tubuh diam padahal nama bone sudah benar | nama vertex group beda dari nama bone (typo) — weight-nya tidak menggerakkan apa pun | Rename group-nya; `blender_validate_rig.py` sekarang melaporkan ini |
| Karakter rebahan | sumbu up salah | FBX: `Up = Y`; Studio: `World Up = Top` |
| Karakter raksasa / kerdil | scale objek armature atau skala FBX | Armature: `Object → Apply → Scale`; FBX: `Apply Scalings = FBX Unit Scale`; unit scene `None` |
| Pivot di tempat aneh | transform tidak di-freeze | `Object → Apply → All Transforms` |
| Bone duplikat / nyasar | `Add Leaf Bones` menyala | Matikan, ekspor ulang |
| Armature tidak bisa dipakai pose | bone tidak ter-parent atau roll aneh | Cek hierarchy, set bone roll konsisten |
| Di Blender jalan, di Studio diam | constraint tidak di-bake | `Bake Action` → hapus constraint → ekspor ulang |
| Animasi hanya sebagian frame | `Frame End` scene lebih pendek dari action | Set frame end ≥ frame akhir action, ekspor ulang |

## 8.2 Blender — animasi

| Gejala | Sebab | Perbaikan |
|---|---|---|
| Kaku / robotik | semua keyframe `Linear` | Ubah ke `Bezier`, tambah breakdown |
| Gerakan berhenti mendadak | handle `Aligned` di posisi salah | Graph Editor, set handle `Auto Clamped` |
| Sendi berputar 180° tiba-tiba | Euler flip | Pakai `Quaternion` untuk rotasi besar |
| Loop kedutan | frame akhir ≠ frame awal | Copy pose frame pertama ke frame terakhir |
| Loop tersendat (bukan kedutan) | ada frame ekstra di akhir yang mengulang pose | Hapus frame terakhir, atau samakan frame awal & akhir |
| Kaki selip | root bergerak, atau kaki bergeser saat stance | Pastikan channel lokasi root statis; kunci kaki dengan IK lalu bake |
| Terlihat mengambang | pinggul tidak turun saat menerima beban | Tambah bounce 0.10–0.20 stud |
| Kepala bergerak serempak dengan badan | tidak ada overlap | Geser keyframe kepala 2–4 frame |
| Squash/stretch tidak kelihatan di game | memakai keyframe skala bone | Roblox hanya membawa rotasi + translasi per joint; pakai geser (`LowerTorso`) dan timing |

## 8.3 Studio — import dan publish

| Gejala | Sebab | Perbaikan |
|---|---|---|
| Tidak ada apa pun setelah import | file tidak berisi rig/animasi | Cek `Bake Animation` ON; cek `Limit to Selected Objects` |
| T-pose di Animation Editor | `KeyframeSequence` ada tapi tidak terpasang ke rig | Import ulang dengan rig yang benar sebagai target |
| Animasi tidak muncul di game | asset ID kosong/salah, atau belum publish | Publish, salin ID, isi `Config` |
| Animasi muncul tapi tidak terlihat | priority lebih rendah dari state lain | Naikkan priority sesuai tabel |
| Animasi berhenti sendiri | `Looped = false` | Set loop ON di editor dan di track |
| Asset tidak bisa dipakai di game grup | publish sebagai `Me`, bukan grup | Publish ulang, pilih grup di field Creator |
| Emote terpotong | durasi script lebih pendek dari animasi | `WaveSeconds > panjang animasi` |
| Animasi default tidak tergantikan | keyframe akhir tidak bernama `End` | Rename `End`, case-sensitive |
| Terlalu cepat / lambat | fps beda antara Blender dan Studio | Blender 30 fps; cek durasi di editor |

## 8.4 Runtime — Luau

| Gejala | Sebab | Perbaikan |
|---|---|---|
| `LoadAnimation` error | dipanggil di `Humanoid`, bukan `Animator` | Pakai `Animator:LoadAnimation` |
| `LoadAnimation` gagal: Animator nil | `Animator` belum ada saat script jalan | `humanoid:WaitForChild("Animator")`, atau buat sendiri |
| Animasi hanya terlihat oleh satu pemain | diputar di client, NPC milik server | Putar di server, atau replikasi lewat RemoteEvent |
| Semakin lama semakin lag | track dibuat ulang di loop | Buat sekali, simpan, `:Play()` ulang |
| Dua animasi bertumpuk aneh | priority sama, weight penuh | Bedakan priority atau `AdjustWeight` |
| Marker tidak terpanggil | nama beda, atau track di-stop sebelum frame-nya | Samakan nama; jangan stop lebih awal |
| SFX kaki dobel | dua marker di frame yang sama | Satu marker per kontak |
| NPC "beku" setelah emote | `playOnce` menunggu `Ended` yang tidak pernah datang | Pakai batas waktu (lihat `templates/anim-playback.luau`) |
| Karakter tersangkut setelah cutscene | state tidak dipulihkan | Selalu kembalikan `CameraType`, `WalkSpeed`, `JumpHeight` |
| Animasi jalan tapi karakter diam di tempat | mengira animasi memindahkan karakter | Gerakkan dengan `MoveTo` / constraint |
| Animasi "berpikir" lambat | `EvaluationThrottled`, LOD | Untuk karakter penting: `PreferLodEnabled = false` |

## 8.5 Tool: kapan pindah jalur

| Situasi | Pindah ke |
|---|---|
| Addon Den_S error di Blender 4.x | Jalur B (RBXMonkey) |
| Butuh melihat hasil tiap menyimpan | Jalur B, `Live Sync` |
| Karakter skinned / advanced R15 | Jalur C (FBX) |
| Cuma perlu animasi 15 bone standar | Jalur A atau B |
| Perlu upload mesh ke Roblox dari Blender | Plugin resmi `Roblox/roblox-blender-plugin` (bukan untuk animasi) |

## 8.6 Yang bukan bug, tapi sering dituduh bug

- **Animasi terlihat beda di Studio dan Blender.** Easing terdegradasi jadi `Cubic`.
  Ini normal; rapikan di Graph Editor Studio kalau mengganggu.
- **Kaki sedikit selip di NPC yang jalannya diperlambat.** `AdjustSpeed` belum
  dipakai.
- **Animasi tidak langsung jalan setelah `Play()`.** Ada fade 0.1–0.2 detik.
- **Dua NPC terlihat sinkron.** Varian idle dipilih acak; tambah varian kalau
  ganggu.
- **Animasi terasa lebih lambat di HP.** FPS perangkat memengaruhi berat, bukan
  timing. Timing animasi tidak berubah.
