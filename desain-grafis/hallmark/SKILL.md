# Hallmark — Skill Desain yang Menolak Terlihat Hasil AI

## Apa itu

Skill desain untuk Claude Code, Codex, Cursor, dan OpenCode yang membangun halaman web dari **50 tema material** (kertas, tipografi, warna, permukaan, komponen, tekstur — masing-masing dengan contoh halaman jadi) dan kemudian **me-lint hasilnya di browser nyata** terhadap ciri-ciri yang terasa buatan mesin: eyebrow di atas setiap heading, label huruf kapital ber-spasi, satu kata berwarna di headline, halaman berisi frame kosong atau foto melulu, hero yang meleset dari layar, form email di akhir setiap halaman, dan form yang bilang "terima kasih" tanpa benar-benar mengirim.

- Repo resmi: https://github.com/Nutlope/hallmark
- Situs: https://www.usehallmark.com (semua 50 tema bisa dilihat di sana)
- Status repo (diverifikasi 2026-11-28): publik, dibuat 2026-04-27, ~62.263 stars, 3.424 forks, 349 commit. Dibuat oleh Together AI.
- Terinspirasi oleh Impeccable, frontend-design Anthropic, Open Design, Kami, taste-skill, dan lainnya — dan memang mengakui Impeccable sebagai inspirasi langsung.

Prinsipnya: tahan "lantai" kualitas yang keras, lalu minggir. Setiap tema adalah material, bukan rencana — tema tidak pernah menentukan isi atau urutan halaman, jadi dua prompt dalam satu tema menghasilkan dua halaman berbeda.

## Lisensi

**MIT.** "Use it, fork it, ship it." (Terverifikasi dari README dan halaman repo GitHub, 2026-11-28.)

Catatan lisensi foto: library foto (`skills/hallmark/scripts/photos.json`) berisi 755 foto berlisensi terbuka yang di-host di Wikimedia Commons — bukan file gambar di repo. Masing-masing foto punya lisensi sendiri (CC0, public domain, CC BY, atau CC BY-SA) dan **Hallmark mengkredit setiap foto yang dipakai di halaman**. Hallmark sengaja tidak memakai situs stok (Unsplash, Pexels, Pixabay) karena syarat mereka melarang AI tool memilih gambarnya.

## Kebutuhan

- Node 18+ untuk instalasi (`npx skills add`).
- **Tidak butuh API key, GPU, atau akun berbayar.**
- Cek browser (`sloplint --render`, screenshot) butuh `npm i -g puppeteer-core` **dan Chrome**; tanpa keduanya, cek statis tetap jalan.
- Harness resmi: Claude Code, Codex CLI, Cursor, OpenCode. **Muse tidak ada di daftar harness resmi** — di Muse, skill ini dipakai sebagai panduan (tema, gates, dan sloplint), bukan sebagai plugin `/hallmark` yang terinstall otomatis.
- Tidak butuh GPU. Berjalan di halaman HTML/CSS mandiri.

## Cara install & pakai

```bash
npx skills add nutlope/hallmark -g
```

`-g` untuk semua proyek; tanpa `-g` hanya untuk proyek saat ini. Satu harness saja: `npx skills add nutlope/hallmark -g --agent claude-code` (atau `codex`, `opencode`, `cursor`, `github-copilot`). Alternatif: plugin Claude Code (`/plugin marketplace add nutlope/hallmark`, lalu `/plugin install hallmark@hallmark`), atau dari clone (`node skills/hallmark/scripts/install.mjs` — memvalidasi semua tema dan referensi sebelum menyalin).

Alur build kanonik (dari README):

1. **Pre-flight** membaca proyek (font, palet, framework, `design.md` yang terkunci) dan meminta sekali materi yang dibutuhkan: foto, screenshot, angka nyata. **Tidak ada yang diada-adakan.**
2. `scripts/theme.mjs deal` menawarkan tiga tema yang cocok; `draw` menyusun anatomi halaman dari tugasnya (halaman booking harus bisa booking, toko harus bisa jualan, newsletter harus bisa subscribe — aksi ditaruh di tempat yang semestinya, dan halaman berakhir di aksi itu).
3. Hero dibangun sendiri dulu, di-render dan di-review dingin sebelum sisa halaman ada.
4. `scripts/sloplint.mjs --render` memeriksa halaman di **delapan lebar layar**, lalu subagent me-review dengan mata segar.

Perintah:

```
/hallmark <prompt>                  # bangun halaman baru
/hallmark redesign ./src/app        # bangun ulang halaman yang ada, konten + wiring dipertahankan
/hallmark audit ./index.html        # hanya melapor, tanpa mengubah
```

Redesign penuh mempertahankan konten dan layout bisa dipertahankan dengan *keep the layout*, atau *polish* untuk hanya memperbaiki ciri-ciri AI. `sloplint --before` merekam semua link, field, handler, dan heading dulu; `sloplint --kept` **menggagalkan** redesign bila ada satu yang hilang. Lint halaman apa pun secara langsung: `node skills/hallmark/scripts/sloplint.mjs <file-atau-dir> --render`.

Gerbang (gates) bertingkat: **Floor** tidak pernah boleh lolos (kontras, fokus, reduced motion, fakta yang diada-adakan, layout HP rusak). **Reflex** adalah default yang biasa dilakukan model; build yang punya alasan boleh mengesampingkan satu gate dengan catatan. **Finish** adalah detail kerajinan yang tidak pernah memblokir shipping. Setiap halaman adalah HTML + CSS mandiri, dicap di komentar CSS pertamanya dengan keputusan yang diambil.

Mode **custom**: katakan "custom" dan Hallmark membuang tema — tanpa rencana, komponen, atau resep palet; hanya lantai, gerbang, dan arahan singkat untuk menemukan satu ide yang hanya dimiliki klien itu lalu membiarkan ide itu menjalankan halaman.

## Batasan — baca dulu

- **Hanya untuk halaman web (HTML/CSS).** Bukan untuk video, bukan untuk aplikasi native, bukan untuk desain grafis cetak.
- **Kualitas "tidak terlihat AI" dinilai oleh linter + reviewer buatan** — tetap butuh mata manusia untuk keputusan rasa akhir. Linter menangkap pola, bukan selera.
- **Tanpa Chrome, cek browser tidak jalan.** Cek statis tetap jalan, tapi verifikasi delapan lebar layar dan screenshot butuh Chrome + puppeteer-core. Di VM ini (tanpa Chrome), hanya cek statis yang bisa dipakai.
- **Foto harus dikreditkan** di halaman bila memakai library fotonya, sesuai lisensi masing-masing (CC BY / CC BY-SA).
- **Halaman yang dihasilkan mandiri** (self-contained HTML/CSS) — bagus untuk landing page, kurang cocok bila butuh komponen framework yang hidup (React/Vue) tanpa adaptasi.
- **Bukan pengganti brief yang benar.** Pre-flight meminta materi nyata (foto, screenshot, angka) — kalau tidak ada materinya, hasilnya tetap akan generik meski temanya bagus.

## Kapan cocok / tidak cocok

**Cocok:**
- Landing page, halaman produk, dan halaman konten yang harus terasa dibuat manusia — terutama yang selama ini terlihat "template AI".
- Redesign halaman yang sudah ada tanpa menghilangkan link, field, atau handler (dijaga `sloplint --kept`).
- Audit cepat halaman sendiri sebelum dipublikasikan.

**Tidak cocok:**
- Video, animasi, atau aset grafis — itu ranah skill video-animasi.
- Aplikasi web kompleks yang state-nya hidup di framework — Hallmark membangun halaman statis mandiri.
- Di Muse, jangan berharap perintah `/hallmark` otomatis aktif — pakai sebagai panduan + jalankan `sloplint` manual.

## SOP keamanan

- Jangan tulis secret / API key / token apa pun di prompt atau file proyek — Hallmark tidak membutuhkannya.
- Bila memakai foto dari library-nya, pastikan kredit dan lisensi masing-masing foto tercantum di halaman.
- Jangan mengada-adakan fakta, angka, atau testimoni di halaman — pre-flight Hallmark memang dirancang untuk menolak itu; jangan memaksa agen mengarang.
- Cek browser (`--render`) hanya di mesin sendiri; jangan menyuntikkan script cek ke situs production.
