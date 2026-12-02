# Aset Roblox — Sumber + Lisensi

Tanggal cek: 30 Nov 2026. Ini bukan nasihat hukum — ringkasan ketentuan yang
bisa dibaca + label lisensi per sumber. **Selalu cek label lisensi di halaman
modelnya sebelum download, bukan asumsi per situs.** NC = tidak boleh monetisasi.

## Tabel sumber asset

| Sumber | Gratis / bayar | Login? | Lisensi | Boleh monetisasi? | Format | Status |
|---|---|---|---|---|---|---|
| Katalog Roblox (Avatar Shop) — item resmi (Pal Hair, dll.) | Gratis–Robux | Ya | Pakai di dalam platform saja (ToS §3.3, §3.4.1) | **Tidak** (ekstraksi ke Blender = di luar Services) | `.mesh` / `.rbxm` via Studio | ✅ ToS dibaca langsung |
| Creator Store / Toolbox (Studio) | Gratis–Robux | Ya | Creator Store Terms; "Allow Copying" = royalty-free **in-platform saja** | **Tidak** untuk video Blender | `.rbxm` | ⚠️ Teks lengkap Creator Store Terms belum dibaca |
| UGC katalog (item kreator) | Gratis–Robux | Ya | Hak cipta milik kreator UGC; lisensi pembeli hanya in-platform | **Tidak** tanpa izin kreator | Sama seperti di atas | ✅ ToS §3.1–3.2 |
| **Sketchfab — upload resmi Roblox** ("Roblox-Bacon-Hair" @Robloxs) | Gratis | Ya (gratis) | **CC-BY-4.0** | **Ya, dengan atribusi** | GLB/GLTF/OBJ/FBX | ✅ Model 88a62bc, 100.126 download |
| Sketchfab — uploader lain | Gratis | Ya | CC-BY/CC-BY-NC per model, tapi sebagian besar rip tanpa izin | ⚠️ Abu-abu; **CC-BY-NC = TIDAK boleh monetisasi** | GLB/GLTF/OBJ/FBX | ✅ Pola umum; cek per model |
| Thingiverse | Gratis | **Tidak** | Per desain: CC (BY / BY-SA / BY-NC / BY-NC-SA / BY-ND) | Tergantung label; banyak NC | **STL** (tanpa tekstur) | ✅ |
| Printables | Gratis | ⚠️ Sumber bertentangan | Per model: CC, kebanyakan NC untuk model Roblox | Umumnya **tidak** untuk model Roblox | STL/3MF | ✅ Sebagian |
| CGTrader (seksi gratis) | Gratis–bayar | Ya | Royalty-Free per model (boleh komersial, dilarang redistribusi file mentah); sebagian Editorial | Ya, kalau Royalty-Free (bukan Editorial) | FBX/OBJ/BLEND/GLTF/STL | ⚠️ Sekunder |
| TurboSquid (seksi gratis) | Gratis–bayar | Ya | Royalty-Free; sebagian Editorial | Ya, kalau Royalty-Free | OBJ/FBX/MAX/C4D | ⚠️ Sekunder |
| Free3D | Gratis | Ya (email/SNS) | Lisensi milik Free3D, ada batasan reuse | ⚠️ Cek per aset | OBJ/FBX/BLEND/3DS | ⚠️ Sekunder |
| Thangs | Gratis–bayar | Ya | Per model | Tergantung label | STL/OBJ/dll. | ❌ Tidak dicek ulang |
| Meshy.ai (generate AI) | Gratis (100 kredit/bln, 10 download/bln) / dari $20/bln | Ya | **Free plan: CC BY 4.0** (boleh komersial + kredit "Model created with Meshy – CC BY 4.0 License"); Paid: milik sendiri | **Ya** | GLB/FBX | ✅ help.meshy.ai |
| Kenney / Quaternius / KayKit / Poly Haven / Poly Pizza (prop generik) | Gratis | **Tidak** | **CC0** | **Ya, paling aman** | GLB/FBX/OBJ/ZIP | ✅ |
| GitHub: jub0t/reverse-roblox-items (tool ekstraksi katalog → glTF/OBJ) | Gratis (MIT) | Butuh cookie `.ROBLOSECURITY` | Tool MIT, **aset hasil ekstrak tetap milik Roblox/kreator** | Tool legal; **hasilnya tidak otomatis legal** | glTF/OBJ + tekstur | ✅ 2 star, 9 commit, dibuat 30 Jul 2026 |
| RBXMonkey / Cautioned (addon Blender ↔ Studio) | Gratis | Ya (OAuth Roblox untuk sebagian aset) | **GPL v3.0** (tool-nya) | Aset yang diimpor tetap tunduk ToS | Import `.rbxm`/`.rbxl` | ✅ v3.1.3, 6 Nov 2026 |
| rblxtool (projects.nitaimaarek.com) | Gratis (web) | Sebagian tanpa akun | Ekstraktor katalog → `.glb`; caveat hukum sama | ⚠️ Teknis bisa, lisensi tidak ikut | `.glb` | ⚠️ Sekunder |

## Lisensi Creative Commons singkat

- **CC0** = domain publik. Bebas total, tanpa atribusi, boleh komersial. Paling aman.
- **CC-BY** = boleh komersial + modifikasi, **wajib memberi kredit** ke pembuat.
- **CC-BY-SA** = boleh komersial, wajib kredit + karya turunan harus berlisensi sama.
- **CC-BY-NC / BY-NC-SA / BY-NC-ND** = ada **NC = TIDAK boleh dimonetisasi** — video
  YouTube beriklan = komersial = melanggar. **ND** = tidak boleh dimodifikasi.
- **"Royalty-free" ≠ gratis dan ≠ bebas.** Artinya cuma "tidak ada royalti lanjutan" —
  tetap ada syarat (biasanya: boleh dipakai di karya jadi seperti video/game,
  **dilarang menjual/membagikan file mentahnya**).
- **"Gratis download" ≠ "bebas dipakai komersial".**

## Yang legal vs yang melanggar (ToS Roblox, efektif 2026)

**Legal (di dalam platform):** memakai item katalog/UGC di avatar sendiri; merekam
gameplay langsung dari Roblox lalu upload ke YouTube (praktik yang didorong Roblox,
ada program Video Stars); memakai aset Creator Store/Toolbox di dalam Studio;
mengambil aset **milik sendiri** lewat Studio atau Open Cloud Asset Delivery API
(butuh API key/OAuth + kepemilikan); export rig sendiri via RBXMonkey.

**Melanggar ToS (meski tool-nya ada dan gampang):** mengekstrak mesh/texture item
katalog (milik Roblox atau UGC orang lain) ke Blender — lewat `reverse-roblox-items`,
`rblxtool`, RBXMonkey, atau assetdelivery API tanpa hak — lalu merendernya jadi
video (ToS §3.3 + §3.4.1). Menjual/memberi aset Roblox dengan uang asli di luar
platform. Memakai logo Roblox di thumbnail/channel art (hanya partner resmi &
Video Stars; yang dibolehkan umum adalah badge resmi "ON ROBLOX").

**Catatan praktis:** penegakan terhadap video animasi fan-made tidak terdokumentasi
di sumber yang ditemukan — Roblox menggugat produsen mainan (WowWee, 2022), bukan
YouTuber animasi. Risiko **rendah tapi bukan nol**, dan membesar seiring channel
tumbuh.

## Item katalog populer (ID terverifikasi)

- **Pal Hair ("Bacon Hair") — 63690008**, gratis, 17 Jul 2012, 2.113.685 favorit.
  Mesh resminya yang legal via Sketchfab (CC-BY-4.0, upload @Robloxs).
- Messy Hair 26658141; Cool Boy Hair 15469944; Shaggy 20573078; Beautiful Hair for
  Beautiful People 16630147 — sumber sekunder Feb 2026, **verifikasi ulang di
  katalog sebelum dipakai**.
- **Wajah klasik 2D sudah DIHAPUS 24 Mar 2026** (Man Face 86487700, Epic Face
  42070576, Chill 7074764, dll. hanya arsip). Man Face kini tersedia sebagai
  dynamic head bundle gratis (menurut panduan Nov 2026 — cek katalog langsung).
- Baju klasik Roblox adalah **tekstur template 2D (585×559)**, bukan mesh —
  bikin sendiri di GIMP/Photoshop dalam 10 menit, 100% milik sendiri.

## Musik/SFX (singkat)

Aman monetisasi: **Openverse** dan **Freesound** — filter **CC0** (bebas total)
atau **CC-BY** (wajib kredit di deskripsi). Hindari CC-BY-NC. Musik APM yang
diputar di dalam game Roblox boleh dimonetisasi bila videonya gameplay — tapi
itu tidak berlaku untuk video render Blender.
