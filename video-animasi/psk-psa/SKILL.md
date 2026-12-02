# PSK/PSA — Import & Export Unreal PSK/PSA di Blender

> **PANDUAN SAJA — tidak jalan di VM ini. Butuh Blender di laptop/PC user (Blender tidak terinstall di VM ini, tanpa GPU, RAM ~600 MB). Add-on-nya sendiri tidak butuh GPU.**

## Apa itu

Extension Blender untuk **import & export file PSK dan PSA** — format mesh dan animasi dari Unreal Engine. Dipakai untuk mengambil mesh + animasi karakter dari game berbasis Unreal ke Blender (dan sebaliknya, export kembali). Mendukung PSKX (varian non-standar: vertex normal, UV channel ekstra, vertex color, shape key — import saja) dan data animasi non-standar (scale key — import saja).

- Repo resmi: https://github.com/DarklightGames/io_scene_psk_psa
- Status repo (diverifikasi langsung dari halaman GitHub, 2026-12-01): publik, dibuat 2019-11-29, **~654 stars**, 52 forks, 535 commit, 28 release, tidak diarsipkan.
- Push terakhir: **12 Nov 2026** (via API GitHub).
- Versi: **9.1.3** (`pyproject.toml`).

## Bukti Blender 5.3.0 — paling kuat di batch ini

`pyproject.toml` resmi mencantumkan grup dependensi per versi Blender yang didukung — termasuk **`blender-5-3`** (`bpy==5.3.*`, Python 3.13), dan grup default untuk development adalah `blender-5-3`. Didukung: **5.0, 5.1, 5.2, 5.3**. User di Blender 5.3.0 — cocok persis.

## Lisensi

**GPL-3.0-or-later** (`pyproject.toml` + `COPYING`). Gratis, termasuk komersial. Catatan GPL seperti biasa: add-on-nya GPL, tapi hasil karyamu tetap milikmu. **Peringatan terpisah dan lebih penting: file PSK/PSA yang diimport adalah aset game orang lain** — lisensi add-on tidak sama dengan lisensi asetnya. Jangan pakai aset game hasil rip untuk video monetisasi tanpa memeriksa haknya (lihat SOP di bawah).

## Kebutuhan

- Blender 4.2+ lewat Blender Extensions (user: 5.3.0 — cocok, lihat bukti di atas). Versi Blender 4.1 ke bawah: pakai versi add-on lama dari tabel Legacy Compatibility di README (7.0.0 untuk 4.1, 6.2.1 untuk 4.0, dst.) — tidak relevan buat user.
- Tidak butuh GPU. Tidak butuh akun/API key/secret apa pun.
- Dependensi: `numpy` + `psk-psa-py==0.0.4` (dibundel/diurus extension).

## Cara install & pakai (di laptop)

1. Blender 4.2+: unduh versi terbaru dari **Blender Extensions** (extensions.blender.org) — cara yang disarankan README.
2. Aktifkan extension, lalu:
   - **Import mesh:** File → Import → Unreal PSK (.psk/.pskx) → pilih file.
   - **Import animasi:** pilih armature dulu → File → Import → Unreal PSA (.psa) → pilih sequence yang mau diimport → Import.
   - **Export mesh:** pilih mesh → File → Export → Unreal PSK (.psk).
   - **Export animasi:** pilih armature → File → Export → Unreal PSA (.psa).
3. **Disarankan pakai workflow Collection Exporters** (bawaan Blender) untuk export yang reliabel dan bisa diulang — README menekankan ini.

### Fitur penting

- Bone collection bisa di-exclude dari export (berguna untuk menyingkirkan IK controller dsb.).
- Export PSA langsung dari action, atau dari timeline marker / pose marker / NLA strip.
- Kompresi sequence export via resampling ratio atau frame quota.
- Metadata sequence PSA (mis. frame rate) dipertahankan saat import dan bisa dipakai lagi saat export.

### Jebakan umum (dari FAQ resmi)

- **Animasi hasil import tidak kelihatan:** importer hanya membuat Action, tidak otomatis memasangnya ke armature. Pasang manual lewat Action Editor / NLA Editor.
- **Model import terlalu besar/kecil:** format PSK tidak punya sistem unit — tiap game punya konvensi sendiri. Perbaiki dengan mengubah unit/scale scene Blender (non-destruktif, disarankan) atau nilai Scale di dialog import.
- **Normal mesh tidak akurat dari UE Viewer:** UE Viewer tidak merekonstruksi smoothing group — jangan pakai PSK dari UE Viewer kalau normal itu penting.
- **Shading export:** PSK tidak mendukung vertex normal — pakai smoothing group; Custom Split Normals diabaikan saat export; atur shading lewat sharp edge + Edge Split.

## Kapan cocok / tidak cocok

**Cocok:**
- Mengambil mesh/animasi karakter game Unreal sebagai referensi studi, retarget, atau kitbash di Blender.
- Export karakter/animasi Blender kembali ke pipeline Unreal.

**Tidak cocok:**
- Aset game hasil rip untuk video monetisasi tanpa izin — risiko hak cipta; baca SOP di bawah.
- Kalau sumbernya bukan Unreal/PSK/PSA — format ini spesifik; untuk FBX/glTF pakai importer bawaan Blender.

## SOP keamanan & hak cipta

- Tes di file Blender kosong dulu; jangan langsung tempel ke proyek video yang sedang jalan.
- **Aset game ≠ aset bebas.** File PSK/PSA dari game komersial adalah milik pemegang hak game itu. Boleh untuk belajar/referensi pribadi; **jangan publish/monetisasi video yang memakai mesh/animasi rip tanpa izin**, dan jangan redistribusikan file-nya.
- Untuk proyek Shorts publik, tetap pakai karakter buatan sendiri (rig manual / `roblox-animation`) — PSK/PSA hanya untuk studi & referensi.
- Tidak ada secret, API key, atau token yang terlibat — **jangan tulis secret/key/token apa pun di file proyek**.
