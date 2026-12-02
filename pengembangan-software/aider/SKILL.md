# Aider — Pair Programming di Terminal

- Pakai skill ini saat user minta bantuan coding lewat CLI: edit file bareng AI, commit ke git, atau refactor kode dari terminal.
- Aider adalah CLI pair programming: lo kasih perintah, dia edit file langsung di repo, dan semua perubahan tercatat sebagai commit git yang bisa lo review.

## Repo resmi

- [Aider-AI/aider](https://github.com/Aider-AI/aider) — repo resmi, baca README dan dokumentasi di sana sebelum install.
- Jalur: CLI (Python, `pip install aider-chat`). Bukan MCP server, bukan skill Claude Code — dia jalan sendiri di terminal.

## Install

```bash
python3 -m pip install aider-chat
aider --version
```

- Butuh Python 3.9+ dan git. Ringan, jalan di VM ini (sudah dites, lihat "Hasil tes" di bawah).
- API key LLM wajib: Aider bukan model, dia hanya client. Siapkan salah satu:
  - `export OPENAI_API_KEY=...` (default, GPT-4o dan kawan-kawan)
  - Atau model lain: `aider --model anthropic/claude-sonnet-4-...` dengan `ANTHROPIC_API_KEY`, atau model lokal via Ollama (`--model ollama/...`).
- Tanpa API key, Aider tidak bisa jalan. Biaya = tarif API model yang dipakai, per token.

## Pakai

```bash
cd /path/ke/repo
aider                      # mulai sesi, pilih model
aider file1.py file2.py    # mulai dengan file tertentu
```

- Di dalam sesi: ketik perintah dalam Bahasa Indonesia/Inggris, misal `tambahkan fungsi validasi email di auth.py`.
- Perintah penting di sesi: `/add <file>` (tambah file ke chat), `/drop <file>`, `/diff` (lihat diff), `/undo`, `/commit`, `/exit`.
- Aider otomatis commit tiap perubahan (pesan commit dibuat AI). Matikan kalau mau review dulu: `aider --no-auto-commits`, lalu commit manual dengan `git commit`.
- `--dry-run` untuk lihat rencana tanpa mengubah file.

## Butuh apa

- Akun + API key provider LLM (OpenAI/Anthropic/dll.) atau Ollama lokal. Tanpa itu tidak jalan.
- Tidak butuh GPU. Tidak butuh akun Aider — tidak ada akun Aider.
- Internet wajib (panggilan API LLM), kecuali pakai model lokal.

## Lisensi + batas komersial

- Lisensi Apache-2.0 — bebas dipakai komersial, boleh dimodifikasi, wajib sertakan notice lisensi.
- Perhatikan lisensi model LLM yang dipakai (tarif dan syarat provider masing-masing).

## SOP keamanan

- **Review diff sebelum commit.** Jalankan `/diff` atau `git diff` sebelum `git push`. Jangan push buta.
- Tes dulu di repo/branch kosong atau branch baru (`git checkout -b coba-aider`), jangan langsung di `main` proyek produksi.
- Jangan pernah paste secret, private key, token, atau password ke sesi Aider — prompt bisa tercatat di log dan histori chat.
- Jangan commit file `.env`, kunci, atau kredensial. Pastikan `.gitignore` benar sebelum mulai.
- Jangan jalankan Aider sebagai root dan jangan beri akses ke folder di luar repo yang sedang dikerjakan.
- Matikan telemetri bila ada: Aider mengumpulkan data penggunaan anonim; cek `--help` untuk opsi opt-out terbaru (`--analytics-disable` bila tersedia di versi yang dipakai).

## Hasil tes (VM ini, 27 Nov 2026)

- `pip install aider-chat` di venv terpisah berhasil (exit 0, sekitar 4 menit karena dependensi besar seperti litellm); `aider --version` → **aider 0.86.2**. Jalan normal, tanpa API key pun perintah `--version` bekerja.
- Catatan: install lambat tapi berhasil; pemakaian nyata tetap butuh API key LLM.

## Skill terkait

- `claude-code`, `codex`, `opencode`, `hermes-agent` — agen coding lain; Aider paling cocok untuk edit cepat di terminal dengan model API.
- `github-pr-workflow`, `github-code-review` — review dan PR setelah Aider selesai.
