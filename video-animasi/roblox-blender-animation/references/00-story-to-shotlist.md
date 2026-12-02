# Gate 0 — dari cerita ke shot list

Animasi yang jelek jarang gagal karena Blender. Biasanya gagal karena tidak ada
yang jelas mau disampaikan. Gate ini memastikan animasinya **punya alasan** sebelum
satu keyframe pun dibuat.

## 0.1 Apa yang sebenarnya diminta

Tiga jenis pekerjaan yang sering tertukar. Bedanya menentukan seluruh pipeline:

| Jenis | Yang ditonton | Kamera | Selesai kalau |
|---|---|---|---|
| **Gameplay loop** (idle, walk, run, wave) | berulang, dilihat sambil main | kamera pemain, jarak 10+ stud | gerakan tidak mengganggu kontrol |
| **Cutscene / sinematik** | sekali, ditonton | kamera dikarang | cerita kecil tersampaikan |
| **Video / render** (YouTube, trailer, portfolio) | sekali, ditonton | bebas, boleh render lama | bagus di 1080p, bukan di viewport |

Untuk loop gameplay, prioritasnya **kebaca dari jauh dan tidak mengganggu**.
Untuk cutscene, prioritasnya **komposisi dan timing**. Untuk video, prioritasnya
**detail dan lighting**. Jangan menilai satu dengan standar yang lain.

## 0.2 Cerita untuk animasi pendek

Animasi 5–30 detik tidak sanggup memuat cerita. Yang sanggup dimuat cuma satu
**perubahan**: dari keadaan A ke keadaan B.

Format yang paling gampang dipakai:

```
SIAPA     Teman, penjaga town, santai, ramah
INGIN     menyapa pemain yang lewat
TERHALANG  dia sedang sibuk / malu / tidak yakin pemain melihatnya
BERUBAH   akhirnya melambai juga
```

Empat baris ini cukup untuk menentukan: pose awal, anticipation, aksi, dan settle.
Tanpa "terhalang", animasinya jadi gerakan tanpa bobot — tangan naik-turun tanpa
alasan.

### Kesalahan yang paling sering

- **Terlalu banyak beat.** 8 detik dengan 6 perubahan = tidak ada yang kebaca.
  Satu perubahan per 4–6 detik.
- **Mulai dari pose netral.** Pose frame 0 yang sempurna simetris langsung terasa
  seperti robot. Mulai dari pose yang sudah "punya pendapat".
- **Akhir yang tidak kembali.** Animasi non-loop yang berhenti di pose aneh bikin
  transisi ke state berikutnya lompat.

## 0.3 Beat sheet → frame

Setelah cerita jelas, baru bagi waktu. Di 30fps:

| Durasi | Beat maksimal | Cocok untuk |
|---|---|---|
| 1–2 detik (30–60 frame) | 3 | emote, gesture, reaksi |
| 3–4 detik (90–120 frame) | 4–5 | idle, duduk, sapaan lengkap |
| 5–10 detik (150–300 frame) | 6–8 | cutscene mini |

Aturan pembagian: **anticipation 10–20% durasi, aksi 50–60%, settle 20–30%.**
Untuk wave 60 frame: 6 frame anticipation, 32 frame aksi, 22 frame settle.

## 0.4 Dari beat ke shot

Kalau animasinya cutscene, beat dipecah jadi shot. Isi `templates/shot-list.md`.
Tiga hal yang menentukan shot bagus atau tidak:

1. **Staging** — siluet pose harus jelas dari arah kamera. Uji: screenshot pose,
   kecilkan jadi 200px, hitam-putih. Masih kebaca apa yang sedang dilakukan?
2. **Kontinuitas arah** — kalau pemain masuk dari kiri frame, dia keluar ke kanan.
   Membalik arah di tengah shot membuat penonton kehilangan orientasi.
3. **Satu ide per shot.** Kalau satu shot harus menyampaikan dua hal, biasanya
   salah satunya hilang.

## 0.5 Audio dulu, bukan nanti

Timing yang enak hampir selalu timing yang mengikuti suara. Urutannya:

1. Rekam/ambil audio (dialog, langkah, ambient) **sebelum** animasi.
2. Taruh di Blender sebagai strip di Video Sequencer atau load di timeline.
3. Animasikan mengikuti audio itu.
4. Baru di akhir, ganti dengan SFX final.

Untuk Roblox, SFX tidak ditaruh di Blender. Ia dipanggil dari **marker** animasi
(`GetMarkerReachedSignal`). Jadi saat animasi dibuat, tentukan di frame mana
langkah kaki terjadi — frame itulah yang diberi marker di Studio.

## 0.6 Animatic: cara termurah menemukan masalah

Sebelum modeling serius: buat animatic. Karakter kotak-kotak, kamera kasar, timing
benar. 30 menit kerja, dan 80% masalah cerita/timing sudah kelihatan.

Di Blender: primitif (cube/cylinder) + keyframe kamera + audio. Render viewport
(`Viewport Render Animation`) dengan EEVEE, kualitas rendah, jangan Cycles.

Kalau animatic-nya membosankan, animasi finalnya juga akan membosankan. Tidak ada
jumlah polish yang menyelamatkan timing yang salah.

## 0.7 Keputusan yang harus diambil di gate 0

Tulis jawabannya di brief (`templates/animation-brief.md`). Kalau kosong, gate
berikutnya akan mengulang pekerjaan.

- [ ] Jenis pekerjaan: loop / cutscene / video
- [ ] Durasi dalam frame (dan dalam detik)
- [ ] Looping on/off, priority
- [ ] Satu kalimat cerita
- [ ] Beat + frame-nya
- [ ] Karakter mana, rig apa (R15 / R6 / custom)
- [ ] Kamera: fixed, scripted di Roblox, atau dikarang di Blender
- [ ] Kalau cutscene: apa yang terjadi kalau pemain mengganggu

## 0.8 Referensi gerak

- Ambil video referensi, **perlambat 0.25×**, dan hitung frame-nya. Jangan menebak.
- Rekam diri sendiri melakukan gerakannya. Ini yang paling cepat dan paling sering
  dilewatkan.
- Simpan di `assets/references/` dengan nama jelas (`wave_ref_slowmo.mp4`).

Yang dicari dari referensi bukan pose-nya, tapi **di mana berat badannya dan kapan
gerakan berhenti**. Itu dua hal yang paling menentukan animasi terasa hidup.
