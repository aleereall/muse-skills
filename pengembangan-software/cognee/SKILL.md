# PANDUAN SAJA — tidak jalan di VM ini, butuh mesin yang lebih besar + LLM

# Cognee — Memori Jangka Panjang untuk Agen AI

- Pakai skill ini saat user minta agen yang ingat: Cognee membangun memori jangka panjang (knowledge graph + vector) dari data dan percakapan, supaya agen bisa mengingat konteks lama.
- Cognee adalah platform memori untuk agen AI: ingest data (dokumen, chat, audio, dll.), bangun graph, lalu agen query memori itu saat bekerja.

> ⚠️ **PILIH SATU DARI TIGA MEMORY/RAG: Graphiti ATAU LightRAG ATAU Cognee, jangan pasang ketiganya.** Pilih yang paling cocok, satu saja.

## ⚠️ Cek dulu integrasi di hermes-agent

- Sebelum install Cognee terpisah, **cek dulu skill `hermes-agent`**: riset awal mencatat kemungkinan Cognee sudah terintegrasi di Hermes.
- Pengecekan 27 Nov 2026: tidak ditemukan penyebutan Cognee di file skill `hermes-agent` (grep `cognee` kosong). Artinya belum ada integrasi yang terdokumentasi di sana — tapi cek ulang langsung ke dokumentasi Hermes terbaru sebelum install terpisah, karena Hermes bisa berubah.
- Kalau ternyata Hermes sudah menyediakan memori Cognee, pakai itu saja — jangan install dua kali.

## Repo resmi

- [topoteretes/cognee](https://github.com/topoteretes/cognee) — repo resmi, dokumentasi di sana.
- Jalur: library/server Python + database graph/vector di belakangnya. Bukan tool standalone.

## Kenapa panduan saja

- Full install berat (dependensi banyak, butuh database + LLM + embedding, indexing makan RAM) — **tidak jalan di VM ini (~900 MB RAM)**.
- Butuh LLM + model embedding (API key OpenAI atau provider lain yang didukung).
- Jalankan di laptop/VPS dengan RAM ≥ 4 GB, atau pakai layanan managed yang didukung Cognee.

## Cara pakai — di mesin yang lebih besar

```bash
# 1. Install (cek README terbaru untuk perintah persisnya)
pip install cognee

# 2. Set environment
export OPENAI_API_KEY=...
# (atau kunci provider LLM/embedding lain yang dipakai)

# 3. Ikuti quickstart di repo: tambah data (add), lalu cari (search)
#    API berubah antar versi — baca README versi yang diinstall
```

- Mulai dari sedikit data dulu untuk mengukur RAM dan biaya API sebelum indexing besar-besaran.

## Butuh apa

- LLM + embedding: API key provider (OpenAI atau yang didukung) atau model lokal.
- Database pendukung sesuai konfigurasi Cognee (cek dokumentasi versi yang dipakai).
- Tidak butuh GPU untuk Cognee sendiri; model lokal yang butuh GPU.

## Lisensi + batas komersial

- Cognee: lisensi Apache-2.0 — bebas dipakai komersial.
- Perhatikan lisensi dan tarif provider LLM/embedding dan database yang dipakai.

## SOP keamanan

- Simpan API key dan kredensial database di environment variable, jangan tulis di file/chat/repo.
- Tes dulu dengan data contoh di environment kosong, jangan langsung indexing data produksi/rahasia.
- Jangan masukkan secret, password, atau PII ke memori — isi memori bisa muncul di jawaban agen.
- Jangan expose server/API Cognee ke internet tanpa auth dan HTTPS.
- Matikan telemetri bila ada opsi di konfigurasi.

## Skill terkait

- `graphiti` / `lightrag` (PANDUAN SAJA) — dua alternatif memory/RAG; pilih satu dari tiga.
- `hermes-agent` — cek dulu integrasi Cognee di sini sebelum install terpisah.
- `qdrant` — vector store yang bisa dipakai sebagai backend Cognee.
