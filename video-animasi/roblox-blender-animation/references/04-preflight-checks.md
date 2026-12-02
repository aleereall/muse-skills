# Gate 4 — preflight check di Blender

Empat menit kerja di sini menghemat berjam-jam di Studio. Semua yang dilewatkan di
gate ini muncul kembali dengan gejala yang menyesatkan: "animasi hilang separuh",
"karakter raksasa", "kakinya selip".

## 4.1 Tiga script, satu urutan

Jalankan berurutan. Jangan lompat.

| # | Script | Kapan | Menangkap |
|---|---|---|---|
| 1 | `scripts/blender_setup_scene.py` | sekali, di file baru | unit, fps, frame start, rotation mode bone |
| 2 | `scripts/blender_validate_rig.py` | setelah rig siap, sebelum animasi | salah nama bone, bone hilang, transform objek kotor, influence bocor, vertex group yang namanya bukan bone |
| 3 | `scripts/blender_audit_action.py` | sebelum **setiap** export | loop seam, root bergerak, fps salah, scene memotong action |

Cara menjalankan: workspace `Scripting` → `Open` → pilih file → `Run Script`.
Output di `Window → Toggle System Console` (Windows/Linux) atau terminal tempat
Blender dijalankan (macOS).

## 4.2 Membaca output

| Tanda | Arti | Tindakan |
|---|---|---|
| `[ok]` | lulus | lanjut |
| `[!!]` | memblokir | perbaiki sekarang; export akan salah kalau tidak |
| `[~]` | informasi | pertimbangkan, tidak memblokir |
| `[--]` | dilewati | wajar; contohnya rest pose dilewati saat ada action aktif |

Kalau satu baris `[!!]` muncul, anggap export-nya belum boleh. Alasan mengecualikan
harus tertulis, bukan "kelihatannya oke".

## 4.3 Saklar yang perlu disetel per animasi

Di atas `blender_audit_action.py`:

```python
LOOPED_ANIMATION = True   # False untuk wave, emote, shot cutscene
```

`True` → script mewajibkan frame awal = frame akhir di setiap channel.
`False` → pemeriksaan loop dilewati, karena animasi non-loop memang berakhir di
pose lain.

Kalau salah setel, hasilnya adalah laporan palsu: loop yang sebenarnya bersih
dilaporkan bolong, atau sebaliknya.

## 4.4 Mengapa cek ini tidak bisa diganti dengan "dilihat aja"

Tiga kesalahan paling mahal tidak kelihatan saat animasi diputar di viewport:

1. **Bone dengan nama mirip.** `LeftLowerarm` vs `LeftLowerArm`. Di Blender
   animasinya sempurna; di Studio bagian itu diam tanpa satu pun error.
2. **Skala objek armature.** `1.0001` tidak terlihat. Di Studio karakternya 10%
   lebih besar dan semua jarak jadi meleset.
3. **Loop yang hampir jahit.** Selisih 0.002 tidak terlihat saat diputar sekali,
   tapi menjadi kedutan setiap 4 detik selama pemain berada di sekitar NPC.

Script membaca angka; mata membaca kesan. Untuk tiga hal di atas, angka yang benar.

## 4.5 Cek manual yang tidak dicakup script

Script tidak bisa menilai rasa. Empat hal ini harus dilihat:

- [ ] Putar animasi 3× berturut-turut — ada kedutan di sambungan loop?
- [ ] Putar di `Constant` (blocking) — pose kuncinya masih kebaca?
- [ ] Lihat dari kamera pemain (jarak 10–20 stud, sudut rendah) — masih kebaca?
- [ ] Kecilkan viewport jadi ~200px — siluetnya masih terbaca?

## 4.6 Kalau ada yang gagal dan sebabnya tidak jelas

`08-troubleshooting.md`, bagian 8.1 dan 8.2. Kalau gejalanya tidak ada di sana,
salinan output script yang lengkap jauh lebih berguna daripada deskripsi gejala.
