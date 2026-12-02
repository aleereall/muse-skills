# LeoMoon LightStudio — Sistem Lighting Studio untuk Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Setup lighting-nya tidak butuh GPU; render Cycles tetap lebih cepat dengan GPU (RTX 3050 user).**

## Apa itu

Sistem lighting studio untuk Blender: tambah/hapus lampu di sekitar objek, simpan sebagai **light profile**, ganti profil dengan satu klik, animasikan visibilitas profil, atur per lampu (tekstur, warna, intensitas, exposure, mask, desaturasi, grid), plus light linking & shadow linking native Blender, dan export lampu sebagai EXR HDRI.

- Repo resmi: https://github.com/leomoon-studios/leomoon-lightstudio
- Situs: https://leomoon.com/downloads/plugins/leomoon-lightstudio/
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2017-01-27, **~431 stars**, 54 forks, 230 commit, 5 release, tidak diarsipkan.
- Push terakhir: **12 Okt 2026** (via API GitHub).
- Versi: **3.2.1** (`blender_manifest.toml`, `blender_version_min = "5.1.0"`).

## Bukti Blender 5.x

- README resmi: *"Tested with **Blender 5.1.1**"* dan *"**Blender 5.1+ (extension format)**"*.
- Manifest mensyaratkan minimum 5.1.0 — add-on ini memang ditulis untuk era 5.x, bukan port dari 4.x.
- User di Blender 5.3.0: di atas versi yang dites (5.1.1) — **uji dulu di file kosong** sebelum dipakai di proyek, karena 5.3 belum disebut eksplisit.

## Lisensi — gratis, tapi jangan salah paham soal Blender Market

**GPL-3.0** (`SPDX:GPL-3.0-or-later` di manifest). README: *"LeoMoon LightStudio is 100% free and open-source. You can download and use it from here without any limitations."* Gratis, termasuk komersial.

Yang berbayar itu **Development Fund**: ada tombol beli di Blender Market — itu donasi sukarela untuk mendanai pengembangan, **bukan** paywall; download yang sama tersedia gratis di GitHub. Jangan beli karena mengira versi gratisnya dibatasi — tidak ada batasan.

## Kebutuhan

- Blender 5.1+ (user: 5.3.0 — cocok, lihat bukti di atas).
- Tidak butuh GPU untuk setup lighting. Render Cycles dengan mesh light lanjut tetap terbantu GPU.
- **Batasan EEVEE (dari README):** LightStudio mendukung EEVEE hanya dengan **"Basic light"** (area light Blender biasa). **Advanced mesh lights hanya untuk Cycles.**
- Tidak butuh akun/API key/secret apa pun. Izin files di manifest: import/export profil `.blend`, render EXR HDRI, buka folder tekstur.

## Cara install & pakai (di laptop)

**PENTING — jangan pakai tombol hijau "Code → Download ZIP".** Itu source code, bukan paket installable. README menekankan ini.

1. Buka halaman **Releases** repo → unduh `leomoon-lightstudio-X.Y.Z_blender-A.B.C.zip`.
2. Di Blender: **Edit → Preferences → Get Extensions** → klik panah dropdown ▼ di kanan atas (di samping pemilih Repositories) → **Install from Disk…** → pilih zip. Extension aktif otomatis dan muncul di bagian Installed.
3. Buka N-panel → tab **LightStudio**.

### Alur kerja singkat

1. Pilih objek/karakter → tambah lampu dari LightStudio Control Panel (manipulasi 2D dengan preview equirectangular yang diterjemahkan ke posisi 3D).
2. Atur per lampu: tekstur (15 HDR light texture realistis sudah termasuk), warna, intensitas, exposure, mask.
3. Simpan sebagai **light profile** (mis. "siang", "sunset", "horor") → ganti profil satu klik; Multi Profile Mode bisa menyalakan beberapa profil sekaligus dan menganimasikan visibilitasnya — berguna untuk perubahan mood antar scene Shorts.
4. Untuk karakter: pakai **Light Linking** per lampu (lampu hanya memengaruhi objek/collection tertentu) — mis. rim light hanya untuk karakter utama.
5. Export profil (`.lls`) untuk dipakai ulang antar proyek; export lampu sebagai EXR HDRI bila perlu.

## Kapan cocok / tidak cocok

**Cocok:**
- Lighting karakter & produk yang konsisten antar scene (profil tersimpan, bukan setting ulang tiap scene).
- Perubahan mood cepat (siang → sunset → malam) lewat ganti profil.
- Render Cycles dengan mesh light lanjutan.

**Tidak cocok:**
- EEVEE + advanced mesh light — tidak didukung; pakai Basic light atau pindah ke Cycles.
- Kalau hanya butuh satu lampu matahari + world HDRI — overkill; pakai lighting bawaan Blender.

## SOP keamanan

- Tes di file Blender kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- Unduh HANYA dari halaman Releases resmi — jangan dari link pihak ketiga.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
