# Gate 5 — export dari Blender, import ke Studio

Sampai di sini animasinya sudah bagus di Blender. Gate ini soal memindahkannya
tanpa kehilangan apa pun.

## 5.1 Sebelum menyentuh export

Lulus dulu dua script pemeriksa. Keduanya murah, dan keduanya menangkap mayoritas
kegagalan import:

```
scripts/blender_validate_rig.py     → nama bone, hierarchy, transform, influence
scripts/blender_audit_action.py     → loop seam, root motion, fps, frame range
```

Selain itu:

- [ ] Action yang aktif di armature adalah animasi yang mau diekspor — bukan action
      kemarin.
- [ ] `Frame End` di scene tidak memotong action (lebih lebar tidak masalah, lebih
      pendek memotong animasi).
- [ ] Scene fps = 30.
- [ ] Constraint sudah di-bake, tidak ada yang masih hidup.
- [ ] Nama action jelas: `Teman_Walk_01`, bukan `Action.003`.

## 5.2 Jalur A — Den_S (plugin Studio + addon Blender)

Standar komunitas sejak 2017, paling banyak tutorialnya. Kekurangan yang harus
diterima: data lewat clipboard, tidak ada live sync, dan **tidak mendukung skinned
mesh**.

**Pasang sekali:**

1. Studio → Toolbox/Store → plugin `Blender rig exporter/animation importer`
   (library `716953901`). Aktifkan.
2. Unduh addon dari thread DevForum `34729` (tautan pastebin di post pertama).
3. Blender → `Edit → Preferences → Add-ons → Install from file` → pilih file `.py`
   → centang addon-nya.
4. Panel addon ada di 3D View, tab `Rbx Animations` (tekan `N`).

**Rig:**

1. Di Studio, klik rig. Plugin harus menampilkan panel tanpa warning.
2. `Export rig` → simpan `.obj` ke `assets/rigs/`.
3. Blender: `File → Import → Wavefront (.obj)`.
4. Panel → `Rebuild rig`. Bone muncul.
5. Cek nama bone sekarang (lihat `02-rigging-and-skinning.md`).

**Animasi:**

1. Pilih armature → `Pose Mode`.
2. Animasikan. Keying set `LocRot`.
3. Panel → `Export animation`. Data masuk **clipboard**, bukan file.
4. Studio → plugin → `Load large animation` → paste.
5. `Upload animation` → jadi asset Roblox.

Panel addon juga punya `Frame Step`; biarkan `1` di 30 fps. Panjang animasi diambil
dari `Frame Start`/`Frame End` scene dan fps-nya — jadi scene yang lebih pendek dari
action memotong animasinya (dikonfirmasi di post Den_S: "the scene frame start and
end times determine how long the animation is in frames").

**Kalau mau file di disk** (project ini menamai `*.rbxanim`): buka text editor,
paste isi clipboard, simpan sebagai `assets/exports/teman_walk_01.rbxanim`. Isinya
data teks, jadi aman di-version-control kalau perlu — tapi `.gitignore` project ini
sudah mengecualikannya.

**Catatan kompatibilitas:** post DevForum mencantumkan addon untuk Blender 2.80,
2.82, 2.91 dan 2.93+. Blender 4.x tidak disebut, dan API-nya banyak berubah — di
4.x addon ini sering error. Kalau itu terjadi, jangan mengoprek addon-nya: pindah ke
jalur B.

## 5.3 Jalur B — RBXMonkey (fork Den_S, untuk Blender 4.x)

Fork aktif dari addon Den_S, lisensi GPL-3.0. Punya yang tidak dimiliki Den_S:
live sync, bone sync, dan easing yang terbawa dua arah.

**Pasang:**

1. Blender: unduh addon dari rilis GitHub
   (`Cautioned/Blender-Animations-Plugin`) atau Blender Extensions, install seperti
   addon biasa.
2. Studio: plugin dari Creator Store, asset `16708835782`.
3. Blender: panel `N` → tab `RBXMonkey` → **start server** (port default `31337`).
4. Studio: tab `Blender Sync` → connect.

**Kerja:**

1. Pilih rig di Studio, pilih armature-nya di Blender.
2. `Import from Blender` → animasi masuk Studio sebagai `KeyframeSequence`.
3. Aktifkan `Live Sync` kalau mau melihat hasil setiap kali menyimpan di Blender.
   Ini yang membuat iterasi 5× lebih cepat.
4. `Bone Sync` membuat bone baru di Blender muncul di Studio sebagai `Motor6D` —
   berguna untuk rig custom.

Karena GPL-3.0: jangan reupload plugin ini sebagai plugin berbayar. Turunan juga
harus open source.

## 5.4 Jalur C — FBX resmi (tanpa plugin pihak ketiga)

Satu file = satu animasi. Tidak ada live sync, tapi ini jalur yang didukung penuh
oleh Roblox dan satu-satunya yang bekerja untuk karakter skinned.

**Di Blender**, dengan armature terpilih:

| Setting | Nilai | Kenapa |
|---|---|---|
| Include → Limit to Selected Objects | ON | jangan ikutkan kamera/lampu |
| Transform → Apply Scalings | `FBX Unit Scale` | skala 1:1 dengan Studio |
| Transform → Forward | `Z Forward` | Blender menghadap +Z |
| Transform → Up | `Y Up` | sesuaikan sumbu |
| Armature → Add Leaf Bones | OFF | leaf bone = joint nyasar |
| Armature → Bake Animation | ON (ada keyframe) | tanpa ini, animasi tidak ikut |
| Animation → Sampling Rate | 1 | jangan disubsample |

Catatan dari dua sumber yang tidak sama:

- **Forward tetap `Z Forward`** sesuai halaman resmi `art/blender`. Skill komunitas
  `muse-skills` menulis `-Y Forward`; itu bertentangan dengan dokumen resmi, jangan
  diikuti tanpa uji di Studio.
- Tip komunitas yang belum saya uji: tambahkan satu keyframe ekstra di frame akhir
  supaya editor tidak memotong pose terakhir, dan pakai `Simplify = 0.0`, `NLA Strips`
  dan `All Actions` OFF. Kalau pose terakhir hilang di Studio, coba tip pertama dulu.

Nama file: `teman_walk_01.fbx`.

**Di Studio:**

1. `File → Import` → pilih `.fbx` (boleh juga langsung dari Animation Editor).
2. Cara paling rapi untuk animasi: buka **Animation Editor** dengan rig yang benar
   sebagai target, lalu `⋯ → Import → From FBX Animation` → pilih file.
3. Keyframe masuk ke timeline. Cek durasi, putar, perbaiki easing kalau perlu.
4. `Save` lalu `Publish to Roblox`.

Kalau memakai `File → Import` biasa, pastikan `Rig Type` dan `Scale Unit = Studs`,
dan bahan yang diimpor memang file berisi rig + animasi.

## 5.5 Sesudah data masuk Studio

Yang ada di Studio sekarang adalah `KeyframeSequence` (atau `CurveAnimation`), bukan
animasi yang bisa langsung dipakai game.

1. **Set Looping** — tombol loop di media controls. Loop OFF untuk wave, ON untuk
   idle/walk.
2. **Set Priority** — `⋯ → Set Animation Priority`. Tabel ada di
   `06-roblox-runtime.md`.
3. **Rename keyframe terakhir jadi `End`** — **hanya** kalau animasi ini akan
   menggantikan animasi default karakter (run/jump/idle). Case-sensitive. Kalau
   tidak menggantikan default, jangan disentuh.
4. **Tambah marker** kalau perlu SFX (`Edit Animation Events`).
5. **Bersihkan**: `⋯ → Optimize Keyframes` kalau keyframe-nya padat.
6. **Publish to Roblox** → judul → deskripsi → **Creator** (pilih grup kalau game-nya
   milik grup, kalau tidak asset-nya tidak bisa dipakai game itu) → Submit.
7. Salin **asset ID** dari Toolbox.

## 5.6 Dari asset ID ke kode

Untuk project ini, urutannya wajib:

1. Catat di `assets/asset-ids.md` (tabel sudah ada: animasi, nama aset, frame,
   looping, priority, asset ID).
2. Salin ke `src/ReplicatedStorage/TemanTown/Config.luau`:

```lua
Config.Animations = {
	Idle = { "rbxassetid://1234567890" },
	Walk = "rbxassetid://1234567891",
	Wave = "rbxassetid://1234567892",
}
```

3. `FallbackAnimations` dibiarkan sampai `Config.Animations` terisi penuh, lalu boleh
   dikosongkan.
4. Uji di Studio `Play`.

`NpcController` sudah mengatur priority-nya sendiri (Idle/Movement/Action) — kalau
priority di Studio dan di script berbeda, script yang menang. Tetap set di Studio,
karena itu yang dipakai kalau orang lain memakai asset-mu.

## 5.7 Penomoran versi

Aturan project: `{npc}_{animasi}_{nomor}`.

- Versi baru = **nomor baru**. Jangan timpa file atau publish ulang dengan nama
  yang sama.
- Asset ID lama tetap dipakai build yang sudah live. Menimpa = game lama ikut
  berubah tanpa dites.
- Kalau harus mengganti, publish sebagai `_02`, uji, baru ganti `Config`.

## 5.8 Verifikasi per tahap

| Tahap | Yang harus benar | Kalau salah, gejalanya |
|---|---|---|
| Blender export | jumlah bone dan frame | animasi pendek/panjang aneh di Studio |
| Import Studio | `KeyframeSequence` muncul di rig | tidak ada apa-apa, atau T-pose |
| Play di Animation Editor | gerakannya sama dengan Blender | sebagian tubuh diam (nama bone), atau arah terbalik (sumbu) |
| Publish | asset ID ada | animasi tidak muncul di game |
| Runtime | priority & loop benar | animasi jalan tapi tidak terlihat / berhenti sendiri |
