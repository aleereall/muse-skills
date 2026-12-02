# PANDUAN SAJA — tidak jalan di VM ini, butuh Neo4j/FalkorDB + mesin yang lebih besar

# Graphiti — Knowledge Graph Temporal untuk Agen

- Pakai skill ini saat user minta memori agen yang paham waktu: siapa melakukan apa, kapan, dan bagaimana hubungannya berubah seiring waktu.
- Graphiti membangun knowledge graph temporal (entitas + relasi + waktu) dari percakapan dan dokumen, lalu menjawab query dengan konteks "kapan" — bukan sekadar "apa".

> ⚠️ **PILIH SATU DARI TIGA MEMORY/RAG: Graphiti ATAU LightRAG ATAU Cognee, jangan pasang ketiganya.** Ketiganya menyelesaikan masalah yang mirip (memori/RAG agen) dengan cara berbeda. Pilih yang paling cocok, satu saja.

## Repo resmi

- [getzep/graphiti](https://github.com/getzep/graphiti) — repo resmi, dokumentasi di sana.
- Jalur: library Python + server graph database (Neo4j atau FalkorDB). Bukan tool standalone.

## Kenapa panduan saja

- Butuh Neo4j atau FalkorDB sebagai database graph — keduanya berat, butuh Docker dan RAM besar, **tidak jalan di VM ini (~900 MB RAM)**.
- Butuh LLM + model embedding untuk mengekstrak entitas/relasi (API key OpenAI atau model lokal).
- Jalankan di laptop/VPS dengan RAM ≥ 4 GB, atau pakai Neo4j Aura (cloud) untuk database-nya.

## Cara pakai — di mesin yang lebih besar

```bash
# 1. Jalankan Neo4j (contoh Docker di laptop)
docker run -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password_kuat \
  neo4j:latest

# 2. Install Graphiti
pip install graphiti-core

# 3. Kode minimal (cek dokumentasi terbaru untuk API persisnya)
from graphiti_core import Graphiti
graphiti = Graphiti("bolt://localhost:7687", "neo4j", "password_kuat")
await graphiti.add_episode(name="chat-1", episode_body="...", source_description="chat")
hasil = await graphiti.search("apa yang dibahas kemarin?")
```

- FalkorDB bisa jadi alternatif Neo4j yang lebih ringan — cek dokumentasi Graphiti untuk konfigurasi yang didukung saat install.

## Butuh apa

- Neo4j atau FalkorDB (lokal Docker atau cloud).
- LLM + embedding: API key OpenAI (atau provider lain yang didukung) atau model lokal.
- Tidak butuh GPU untuk Graphiti sendiri; model lokal yang butuh GPU.

## Lisensi + batas komersial

- Graphiti: lisensi Apache-2.0 — bebas dipakai komersial.
- Neo4j: Community Edition GPLv3 (perhatikan batas komersial), Enterprise berbayar. FalkorDB: cek lisensi rilis yang dipakai. Cek lisensi database sebelum produksi.

## SOP keamanan

- Jangan expose Neo4j (port 7474/7687) ke internet tanpa auth dan firewall.
- Simpan password database dan API key LLM di environment variable, jangan tulis di file/chat/repo.
- Tes dulu dengan data contoh di database kosong, jangan langsung indexing percakapan/data produksi yang sensitif.
- Ingat: graph menyimpan fakta dari percakapan — data sensitif yang masuk graph akan tersimpan dan bisa muncul di jawaban. Jangan masukkan secret, password, atau PII tanpa alasan jelas.
- Matikan telemetri bila ada opsi di stack yang dipakai.

## Skill terkait

- `lightrag` / `cognee` (PANDUAN SAJA) — dua alternatif memory/RAG; pilih satu dari tiga.
- `qdrant` — vector store yang bisa dipakai bareng Graphiti untuk pencarian hybrid.
- `duckdb` — analisis data lokal sebelum masuk graph.
