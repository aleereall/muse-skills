# x-post-reader — Baca X/Twitter tanpa Login atau API Key

> Skill berbasis skrip Python. Folder lengkapnya (scripts/, mcp/) ada di repo upstream. Contoh perintah di bawah mengikuti README upstream dan belum dijalankan di repo ini.

## Apa itu

Membaca dan menelusuri X/Twitter: satu post, balasan, thread, timeline, trending, dan pencarian, tanpa login dan tanpa API key. Permintaan dikirim ke mirror publik FxEmbed (fxtwitter), bukan langsung ke x.com, karena halaman x.com hanya berisi skrip dan perlu login.

## Repo resmi

https://github.com/escape9th/x-post-reader (juga bisa dipakai sebagai server MCP)

## Lisensi

MIT.

## Kebutuhan

- Python 3. CLI tidak punya dependensi lain.
- Untuk mode MCP: `pip install "mcp<2"`.

## Cara install

- Sebagai skill: `git clone https://github.com/escape9th/x-post-reader`, lalu salin folder itu ke folder skills runtime Anda (README upstream menyebut `~/.claude/skills/` untuk Claude Code dan `~/.agents/skills/` untuk Codex).
- Sebagai MCP: tambahkan server ke konfigurasi klien. Contoh lengkapnya ada di `mcp/README.md` upstream.

## Perintah contoh

- `python scripts/xpost.py tweet <url-atau-id>`
- `python scripts/xpost.py replies <url-atau-id> --count 20`
- `python scripts/xpost.py thread <url-atau-id>`
- `python scripts/xpost.py timeline <handle> --count 10`
- `python scripts/xpost.py trending --count 10`
- `python scripts/xpost.py search "<kata kunci>"` (sering kosong, karena indeks pencariannya dangkal)

## Batasan

- Hanya baca. Tidak bisa posting, like, atau follow.
- Hanya konten publik. Angka likes dan views adalah snapshot saat diambil.
- Mirror memberi batas sekitar 1000 permintaan per menit per IP.
- Kueri Anda dikirim ke pihak ketiga (fxtwitter). Jangan memasukkan data pribadi ke dalam kueri.

## Kapan cocok / tidak cocok

Cocok: membaca post atau balasan yang Anda berikan, atau mengumpulkan post publik untuk riset.

Tidak cocok: akun privat, DM, atau pengambilan data massal yang melanggar ketentuan platform.

## SOP keamanan

- Patuhi ketentuan layanan X dan robots.txt. Jangan dipakai untuk scraping massal.
- Jangan kirim kredensial atau informasi sensitif lewat URL mirror.
