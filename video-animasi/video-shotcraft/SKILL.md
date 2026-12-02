# video-shotcraft — 124 Kartu Resep Shot: Storyboard, Beat Sync, Workbench

> **PANDUAN SAJA — render butuh Node + Remotion + headless Chrome, jadi jalan di laptop user, bukan di VM ini (tanpa Chrome). Kartu resep shot-nya bisa dibaca di VM.**

## Apa itu

Skill Claude Code/Codex untuk membuat promo produk sinematik yang bisa diedit: agen menangkap halaman asli produk, memilih shot dari perpustakaan **124 kartu resep (150 shot)**, menyusun storyboard, menganimasikan dengan Remotion, memotong mengikuti beat musik, menambah sound design, memeriksa tiap frame, dan menyerahkan MP4 + proyek Remotion yang tetap bisa diedit. Bukan video generator: tiap frame digambar kode dari screenshot + copy sendiri, jadi tajam, on-brand, dan bisa diedit penuh.

- Repo resmi: https://github.com/Vincentwei1021/video-shotcraft
- Galeri 150 shot: https://vincentwei1021.github.io/video-shotcraft/
- Status repo (diverifikasi 2026-12-01): publik, Apache-2.0, update terakhir Nov 2026 (refresh shot library Okt 2026: 216 demo dipoles dan direview menjadi 124 kartu/150 shot). Aktif. (Jumlah bintang tidak tercatat dari halaman yang dibaca.)

## Lisensi

**Apache-2.0 untuk skill-nya.** Gratis untuk komersial. **Remotion punya lisensi sendiri**: gratis untuk individu dan perusahaan sampai 3 orang; di atas itu butuh Company License ($25/bulan/kursi untuk pembuat video). User solo → aman. (Terverifikasi dari halaman repo + ulasan pihak ketiga, 2026-12-01.)

## Kebutuhan

- Node.js + ffmpeg. Remotion mengunduh headless Chrome sendiri saat pertama render.
- SFX diunduh per proyek dari Freesound (default CC0; CC BY kalau opt-in, wajib kredit) — panduan sourcing repo melarang lisensi non-komersial untuk film komersial; simpan file kredit yang ditulis skill.
- Ekspor JianYing (CapCut CN) terverifikasi di macOS saja.

## Cara install & pakai

```bash
npx skills add Vincentwei1021/video-shotcraft
# atau: git clone https://github.com/Vincentwei1021/video-shotcraft.git
```

Alur 8 tahap (dari `references/pipeline.md` repo): produk → capture halaman asli → storyboard dari kartu resep shot → animasi Remotion → beat sync + sound design → render → frame QA → MP4 + Motion Workbench + draft JianYing.

Perintah khas: `Use video-shotcraft to make a promo for my product.` — agen memperkenalkan template Ink Press, bertanya apakah dipakai, lalu menangkap halaman dan membangun film.

### Yang ada di dalam

- **124 kartu resep shot dalam 10 kategori** (`references/shots/<kategori>/<kartu>.md`), masing-masing dengan implementasi Remotion di `demos/<kategori>/<kartu>/`. Kartu-kartu ini adalah **kosakata gerak umum** — SKILL.md repo sendiri bilang kartu bisa dipakai sebagai satu shot di video apa pun, bukan hanya promo produk.
- **Motion Workbench**: editor gaya CapCut di browser (`node workbench/scripts/open.mjs <project>`) — film terbelah jadi track shot, transisi, caption, dan SFX persis seperti ditulis; edit copy/font/warna, pindah/trim/speed-ramp klip, drag shot dari library, ekspor ulang dengan Remotion. Preview dan render frame-identical.
- **Musik**: 5 trek background di bawah lisensi Mixkit (tanpa kredit, dengan nilai BPM untuk analisis beat).
- **Template Ink Press** + ekspor draft JianYing (klip per shot, track caption native, track SFX/BGM terpisah).

## Kapan cocok / tidak cocok

**Cocok:**
- Menutup celah **directing/storyboard lemah**: storyboard tidak lagi "tebak-tebakan urutan scene" — dipilih dari 124 kartu resep yang masing-masing sudah teruji, lengkap dengan implementasi.
- Menutup celah **motion kaku**: tiap kartu adalah resep gerak yang dipoles dan direview (refresh Okt 2026), bukan gerakan default.
- Beat sync + sound design + frame QA dalam satu alur — menutup "musik asal tempel" dan "tidak ada yang memeriksa frame".
- Workbench memberi user kontrol edit pasca-delivery tanpa harus meminta agen mengulang semuanya.

**Tidak cocok:**
- Fokusnya promo produk web/desktop; untuk Shorts cerita/karakter, ambil kartu shot-nya sebagai kosakata, bukan seluruh pipeline-nya.
- Render Remotion berat: butuh Chrome + Node di laptop; di mesin core sedikit, turunkan konkurensi render.
- **Satu trek musik bawaan sumbernya tidak terlacak** dan repo menandainya untuk direview sebelum pemakaian komersial — jangan pakai trek itu untuk Shorts monetisasi sebelum dicek.

## SOP keamanan

- Tes di folder/proyek kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Simpan file kredit Freesound yang ditulis skill; jangan pakai SFX/musik berlisensi non-komersial untuk Shorts monetisasi.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
