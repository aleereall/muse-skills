# rea-video — Bedah Video Referensi Shot-by-Shot, Lalu Tiru Caranya

> **Jalan di VM ini untuk analisis offline** (ffmpeg + Python, tanpa model vision). Butuh kunci API model vision (Gemini/Doubao) hanya kalau mau penilaian live/AI/3D yang lebih akurat dan prompt rekayasa balik per shot. Render/remake code-based tetap lewat Remotion/HyperFrames.

## Apa itu

Skill + CLI agen yang membalik-rekayasa (reverse-engineer) video apa pun — live-action, AI, 3D/animasi, kinetic type, screen recording, campuran — shot demi shot, lalu menulis hasilnya dalam format terbuka **VIDEO.md** plus laporan HTML/PDF yang enak dibaca manusia. Untuk tiap shot ia menjawab: ini direkam, dibuat AI, atau dibuat dari kode — dan bagaimana cara membuatnya ulang.

- Repo resmi: https://github.com/JuneYaooo/rea-video
- Format output: https://videomd.github.io (VIDEO.md)
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-10-29, ~15.281 stars, 2.212 forks, 236 commit, update terakhir 2026-11-21. Sangat aktif.

## Lisensi

**Apache-2.0.** Gratis untuk komersial. (Terverifikasi dari halaman repo GitHub, 2026-12-01.)

## Kebutuhan

- ffmpeg + Python 3.10+.
- Tanpa model vision pun jalan: bukti offline (frame cadence, noise sensor, tag AIGC di metadata, BPM, dsb.) saja sudah 98–99% akurat di file asli menurut `eval/RESULTS.md` repo. Video unduhan platform yang sudah dikompresi ulang butuh cek visual agen untuk kembali di atas 99%.
- Opsional: endpoint + key model vision (Gemini atau Doubao) untuk penilaian yang lebih akurat + reverse-engineered prompt per shot.
- Tidak butuh GPU.

## Cara install & pakai

```bash
# Lewat agen (Claude Code / Codex):
# "Install https://github.com/JuneYaooo/rea-video, then break down this video: /path/to/video.mp4"

# Sebagai plugin:
claude plugin marketplace add JuneYaooo/rea-video
claude plugin install rea-video@rea-video
```

Alur kerja (dari README resmi):

1. **Split:** potong video jadi shot, pisah audio jadi voice/music/SFX.
2. **Gather evidence:** ukur (frame cadence, noise sensor, apakah gambar bergerak sebagai satu bidang datar, tag AIGC), lihat (tangan, teks, fisika), dengar (BPM, kunci, nyanyi vs bicara).
3. **Decide:** bukti keras (tag AIGC, frame cadence) mengalahkan "kelihatannya". Konflik ditandai untuk dicek visual oleh agen.
4. **Plan the remake:** kelompokkan shot sesuai kemampuan model target (durasi klip maks, dukungan multi-shot, jumlah reference image).

Yang dibedah tiap video (selain cara pembuatan visual):

- Caption/teks bergaya: awal-akhir tiap baris (ekspor SRT/ASS), warna, outline, cara masuknya.
- Stiker, emoji, picture-in-picture: posisi + durasi.
- Editing: letak cut, kecepatan, apakah jatuh di beat.
- Audio: voice manusia/AI, musik AI/perpustakaan + BPM, letak tiap SFX.
- Material yang harus disuplai sendiri: screen recording, screenshot, foto produk.

## Kapan cocok / tidak cocok

**Cocok:**
- Belajar dari video referensi yang gerakannya bagus (mis. Shorts capybluh / kreator lain): bedah shot-nya — framing, camera move, durasi shot, ritme cut, kapan SFX jatuh — lalu tiru polanya dengan kode/Blender, bukan menjiplak asetnya.
- Menutup celah **directing/storyboard lemah** dan **motion kaku**: angka-angka referensi (durasi shot, easing, cut on beat) jadi target terukur, bukan tebakan.
- Audit video sendiri: kenapa satu video terasa "lemah" dibanding referensi — bandingkan breakdown keduanya.

**Tidak cocok:**
- Bukan renderer dan bukan editor: ia tidak membuat MP4. Output-nya rencana + analisis.
- Remake plan default-nya memakai MiniMax H3 (model video berbayar) — untuk jalur code-based, minta remake plan versi Remotion/HyperFrames/Blender, dan abaikan rencana generasi video model.
- Video yang direkam ulang dari platform (TikTok/Douyin) kehilangan bukti noise — hasilnya butuh review visual agen.

## SOP keamanan

- Bedah video referensi untuk **belajar tekniknya** (timing, framing, ritme, struktur). Jangan salin aset orang: font, gambar, musik, dan footage referensi tetap milik pemiliknya; pakai aset sendiri/CC0.
- Jangan jalankan `rea-video` pada video yang berisi data pribadi orang lain tanpa izin.
- Tidak ada secret yang terlibat kecuali key model vision opsional — **jangan tulis key apa pun di file proyek**; key hanya lewat environment/konfigurasi agen.
