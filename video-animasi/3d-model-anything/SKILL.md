# 3D Model Anything — Scan Ruangan iPhone LiDAR Jadi Scene Three.js yang Bisa Diedit

## Apa itu

Workflow scan-to-3D: rekam sebuah ruangan dengan iPhone, lalu pakai geometri + foto hasil scan untuk membangun ulang ruangan itu sebagai scene Three.js yang bisa diedit, dengan bantuan AI coding agent. **Bukan konverter satu klik scan-jadi-model-sempurna** — ini workflow rekonstruksi iteratif: app merekam bukti (pengukuran + foto), lalu skill agen (`scan-to-threejs`) memandu pengukuran, pemodelan, dan perbandingan visual kamera-per-kamera. Fokus saat ini: ruangan dan interior.

- Repo resmi: https://github.com/wesbos/3d-model-anything
- Demo viewer (kantor Wes Bos): https://wesbos.github.io/3d-model-anything/
- Video pengantar: https://www.youtube.com/watch?v=JGQCcCzuS88
- Status repo (diverifikasi 2026-11-28): publik, dibuat 2026-10-21, ~3.165 stars, 476 forks, **baru 5 commit**. Sangat baru dan masih eksperimental.

Isi repo: aplikasi iPhone (`apps/house-capture`), viewer Three.js (`apps/room-viewer`), agent skill `scan-to-threejs` di `.agents/skills/scan-to-threejs/`, dan demo kantor lengkap Wes Bos.

## Lisensi

**MIT untuk kode dan skill yang bisa dipakai ulang** (file `LICENSE`, Copyright (c) 2026 Wes Bos; ditegaskan lagi di README bagian "Privacy and licensing"). Dua catatan penting:

- Gambar/teksur kantor contoh punya **ketentuan aset terpisah** (`ASSETS-LICENSE.md`) — bukan MIT.
- Merek, artwork, dan produk pihak ketiga yang tampak di scan **tidak** dilisensikan oleh lisensi kode.
- Catatan kejujuran: metadata GitHub saat dicek menampilkan lisensi sebagai "Other (NOASSERTION)" meski isi file `LICENSE` adalah teks MIT — kalau mau dipakai komersial, baca dulu `LICENSE` dan `ASSETS-LICENSE.md` di repo, jangan cuma percaya badge.

## Kebutuhan

- **iPhone atau iPad ber-LiDAR** untuk scanning. Perangkat tanpa LiDAR hanya bisa mengimpor dan meninjau scan, tidak bisa memindai.
- **Xcode** untuk membangun aplikasi iPhone dari source. **Belum ada unduhan App Store** — repo menegaskan jangan berasumsi App Store sudah tersedia; rilis App Store adalah langkah distribusi terpisah.
- **Node.js 22.12+** untuk viewer (Vite + Three.js).
- **Python 3** untuk helper skill; perbandingan foto butuh Pillow, rekonstruksi depth opsional butuh NumPy, Open3D, dan Pillow. Script capture memakai CLI `agent-browser`.
- **Agen AI yang mendukung local skills** (mis. Claude Code) untuk menjalankan `scan-to-threejs`.
- Tidak butuh GPU, API key, atau akun berbayar untuk workflow dasar — tapi butuh perangkat Apple ber-LiDAR, itu syarat kerasnya.

## Cara install & pakai

### 1. Jalankan viewer demo (tanpa iPhone, untuk melihat hasilnya)

```bash
git clone https://github.com/wesbos/3d-model-anything
cd 3d-model-anything
npm ci
npm run dev
# buka http://localhost:5188 — mode dollhouse, walking, overhead, wireframe, knolling
# playground: /play.html?room=office-v4&mode=fpv
```

```bash
npm run build
npm run preview
```

Catatan: demo hanya menyertakan kantor yang sudah direkonstruksi + sebagian tekstur. Scan dan foto asli tidak didistribusikan, jadi mode Scan dan Overlay nonaktif di contoh ini.

### 2. Scan ruangan sendiri

Bangun aplikasi iPhone dari `apps/house-capture/README.md` dengan Xcode, scan ruangan, lalu ekspor lewat system share sheet dan ekstrak ke direktori `data/captures-in/<nama-ruangan>/` (direktori ini di-ignore git). Ekspor mengikuti kontrak `house-capture/5`.

### 3. Rekonstruksi dengan skill agen

Skill ada di `.agents/skills/scan-to-threejs/SKILL.md`. Buka repo ini di agen yang mendukung local skills, atau salin folder skill itu ke direktori skill agen; runtime/viewer di repo ini tetap dibutuhkan untuk workflow capture-nya.

Contoh perintah ke agen (dari README resmi):

> Use scan-to-threejs to rebuild the room in data/captures-in/my-room. Inspect the measurements and photos, create an editable scene, and compare rendered views with the original photographs.

Mulai dari panduan format (`.agents/skills/scan-to-threejs/references/house-capture.md`) dan layout proyek (`.agents/skills/scan-to-threejs/references/project-layout.md`). Ruangan baru masuk ke `demos/<id>/` dan didaftarkan di `demos/index.ts`.

## Batasan — baca dulu

- **Sangat baru: 5 commit, dibuat Oktober 2026.** API, format ekspor, dan skill bisa berubah sewaktu-waktu. Jangan jadikan ini fondasi proyek yang harus stabil.
- **Bukan sulap satu klik.** Hasilnya rekonstruksi manual berbantuan agen yang butuh iterasi dan perbandingan visual — ruangan yang rumit/berantakan akan butuh banyak ronde.
- **Hanya ruangan/interior.** Bukan untuk objek kecil, manusia, atau outdoor.
- **Tanpa iPhone LiDAR, tidak bisa scan.** Viewer demo saja yang bisa dicoba di VM/laptop.
- **Tanpa App Store.** Harus build sendiri dari Xcode — butuh Mac + akun Apple Developer untuk install ke perangkat.
- **Privasi:** scan berisi denah rumah sendiri. Jaga capture tetap privat; periksa aset sebelum mempublikasikan demo sendiri. Hanya contoh kantor yang didistribusikan; tidak ada ruangan lain, layout rumah, atau riwayat git pengembangan di repo.
- **Tidak jalan di VM ini** untuk bagian scan (butuh iPhone + Xcode/Mac). Viewer Three.js-nya sendiri hanya butuh Node + browser, tapi itu baru berguna kalau sudah ada hasil scan.

## Kapan cocok / tidak cocok

**Cocok:**
- Punya iPhone LiDAR + Mac, mau membangun set 3D ruangan nyata (kantor, kamar, studio) untuk dipakai sebagai latar scene animasi Three.js / HyperFrames.
- Mau belajar workflow scan-to-3D modern yang dipandu agen AI.
- Sekadar menjelajah demo kantor di viewer untuk referensi cara menyusun scene interior Three.js.

**Tidak cocok:**
- Tanpa perangkat Apple ber-LiDAR — tidak ada jalan pintas scan.
- Butuh model 3D objek/outdoor, atau hasil instan tanpa iterasi.
- Proyek yang butuh dependensi stabil dan terawat jangka panjang (repo ini masih bayi).

## SOP keamanan

- Jangan publikasikan hasil scan rumah/kantor sendiri tanpa memeriksa isinya (denah, barang pribadi, dokumen yang terekam kamera).
- Jangan tulis secret/API key/token apa pun di file proyek atau capture.
- Cek `ASSETS-LICENSE.md` sebelum memakai ulang tekstur/gambar contoh kantor di karya sendiri.
