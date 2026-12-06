# Concat — Editor Video Open-Source dengan Server MCP

> Aplikasi desktop dan Android (beta), bukan library. Tidak jalan di VM ini. Pasang di laptop, lalu hubungkan agen lewat MCP.

## Apa itu

Concat adalah editor video gratis yang berjalan lokal: multi-track, subtitle otomatis, pemisahan suara, teks-ke-suara dan voice cloning lokal, penghapusan latar, keyframe, efek, dan ekspor sampai 4K 60 fps dengan H.264, HEVC, atau AV1. Tidak ada watermark, akun, atau unggahan video.

Bagian yang relevan untuk agen: server MCP bawaan. Agen bisa membuat proyek, mengimpor media, memotong, menambah judul dan caption, mengatur keyframe, dan mengekspor.

- Repo: https://github.com/jub0t/Concat (AGPL-3.0-or-later, lisensi komersial tersedia terpisah)
- Situs: https://concatapp.com
- Dokumentasi MCP: `docs/MCP.md` di repo
- Angka bintang (sekitar 24.900) diambil dari GitHub pada 5 Des 2026.

## Pasang

- macOS, Windows, Linux, atau Android: unduh dari situs atau halaman rilis GitHub.
- Build dari sumber: butuh Rust 1.93 atau lebih baru, FFmpeg 7 atau lebih baru, cmake, dan compiler C++.

Model AI untuk caption, suara, dan cutout diunduh sekali dari Settings, lalu berjalan offline.

## Hubungkan agen (MCP)

Arahkan klien MCP ke binary Concat dengan argumen `--mcp`.

Claude Code di macOS:

```sh
claude mcp add concat -- /Applications/Concat.app/Contents/MacOS/concat --mcp
```

Lokasi binary: macOS `/Applications/Concat.app/Contents/MacOS/concat`; Windows `%LOCALAPPDATA%\Programs\Concat\concat.exe` atau `C:\Program Files\Concat\concat.exe`; Linux `/usr/bin/concat` (paket .deb, .rpm, atau Arch), atau file .AppImage itu sendiri.

Mode:

- `--mcp window`: Concat sedang terbuka dan Settings > Automation > Scripts and apps aktif. Agen lewat jendela itu, sehingga tidak menimpa proyek yang sedang Anda buka.
- `--mcp headless`: tanpa jendela. Proyek yang sedang dibuka di jendela akan ditolak.
- `--mcp auto` (default).

Agen hanya menulis file di folder home. Untuk folder lain di mode headless, set `CONCAT_MCP_ROOTS`.

## Tool utama

- Proyek: `project_list`, `project_create`, `project_open`, `project_save`, `project_close`.
- Membaca: `timeline_read`, `project_get`, `media_probe`, `media_import`.
- Menyunting: `clip_add`, `clip_trim`, `clips_split`, `clips_move`, `clip_transform`, `clip_speed`, `captions_add`, `title_add`, `keyframe_set`, `effect_layer_add`.
- Umum: `edit_apply` (perintah edit apa pun, bisa dibatch), `edit_undo`, `edit_redo`.
- Ekspor: `export_start`, `export_status`, `export_wait`, `export_cancel`.
- Melihat hasil: `preview_frame`, `project_cover`.

Perubahan tetap di memori sampai `project_save`. Waktu dalam detik. Posisi keyframe berupa pecahan 0 sampai 1 dari klip. Ukuran dan offset berupa pecahan dari bingkai.

## Batasan

- Beta. Upstream mengakui masih ada celah.
- Agen tidak mengedit proyek yang sedang terbuka di jendela. Mode live belum ada (issue #337 di repo).
- Dipakai dari laptop, bukan dari VM tanpa layar.
- Tidak ada API key yang dibutuhkan untuk penyuntingan. Model AI yang diunduh mengikuti lisensinya masing-masing.

## Kapan cocok / tidak cocok

Cocok: video pendek (Shorts, TikTok, Reels) yang disunting lokal, dengan agen yang memotong, memberi caption, dan mengekspor; pekerjaan yang tidak boleh diunggah ke layanan lain.

Tidak cocok: produksi video dari nol dengan AI generatif (pakai skill video lain di kategori ini); pekerjaan yang butuh kepastian stabil di versi produksi.

## SOP keamanan

- Pasang hanya dari situs resmi atau halaman rilis GitHub.
- Cek proyek dan folder ekspor sebelum agen menulis. Agen hanya menulis di folder home atau folder di `CONCAT_MCP_ROOTS`.
- Jangan tulis token atau kunci ke file proyek. `CONCAT_API_TOKEN` disimpan di environment klien MCP.
- Lisensi kode AGPL-3.0; pakai komersial tertutup perlu lisensi terpisah.
