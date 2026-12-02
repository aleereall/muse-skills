# PANDUAN SAJA — tidak jalan di VM ini, butuh mesin yang lebih besar + LLM

# LightRAG — RAG Dokumen + Knowledge Graph

- Pakai skill ini saat user minta tanya-jawab di atas banyak dokumen: LightRAG membaca dokumen, membangun knowledge graph, lalu menjawab dengan konteks gabungan graph + vector.
- LightRAG menggabungkan RAG berbasis graph (entitas/relasi) dan vector (embedding) — kuat untuk pertanyaan yang butuh menghubungkan banyak dokumen.

> ⚠️ **PILIH SATU DARI TIGA MEMORY/RAG: Graphiti ATAU LightRAG ATAU Cognee, jangan pasang ketiganya.** Pilih yang paling cocok, satu saja.

## Repo resmi

- [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) — repo resmi, dokumentasi di sana.
- Jalur: library Python + server API + WebUI (opsional). Bukan tool standalone.

## Kenapa panduan saja

- Full install + WebUI berat (banyak dependensi, indexing dokumen besar makan RAM dan waktu) — **tidak jalan di VM ini (~900 MB RAM)**.
- Butuh LLM + model embedding (API key OpenAI atau model lokal).
- Jalankan di laptop/VPS dengan RAM ≥ 4 GB (lebih besar lebih baik untuk banyak dokumen).

## ⚠️ Peringatan keamanan server — WAJIB dibaca

- Server API LightRAG secara default **bind `0.0.0.0` (semua interface) dan auth MATI**. Artinya siapa pun di jaringan bisa mengakses API dan dokumen lo.
- Sebelum menjalankan server, wajib salah satu:
  - Set `HOST=127.0.0.1` (hanya localhost), atau
  - Set `LIGHTRAG_API_KEY=...` (kunci rahasia yang kuat) dan pakai HTTPS/reverse proxy.
- Jangan pernah menjalankan server LightRAG di VPS dengan default `0.0.0.0` + tanpa API key.

## Cara pakai — di mesin yang lebih besar

```bash
# 1. Install (cek README terbaru untuk perintah persisnya)
pip install lightrag-hku

# 2. Set environment (contoh OpenAI)
export OPENAI_API_KEY=...
export HOST=127.0.0.1
export LIGHTRAG_API_KEY=kunci_rahasia_kuat

# 3. Index dokumen lalu query — ikuti contoh quickstart di repo
#    (API berubah antar versi; baca README versi yang diinstall)
```

- WebUI hanya untuk percobaan lokal; jangan expose WebUI ke publik.
- Mulai dari sedikit dokumen dulu (puluhan, bukan ribuan) untuk mengukur RAM dan biaya API.

## Butuh apa

- LLM + embedding: API key OpenAI (atau provider lain yang didukung) atau model lokal.
- Tidak butuh GPU untuk LightRAG sendiri; model embedding/LLM lokal yang butuh GPU.
- Internet untuk API LLM, kecuali pakai model lokal sepenuhnya.

## Lisensi + batas komersial

- LightRAG: lisensi MIT — bebas dipakai komersial.
- Perhatikan lisensi dan tarif provider LLM/embedding yang dipakai.

## SOP keamanan

- **Wajib `HOST=127.0.0.1` atau `LIGHTRAG_API_KEY`** sebelum server dinyalakan — jangan jalankan default.
- Simpan API key di environment variable, jangan tulis di file/chat/repo.
- Tes dulu dengan dokumen contoh di folder kosong, jangan langsung indexing dokumen produksi/rahasia.
- Jangan indexing dokumen berisi secret, password, atau PII — isi dokumen bisa muncul di jawaban RAG.
- Matikan telemetri bila ada opsi di konfigurasi.

## Skill terkait

- `graphiti` / `cognee` (PANDUAN SAJA) — dua alternatif memory/RAG; pilih satu dari tiga.
- `qdrant` — vector store alternatif/pendamping.
- `duckdb` — olah data tabular sebelum masuk RAG.
