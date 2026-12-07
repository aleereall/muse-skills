# Koleksi Skill Muse

Kumpulan **232 skill custom** untuk Muse (Meta AI agent) — workflow, panduan, dan playbook yang dikumpulkan dari riset GitHub, X, dan sumber lain, lalu dibedah kritis sebelum dipasang.

Skill bawaan Muse (57 skill) **tidak** termasuk di repo ini — yang ada di sini hanya skill custom.

## Kategori

| Kategori | Jumlah |
|---|---|
| [Video & Animasi](video-animasi/) | 97 |
| [Desain Grafis](desain-grafis/) | 19 |
| [Pengembangan Software](pengembangan-software/) | 49 |
| [Produktivitas](produktivitas/) | 28 |
| [Bisnis & Pemasaran](bisnis-pemasaran/) | 11 |
| [Musik & Audio](musik-audio/) | 8 |
| [Game Dev](game-dev/) | 5 |
| [Keamanan](keamanan/) | 5 |
| [Penulisan & Konten](penulisan-konten/) | 5 |
| [Lainnya](lainnya/) | 5 |
| **Total** | **232** |

## Cara pakai

1. Pilih skill yang mau dipakai, salin foldernya ke `~/workspace/custom-skills/` di mesin Muse kamu.
2. Pastikan file `skill.yaml` di dalam folder skill itu punya `include_in_prompt: false` (semua skill di repo ini sudah begitu).
3. Baca `SKILL.md` di folder skill untuk cara pakai, batasan, dan sumber aslinya.

## Catatan

- Tiap `SKILL.md` mencantumkan sumber aslinya (repo GitHub / postingan / dokumentasi). Tool pihak ketiga tetap mengikuti lisensinya masing-masing — repo ini hanya berisi panduan pemakaian yang ditulis ulang.
- Beberapa skill adalah panduan saja (butuh GPU / laptop / akun berbayar untuk jalan) — keterangannya ada di `SKILL.md` masing-masing.
- Jangan taruh secret (API key, token, private key) di dalam file skill.
