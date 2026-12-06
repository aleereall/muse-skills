# last30days — Riset Topik 30 Hari Terakhir

> Engine Python dengan banyak referensi dan skrip. Di repo ini hanya ringkasan. Jalankan dari repo upstream, dan jangan hanya menyalin SKILL.md. Belum dijalankan di VM ini.

## Apa itu

Skill yang meneliti apa yang dibicarakan orang tentang sebuah topik dalam 30 hari terakhir, lintas sumber (Reddit, X, YouTube, TikTok, Hacker News, Polymarket, dan lainnya), lalu menyusun laporan dengan kutipan sumber. Cocok untuk mencari tema konten dan memantau pembicaraan publik.

## Repo resmi

https://github.com/mvanhorn/last30days-skill. SKILL.md ada di `skills/last30days/`. Versi yang dibaca: 4.9.0.

## Lisensi

MIT.

## Kebutuhan

- Python 3.12 atau lebih baru (wajib menurut SKILL.md).
- Node.js dan python3 (sesuai metadata skill).
- Hacker News dan Polymarket tersedia tanpa key. Sumber lain memakai API key opsional (misalnya ScrapeCreators, xAI, OpenAI, Brave).

## Cara install

Ikuti README upstream. Skill ini mengandalkan skrip dan referensi di folder upstream.

## Pemakaian

Berikan topik, misalnya: "last30days AI video tools". Skill akan menjalankan riset, lalu menyusun laporan dengan kutipan. Ada juga mode trending dan mode ekspor HTML.

## Batasan

- Banyak sumber bersifat opsional dan butuh kredensial. Isi hanya yang Anda perlukan.
- Skill bisa membaca cookie browser, tetapi hanya setelah Anda setujui secara eksplisit. Tolak bila tidak perlu.
- Beberapa sumber berbayar atau berlangganan bisa menimbulkan biaya.
- Kueri Anda dikirim ke beberapa layanan pihak ketiga, sesuai bagian Security di SKILL.md upstream.

## Kapan cocok / tidak cocok

Cocok: riset tren mingguan, mencari ide konten, memantau pembicaraan publik tentang sebuah topik.

Tidak cocok: riset yang butuh data internal atau privat.

## SOP keamanan

- Simpan API key di environment, bukan di file skill atau chat.
- Periksa skrip upstream sebelum dijalankan, sesuai peringatan di SKILL.md upstream.
