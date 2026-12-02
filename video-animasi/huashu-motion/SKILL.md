# huashu-motion — Launch Film + Komposer Musik, dengan Editor "Tunjuk Frame-nya"

> **PANDUAN SAJA — butuh Node 22+ + Chrome + FFmpeg, jadi render jalan di laptop user, bukan di VM ini (tanpa Chrome). Repo sejauh ini hanya teruji di macOS — Windows belum teruji resmi, coba dulu di proyek kecil.**

## Apa itu

Agent skill yang membuat launch film / product promo kelas komersial: agen membaca produk, menawarkan 3 arah, menulis rhythm sheet, membangun filmnya, **menulis sendiri partitur musiknya** (notasi ABC, dimainkan sampel instrumen asli), lalu membuka editor browser tempat user bisa menunjuk satu frame, menulis "bagian ini jelek", dan agen hanya mengubah bagian itu.

- Repo resmi: https://github.com/alchaincyf/huashu-motion
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-18, ~3.368 stars, 351 forks, 27 commit, 12 release. Aktif.

## Lisensi

**MIT.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub, 2026-12-01.) Catatan: film >4 detik menyisipkan watermark kecil "Made with huashu-motion" 1,2 detik terakhir — bisa dimatikan dengan bilang ke agen.

## Kebutuhan

- Node 22+ + Chrome (atau Chromium/Edge) + FFmpeg.
- Sampel instrumen asli (opsional): `om samples build` mengunduh ~55 MB sampel gratis (CC0 dan CC-BY); tanpa itu dipakai timbre sintetis.
- Voiceover (opsional): suara sistem macOS tanpa install; Kokoro untuk Mandarin butuh uv + Python 3.12 + model ~325 MB; word-alignment butuh whisper-cli.
- Tanpa API key untuk inti skill. Musik di-generate lokal, tanpa memanggil API berbayar.

## Cara install & pakai

```bash
npx skills add alchaincyf/huashu-motion
# atau: git clone https://github.com/alchaincyf/huashu-motion.git
```

Perintah `om` (dari README resmi):

| Perintah | Fungsi |
|---|---|
| `om grab` | Kumpulkan materi asli produk: screenshot, logo, warna brand, font |
| `om new` / `om templates` | Proyek baru dari 12 template |
| `om studio` | Editor: preview live, ubah nilai, komentar di frame |
| `om inbox --wait` / `om look` / `om done` | Agen menerima komentar user dari frame |
| `om sound` / `om music` / `om voice` / `om samples` | Sound design, musik, voiceover, sampel |
| `om check` / `om qa` / `om still` | Cek pra-render, cek film jadi, screenshot satu frame |
| `om render` / `om share` / `om export html` / `om fork` | Ekspor MP4/MOV transparan/WebM/GIF, paket share, ganti aspek |
| `om learn` / `om undo` / `om doctor` | Simpan pengalaman, undo, cek environment |

### Metode directing-nya (nilai utama skill ini)

- **Diukur, bukan ditebak.** 21 launch film nyata (Apple, Nothing, GoPro, Google, Vercel, Linear, Anthropic, ...) diukur cut point, beat, loudness, dan kurva energinya dengan FFmpeg; 142 film high-engagement dibedah menjadi **20 bahasa gerak** (tiap bahasa: pesannya apa, cocok untuk produk apa, bagaimana caranya).
- **Rhythm sheet dulu.** Tiap film: hook dalam 3 detik, satu ledakan di tengah, sebelum momen paling keras ada jeda satu beat.
- **Warna dari produk.** Warna top launch film hampir selalu diambil dari produknya (warna brand, casing, cahaya di foto) — `om swatch` menampilkan palet + kontras.
- **Suara adalah separuh film.** Mode komposer: agen menulis skor (ABC), tanda scene sejajar dengan musik, dimainkan piano/strings/drum sampel asli; 23 SFX (landing, whoosh, ketik, stempel, glitch, ...) ditulis di baris kode tempat animasi mendarat; 12 kategori produk × 3 arah musik fallback.
- **Delivery ada yang memeriksa.** `om check`: cek script, file hilang, pola animasi yang melanggar aturan, teks terpotong/tertutup/kontras kurang. `om qa`: cek single-frame flash, jeda tanpa gerakan, hard cut, kurva gerakan seluruh film + contact sheet (4 frame/detik). Skill mewajibkan agen benar-benar menonton frame sebelum menyerahkan.

## Kapan cocok / tidak cocok

**Cocok:**
- Launch film / promo produk 15–60 dtk dengan musik yang nempel di beat — menutup celah **directing lemah** (rhythm sheet, 20 bahasa gerak) dan **sound yang asal tempel** (skor ditulis mengikuti scene, bukan sebaliknya).
- Revisi terarah: user menunjuk frame yang jelek, agen memperbaiki hanya itu — cocok dengan cara kerja user yang mengoreksi frame-by-frame.
- Output vertikal 9:16 tersedia (`om fork` + re-layout).

**Tidak cocok:**
- Animasi karakter 3D / cerita — ini skill launch film produk, bukan character animation.
- README dominan Mandarin (tersedia `README.en.md` berbahasa Inggris); isi skill juga Mandarin — agen harus tahan membaca referensi Mandarin.
- Hanya teruji di macOS; di Windows (laptop user) harus dicoba dulu. Render paralel Chrome default maks. 8 browser — di laptop 16 GB, turunkan konkurensinya.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- `om doctor` dulu untuk cek apa yang kurang sebelum render.
- Musik default library: 11 lagu murni **AI-generated, dilepas mirip CC0** (lihat `music/LICENSE.md` di repo) — aman dipakai, tapi catat sumbernya di CREDITS.
- Tidak ada secret yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
