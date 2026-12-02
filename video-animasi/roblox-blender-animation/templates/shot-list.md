# Shot list — [nama scene]

Dipakai untuk cutscene / animasi yang ditonton (bukan loop gameplay). Satu baris =
satu shot. Total durasi dijumlah di bawah; kalau lebih dari 30 detik, potong.

Aturan: **setiap shot harus punya alasan untuk jadi shot.** Kalau dua shot bisa
digabung tanpa kehilangan informasi, gabungkan.

| # | Frame | Durasi | Ukuran | Kamera | Aksi | Audio | Catatan |
|---|---|---|---|---|---|---|---|
| 1 | 0–48 | 1.6s | Wide | statis, rendah | Teman berdiri di waypoint, pemain masuk frame | ambient town | establish lokasi |
| 2 | 48–96 | 1.6s | Medium | dolly pelan masuk | Teman menoleh, mendengar | langkah kaki | perkenalan |
| 3 | 96–180 | 2.8s | Close | statis | lambaian 2×, kepala sedikit miring | "hai!" | beat utama |
| 4 | 180–228 | 1.6s | Medium | mundur pelan | kembali ke idle, pemain jalan lewat | ambient | keluar mulus |

**Total: 228 frame = 7.6 detik @30fps.**

## Ukuran shot (acuan kasar, satuan stud jarak kamera)

| Ukuran | Jarak kamera | Yang terbaca | Dipakai untuk |
|---|---|---|---|
| Wide / establish | 25–40 | postur, lokasi, arah | pembuka, transisi |
| Medium | 10–20 | gesture, arah hadap | mayoritas dialog |
| Close | 3–8 | ekspresi kepala/leher | reaksi, beat emosi |
| Insert | < 3 | detail (tangan, benda) | penekanan |

Standard R15 tidak punya rig wajah. "Ekspresi" dikerjakan lewat:
kemiringan kepala, kecepatan napas, jeda sebelum bergerak, dan postur. Kalau shot
menuntut ekspresi mikro, itu tanda shot-nya terlalu dekat — mundurkan kamera.

## Timing

- Semua dihitung 30fps. 1 detik = 30 frame.
- Jeda sebelum aksi (anticipation) minimal 4 frame, kalau tidak, gerakannya terasa
  tanpa beban.
- Shot yang isinya cuma "transisi" maksimal 12 frame.

## Keputusan yang harus diambil di sini, bukan nanti

1. **Cutscene ini dirender di Blender atau dijalankan di Roblox?**
   - Dirender di Blender (video): kamera bebas, boleh pakai Cycles/Eevee, tapi tidak
     bisa menyesuaikan dengan pemain sungguhan.
   - Dijalankan di Roblox (real-time): pakai `Camera` di `CurrentCamera` + animasi
     karakter. Pemain bisa mengganggu — kunci `CameraType = Scriptable` dan
     `Humanoid.WalkSpeed = 0` selama cutscene.
2. **Satu karakter atau banyak?** Banyak karakter = satu karakter per animasi, lalu
   disinkronkan lewat `task.wait` atau `AnimationTrack.TimePosition`.
3. **Apa yang terjadi kalau pemain lompat/keluar saat cutscene?** Harus ada
   jawabannya sebelum mulai animasi.
