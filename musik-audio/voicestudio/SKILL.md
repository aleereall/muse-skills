# VoiceStudio — Studio Suara Lokal (TTS, Clone Suara, Dubbing, Transkripsi)

> Aplikasi desktop dan server, bukan library kecil. Tidak jalan di VM ini. Pasang di laptop atau PC, atau di Docker di mesin sendiri.

## Apa itu

VoiceStudio adalah aplikasi open-source yang jalan di perangkat sendiri untuk text-to-speech, voice cloning, voice design, dubbing video, transkripsi, dan pembuatan audiobook, dengan klaim 646 bahasa. Ia juga menyediakan server MCP, sehingga agen seperti Claude Code atau Cursor bisa meminta audio langsung.

- Repo: https://github.com/debpalash/VoiceStudio
- Situs dan unduhan: https://voicestudio.sh dan halaman rilis di GitHub
- Dokumentasi MCP: `docs/mcp.md` di repo
- Lisensi kode: AGPL-3.0. Bobot model punya lisensi sendiri.

Angka 123 ribu bintang dan 646 bahasa diambil dari halaman GitHub dan README pada 5 Des 2026. Belum saya verifikasi lebih lanjut.

## Lisensi dan izin model (baca dulu)

- Kode aplikasi AGPL-3.0, termasuk pemakaian komersial sesuai syarat AGPL.
- Model default (OmniVoice) memakai CC-BY-NC, yaitu non-komersial. Untuk pekerjaan klien, cek lisensi tiap model di Model Manager sebelum dipakai.
- Versi Pro dan Cloud adalah layanan terpisah. Keduanya tidak wajib untuk pemakaian lokal.

## Kebutuhan

- Windows 10/11 x64, macOS 13.3+ (Apple Silicon), Linux x64, atau Docker. Ada juga build Android dan iOS (preview).
- GPU NVIDIA, AMD (ROCm terbatas), atau Apple Silicon mempercepat. Tanpa GPU tetap bisa, tapi lebih lambat.
- Unduhan model pertama bisa sekitar 2,3 GB. Aplikasi meminta izin sebelum mengunduh.
- Tidak butuh API key untuk pemakaian lokal.

## Cara pasang

- Desktop: unduh dari halaman rilis, atau `brew install --cask debpalash/tap/voicestudio` di macOS.
- Linux: `curl -fsSL https://voicestudio.sh/install | sh`.
- Docker, CPU saja: jalankan image `ghcr.io/debpalash/voicestudio:stable` dengan port 3900 hanya di localhost, dan set `OMNIVOICE_API_KEY`.
- Dari sumber: `git clone` lalu `bun run dev`.

## Menghubungkan agen (MCP)

Server MCP ada di `http://localhost:3900/mcp/`. Ada juga shim stdio (`backend.mcp_shim`) untuk klien yang hanya mendukung stdio.

Tool utama:

- `generate_speech`: teks menjadi WAV (atau Ogg/Opus, perlu ffmpeg).
- `clone_voice`: audio referensi menjadi profil suara baru.
- `design_voice` dan `describe_voice`: suara dari deskripsi kata-kata.
- `transcribe`: audio menjadi teks.
- `list_voices`, `list_languages`, `check_health`.

Jika file ingin dibaca agen, set `OMNIVOICE_MCP_OUTPUT_MODE=files` dan `OMNIVOICE_MCP_BASE_PATH`. Path hanya boleh di dalam direktori itu.

Binding per agen: `PUT /api/mcp/bindings` menetapkan profil suara untuk client id tertentu, misalnya `claude-code`.

## Alur kerja

1. Pasang aplikasi, lalu tunggu model default selesai diunduh.
2. Untuk narasi biasa, pakai suara bawaan atau `design_voice`. Tidak perlu rekaman.
3. Untuk clone, pakai rekaman bersih yang dimiliki atau yang sudah mendapat izin dari pemiliknya.
4. Kirim teks lewat `generate_speech`. Gunakan `[pause 800ms]` untuk jeda.
5. Cek hasilnya dengan mendengarkan. Untuk dubbing, periksa juga timing terhadap video asli.

## Batasan

- Belum diuji di VM ini. Klaim soal kecepatan dan kualitas di README dibuat penulisnya.
- Bahasa Indonesia belum saya verifikasi di dokumentasi. Dengarkan sendiri sebelum dipakai untuk konten publik.
- Tidak cocok untuk jalan tanpa GPU dan dengan RAM kecil.
- Kualitas suara dan transkripsi bergantung pada mesin dan model yang dipakai.

## Kapan cocok / tidak cocok

Cocok: narasi atau VO untuk video yang butuh suara lokal tanpa langganan; dubbing dengan timing; transkripsi yang tetap di perangkat; agen yang perlu bersuara.

Tidak cocok: pekerjaan klien komersial dengan model non-komersial tanpa mengganti model; tanpa GPU dan RAM kecil; kebutuhan bahasa yang belum diuji.

Dibandingkan skill kokoro: kokoro ringan dan CPU, tetapi hanya Inggris. VoiceStudio lebih lengkap dan butuh mesin yang lebih kuat.

## SOP keamanan dan etika

- Clone suara hanya dengan izin tertulis dari pemilik suara. Repo ini sendiri melarang clone tanpa izin dan penipuan.
- Simpan API key di environment, bukan di file skill. Jangan tulis `OMNIVOICE_API_KEY` ke proyek.
- Jangan membuka `/mcp` ke internet terbuka. Gunakan jaringan lokal atau tunnel terenkripsi.
- Ikuti syarat setiap model, dan beri kredit bila lisensinya meminta.
