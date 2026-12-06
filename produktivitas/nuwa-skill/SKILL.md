# 女娲 Nuwa — Menyuling Cara Berpikir Tokoh menjadi Skill

> Panduan ringkas. Skill lengkapnya (SKILL.md, references/, scripts/) ada di repo upstream. Riset dan penulisan skill memakan banyak token dan waktu.

## Apa itu

Skill yang menyuling cara berpikir seseorang dari materi publik (buku, wawancara, tulisan, keputusan yang tercatat) menjadi skill yang bisa dipanggil agen: model mental, heuristik keputusan, gaya bicara, dan batasannya. Tujuannya menganalisis masalah dengan kerangka tokoh itu, bukan sekadar memainkan perannya.

Repo upstream juga memuat contoh tokoh yang sudah disuling, misalnya Steve Jobs, Munger, dan Feynman, serta tema X導師 (x-mentor-skill).

## Repo resmi

https://github.com/alchaincyf/nuwa-skill (penulis: 花叔 Huashu)

## Lisensi

MIT.

## Cara install

Menurut README upstream: `npx skills add alchaincyf/nuwa-skill`. Atau salin folder ke folder skills runtime Anda.

## Alur

1. Tentukan tokoh dan fokusnya (lengkap atau satu dimensi).
2. Tulis prior: apa yang sudah diketahui model tentang tokoh itu tanpa riset. Ini jadi pembanding untuk mengukur tambahan dari riset.
3. Riset enam jalur (karya, wawancara, pernyataan singkat, kritik, keputusan, linimasa). Simpan di `references/research/`.
4. Sisihkan 3 sampai 5 keputusan nyata sebagai soal uji (holdout). Soal ini tidak masuk ke skill, tapi dipakai untuk menguji hasilnya.
5. Suling: jurus, model mental yang lolos tiga uji, heuristik, kasus nyata, kesalahpahaman umum, gaya bicara, tegangan, dan batasan.
6. Verifikasi: tes tugas, tes soal uji, tes batas. Tulis hasilnya di FIDELITY.md.

## Batasan

- Materi yang dipakai harus publik atau diberikan pengguna. Untuk orang yang masih hidup dan bukan figur publik, minta izin orang itu dan pakai hanya materi yang Anda sediakan.
- Yang disuling adalah kerangka yang tercatat, bukan intuisi. Hasilnya bisa keliru bila sumbernya sedikit.
- Riset besar memakan biaya. Pilih tingkat (cepat, standar, atau dalam) sebelum mulai.

## Kapan cocok / tidak cocok

Cocok: ingin sudut pandang tokoh untuk menganalisis keputusan atau masalah tertentu.

Tidak cocok: meniru seseorang untuk menipu atau membuat pernyataan palsu, atau mengandalkan hasilnya untuk keputusan berisiko tinggi tanpa verifikasi.

## SOP keamanan

- Jangan publikasikan skill tokoh yang masih hidup tanpa izin.
- Simpan API key atau token di environment, bukan di folder skill.
