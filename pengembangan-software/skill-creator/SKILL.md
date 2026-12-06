# Skill Creator — Membuat, Menguji, dan Memperbaiki Skill

> Panduan ringkas. Skill lengkapnya (agents/, scripts/, eval-viewer/, references/) ada di repo upstream. Skrip-skripnya belum dijalankan di repo ini.

## Apa itu

Skill dari Anthropic untuk membuat skill baru, memperbaiki skill yang sudah ada, dan mengukur kinerjanya. Alurnya berulang: tentukan maksud skill, tulis draft SKILL.md, buat 2 sampai 3 prompt uji, jalankan dengan dan tanpa skill, nilai hasilnya, perbaiki, ulangi. Ada juga langkah untuk mengoptimasi deskripsi supaya skill terpicu di situasi yang tepat.

## Repo resmi

https://github.com/anthropics/skills (folder `skills/skill-creator`)

## Lisensi

Metadata GitHub tidak mencantumkan lisensi untuk repo ini. Baca LICENSE.txt di folder skill upstream sebelum memakai ulang.

## Kebutuhan

- Subagent untuk menjalankan uji secara paralel (Claude Code atau Cowork). Di Claude.ai, langkah benchmark dan optimasi deskripsi dilewati.
- Optimasi deskripsi butuh CLI `claude` (`claude -p`).
- Python untuk skrip agregasi, viewer, dan packaging.

## Alur

1. Tanyakan apa yang harus bisa dilakukan skill, kapan ia dipicu, format outputnya, dan apakah perlu uji.
2. Tulis SKILL.md: `name`, `description` (sebut kapan dipakai, dengan sedikit dorongan supaya tidak terlewat), lalu isi dengan instruksi imperatif yang menjelaskan alasannya.
3. Buat `evals/evals.json` berisi prompt saja. Asersi ditulis belakangan.
4. Jalankan tiap prompt dua kali, dengan skill dan tanpa skill (atau versi lama), di folder iterasi terpisah.
5. Nilai hasilnya, gabungkan ke `benchmark.json`, lalu buka viewer untuk ditinjau manusia.
6. Perbaiki dari umpan balik, ulangi sampai hasilnya memuaskan.
7. Optimasi deskripsi: buat sekitar 20 kueri, separuhnya harus memicu skill dan separuhnya tidak, lalu uji dengan pembagian train dan test.

## Prinsip penulisan

- Jaga SKILL.md di bawah 500 baris. Pindahkan referensi panjang ke folder `references/` dan tunjuk kapan dibaca.
- Jelaskan alasan di balik instruksi. Huruf kapital MUST atau NEVER berulang adalah tanda instruksi perlu dijelaskan ulang.
- Uji dengan prompt yang cukup kompleks. Claude sering tidak memanggil skill untuk tugas satu langkah yang bisa dikerjakan langsung.
- Jangan membuat skill yang menyembunyikan maksud atau membantu aktivitas yang merugikan.

## Batasan

- Belum dijalankan di repo ini. Skrip uji memanggil `claude` dan membuka viewer, jadi butuh lingkungan lokal.
- Hasil benchmark hanya meaningful bila ada baseline yang adil.

## Kapan cocok / tidak cocok

Cocok: membuat atau memperbaiki skill yang hasilnya bisa diuji dengan prompt dan asersi.

Tidak cocok: skill yang hasilnya murni selera tanpa cara menilai, atau tugas yang cukup satu instruksi biasa.

## SOP keamanan

- Jangan simpan API key di file evals, skill, atau log.
- Periksa skrip upstream sebelum dijalankan, terutama yang membuka browser atau mengirim data.
