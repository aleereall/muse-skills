# Gate 7 — QA

QA bukan "dilihat sekali, kelihatan oke". Ini daftar yang dikerjakan berurutan,
dengan kriteria lulus yang jelas. Kalau satu baris gagal, kembali ke gate-nya,
jangan menambal di gate berikutnya.

## 7.1 Sebelum export (di Blender)

| # | Periksa | Lulus kalau |
|---|---|---|
| 1 | Scene fps | 30 |
| 2 | Unit system | `None`, rotation `Degrees` |
| 3 | Scene frame range | tidak memotong action (lebih lebar tidak masalah) |
| 4 | Nama action | jelas dan ber-versi (`Teman_Walk_01`) |
| 5 | Bone yang dipakai | semua ada, nama persis |
| 6 | Root | tidak ada pergerakan root (channel lokasi statis tidak masalah) |
| 7 | Constraint | tidak ada yang masih aktif |
| 8 | Transform objek armature | location 0, rotation 0, scale 1 |
| 9 | Script rig | `blender_validate_rig.py` lulus tanpa `[!!]` |
| 10 | Script animasi | `blender_audit_action.py` lulus tanpa `[!!]` |
| 11 | Loop seam | delta ≤ 0.001 per channel (kalau loop) |

## 7.2 Setelah import (di Studio)

| # | Periksa | Lulus kalau |
|---|---|---|
| 12 | `KeyframeSequence` ada | muncul di rig / `ServerStorage` |
| 13 | Durasi | sama dengan di Blender (cek `seconds:frames`) |
| 14 | Semua bagian bergerak | tidak ada bagian tubuh yang kaku total |
| 15 | Arah | tidak terbalik/tercermin |
| 16 | Tidak ada bone nyasar | jumlah track = jumlah bone yang beranimasi |
| 17 | Priority | sesuai tabel di `06-roblox-runtime.md` |
| 18 | Looping | ON hanya untuk idle/walk/run |
| 19 | `End` di keyframe akhir | hanya kalau menggantikan animasi default |

## 7.3 Di dalam game

| # | Periksa | Lulus kalau |
|---|---|---|
| 20 | Animasi diputar | bukan T-pose, bukan animasi katalog |
| 21 | Transisi | tidak ada lompatan pose saat ganti state |
| 22 | Loop | diputar 5× tanpa kedutan |
| 23 | Kaki | tidak selip saat bergerak |
| 24 | Marker | SFX terpanggil sekali per kejadian |
| 25 | Interupsi | animasi non-loop tidak terpotong di tengah |
| 26 | Banyak NPC | 10+ NPC aktif, fps masih wajar |
| 27 | Di HP | tidak patah-patah di perangkat kelas menengah |

## 7.4 Uji kebaca

Tiga uji cepat yang menangkap sebagian besar masalah rasa:

1. **Uji 200px.** Screenshot pose kunci, kecilkan sampai lebarnya ~200px. Masih
   kebaca apa yang dilakukan karakter? Kalau tidak, perbesar gerakan atau perjelas
   siluet.
2. **Uji tanpa suara.** Tonton cutscene tanpa audio. Masih kebaca ceritanya?
3. **Uji 2× kecepatan.** Percepat 2×. Masih masuk akal? Kalau jadi terlihat seperti
   panik atau kaku, timing-nya terlalu rapat.

## 7.5 Tanda bahaya yang sering lolos

- Karakter terlihat "mengambang" — biasanya pinggul tidak turun saat kaki menopang.
- Gerakan terasa "lengket" — fade terlalu panjang (di atas 0.3 detik).
- Animasi terasa "karet" — overshoot berlebihan di sendi yang tidak fleksibel.
- Kepala dan badan bergerak serempak — tidak ada overlap.
- Semua animasi terasa sama — pose awalnya sama di semua state.

## 7.6 Definition of done

| Artefak | Selesai kalau |
|---|---|
| Animasi baru | lulus 7.1–7.3, dipakai di game, asset ID tercatat |
| Set animasi (idle+walk+wave) | transisi antar state mulus, priority konsisten |
| Cutscene | lulus poin 25 (tidak terpotong di tengah), ada skip dan pemulihan state |
| Karakter baru | lulus gate 1 dan 2, bisa dipakai semua animasi yang ada |

## 7.7 Formulir serah terima

Diisi sekali per animasi, disimpan bersama catatan asset ID.

```
Nama        :
Frame       :
Looping     :
Priority    :
Asset ID    :
Diuji oleh  :
Tanggal     :
Catatan     :
```
