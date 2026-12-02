# Openverse API — SFX / Ambience / Musik Gratis Berlisensi Terbuka

> Verdict: **tinggi — adopsi segera**, dengan SOP lisensi di bawah.
> Ini mengisi celah HyperFrames/Remotion yang tidak menyediakan audio:
> SFX transisi + ambience + musik latar pendek untuk Shorts dan video
> YouTube, lalu di-mux dengan VO via FFmpeg.

## Apa itu

Openverse (WordPress) adalah mesin pencari media berlisensi terbuka.
Sisi audio-nya mengindeks file dari **Freesound, Wikimedia Commons, dan
Jamendo**. Ini katalog + API pencarian — bukan library audio, bukan
generator SFX.

- **Endpoint:** https://api.openverse.org/v1/
- **Docs:** https://docs.openverse.org/
- **Lisensi API/katalog:** per file (lihat SOP lisensi di bawah).
- **Butuh GPU:** tidak. **Butuh API key / akun:** tidak untuk pemakaian
  anonim. Registrasi OAuth2 opsional untuk limit lebih tinggi.
- **Stack:** HTTP/JSON biasa — bisa dipanggil dengan curl, Python, atau
  fetch. Tanpa instalasi apa pun.

## ⚠️ KOREKSI KLAIM POST: "5.2M+ sound effects" MENYESATKAN

Angka total katalog audio memang ~5,24 juta — **tapi mayoritas BUKAN SFX**.
Data resmi dari endpoint `/v1/audio/stats/` (dicek 27 Nov 2026 via curl):

| Sumber | Jumlah file |
|---|---|
| Wikimedia Commons | 4.006.334 |
| Jamendo (musik) | 644.709 |
| Freesound (SFX) | 591.899 |
| **Total** | **5.242.942** |

Jadi ~76% katalog adalah rekaman/musik Wikimedia, dan SFX yang sesungguhnya
(mostly Freesound) hanya ~592 ribu. Jangan klaim "5,2 juta SFX" — klaim yang
benar: **~5,2 juta file audio berlisensi terbuka, ~592 ribu di antaranya
SFX dari Freesound**. Untuk SFX, selalu filter `source=freesound`.

## Cara pakai langkah-demi-langkah

### 1. Cari (tanpa key)

```bash
curl -s -H "Accept: application/json" \
  "https://api.openverse.org/v1/audio/?q=whoosh&license=cc0&source=freesound&page_size=5"
```

Parameter penting:

| Parameter | Fungsi |
|---|---|
| `q=` | kata kunci, mis. `whoosh`, `market ambience`, `rain` |
| `license=cc0` | hanya CC0 (tanpa kewajiban atribusi) |
| `license_type=commercial` | hanya yang boleh dipakai komersial |
| `license=by,by-sa` | CC BY / BY-SA (wajib atribusi, boleh komersial) |
| `source=freesound` | SFX — sumber paling kaya SFX |
| `source=jamendo` | musik |
| `page_size=` | maks 20 untuk anonim |
| `duration=` | filter durasi, mis. `<10000` (ms) |

> Selalu kirim header `Accept: application/json` — tanpa itu server
> mengembalikan halaman HTML browsable API, bukan JSON.

### 2. Pilih dari `results[]`

Setiap hasil membawa: `title`, `creator`, `license`, `license_url`,
`duration` (ms), `url` (file preview), `filetype`, `bit_rate`,
`foreign_landing_url`, string `attribution` siap pakai, dan `alt_files`
(file kualitas penuh, mis. WAV via Freesound).

### 3. Unduh + cek kualitas

```bash
curl -L -o sfx/whoosh.mp3 "<url dari results[].url>"
ffprobe -hide_banner sfx/whoosh.mp3        # cek durasi, bitrate, codec
ffmpeg -i sfx/whoosh.mp3 -af volumedetect -f null -  # cek peak/volume
```

- `url` adalah file **preview** (contoh terverifikasi: MP3 128 kbps).
  Untuk kualitas penuh, pakai `alt_files[]` (mis. WAV).
- **Dengarkan dulu.** Jangan asal ambil hasil pertama — kualitas tidak
  konsisten. Unduh 3–5 kandidat, ukur durasi/peak dengan FFmpeg, baru pilih.

### 4. Simpan salinan lokal + metadata

Jangan hotlink URL CDN/sumber — file bisa hilang, URL bisa berubah.
Simpan file + catat `foreign_landing_url`, lisensi, dan kreator di
`CREDITS.md` (lihat SOP di bawah).

## SOP LISENSI + CREDITS.md (WAJIB sebelum publish)

Lisensi berlaku **per file, bukan per API**. Satu file yang salah lisensi
bisa jadi masalah monetisasi/claim.

- **CC0** — bebas, tanpa atribusi. Paling aman untuk Shorts komersial.
- **CC BY / BY-SA** — boleh komersial, **wajib atribusi** (nama kreator +
  link lisensi). BY-SA: karya turunan harus berlisensi sama.
- **CC BY-NC / NC-SA** — **JANGAN dipakai** untuk video monetisasi
  (NC = non-komersial).
- **CC BY-ND** — **JANGAN dipakai** bila audio dipotong/diubah (ND =
  no derivatives).
- Filter aman default: `license=cc0` atau `license_type=commercial`.
  Bila ragu soal satu file, jangan pakai — cari alternatif CC0.

Template `CREDITS.md` (simpan di folder proyek, satu file per video):

```markdown
# Kredit Audio — <judul video>

| File lokal | Judul | Kreator | Sumber | Lisensi | Link |
|---|---|---|---|---|---|
| sfx/whoosh.mp3 | Deep Whoosh #1 | Kinoton | Freesound via Openverse | CC0 1.0 | https://freesound.org/people/Kinoton/sounds/351256 |

Atribusi (bila lisensi menuntut): "<judul>" oleh <kreator>, lisensi <lisensi>, via Openverse.
```

## Hasil tes (27 Nov 2026, VM ini, via curl)

```bash
GET /v1/audio/?q=whoosh&license=cc0&page_size=1
→ result_count: 240, hasil: "Deep Whoosh #1" oleh Kinoton,
  license: cc0, provider/source: freesound, duration: 3155 ms,
  filetype: mp3, bit_rate: 128000,
  url: https://cdn.freesound.org/previews/351/351256_2247456-hq.mp3
GET /v1/audio/stats/ → total 5.242.942 (lihat tabel koreksi di atas)
```

Endpoint aktif tanpa API key. ✅

## Batasan

- **Rate limit anonim ketat** (klaim sekunder, belum terverifikasi langsung
  di sesi ini): ~20 req/menit, 200 req/hari; `page_size` maks 20. Kena
  HTTP 429 → berhenti, tunggu, atau registrasi OAuth2
  (`POST /v1/auth_tokens/register/`) untuk limit lebih tinggi.
- Kualitas tidak konsisten; preview MP3 128 kbps — cek `alt_files` untuk WAV.
- Ketergantungan jaringan + sumber pihak ketiga.
- Bukan satu-satunya sumber musik yang butuh konsistensi gaya/brand —
  kurasi manual tetap perlu.

## SOP keamanan

- Tes di folder kosong dulu; jangan langsung unduh ke folder proyek produksi.
- Jangan tulis secret/key/token apa pun di file skill atau skrip
  (token OAuth2, bila ada, simpan di luar repo).
- Verifikasi lisensi tiap file sebelum publish — jangan percaya filter
  saja; baca `license` + `license_url` di hasil API.

## Kapan cocok / tidak cocok

**Cocok:**
- SFX transisi (whoosh/pop), ambience warung bakso, musik latar pendek
  untuk Shorts 9:16 — pola: search CC0 + `source=freesound` → unduh 3–5
  kandidat → ukur dengan FFmpeg → pilih → tulis atribusi.
- Music bed untuk video YouTube 16:9 55–70 detik (claude-animated-shorts).

**Tidak cocok:**
- SFX yang harus presisi di frame tertentu tanpa kurasi manual.
- Produksi komersial tanpa proses cek lisensi.
- Satu-satunya sumber musik bila butuh konsistensi gaya/brand yang ketat.

## Alur dengan tool lain

Openverse → unduh audio → librosa (beats.json, bila ada music bed) /
WhisperX (words.json, bila butuh caption) → FFmpeg mux VO+SFX+musik →
MP4 final.
