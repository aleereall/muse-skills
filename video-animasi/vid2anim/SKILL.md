# vid2anim — Video jadi Animasi 3D (AI Mocap + Retargeting)

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Python 3.10–3.12 + (opsional) Blender di laptop/PC user. Engine MediaPipe jalan 100% CPU; engine GVHMR butuh GPU + unduhan ~5,3 GB — JANGAN pakai GVHMR di laptop RTX 3050 sebelum tes MediaPipe dulu.**

## Apa itu

Tool open-source yang mengubah **video referensi (atau foto) menjadi animasi 3D** pada karakter apa pun — pose estimation AI lalu retarget otomatis ke armature karakter, dan hasilnya di-bake jadi keyframe Blender standar (Action) atau diekspor sebagai `.glb` / `.bvh`.

- Repo resmi: https://github.com/mehulcode12/vid2anim
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2026-10-13, **11 stars**, 0 watcher, 1 fork, 66 commit, tidak diarsipkan. Juga ada di PyPI sebagai `vid2anim` 0.1.1 (19 Okt 2026). **Repo sangat muda dan kecil — baca bagian risiko di bawah.**
- Cara kerja: rekam dirimu memeragakan gerakan dengan HP (kamera statis), jalankan pipeline, gerakanmu pindah ke karakter.

## Celah kualitas yang ditutup

**Karakter kaku + workflow rigging/animasi yang lambat.** Selama ini tiap gerakan harus di-keyframe manual pose per pose. Dengan vid2anim, akting direkam sekali lalu jadi keyframe — gerakan jadi organik (timing, weight shift, follow-through alami dari tubuh manusia asli), bukan hasil tebak pose manual. Ini jalur mocap termurah: tanpa suit, tanpa kamera khusus, tanpa langganan cloud.

## Lisensi

**MIT** (halaman repo + PyPI). Gratis, termasuk komersial. Catatan: engine GVHMR memakai model SMPL-X — cek lisensi modelnya sendiri sebelum pemakaian komersial berat; engine MediaPipe/DWPose tidak punya beban itu untuk pemakaian normal.

## Kebutuhan

- Python **3.10, 3.11, atau 3.12** (badge README). Install via `pip install -e .` dari clone repo, atau `pip install vid2anim` dari PyPI.
- Blender **3.0–4.2+ LTS** menurut badge README untuk bridge add-on-nya — **Blender 5.3.0 user BELUM tercantum / belum terverifikasi**. Jalur CLI (video → `.glb`/`.bvh`) tidak tergantung versi Blender: hasil `.glb` tinggal di-import ke Blender 5.3.0. Bridge add-on (1-klik di dalam Blender) harus dites dulu di 5.3.0; kalau gagal, pakai jalur CLI.
- GPU: **tidak wajib.** Engine MediaPipe 100% CPU (~28 MB, 60–100+ FPS klaim README). DWPose bisa CPU atau CUDA (~150 MB ONNX). GVHMR butuh CUDA + ~5,3 GB — **di laptop RTX 3050 (VRAM 4 GB) kemungkinan besar tidak muat / sangat lambat; jangan jadikan rencana utama.**
- Tanpa API key, tanpa akun, tanpa secret apa pun. Semua proses lokal.

## Tiga engine pelacak (pilih sesuai kebutuhan)

| Engine | Pakai untuk | Hardware | Unduhan | Catatan |
|---|---|---|---|---|
| **MediaPipe Pose** `--engine mediapipe` | Mulai di sini; laptop biasa, klip HP | 100% CPU | ~28 MB | Cepat, tracking 2D→3D; jari kurang detail |
| **DWPose WholeBody** `--engine dwpose` | Gestur ekspresif, dance, bahasa isyarat | CPU atau CUDA | ~150 MB | 133 keypoint whole-body, 21 titik jari + face tracking |
| **GVHMR Studio** `--engine gvhmr` | Sinematik, putaran badan penuh, aktor berjalan | CPU atau CUDA | ~5,3 GB | SMPL-X mesh recovery, root trajectory metrik — **berat, hindari di laptop ini** |

## Cara install & pakai (di laptop)

```bash
git clone https://github.com/mehulcode12/vid2anim.git
cd vid2anim
python -m venv .venv
.venv\Scripts\Activate.ps1   # Windows (PowerShell)
pip install -e .
vid2anim doctor              # cek CPU, device, engine yang aktif
```

### Jalur A — CLI (paling aman di Blender 5.3.0, tidak tergantung bridge add-on)

```bash
# 1. Video referensi -> karakter .glb beranimasi (engine CPU)
vid2anim run --input clip_acting.mp4 --model karakter.glb --engine mediapipe --output outputs/karakter_anim.glb

# 2. Ekstrak motion sekali, retarget ke banyak karakter
vid2anim extract --input clip_acting.mp4 --engine mediapipe --output outputs/motion.npz
vid2anim retarget --motion outputs/motion.npz --model karakter1.glb --output outputs/k1_anim.glb
vid2anim retarget --motion outputs/motion.npz --model karakter2.glb --output outputs/k2_anim.glb

# 3. Cek rig apa yang terdeteksi sebelum retarget
vid2anim inspect karakter.glb

# 4. Import hasil .glb ke Blender 5.3.0 (File > Import > glTF 2.0), animasi sudah jadi Action
```

### Jalur B — Web Studio (preview dulu sebelum export)

```bash
vid2anim serve --port 8080
# buka http://localhost:8080 — drag video + .glb, preview side-by-side, unduh .glb/.bvh
```

### Jalur C — Bridge add-on di dalam Blender (TES DULU, belum terverifikasi 5.3.0)

1. `vid2anim addon --export` (bungkus jadi zip) atau `--install` (auto-install, deteksi Blender 3.0–4.2+).
2. Di Blender: **Edit → Preferences → Add-ons → Install…** → pilih `plugins/blender/vid2anim_blender.py` → centang **Animation: vid2anim Blender Bridge**.
3. Di 3D Viewport tekan `N` → tab **vid2anim** → pilih armature → pilih video + engine → **Animate Selected Armature**. Keyframe masuk ke Action Blender.

## Rig yang didukung (auto-detection)

Mixamo, VRM/VTuber (Ready Player Me), **Blender Rigify**, Unreal Mannequin UE4/UE5, Daz3D/Character Creator, plus auto-rig untuk mesh statis tanpa tulang. Output: `.glb` (glTF 2.0) dan `.bvh`.

## Batasan PENTING untuk karakter blocky Roblox R6

- **Rig R6 Roblox TIDAK ada di daftar rig yang didukung.** R6 itu 6 bagian kaku + Motor6D, bukan humanoid standar. Jangan harap retarget sekali klik langsung nempel di rig R6.
- Jalur yang benar untuk Shorts Roblox: (a) retarget video ke rig **Rigify/Mixamo humanoid** dulu sebagai referensi gerak, lalu pindahkan pose kuncinya secara manual ke rig R6 (pakai panduan retarget di `blender-skills` → `blender-animation`); atau (b) pakai hasil `.bvh` sebagai referensi timing di samping rig R6.
- Tangan: engine DWPose/GVHMR mengklaim tracking 5 jari — tapi tangan R6 itu kotak tanpa jari, jadi detail jari tidak kepakai di karakter blocky; yang kepakai adalah gerakan lengan/badan/kepala.

## Tips rekam video referensi (dari README resmi)

| Faktor | Lakukan | Hindari |
|---|---|---|
| Framing | Seluruh badan kelihatan (kepala–kaki) | Kaki/tangan terpotong |
| Kamera | Statis, setinggi dada | Handheld goyang, bird/worm-eye ekstrem |
| Cahaya | Kontras jelas aktor vs background | Siluet gelap |
| Baju | Pas badan / kasual | Gaun longgar, jubah panjang |
| Rest pose model | T-Pose bersih atau A-Pose 45° | Bind pose aneh |

## Risiko — baca sebelum mengandalkan tool ini

1. **Repo sangat muda (dibuat 13 Okt 2026, 11 stars, 1 fork, 66 commit).** Klaim README ("57 tes lolos", "60–100+ FPS") belum diverifikasi pihak ketiga. Tes dulu dengan sampel bawaan repo (`samples/models/ybot.glb` + `samples/videos/dance_urban.mp4`, 1080×1920 vertikal — format yang sama dengan Shorts) sebelum dipakai di proyek.
2. **Blender 5.3.0 belum tercantum** di badge/dukungan bridge add-on (maks 4.2+). Jalur CLI → `.glb` adalah jalur utama yang aman.
3. Hasil mocap mentah hampir selalu butuh **cleanup**: smoothing (sudah ada anti-jitter filter bawaan), perbaiki foot sliding, dan **exaggeration** untuk gaya kartun capybluh — mocap realistis mentah terlihat datar di karakter blocky. Selalu bandingkan frame demi frame sebelum render (aturan frame-confirmation tetap berlaku).
4. Pin commit eksak saat install; jangan pakai `main` yang bergerak.

## Kapan cocok / tidak cocok

**Cocok:**
- Gerakan badan natural (jalan, lari, joget, jatuh, menoleh) yang susah di-keyframe manual.
- Bikin bank gerakan sekali rekam, retarget ke banyak karakter.
- Preview cepat lewat Web Studio.

**Tidak cocok:**
- Ekspresi wajah (ini bukan face capture — lihat `livelinkface-arkit-receiver`).
- Rig R6 langsung tanpa langkah retarget manual (lihat batasan di atas).
- Gerakan yang butuh presisi kartun berlebihan — mocap mentah harus di-exaggerate manual.
- Render di VM ini — Python + model AI tidak dites di VM (RAM ~600 MB).

## SOP keamanan

- Tes di folder kosong dengan sampel bawaan repo dulu; jangan arahkan ke file produksi.
- Jangan tulis secret/key/token apa pun — tool ini tidak membutuhkannya.
- Semua proses lokal; video referensi tidak diunggah ke cloud (verifikasi: tidak ada endpoint cloud di README; kalau saat install muncul permintaan upload/akun, berhenti dan laporkan).
- Periksa hasil `.glb` sebelum import ke Blender produksi (cek jumlah bone + Action yang terbentuk).
