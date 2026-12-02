# Cheat Sheet — Animasi Roblox (Shorts Blender + Studio)

Tanggal: 30 Nov 2026. Detail + sumber: `SKILL.md`, riset lengkap: `riset.md`.

## A. Pipeline Shorts Blender (capybluh-style) — checklist

```
[ ] 1. Premis 1 kalimat → storyboard 5–9 adegan (1 visual + 1 teks + 1 SFX per adegan)
[ ] 2. Kunci durasi per adegan (total ~50–60 dtk, 30 fps) — audio/VO dulu
[ ] 3. build_frames.py: 1 still frame per adegan (rig bpy, Eevee, 1080×1920)
[ ] 4. Kirim frame ke user → konfirmasi SEMUA frame → baru animasi + render
[ ] 5. Animasi manual shape-by-shape, tiap aset bergerak sendiri
[ ] 6. Render Eevee → QC numerik (beda antar frame, tanpa frame hitam)
[ ] 7. Mux SFX + musik CC0 (FFmpeg) → CREDITS.md (sumber + lisensi + tanggal)
```

## B. Proporsi R6 (1 stud = 0,28 m)

| Part | Stud | Meter (Blender) |
|---|---|---|
| Torso | 2 × 2 × 1 | 0,56 × 0,56 × 0,28 |
| Lengan / kaki (masing-masing) | 1 × 2 × 1 | 0,28 × 0,56 × 0,28 |
| Tinggi total | ±5 stud | ±1,40 m |
| Kepala | ±1,2 stud (?) | **belum terverifikasi — cek di Studio** |

## C. Set ekspresi wajah minimal (7 pose)

Netral · Kaget (mata melotot + mulut O) · Senang/tawa · Sedih · Marah ·
Smug (satu alis naik + senyum miring + mata melirik) · Lelah/pasrah.
Teknik: (1) bone-driven geometri terpisah — terbaik; (2) texture-swap buat
varian ekstrem; (3) 2–3 shape key kecil. Interpolasi Constant saat ganti
ekspresi. Hold 12–24 frame. Ekspresi 150–200% dari manusia normal.

| Aksi (30 fps) | Masuk | Hold | Keluar |
|---|---|---|---|
| Kedip | 2 f tutup, 2 f buka | — | — |
| Kaget | 2–3 f | 12–18 f | 6–8 f |
| Senyum → tawa | 4–6 f | 12 f | 6 f |
| Sedih | 8–12 f | 18–30 f | 8 f |
| Marah | 3–4 f | 10–15 f | 6 f |
| Smug | 4–6 f | 15–24 f | 6 f |

Checklist ekspresi (FACS, dari Dynamic Head): EyesLookDown/Left/Right/Up,
JawDrop, EyeClosed L/R, LipCornerPuller L/R, LipStretcher L/R,
LowerLipDepressor L/R, UpperLipRaiser L/R, LipsTogether, Pucker.

## D. Timing gerak (30 fps)

Snap 2–4 f · cepat 6–8 f · normal 12–15 f · lambat/berat 20–30 f ·
dramatis 40+ f. Gerakan combat 0,3–0,7 dtk, 5 pose: idle, antisipasi,
kontak, follow-through, recovery. Tulis pose sebagai **FK, bukan IK**.

## E. Blender → Studio (FBX)

```
1. Bake dulu: Object → Animation → Bake Action (Visual Keying ON)
2. Export FBX: Apply Scalings = FBX Unit Scale · Forward = -Y Forward
   · Triangulate Faces ON · Add Leaf Bones OFF · NLA Strips OFF
   · All Actions OFF · Force Start/End Keyframes OFF · Simplify = 0.0
3. Studio: Clip Editor → Import → From FBX Animation → Publish
   (impor tersimpan di ServerStorage/AnimSaves — harus di-publish)
4. Jebakan: tambah 1 keyframe ekstra di akhir (editor memotong pose terakhir)
   Batas: mesh 20.000 tris · 30 fps · satu klip per file
```

## F. Studio — mainkan animasi (Luau, ringkas)

```luau
local animator = character:WaitForChild("Humanoid"):WaitForChild("Animator")
local animation = Instance.new("Animation")
animation.AnimationId = "rbxassetid://123456789" -- ganti ID lo
local track = animator:LoadAnimation(animation)
track.Priority = Enum.AnimationPriority.Action
track:Play()
```

NPC tanpa Humanoid: `AnimationController` + `Animator` di dalam Model,
lalu `AnimationController:LoadAnimation`. Jangan load di `Humanoid`
(deprecated). Animasi harus di-upload akun/grup yang sama dengan pemilik game.

## G. Jebakan cepat (cek dulu sebelum panik)

1. Animasi tidak jalan → kepemilikan (akun vs grup) · rig R6/R15 · load di Animator?
2. Animasi ketutup saat jalan → prioritas terlalu rendah, set `Action`.
3. Kaki slide / masuk tanah → tidak ada foot-lock, atau idle full-body menutupi walk.
4. Rig "rusak" di Blender → cek switch IK/FK (`ARM_IK_FK`/`LEG_IK_FK`) + jebakan Action rest pose.
5. TweenService buat sendi karakter → salah alat (Animator buat sendi).
6. Plugin crack / mirror GitHub → jangan pernah (malware + banned).
7. Classic face ID lama → sudah mati 24 Mar 2026, jangan andalkan.
8. Cautioned 3.1.3 di Blender 5.3 → belum terverifikasi, uji dulu.
9. Tool AI (Prompt to Animation, NPCMotion, Capture) → R15 saja, bukan R6.
10. Aset katalog rip → melanggar ToS; pakai jalur bersih (SKILL.md §5).
