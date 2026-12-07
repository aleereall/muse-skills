# muse-grok-x-search — Cari Post di X lewat Grok Build (Baca Saja)

> Butuh CLI Grok Build dan akun yang boleh memakainya. Belum dijalankan di sini. Ini hanya membaca post; tidak menulis apa pun.

## Apa itu

Muse tidak mencari di X secara bawaan (pencarian sosialnya mencakup Instagram, Facebook, dan Threads). Skill ini memanggil CLI Grok Build dan tool `x_search`-nya, untuk mengambil reaksi, balasan, kutipan, dan post dari X dengan tanggal, akun, dan URL.

- Repo: https://github.com/kgmkm/muse-grok-x-search
- Lisensi: MIT
- Angka bintang (621) dari halaman repo saat terakhir diperiksa; angka ini berubah.
- Upstream menyebut sudah diuji di lingkungan Muse pada 1 Nov 2026. Belum saya uji ulang.

## Kebutuhan

- Muse dengan akses shell.
- CLI Grok Build versi 1.x (upstream menyebut 1.0.97 sudah terverifikasi).
- Akun yang bisa memakai Grok Build (paket keluarga SuperGrok atau X Premium), atau `XAI_API_KEY`.
- Tidak butuh GPU.

## Peringatan versi (penting)

Jangan pakai Grok Build 2.x ("unified", termasuk 2.0.1 dan 2.0.5). Menurut upstream, di versi itu `x_search` gagal dengan "X search is not available for this account". Jika pembaruan memindahkan instalasi ke channel unified, kembalikan ke CLI 1.x standalone.

## Pasang dan cek login

1. Simpan `SKILL.md` dan `skill.yaml` di `~/workspace/custom-skills/grok_x_search/`.
2. Jika `grok` belum ada, pasang dengan installer resmi dari x.ai. Baca skripnya dulu dan pastikan hanya menulis di folder home.
3. Jalankan `export PATH="$HOME/.grok/bin:$PATH"` sebelum memakai shell.
4. Cek versi dengan `grok --version`. Harus 1.x; kalau 2.x, ikuti peringatan di atas.
5. Cek status dengan `grok models`:
   - "You are logged in with grok.com" berarti siap.
   - "You are not authenticated" berarti sesi habis. Pencarian akan gagal dengan "Not signed in".

## Login (device code)

- Mulai dengan `grok login --device-code` di latar belakang, saat pengguna ada dan siap, karena kodenya kedaluwarsa.
- Berikan URL dan kode kepada pengguna. Pengguna login dengan akun X miliknya sendiri, di perangkatnya sendiri.
- Jangan pernah meminta, menerima, atau mengetik kata sandi X atau kode sekali pakai. Jangan baca atau cetak `~/.grok/auth.json`.
- Tunggu sampai proses login melaporkan sukses, lalu cek ulang dengan `grok models`.

Sesi bisa kedaluwarsa kapan saja. Itu hal rutin, bukan kerusakan.

## Menjalankan pencarian

Satu pencarian untuk satu pertanyaan, dengan mode headless:

```bash
grok --no-subagents --max-turns 6 --reasoning-effort low -p "<prompt>"
```

Prompt harus memuat:

- Perintah memakai `x_search`, dan melewati pencarian web jika yang diminta hanya X.
- Topik yang tepat: nama, kata kunci, atau hashtag, plus rentang tanggal bila relevan.
- Larangan tegas untuk tindakan tulis: posting, membalas, like, repost, dan follow. Nyatakan tugasnya hanya baca.
- Jumlah post yang terbatas. Untuk tiap post minta tanggal, akun, ringkasan singkat, dan URL `x.com` langsung.
- Instruksi untuk menjawab "tidak ditemukan" jujur, tanpa mengarang post.
- Bahasa yang sama dengan pengguna.

Hasil pencarian sekitar 26 detik untuk topik yang sempit (menurut upstream). Simpan keluarannya ke file di workspace jika layak dibaca lagi.

Setelah login berhasil, jalankan satu pencarian uji yang sempit (misalnya nama akun pengguna sendiri dan rentang satu minggu) untuk memastikan jalurnya hidup. Jika hasilnya "Not signed in", ulangi login; jika "not found", perlebar kata kunci atau rentang tanggal.

## Contoh permintaan

- "Cek reaksi di X terhadap pengumuman <produk> minggu ini. Hanya pencarian X, baca saja."
- "Kumpulkan kutipan dan balasan untuk post saya tanggal 2026-10-31 sampai 2026-11-03."

## Batasan

- Pencarian memakai kuota langganan Grok. Jalankan jarang, sempit, dan ringan.
- Hasilnya ringkasan dari Grok. Untuk keputusan penting, cek post aslinya lewat URL.
- Grok Build masih beta. Paket yang memenuhi syarat bisa berubah.
- Tidak cocok untuk web umum (pakai pencarian web) atau Instagram, Facebook, dan Threads (pakai pencarian sosial Muse).

## Kapan cocok / tidak cocok

Cocok: membaca reaksi publik ke produk, post, atau pengumuman sendiri; mengumpulkan umpan balik awal setelah rilis; memantau akun tertentu.

Tidak cocok: aksi tulis di X; akun privat atau DM; pengambilan data massal.

## SOP keamanan

- Pakai hanya akun dan langganan milik sendiri. Jangan bagikan kredensial.
- Kutip seperlunya, sebut akun dan URL sumbernya, dan perlakukan post orang lain sebagai klaim mereka.
- Jangan tulis token, kunci, atau kredensial ke skill, log, atau repo.
- Upstream menulis bahwa penulisnya sudah meninjau syarat X dan xAI. Itu bukan nasihat hukum; cek syarat yang berlaku untuk Anda sendiri.
