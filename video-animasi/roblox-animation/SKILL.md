# Roblox Animation — Shorts gaya capybluh di Blender + animasi in-game di Studio

> **Dua dunia, jangan dicampur.** Dunia 1 (jalur utama user): **video Shorts bergaya
> Roblox di Blender** — render MP4, karakter blocky R6, humor visual tanpa dialog.
> Dunia 2: **animasi in-game di Roblox Studio** — KeyframeSequence, Animator,
> dimainkan di game. Skill ini mencakup keduanya, tapi selalu sebutkan dunia mana
> yang sedang dibahas. Riset lengkap: `riset.md` (27 Nov 2026 + deep research
> 30 Nov 2026). Proyek aktif user: `in-this-town-number/` (Shorts "In This Town,
> Everyone Has a Number", Blender 5.3, laptop Windows RTX 3050, 16 GB RAM).

> **Koreksi 2026-12-02** (dari riset `aleereall/TemanTown`, diverifikasi ke docs resmi Roblox): FBX Forward = Z (bukan -Y); daftar 17 pose FACS diganti ke daftar resmi; klaim AJU Fase 3 akhir 2026 belum terkonfirmasi; tip keyframe ekstra di akhir masih tip komunitas (belum teruji).

## Pilih jalur dulu

| Tujuan | Jalur | Alat utama |
|---|---|---|
| Shorts vertikal 9:16 gaya capybluh/onca (video) | **Blender 5.3, render Eevee** | Rig R6 manual (`bpy`) atau rig siap pakai, keyframe manual |
| Animasi NPC/emote di dalam game | **Roblox Studio** | Animation Editor / Clip Editor, atau Apex Animator (gratis) |
| Animasi Blender → dipakai di game | Blender → FBX → Clip Editor → Publish | Cautioned/RBXMonkey, bake dulu |
| Draft gerak cepat (in-game, R15 saja) | Tool AI resmi Roblox (beta) | Prompt to Animation, Motion Rebuilder, Animation Capture |

## 1. Workflow Shorts Blender (jalur utama)

Urutan yang terbukti di proyek user — jangan dibalik:

1. **Naskah + storyboard dulu.** Tulis premis 1 kalimat, pecah jadi 5–9 adegan,
   tiap adegan 1 visual + 1 teks layar + 1 SFX. Tanpa dialog: cerita harus
   terbaca dari gambar + ekspresi saja.
2. **Kunci durasi per adegan** (total Shorts ~50–60 dtk, 30 fps). Audio/VO
   dulu, baru gerak — perubahan timing belakangan memaksa ulang segalanya.
3. **Bangun karakter + set sebagai rig `bpy`** (lihat §2). Satu script
   `build_frames.py`: 1 still frame per adegan.
4. **Kirim frame per adegan ke user, tunggu konfirmasi SEMUA frame.**
   Baru setelah itu tulis script animasi penuh + render. (Aturan user,
   berlaku untuk semua video — dilanggar sekali di turbofan, jangan diulang.)
5. **Animasi manual, shape-by-shape**: tiap aset di tiap frame bergerak
   dengan animasinya sendiri. Bukan slow zoom/fade, bukan slideshow.
6. **Render Eevee 1080×1920 30 fps**, QC numerik (cek beda antar frame,
   tidak ada frame hitam), lalu mux SFX + musik CC0 dengan FFmpeg.

**Prinsip gerak (30 fps):** snap 2–4 frame, cepat 6–8, normal 12–15,
lambat/berat 20–30, dramatis 40+. Ekspresi besar ditahan (hold) 12–24 frame
supaya terbaca. Timing Roblox itu cepat: gerakan combat 0,3–0,7 dtk,
5 pose: idle, antisipasi, kontak, follow-through, recovery.

## 2. Karakter — R6 vs R15

| Aspek | R6 (pilihan user buat Shorts) | R15 |
|---|---|---|
| Part | 6 (kepala, torso, 2 lengan, 2 kaki) | 15 (siku, lutut, pergelangan, torso 2 bagian) |
| Gerak | Kaku satu bongkah — **justru ciri khasnya** | Lentur, natural |
| Komedi | Lewat wajah + squash & stretch + timing | Sama, tapi "terlalu halus" bisa hilang rasa Roblox-nya |
| Rigging/render | Paling ringan di laptop | Lebih berat, posing lebih lama |
| Tool AI (Prompt to Animation, Capture, NPCMotion) | **Tidak didukung** | Didukung semua |

**Tetap R6 untuk Shorts ini.** R15 baru dipertimbangkan bila satu adegan
(dance/aksi lentur) mustahil di R6 — dan itu pun sebagai karakter terpisah,
bukan mengubah karakter utama.

**Proporsi R6 baku (terverifikasi):** 1 stud = 0,28 m. Torso 2×2×1 stud,
lengan & kaki 1×2×1 stud masing-masing, tinggi total ±5 stud (±4,75–5,12).
Di Blender (meter): torso 0,56×0,56×0,28; lengan/kaki 0,28×0,56×0,28.
Ukuran kepala masih konflik antar sumber (±1,2 stud vs klaim lain) —
**belum terverifikasi**, cek langsung di Studio sebelum dijadikan patokan.
Karakter asli Roblox memang box — yang bikin hidup adalah wajah + squash &
stretch (±15% saja, kubus yang terlalu penyok terlihat rusak), bukan detail mesh.

**Rig siap pakai (pilih satu, jangan campur):**

- **R6 IK+FK V2.22 (Aeresei)** — rig premade paling penting. Download `.blend` +
  `.rbxm` dari **lampiran thread DevForum asli**
  (`roblox.com/t/r6-ik-fk-blender-rig-v222/3586405`), bukan mirror acak.
  Gratis, **lisensi tidak dinyatakan — boleh pakai, jangan redistribusi**
  file rig-nya. Butuh akun Roblox + akses DevForum. **Belum terbukti jalan
  di Blender 5.3** (dites di 4.x).
- **Roblox Starter Rigs (Softy / ChillingParibes, Gumroad $0)** — rig GFX
  (Blocky, 2.0, Boy, Woman, Man, Girl, Superhero) + 350+ wajah klasik
  upscale 4K + Torso Bendiness khusus Blocky. Paling cepat buat Shorts.
  **Bukan rig Motor6D autentik — animasinya tidak bisa diekspor ke Studio.**
  Buat video saja, itu tidak masalah. Lisensi Gumroad kustom: personal &
  komersial boleh, redistribusi/jual ulang dilarang. Butuh akun Gumroad
  (checkout $0 minta email).
- **Cautioned / RBXMonkey (Blender Animations Plugin, GPL-3.0, gratis)** —
  jalur transfer rig Studio ↔ Blender (`.rbxanim`/FBX, live sync port 31337,
  bone sync). v3.1.3 (6 Nov 2026), status "Awaiting Review" di Blender
  Extensions. **Belum ada catatan rilis yang menyebut Blender 5.3** (baru
  5.2) — uji dulu di laptop sebelum dijadikan tulang punggung. Mulai v3.3
  butuh login OAuth Roblox untuk load sebagian besar aset.
- **openrig-studio (hildlabs, MIT, 30 star, aktif)** — draft animasi R15
  dari AI, kirim ke Studio via MCP. **R15 saja, untuk game — bukan untuk
  render video Blender.**
- **Paribes Rig Vault (Gumroad $0+)** — 50 rig GFX tak biasa (Korblox,
  Headless Horseman, mech, dll.) buat variasi NPC/monster. **AEPBR Rig
  (Gumroad $0+, masih BETA)** — rig wajah paling canggih (mata/alis/mulut/
  gigi/lidah, blink, ARKit mocap) — inspirasi face-rig, belum tentu cocok 5.3.

**Custom character / UGC (aturan 2026):** jual UGC butuh verifikasi ID +
langganan Plus/Premium + 80 Robux/item + publishing advance; aksesori rigid
≤4.000 tris, tekstur ≤1.024 px; layered clothing & dynamic head **hanya R15**.
Buat video, yang relevan: **karakter "original, Roblox-style" yang dibangun
manual + avatar user sendiri** adalah jalur paling aman (lihat §5).

## 3. Animasi in-game (Studio) — ringkas

- **Animator adalah otaknya.** `Animator` di dalam `Humanoid` (pemain) atau
  di bawah `AnimationController` (NPC/rig tanpa Humanoid) yang memutar
  `AnimationTrack`. Track hanya didapat dari `Animator:LoadAnimation` —
  jangan `Instance.new("AnimationTrack")`, jangan load di `Humanoid`
  (deprecated).
- **KeyframeSequence adalah datanya.** `Animation` cuma referensi ke asset ID
  (`rbxassetid://...`); di dalamnya ada `KeyframeSequence` berisi `Keyframe`
  berisi pohon `Pose` per joint. Tulis pose sebagai **FK, bukan IK** —
  KeyframeSequence itu pohon rotasi per joint (satu per Motor6D); IK bikin
  roll lengan bebas dan anggota badan "pop" antar frame.
- **Prioritas:** animasi default jalan di `Core`. Emote/serangan harus
  `Action` (atau lebih tinggi), kalau tidak ketutup animasi jalan. Jangan
  pose kaki di animasi idle full-body kalau tidak mau walk-nya ketutup.
- **Kepemilikan:** animasi yang di-upload akun pribadi tidak jalan di game
  milik grup, dan sebaliknya. Upload ulang ke pemilik game yang benar.
  Ini penyebab nomor satu "animasi tidak jalan" yang bukan bug kode.
- **TweenService bukan buat sendi karakter.** Tween menganimasikan properti
  (Position, Color, Size) — buat pintu/platform/UI. Sendi digerakkan Animator.
- **Editor resmi kini bernama Clip Editor** (dulu Animation Editor), 30 fps
  default (24 fps opsional), 5 easing style. Trik loop tanpa pop: duplikasi
  keyframe pertama sebagai keyframe terakhir.
- **Avatar Joint Upgrade (AJU) — TERVERIFIKASI SEBAGIAN.** R15 kini pakai
  `AnimationConstraint` (bukan Motor6D); `C0/C1/Part0/Part1` read-only;
  `IsA("Motor6D")` tidak menemukan sendi baru — cari `AnimationConstraint`
  dulu, fallback ke Motor6D. `Transform` bekerja sama seperti dulu.
  R6 di luar jalur konversi standar AJU. Klaim 'Fase 3 (migrasi paksa)
  ditargetkan akhir 2026' **belum terkonfirmasi** — halaman joint-upgrade
  resmi 404 (TemanTown 09-riset-status §2b).
- **Blender → Studio (FBX, per docs resmi Roblox, diverifikasi
  2026-12-02):** bake dulu (Bake Action + Visual Keying) → Export FBX:
  Apply Scalings = FBX Unit Scale, Forward = Z Forward, Up = Y Up,
  centang Triangulate Faces, **matikan Add Leaf Bones** (per
  export-requirements),
  matikan NLA Strips / All Actions / Force Start-End Keyframes, Simplify =
  0.0 → Clip Editor → Import → From FBX Animation → Publish. Batas impor
  mesh 20.000 tris; animasi 30 fps; satu klip per file. Jebakan: editor
  cenderung memotong pose di frame terakhir — tambah 1 keyframe ekstra
  di akhir (tip komunitas, belum teruji). Impor tersimpan di folder
  `AnimSaves` (ServerStorage, lokal —
  harus di-publish untuk dapat Asset ID).

**Jebakan Blender (dari SyphoDev, 28 jebakan):** rig yang membawa Action
rest pose membuat pose yang lo set tidak kelihatan di render — obatnya
insert keyframe ke Action yang sama lalu `frame_set()` per frame. Kalau
tulang FK kelihatan mati, cek switch IK/FK dulu (`ARM_IK_FK` / `LEG_IK_FK`,
1.0 = IK, 0.0 = FK). Jangan langsung vonis rig rusak.

**Tool AI resmi Roblox (beta, gratis, R15 saja):**

- **Prompt to Animation + Motion Rebuilder (5 Nov 2026)** — teks jadi klip
  R15 (maks 10 dtk, tanpa jari/wajah); Motion Rebuilder mengubah klip R6
  lama jadi R15. Beta Features → Animation Generation in Assistant →
  `/generate_animation`. Limit 4 generasi/menit/akun. Kadang lutut/siku
  menekuk ke arah yang salah; ada slider Blend dan Bend.
- **Animation Capture (beta, gratis)** — video <15 dtk, 1 orang, kamera
  stabil → keyframes R15; Face Capture via webcam ≤60 dtk (butuh Dynamic Head
  + usia 13+ terverifikasi).
- **Studio MCP resmi (4 Nov 2026)** — agen luar bisa baca/edit script,
  playtest, screenshot, dan panggil `generate_animation`. Pakai salinan place.

**Tool AI pihak ketiga (R15 saja, berbayar):** NPCMotion / NoCapMocap —
teks atau video → R15, ~$0,16–0,28/detik (1 kredit = 1 detik, paket dari
$7; plan $9–$99/bln), klip maks 10 dtk, foot-lock. NoCapMocap: 4 variasi
per prompt, video sampai 8 orang. **Tidak berguna buat rig R6 user —
jangan beli untuk Shorts ini.** Perbandingan vendor ditulis vendor yang
berkompetisi — tidak ada pengujian independen.

**Plugin Studio (in-game, berbayar vs gratis):** Moon Animator 2 (@xsixx,
Creator Store asset 4725618216, sejak 2020) $29,99 ($19,99 saat sale) —
paling mapan, tutorial melimpah. Eclipse Animator (riftkuro, rilis 14 Okt
2026) $19,99 — klaim impor/ekspor Blender dua arah belum teruji independen.
**Apex Animator (codedtocode, 6 Okt 2026) GRATIS** — IK/FK, graph editor
Bezier, layers, animasi wajah, Team Create — coba ini dulu sebelum beli.
**Jangan pernah** pakai Moon Animator dari mirror GitHub / crack / "unlocked":
plugin bajakan adalah jalur umum penyebaran script jahat.

## 4. Animasi wajah — alat cerita utama Shorts tanpa dialog

Tanpa dialog, ekspresi adalah dialognya. Aturan: ekspresi dilebih-lebihkan
**150–200% dari manusia normal** supaya terbaca di layar HP 9:16; masuk
2–6 frame (kaget paling cepat, sedih paling pelan), **hold 12–24 frame**,
interpolasi **Constant** untuk pergantian ekspresi (Linear/Bezier bikin wajah
"meluncur" setengah-setengah). Satu karakter berekspresi besar, karakter lain
tetap datar — kontras itu punchline-nya.

**Teknik, diurutkan buat proyek ini (Blender, kepala kubus R6):**

1. **Bone-driven geometri terpisah — TERBAIK.** Mata/alismu/mulut sebagai
   objek terpisah (sphere pipih, box tipis) di permukaan kepala, di-parent
   ke bone, di-keyframe lokasi/rotasi/skala. Bisa 100% dilebih-lebihkan
   (mata melotot = skala pupil 1,5x + alis naik 0,3 stud), render Eevee
   ringan, tiap ekspresi cuma 2–4 keyframe. **Ini yang dipakai proyek
   aktif user** (mata oval + alis + mulut box/sphere, wajah smug custom).
2. **Texture swapping — cadangan terbaik.** 6–10 gambar wajah PNG transparan
   (netral, kaget, senang, sedih, marah, smug, mata-tertutup, mulut-O),
   dipilih lewat satu Value node → rantai Mix (atau atlas + geser UV).
   Keyframe Value dengan interpolasi Constant. Paling dekat dengan *look*
   capybluh (wajah terlihat seperti gambar 2D yang diganti per ekspresi).
   Pakai ini untuk varian yang mustahil dari geometri (mata spiral pusing,
   mata hati, air mata).
3. **Shape keys (blendshape) — nomor 3.** Berguna untuk mulut/alis geometri
   itu sendiri (skala/geser), bukan untuk kepala kubus (tidak ada kelopak/
   bibir yang bisa di-deformasi halus). Pisah kiri/kanan (`..._L`/`..._R`)
   untuk smug asimetris. Hibrida ideal: bone (#1) + 2–3 shape key kecil.
4. **Dynamic Heads / FaceControls (FACS) — referensi saja, bukan jalur
   render.** Kepala = Skinned MeshPart + `FaceControls` (nilai 0–1 per
   kontrol FACS) + Cage. Syarat publish Marketplace: minimal **17 pose
   wajib** (daftar resmi
   create.roblox.com/docs/avatar/dynamic-heads/specifications,
   diverifikasi 2026-12-02: LeftEyeClosed, RightEyeClosed, EyesLookDown,
   JawDrop, Pucker, LeftLipCornerPuller, RightLipCornerPuller, ChinRaiser,
   ChinRaiserUpperLip, LeftCheekRaiser, RightCheekRaiser,
   LeftInnerBrowRaiser, RightInnerBrowRaiser, LeftLipCornerDown,
   RightLipCornerDown, LeftLowerLipDepressor, RightLowerLipDepressor),
   kepala ≤4.000 tris
   (total avatar 10.742). Dirancang untuk **R15**; klaim "R6 compatible"
   dari listing UGC belum terbukti. Yang bisa diambil: **daftar 17 pose
   sebagai checklist ekspresi**. Tool pembantu: Rigsmith Dynamic Head
   Builder $12, BoneBake $15 (GPL-3.0) — keduanya **belum dites di
   Blender 5.3**.

**Set ekspresi minimal (7 pose, kunci semua adegan):** netral, kaget (mata
melotot + mulut O), senang/tawa, sedih, marah, smug (satu alis naik + senyum
miring + mata melirik), lelah/pasrah. Tambahan bila sempat: bingung, jijik.

| Aksi wajah (30 fps) | Masuk | Hold | Keluar |
|---|---|---|---|
| Kedip normal | 2 f tutup, 2 f buka | — | — |
| Kaget | 2–3 f (snap) | 12–18 f | 6–8 f |
| Senyum → tawa | 4–6 f | 12 f | 6 f |
| Sedih | 8–12 f (pelan!) | 18–30 f | 8 f |
| Marah | 3–4 f | 10–15 f | 6 f |
| Smug | 4–6 f | 15–24 f (punchline — tahan lama) | 6 f |
| Angka di atas kepala berubah | 2 f (pop) | — | — |

**Pola capybluh (dari repost, bukan pengakuan kreator):** siklus reaksi
bertingkat vs objek statis (netral → bingung → kesal → marah → jijik →
smug → pasrah); bait-and-switch emosi (tahan marah ~7 dtk, flip ke tawa
dalam 2–3 frame); ekspresi berubah bersamaan dengan pergantian situasi.
**Tool capybluh tetap BELUM terverifikasi** (Blender vs Moon Animator) —
jangan jadikan klaim tool-nya sebagai fakta.

**Classic face decal SUDAH MATI (koreksi besar).** Classic Faces & Heads
dihapus dari katalog/inventaris **24 Maret 2026**, diganti Dynamic Head.
ID-ID lama (Man Face 86487700, Epic Face 42070576, Super Super Happy
494291269, Chill 7074764, dll.) hanya arsip — tidak bisa dibeli/dipasang
di game baru. Buat video Blender ini tidak masalah: tiru *tampilannya*
(gambar wajah PNG buatan sendiri di depan kepala kubus), jangan rencanakan
workflow yang bergantung pada sistem decal klasik. Catatan: ID katalog ≠
ID decal gambar (Epic Face 42070576 vs gambarnya 109251560).

**Face capture:** di Roblox butuh usia 13+ terverifikasi + Dynamic Head,
hasilnya keyframe Studio (bukan file Blender) — bukan jalan pintas buat
video. Jalur gratis ke Blender ada (Universal Facial Mocap/MediaPipe →
52 blendshape ARKit; LiveLinkFace iPhone + add-on GPL-3.0; studioigor/
3d-animator-skill MIT; video2mocap Apache-2.0) — tapi butuh shape key
ARKit yang dibuat manual dulu + smoothing + exaggeration; hasil webcam
jauh di bawah iPhone TrueDepth. **Untuk Shorts tanpa dialog, akting manual
5–7 pose kunci hampir selalu lebih lucu** daripada retarget mentah.

**Prinsip tanpa dialog (12 Prinsip Disney, yang relevan):** anticipation
(2–4 frame sebelum kaget, mata menyipit dulu), squash & stretch (±15%),
staging (wajah menghadap kamera saat punchline), timing, exaggeration,
follow-through. Kunci ekspresi + gerakan kepala + SFX dalam satu beat
yang sama — wajah saja tidak cukup; kepala menunduk + bahu turun menjual
"sedih" lebih dari sekadar mulut turun.

**Character locking / face memo — kunci wajah antar episode (adaptasi).**

Diambil dari workflow AI-video artikel @kodama_aiojisan "Muse 動画制作の教科書"
(4 Des 2026, via quote-post @niramayo2096) — aslinya buat video AI, diadaptasi
ke Blender manual di sini. **Ini adaptasi, bukan teknik yang sudah terbukti di
render Blender user** — yang terbukti baru aturannya di bawah; tampilannya
masih harus dilihat di frame render user.

- **Face memo = spesifikasi wajah yang dikunci per karakter.** Satu file per
  tokoh (mis. `characters/pak-ali.md` di folder proyek) berisi angka yang
  sama dipakai tiap episode: ukuran kotak mata/mulut/alis + nilai rotasi
  sumbu Y per ekspresi (aturan AGENTS.md: rotasi wajah sumbu Y,
  `rot=(0,angle,0)` — BUKAN sumbu Z; smile MouthL `(0,+25,0)`, MouthR
  `(0,-25,0)`; mata happy EyeA `(0,-35,0)`, EyeB `(0,+35,0)`). Jangan
  kira-kira ulang tiap episode — kalau angkanya beda, mukanya beda.
- **Character sheet = 4 render still dari Blender** (depan / samping /
  jalan / close-up wajah) sebagai acuan visual per karakter. Contoh utama:
  Pak Ali (jas hitam + dasi merah + peci hitam) dan protagonis party
  (avatar user). Render sheet ini sekali per karakter, dipakai ulang tiap
  episode.
- **Tes 6 detik, 1 gerakan, sebelum episode penuh.** Render 1 shot tes
  pendek (satu aksi, mis. angguk pelan 1x), konfirmasi wajah + proporsi
  dulu. Kalau wajah sudah lolos di tes, baru bangun episode penuh.
- **1 perbaikan per iterasi.** Kalau frame salah, ubah 1 hal saja, render
  ulang, cek ulang — selaras dengan aturan frame-confirmation (kirim frame,
  tunggu konfirmasi semua, baru animasi).
- **Jebakan dari uji penulis artikel:** karakter neneknya lolos uji wajah
  setelah 2 tes 6 detik, tapi kacamatanya melorot di tengah adegan. Analog
  di Blender: aksesori (peci, kacamata, dasi) yang bergeser antar shot —
  parent aksesori ke bone kepala dan cek posisinya di tiap frame
  konfirmasi, jangan cuma di frame pertama.

## 5. Asset — dari mana ambil, apa lisensinya

Detail lengkap + tabel: `assets.md`. Ringkasan yang harus diingat:

**✅ Aman dipakai (video monetisasi):**
- Karakter blocky **orisinal buatan sendiri** (rig R6 manual + rambut/wajah/
  baju digambar sendiri) — satu-satunya jalur bersih 100%.
- Mesh **Roblox-Bacon-Hair resmi di Sketchfab (CC-BY-4.0)** — upload akun
  resmi Roblox (@Robloxs), boleh komersial **dengan atribusi** di deskripsi
  video. Download butuh login gratis. **Satu-satunya mesh "asli Roblox"
  yang berlisensi jelas.**
- Prop generik **CC0** (Kenney, Quaternius, KayKit, Poly Haven, Poly Pizza)
  — tanpa login, tanpa atribusi. Paling aman buat meja/pohon/bangunan.
- Model Meshy free plan (**CC BY 4.0**, boleh komersial + kredit "Model
  created with Meshy – CC BY 4.0 License") — jangan generate dari
  foto/referensi Roblox. Model CGTrader/TurboSquid berlabel **Royalty-Free**
  (bukan Editorial) — buat prop, bukan karakter Roblox.
- Musik/SFX **CC0** (Openverse, Freesound).

**⚠️ Abu-abu / jangan:**
- Ekstrak mesh katalog/UGC apa pun ke Blender — ToS Roblox (§3.3, §3.4.1,
  efektif 2026) melarang pemakaian Roblox-Owned Content di luar Services
  tanpa izin tertulis. Classic Avatars (R6/R15) adalah merek dagang Roblox;
  video monetisasi = konten komersial. Praktiknya: ribuan channel tidak
  ditindak (toleransi penegakan, bukan izin) — risiko rendah tapi bukan nol,
  membesar seiring channel tumbuh. Jangan pakai logo Roblox di thumbnail.
- Model Sketchfab/Thingiverse/Printables berlabel **CC-BY-NC** (NC = tidak
  boleh monetisasi) atau dari ripper (bukan akun resmi Roblox) meski berlabel
  CC-BY. **Selalu cek label per model, bukan per situs.**
- Item UGC yang meniru IP pihak ketiga (mis. rambut "Gojo/Sukuna") — melanggar
  dua lapis hak (kreator UGC + pemegang IP anime).
- **Jangan pernah** kirim cookie `.ROBLOSECURITY` ke tool pihak ketiga —
  itu kunci penuh akun; pemakaian untuk scraping bisa berujung moderasi akun.
- Tool ekstraksi ≠ izin: `reverse-roblox-items` (MIT) dan RBXMonkey (GPL)
  adalah tool legal — **hasil ekstraknya tetap milik Roblox/kreator**.
  RBXMonkey tetap berguna untuk rig/avatar **sendiri**.

**Lisensi CC singkat:** CC0 = bebas total. CC-BY = boleh komersial, wajib
kredit. CC-BY-SA = + turunan harus berlisensi sama. **CC-BY-NC = tidak boleh
monetisasi.** ND = tidak boleh dimodifikasi. "Royalty-free" ≠ gratis —
artinya tanpa royalti lanjutan, biasanya dilarang redistribusi file mentah.
"Gratis download" ≠ "bebas dipakai komersial".

**Kebiasaan wajib:** tiap aset CC-BY yang dipakai dicatat di `CREDITS.md`
proyek (sumber + lisensi + tanggal download) — seperti yang sudah dilakukan
buat musik. Kalau suatu hari ada klaim, file ini bukti itikad baik.

**Item katalog populer (ID terverifikasi):** Pal Hair ("Bacon Hair")
**63690008** (gratis, 17 Jul 2012, 2.113.685 favorit) — mesh resminya yang
legal via Sketchfab di atas. ID rambut lain (Messy Hair 26658141, dll.)
dari sumber sekunder Feb 2026 — verifikasi ulang di katalog sebelum dipakai.
Baju klasik Roblox adalah tekstur template 2D (585×559), bukan mesh —
bikin sendiri di GIMP/Photoshop dalam 10 menit, 100% milik sendiri.

## 6. Kapan TIDAK cocok

- Video generatif fotoreal / AI clip (Veo, Sora) — bukan animasi rig.
- Mau hasil instan tanpa posing manual — tool AI di §3 hanya draft R15,
  tetap butuh poles manual; untuk Shorts R6, manual tetap jalurnya.
- Mau pakai aset katalog rip di video monetisasi tanpa risiko — tidak ada
  jalur seperti itu; baca §5.
- Render di VM ini — VM tanpa GPU, RAM ~600 MB, Blender tidak terinstall.
  Render di laptop user (Blender 5.3, RTX 3050).

## 7. SOP keamanan

- Jangan install plugin Studio / add-on Blender dari mirror GitHub, crack,
  atau "unlocked" — plugin bisa berisi script berbahaya. Hanya dari Creator
  Store, Blender Extensions, atau repo resmi yang dikenal.
- Jangan jalankan script Blender (`.py`/`.blend` dari internet) tanpa
  membaca isinya dulu; buka `.blend` pihak ketiga dengan "Trusted Source"
  dimatikan bila ragu.
- Jangan tulis secret/key/token/cookie (termasuk `.ROBLOSECURITY`) di file
  proyek, chat, atau SKILL.md. API key (ElevenLabs, dll.) lewat file, bukan
  chat — sesuai preferensi privacy user.
- Cek file sebelum klaim: star/commit repo, harga plugin, dan lisensi
  berubah cepat — angka di skill ini adalah snapshot 30 Nov 2026.

## Skill terkait

`blender` (Blender itu sendiri), `blender-mcp` (agen mengendalikan Blender),
`hyperframes` (jalur utama Shorts non-3D), `motion-design-skill` (prinsip
motion), `openverse` (SFX/musik CC0), `ffmpeg` (encode/mux/QC),
`stickman-video-director` (Shorts cerita vertikal), `unirig` (rigging),
`three-js` (pakai ekspor GLB di web). `roblox-blender-animation` (pipeline
produksi animasi R15 Blender → Studio dari repo `aleereall/TemanTown` —
pelengkap buat animasi in-game, 8 gate + script pemeriksa). Proyek aktif:
`in-this-town-number/` (STORY.md, MODEL.md, build_frames.py, RUN.md).
