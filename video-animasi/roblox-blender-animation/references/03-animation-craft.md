# Gate 3 — animasi: dari blocking sampai polish

Sebagian besar isi gate ini bukan tentang Blender. Blender cuma alat; yang dinilai
pemain adalah timing, berat, dan kebaca.

## 3.1 Prinsip klasik, versi yang benar-benar kelihatan di Roblox

Banyak prinsip klasik tidak relevan untuk karakter bersendi kaku. Yang tersisa dan
paling berdampak:

| Prinsip | Wujud nyatanya di project ini |
|---|---|
| **Timing** | 4 frame anticipation sebelum lambaian; napas idle 4 detik |
| **Ease in/out** | Semua keyframe default `Bezier`; `Linear` hanya untuk gerak mekanis |
| **Anticipation** | Badan miring 3° sebelum lengan naik |
| **Follow-through** | Tangan terus bergerak sedikit setelah lengan berhenti |
| **Overlap** | Kepala bergerak 3–4 frame setelah badan |
| **Squash & stretch** | Terbatas di rig kaku — yang terbawa ke Roblox hanya rotasi & translasi per joint, jadi pakai **geser** `LowerTorso` + timing, bukan skala bone (`Motor6D.Transform` itu CFrame, tidak punya skala) |
| **Arcs** | Lengan bergerak di busur, bukan garis lurus |
| **Staging** | Siluet pose kebaca dari kamera pemain |
| **Secondary action** | Kepala menoleh saat tangan melambai |
| **Exaggeration** | 20–30% lebih besar dari referensi asli, bukan 100% |

Yang **tidak** berdampak di R15 standar: shape key, bendy bone, facial rig,
cloth simulation. Jangan buang waktu di sana.

## 3.2 Alur tiga tahap — jangan dicampur

**Tahap 1 — Blocking (keyframe `Constant`)**

- 3–5 pose kunci per animasi. Titik kontak, titik terendah, titik tertinggi, kembali.
- Interpolation `Constant` supaya tidak ada interpolasi yang menipu mata.
- Putar berulang di viewport. Kalau di tahap ini sudah aneh, spline tidak akan
  menolong — kembali ke pose, bukan ke curve.
- Target: siluet tiap pose kebaca saat viewport dikecilkan.

**Tahap 2 — Breakdown & timing**

- Sisipkan pose breakdown di antara pose kunci (biasanya di tengah, tapi tidak
  selalu — breakdown yang digeser 1–2 frame adalah sumber "hidup").
- Geser timing: satu pose kunci dimajukan 2 frame sering mengubah segalanya.
- Baru di sini ubah ke `Bezier`.

**Tahap 3 — Polish (Graph Editor)**

- Rapikan handle. Cari kurva yang "berhenti mendadak" — biasanya karena handle
  `Aligned` di posisi yang salah.
- Tambah overlap: geser keyframe kepala/pinggang 2–4 frame dari badan.
- Tambah settle di akhir: satu overshoot kecil lalu kembali.
- Hapus keyframe yang tidak mengubah apa pun.

## 3.3 Loop: matematika yang tidak bisa ditawar

Roblox **tidak** menginterpolasi dari frame terakhir ke frame pertama. Kalau frame
terakhir beda dengan frame awal, hasilnya kedutan setiap loop.

Resep:

1. Tentukan durasi dalam frame, misal 4 detik @30fps = 120 frame.
2. Kerjakan animasi dari frame pertama (0 atau 1 — pilih satu dan pakai konsisten;
   `docs/02-resep-animasi-teman.md` memakai 0) sampai frame `N`.
3. Copy pose frame pertama → paste di frame `N`.
4. Set `Frame End = N`, lalu `scripts/blender_audit_action.py` harus melaporkan
   delta loop ≈ 0 (set `LOOPED_ANIMATION = True`).

**Konsekuensi yang harus diketahui:** dengan frame `N` identik frame 0, pose itu
dimainkan dua kali berturut-turut di sambungan loop — satu frame, 33 ms. Pada
30fps ini praktis tidak terasa, dan ini yang dipakai hampir semua animasi Roblox.
Kelemahannya baru terasa pada gerakan sangat cepat atau loop 1 detik.

Kalau butuh loop yang benar-benar tanpa frame ganda: jangan duplikat pose, dan
pastikan frame terakhir adalah frame **sebelum** pose pertama kembali. Cara ini
lebih tepat secara matematis tapi lebih rawan — kalau salah hitung satu frame,
hasilnya justru lebih buruk. Untuk pemula: duplikat. Untuk loop pendek dan cepat:
hitung.

Jangan menambah frame ekstra "supaya aman". Frame ekstra berarti pose yang sama
ditahan lebih lama, dan loop-nya terasa tersendat.

Alternatif yang lebih cepat di Blender: pasang **F-Curve modifier `Cycles`** pada
semua kurva, lalu render/preview beberapa loop. Tapi tetap: untuk ekspor, keyframe
awal dan akhir harus benar-benar identik.

Untuk idle bernapas, jangan bikin loop 2 detik. 4 detik terasa tenang; 2 detik
terasa panik.

## 3.4 Root motion: dilarang, dan cara menggantinya

Roblox tidak memindahkan karakter dari animasi. `HumanoidRootPart` yang bergerak di
animasi akan membuat karakter "bergeser" lalu ditarik balik oleh physics — inilah
kaki selip yang semua orang kenal.

Yang benar:

| Kebutuhan | Solusi |
|---|---|
| Jalan ke depan | `Humanoid:MoveTo()` / `Humanoid.WalkSpeed`; animasi jalan di tempat |
| Meluncur / dash | `AlignPosition` atau ubah `CFrame` dari script |
| Lompat | `Humanoid.Jump`; animasi lompat cuma menggerakkan sendi |
| Terlempar | constraint / `LinearVelocity`, bukan animasi |

Praktisnya: **jangan animasikan root sama sekali.** `scripts/blender_audit_action.py`
melaporkan pergerakan root sebagai `[!!]`, dan itu memang aturan yang mau dipakai
sebagai default. Naik-turun badan saat melompat dikerjakan lewat `LowerTorso`, bukan
`HumanoidRootPart` — hasilnya sama di mata pemain, tanpa risiko physics menarik
karakter balik.

Kalau suatu saat kamu benar-benar butuh root bergerak (misal animasi terlempar yang
sengaja), itu pengecualian yang harus ditulis alasannya di brief, bukan default.

## 3.5 Kaki menapak (foot planting)

Kesalahan nomor dua setelah loop. Kaki yang menapak harus **diam relatif ke dunia**
selama fase stance, walau pinggul bergerak.

Cara di Blender:

1. Aktifkan IK pada kaki (target = empty di lantai).
2. Kunci empty itu selama fase stance (keyframe posisi, bukan rotasi).
3. Setelah selesai, bake IK → keyframe rotasi murni.
4. Cek: di frame stance, ujung kaki tidak bergeser sama sekali.

Tanpa IK, cara manual: hitung rotasi `UpperLeg`/`LowerLeg` supaya posisi ujung kaki
konstan. Bisa, tapi lambat dan rawan.

## 3.6 Berat badan & pusat gravitasi

Karakter terasa punya berat kalau:

- Pinggul turun saat kaki menerima beban (bounce, ±0.15 stud cukup).
- Badan miring ke sisi kaki yang menopang, bukan ke tengah.
- Ada jeda sebelum bergerak — massa butuh waktu untuk mulai.

Angka wajar untuk karakter manusia 5 stud: bounce walk 0.10–0.20 stud, geser
pinggul idle 0.03–0.05 stud, kemiringan badan 2–5°.

## 3.7 Easing: Blender → Roblox

Interpolasi Blender tidak diterjemahkan utuh. Yang benar-benar terbawa (dan yang
paling aman) adalah:

| Blender | Roblox | Catatan |
|---|---|---|
| `Constant` | `Constant` | untuk blocking, dan untuk "snap" |
| `Linear` | `Linear` | gerak mekanis, roda, layar |
| `Bezier` (halus) | `CubicV2` | default untuk hampir semua gerakan organik |
| Bezier dengan overshoot | `Elastic` / `Bounce` | perlu dirapikan manual di Studio |
| `Back` (mundur dulu) | `Back` | hanya lewat script (`Enum.EasingStyle.Back`) |

Catatan: UI Animation Editor hanya menampilkan sebagian easing (Linear, Constant,
CubicV2, Elastic, Bounce). `Enum.EasingStyle` punya lebih banyak — kalau membangun
`KeyframeSequence` lewat script, semuanya tersedia.

Handle curve tidak terbawa. Artinya: **polish halus sebaiknya dikerjakan di Blender,
tapi verifikasi feel-nya di Studio.** Kalau hasil di Studio terasa beda, biasanya
karena easing terdegradasi jadi Cubic, bukan karena rig-nya salah.

## 3.8 Marker: titip kejadian ke runtime

Marker dibuat di **Animation Editor Studio**, bukan di Blender. Tapi keputusannya
diambil saat animasi dibuat:

- `FootStep` di frame kontak kaki kiri dan kanan → SFX langkah.
- `WaveStart` / `WaveEnd` → memulai dan menghentikan emote.
- `Hit` → damage window di combat.

Satu marker per kejadian. Marker dobel = suara kaki dua kali.

## 3.9 Kebaca untuk NPC

NPC dilihat dari jarak 10–30 stud, sering sambil bergerak. Konsekuensinya:

- Gerakan kecil (pergelangan tangan 5°, jari) tidak terlihat. Buang.
- Gerakan besar tapi lambat lebih kebaca daripada gerakan kecil dan cepat.
- Kepala adalah bagian yang paling kebaca. Arahkan kepala sebelum badan bergerak.
- Hentikan NPC sejenak sebelum aksi besar — jeda adalah bagian dari animasi.

## 3.10 Keyframe economy

Setiap keyframe = data yang dikirim dan dievaluasi. Untuk NPC yang banyak, ini
nyata.

| Animasi | Target keyframe per bone |
|---|---|
| Idle 4 detik | 3–5 |
| Walk 1 detik | 4–6 |
| Wave 2 detik | 6–8 |

Kalau angka ini terlampaui jauh, biasanya karena Graph Editor dipakai untuk
menambal blocking yang belum benar. Kembali ke tahap 1.

`scripts/blender_audit_action.py` melaporkan jumlah keyframe per bone (`[~]`,
tidak memblokir — angka besar bukan kesalahan otomatis, hanya tanda yang perlu
dijelaskan).

## 3.11 Checklist gate 3

- [ ] Blocking dulu, `Constant`, putar berulang sebelum menyentuh spline
- [ ] Pose kunci kebaca di ukuran 200px
- [ ] Frame terakhir = frame pertama (kalau loop)
- [ ] Tidak ada pergerakan root
- [ ] Kaki menapak tidak bergeser saat stance
- [ ] Overshoot + settle ada di akhir animasi non-loop
- [ ] Easing seragam (tidak campur Linear dan Bezier tanpa alasan)
- [ ] Constraint sudah di-bake
- [ ] Keyframe per bone sesuai target
