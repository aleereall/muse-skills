# social-media-research-skills — 13 Skill Riset Media Sosial (ScrapeCreators)

> Membutuhkan API key ScrapeCreators (berbayar setelah kuota gratis, cek harganya sendiri). Belum dijalankan di sini.

## Apa itu

Kumpulan 13 skill untuk agen AI yang meneliti media sosial: mencari post yang melampaui rata-rata akun, menambang komentar, membedah iklan, membuat brief tren, dan mengubah data publik menjadi aset yang bisa dipakai. Data diambil lewat API ScrapeCreators.

- Repo: https://github.com/ScrapeCreators/social-media-research-skills (organisasi ScrapeCreators)
- Lisensi: MIT
- Angka bintang (sekitar 8.884) diambil dari GitHub pada 5 Des 2026.

## Isi (13 skill)

| Skill | Dipakai untuk |
|---|---|
| outlier-post-finder | Post yang jauh di atas rata-rata akun, beserta hook dan formatnya |
| transcript-intelligence | Ringkasan, hook, dan klaim dari transkrip video |
| comment-mining | Pertanyaan, keberatan, dan bahasa audiens dari komentar |
| competitor-social-research | Strategi media sosial kompetitor dan celahnya |
| ad-library-teardown | Iklan aktif di Meta, Google, dan LinkedIn |
| trend-discovery | Tren, hashtag, dan format pendek di satu niche |
| influencer-prospecting | Daftar calon kreator dengan skor kecocokan |
| audience-research | Kecocokan audiens dari profil publik |
| social-listening-brief | Apa yang dibicarakan orang tentang merek atau topik |
| product-demand-research | Sinyal permintaan dan keluhan dari post dan komentar |
| creator-profile-teardown | Mengapa satu akun berhasil dan apa yang bisa ditiru |
| content-repurposing | Ubah video atau post menjadi aset konten baru |
| scrapecreators-api | Mengarahkan permintaan mentah ke endpoint yang tepat |

Platform yang disebut upstream: TikTok, Instagram, YouTube, Reddit, X, LinkedIn, Facebook, Threads, Bluesky, Pinterest, dan Rumble.

## Pasang

- Untuk agen yang mendukung npx: `npx skills add ScrapeCreators/social-media-research-skills`.
- Untuk Muse: salin folder skill yang dipakai ke `~/workspace/custom-skills/`, sesuai cara pakai di README repo ini. Pastikan `include_in_prompt: false`.

Atur kunci di lingkungan, bukan di file:

```bash
export SCRAPECREATORS_API_KEY=...
```

## Kebutuhan

- `SCRAPECREATORS_API_KEY`, dari scrapecreators.com. Cek kuota gratis dan harga paket di situs itu.
- Koneksi internet.
- Tanpa GPU.

## Batasan

- Hanya data publik. Upstream tidak menjanjikan data privat atau yang butuh login.
- Setiap panggilan API bisa dikenai biaya. Rencanakan jumlah pengambilan data sebelum menjalankan analisis besar.
- Layanan pihak ketiga (ScrapeCreators) bisa berubah. Endpoint di `scrapecreators-api` mengikuti dokumentasi mereka.
- Belum diuji di VM ini.

## Kapan cocok / tidak cocok

Cocok: riset kompetitor, pencarian ide konten dari post yang sudah berhasil, analisis komentar audiens, pemetaan iklan kompetitor.

Tidak cocok: data internal atau privat; pengambilan massal tanpa izin atau melanggar syarat platform; skala yang membuat biaya tak terkendali.

## SOP keamanan

- Jangan tulis API key ke file skill, chat, log, atau repo.
- Patuhi syarat layanan tiap platform dan batas penggunaan ScrapeCreators.
- Simpan URL sumber untuk setiap temuan, dan kutip komentar atau hook secara akurat.
- Jangan dipakai untuk menguntit atau mengumpulkan data pribadi orang secara massal.
