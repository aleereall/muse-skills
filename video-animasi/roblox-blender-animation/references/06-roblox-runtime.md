# Gate 6 — runtime: memutar animasi di Roblox

Bagian yang paling sering diabaikan setelah animasi jadi. Animasi bagus yang
dipanggil dengan cara salah tetap terlihat rusak.

## 6.1 Apa yang sebenarnya disimpan Roblox

| Tipe | Isi | Kapan muncul |
|---|---|---|
| `KeyframeSequence` | daftar `Keyframe`, tiap keyframe berisi `Pose` per part dengan CFrame | hasil Animation Editor dan plugin animasi |
| `CurveAnimation` | track per sumbu (X/Y/Z), Euler atau quaternion | kalau membuka Curve Editor |

Keduanya cuma data. Yang memutar adalah `Animator`. Di dalam `Humanoid`,
`Animator` menulis `Transform` setiap frame untuk 15 joint itu: `Motor6D.Transform`
di rig standar, dan `AnimationConstraint.Transform` di rig hasil Joint Upgrade (lihat
`02-rigging-and-skinning.md` §2.3).

Konsekuensi yang penting dipahami:

- Animasi **tidak** memindahkan karakter. Posisi tetap tugas physics/script.
- Animasi **tidak** mengubah bentuk mesh. Skala hanya lewat `Humanoid` body scale.
- Dua animasi yang jalan bersamaan digabung menurut priority dan weight.

## 6.2 Priority

Roblox membandingkan priority secara numerik; yang lebih tinggi menang.

| Enum | Nilai | Dipakai untuk |
|---|---|---|
| `Idle` | 0 | diam, napas, menunggu |
| `Movement` | 1 | walk, run, swim |
| `Action` | 2 | emote, wave, ambil barang |
| `Action2` | 3 | aksi yang menimpa Action |
| `Action3` | 4 | combo, cutscene |
| `Action4` | 5 | override terakhir |
| `Core` | 1000 | animasi sistem inti — **jangan dipakai untuk gameplay** |

Aturan penugasan:

| Animasi | Priority | Loop |
|---|---|---|
| Idle | `Idle` | ON |
| Walk / Run | `Movement` | ON |
| Wave / emote / gesture | `Action` | OFF |
| Duduk / bangun | `Action2` | sesuai |
| Cutscene (override penuh) | `Action3` atau `Action4` | OFF |

Catatan soal `Core`: nilai enum-nya 1000, tapi halaman Animation Editor mendaftarkan
`Core` sebagai priority **terendah**. Kedua sumber ini tidak konsisten, dan `Core`
memang dipakai engine untuk animasi sistem (fall, swim, climb), bukan untuk
gameplay. Praktisnya: **jangan memakai `Core` untuk animasi sendiri.** Rentang
`Idle`–`Action4` sudah cukup untuk semua kebutuhan, dan perilakunya tidak ambigu.

## 6.3 Pola dasar yang benar

```lua
local humanoid = model:FindFirstChildOfClass("Humanoid")
local animator = humanoid:FindFirstChildOfClass("Animator")
if not animator then
	animator = Instance.new("Animator")
	animator.Parent = humanoid
end

local animation = Instance.new("Animation")
animation.AnimationId = "rbxassetid://1234567890"

local track = animator:LoadAnimation(animation)
track.Priority = Enum.AnimationPriority.Action
track.Looped = false

track:Play(0.15)      -- fadeTime
```

Empat kesalahan yang sering terjadi:

1. **`Humanoid:LoadAnimation`** — sudah deprecated. Pakai `Animator:LoadAnimation`.
2. **Membuat track di dalam loop.** `LoadAnimation` setiap kali main = bocor.
   Buat sekali, simpan, panggil `:Play()` berulang.
3. **Memutar animasi di client untuk NPC milik server.** Pemain lain tidak melihat
   apa pun. Untuk NPC: buat `Animator` di server.
4. **Tidak `WaitForChild("Animator")`.** Karakter baru sering belum punya
   `Animator` saat script jalan.

## 6.4 Fade, weight, speed

| Method | Gunanya | Angka wajar |
|---|---|---|
| `Play(fadeTime, weight, speed)` | mulai | fade 0.1–0.3 detik |
| `Stop(fadeTime)` | berhenti | fade 0.2–0.3 |
| `AdjustSpeed(speed)` | ubah tempo mengikuti kecepatan | walk: `speed = walkSpeed / 8` |
| `AdjustWeight(weight, fadeTime)` | campur dua animasi | 0–1 |

Fade 0 = patah. Fade 0.5 = lambat dan lembek. 0.15–0.25 hampir selalu benar untuk
transisi state.

Untuk walk yang mengikuti kecepatan karakter:

```lua
local baseSpeed = 8 -- kecepatan animasi dibuat
track:AdjustSpeed(math.max(0.4, humanoid.WalkSpeed / baseSpeed))
```

Tanpa ini, NPC yang jalannya diperlambat akan terlihat seperti berjalan di atas es.

## 6.5 Loop

`Looped` di-set di `AnimationTrack`, dan juga tersimpan di asset (hasil tombol loop
di Animation Editor). Kalau keduanya berbeda, yang menang adalah nilai di track.

Looping tidak menginterpolasi akhir → awal. Kalau animasinya dijahit dengan benar,
tidak terlihat. Kalau tidak, kedutan setiap siklus.

## 6.6 Marker

Event track-nya tidak tampil secara bawaan: klik ikon setelan di kanan timeline →
**Show Animation Events**. Baru setelah itu `Edit Animation Events` bisa dipakai.
Markernya dipanggil dengan:

```lua
track:GetMarkerReachedSignal("FootStep"):Connect(function(paramString)
	-- mainkan SFX langkah
end)
```

Aturannya:
- Nama marker harus sama persis, case-sensitive.
- Marker hanya terpanggil kalau track benar-benar lewat frame itu. Kalau di-`Stop`
  lebih awal, tidak terpanggil.
- Jangan taruh logika gameplay penting di marker. Marker untuk presentasi
  (SFX, VFX), bukan untuk state machine.

## 6.7 NPC: pola yang dipakai project ini

`NpcController.luau` sudah benar strukturnya: track dibuat sekali di
`_loadAnimations`, lalu `play`/`stop` dipanggil per state. Hal yang perlu dijaga
saat menambah animasi:

1. Tambah entri di `Config.Animations` — jangan bikin track baru di tengah loop.
2. Kalau menambah state baru (misal `Sit`), tambah juga method `playSit`/`stopSit`
   dengan pola yang sama, dan pastikan state sebelumnya dihentikan dulu.
3. `Wave` non-loop: durasi `Config.WaveSeconds` harus **lebih panjang** dari
   panjang animasi. Kalau lebih pendek, lambaiannya terpotong di tengah.
4. Untuk banyak NPC, jangan memuat ulang animasi saat state berubah-ubah cepat.
   `IsPlaying` dicek dulu sebelum `Play`.
5. `NpcController` **tidak** menyetel `track.Looped` — yang dipakai adalah nilai
   loop dari Animation Editor. Jadi `Wave` wajib di-publish dengan loop **OFF**.
   Kalau lupa, lambaiannya berulang sampai `:Stop()` di script memotongnya, dan
   potongan itu kelihatan.

Versi yang lebih rapi: `templates/anim-playback.luau` — modul yang memisahkan
"state" dari "caranya memutar".

## 6.8 Cutscene

Cutscene di Roblox bukan animasi — ia pengaturan kamera + animasi karakter +
penahanan pemain.

```lua
-- Dipanggil dari LocalScript: kamera hanya milik client.
local Players = game:GetService("Players")
local player = Players.LocalPlayer
local camera = workspace.CurrentCamera
local character = player.Character or player.CharacterAdded:Wait()
local humanoid = character:WaitForChild("Humanoid")

local oldCameraType = camera.CameraType
local oldWalkSpeed = humanoid.WalkSpeed
local oldJumpHeight = humanoid.JumpHeight

-- 1. Kunci pemain
camera.CameraType = Enum.CameraType.Scriptable
humanoid.WalkSpeed = 0
humanoid.JumpHeight = 0

-- 2. Posisikan kamera (CFrame, bukan Position + LookAt terpisah)
camera.CFrame = CFrame.lookAt(
	Vector3.new(0, 8, 20),
	Vector3.new(0, 5, 0)
)

-- 3. Jalankan animasi NPC, dengan batas waktu
local finished = false
task.spawn(function()
	finished = npcAnim:playOnce("Talk")
end)

local deadline = os.clock() + 5
while not finished and os.clock() < deadline do
	task.wait(0.05)
end

-- 4. Kembalikan — harus terjadi walau cutscene gagal
camera.CameraType = oldCameraType
humanoid.WalkSpeed = oldWalkSpeed
humanoid.JumpHeight = oldJumpHeight
```

Yang wajib ada di setiap cutscene:

- **Timeout.** Kalau ada `:Wait()` yang tidak pernah selesai, pemain terkunci
  selamanya. Bungkus dengan `task.delay` atau cek batas waktu.
- **Pemulihan.** `CameraType`, `WalkSpeed`, dan `JumpHeight` harus kembali walau
  cutscene gagal.
- **Jalan keluar.** Pemain keluar game di tengah cutscene: state tidak perlu
  disimpan.
- **Skip.** Kalau lebih dari 10 detik, sediakan cara melewati.

Kalau cutscene-nya hanya untuk dilihat sekali (bukan interaktif), pertimbangkan
merendernya di Blender sebagai video dan memutarnya lewat `VideoFrame`. Lebih bagus
gambarnya, tanpa risiko state rusak.

## 6.9 Performa

| Masalah | Sebab | Solusi |
|---|---|---|
| FPS turun dengan banyak NPC | tiap NPC punya track dan keyframe padat | optimalkan keyframe, kurangi NPC yang bergerak bersamaan |
| Animasi "berpikir" lambat | evaluasi dibatasi | `Animator.PreferLodEnabled = false` untuk karakter penting |
| Animasi jauh tetap dievaluasi | LOD | `Animator.PreferLodEnabled = true` untuk NPC jauh yang tidak penting |
| Sendi bergetar | dua animasi priority sama, weight 1 | bedakan priority, atau `AdjustWeight` |

Angka praktis: NPC dengan 15 bone dan ≤ 8 key per bone, 20 NPC aktif bersamaan,
masih aman di perangkat kelas menengah. Kalau butuh lebih, mulailah dari
mengurangi jumlah bone yang beranimasi, bukan dari mengurangi NPC.

## 6.10 Checklist gate 6

- [ ] `Animator` ada dan dipakai (bukan `Humanoid:LoadAnimation`)
- [ ] Track dibuat sekali, disimpan, dipakai ulang
- [ ] Priority eksplisit per animasi, sesuai tabel
- [ ] `Looped` benar untuk tiap animasi
- [ ] `AdjustSpeed` dipakai kalau kecepatan gerak berubah
- [ ] Marker dipasang untuk SFX, nama sama persis
- [ ] NPC: animasi diputar di server
- [ ] Cutscene: ada timeout, pemulihan state, dan jalan keluar
