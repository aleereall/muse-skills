# Animation brief — [nama animasi]

Diisi **sebelum** buka Blender. Kalau ada baris yang tidak bisa dijawab, animasinya
belum siap dikerjakan.

## 1. Identitas

| Field | Isi |
|---|---|
| Nama animasi | `Teman_Wave_01` |
| Untuk siapa | NPC `Teman` (R15), bisa juga pemain |
| Dipakai di mana | `NpcController:greet()` saat pemain < 12 stud |
| Durasi | 60 frame @30fps = 2.0 detik |
| Looping | OFF |
| Priority | `Action` |
| Root motion | tidak ada |

## 2. Cerita dalam satu kalimat

> Teman berhenti, menoleh ke pemain, melambai dua kali dengan berat badan sedikit
> bergeser, lalu kembali ke pose diam.

Kalau kalimat ini tidak bisa ditulis, yang dibutuhkan bukan animasi — tapi
keputusan desain.

## 3. Beat

| Beat | Frame | Yang harus kebaca |
|---|---|---|
| Awal | 0 | pose idle dasar, sama dengan frame 0 idle |
| Anticipation | 6 | badan miring 3°, tangan turun mundur sedikit |
| Aksi | 14–38 | tangan naik, dua kali lambaian, kepala ikut |
| Settle | 46–56 | tangan turun, sedikit overshoot ke belakang |
| Akhir | 60 | persis pose frame 0 |

## 4. Batasan teknis

- Bone yang boleh bergerak: `RightUpperArm`, `RightLowerArm`, `RightHand`, `Head`,
  `UpperTorso`, `LowerTorso`. Nama di sini nama **bone**, bukan nama `Motor6D`
  (`RightWrist` adalah nama joint, bukan bone — lihat `02-rigging-and-skinning.md`).
- Root (`HumanoidRootPart`) tidak boleh bergerak. Channel lokasi yang statis tidak
  masalah; yang dilarang adalah pergeseran.
- Keyframe budget: ≤ 8 key per bone. Lebih dari itu, cek ulang timing-nya — biasanya
  masalahnya di blocking, bukan di jumlah key.

## 5. Jalur transport (pilih satu, jangan diubah di tengah)

- [ ] A — Den_S (`.rbxanim` via clipboard)
- [ ] B — RBXMonkey (live sync)
- [ ] C — FBX resmi

Alasan memilih: …………………………………………………

## 6. Test kebaca

- [ ] Diputar dari kamera 10 stud: masih kebaca lambaiannya?
- [ ] Viewport dikecilkan ~200px: masih kebaca?
- [ ] Dipotong di frame 30: pose-nya masih enak dilihat (tidak ada pose "setengah jalan")?

## 7. Sesudah selesai

| Item | Isi |
|---|---|
| File kerja | `assets/animations/teman_wave_01.blend` |
| File export | `assets/exports/teman_wave_01.rbxanim` |
| Asset ID | `rbxassetid://…` |
| Dicatat di | `assets/asset-ids.md` |
| Disalin ke | `Config.Animations.Wave` |

---

## Contoh terisi: Idle

| Field | Isi |
|---|---|
| Nama | `Teman_Idle_01` |
| Durasi | 120 frame @30fps = 4 detik |
| Looping | ON |
| Priority | `Idle` |
| Cerita | Teman berdiri santai: napas 4 detik, berat badan pindah sedikit, kepala menoleh pelan |
| Test | frame 120 harus identik dengan frame 0; diputar 3× tidak boleh kedutan |

Napas **4 detik**, bukan 2. Napas cepat = karakter terlihat panik.
