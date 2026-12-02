# Qdrant — Vector Database untuk Pencarian Semantik

- Pakai skill ini saat user minta pencarian semantik / RAG: simpan embedding (vektor) lalu cari yang paling mirip — misalnya cari dokumen relevan untuk chatbot.
- Qdrant adalah vector database open source: simpan vektor + metadata (payload), query dengan kemiripan kosinus/dot-product, lengkap dengan filter.

## Repo resmi

- [qdrant/qdrant](https://github.com/qdrant/qdrant) — repo resmi (Rust), dokumentasi di [qdrant.tech/documentation](https://qdrant.tech/documentation).
- Jalur: server (binary atau Docker) + client (Python `qdrant-client`, JS, Rust, atau REST API). Bukan sekadar library — butuh server jalan.

## Install — di LAPTOP, bukan VM ini

VM ini RAM ~900 MB, jadi **jangan jalankan server Qdrant di sini**. Pakai laptop/PC user atau VPS dengan RAM ≥ 2 GB.

```bash
# Cara paling mudah: Docker di laptop
docker run -p 6333:6333 -p 6334:6334 \
  -v $(pwd)/qdrant_storage:/qdrant/storage \
  -e QDRANT__TELEMETRY_DISABLED=true \
  qdrant/qdrant

# Tanpa Docker: download binary dari rilis GitHub, lalu
./qdrant
```

- Dashboard web: `http://localhost:6333/dashboard` (hanya dari mesin yang sama).
- Client Python: `pip install qdrant-client`.

## Pakai — contoh cepat

```python
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

client = QdrantClient(url="http://localhost:6333", api_key="KUNCI_RAHASIA_LO")
client.create_collection("dokumen", vectors_config=VectorParams(size=384, distance=Distance.COSINE))
client.upsert("dokumen", points=[
    PointStruct(id=1, vector=[0.1, 0.2, ...], payload={"judul": "panduan A"}),
])
hasil = client.query_points("dokumen", query=[0.1, 0.2, ...], limit=5).points
```

- Vektor didapat dari model embedding (misal `sentence-transformers`, OpenAI embeddings) — Qdrant tidak membuat embedding sendiri.
- Koleksi kecil saja di mesin terbatas: ratusan ribu vektor dengan dimensi kecil (384) masih ringan; jutaan vektor butuh RAM/disk lebih besar.

## Butuh apa

- Server Qdrant (Docker/binary) di laptop/VPS — jangan di VM ini.
- Model embedding atau API key provider embedding untuk membuat vektor.
- Tidak butuh GPU untuk Qdrant sendiri; model embedding lokal yang butuh GPU.
- API key Qdrant: wajib diaktifkan kalau server bisa diakses dari jaringan (lihat bawah).

## Lisensi + batas komersial

- Lisensi Apache-2.0 — bebas dipakai komersial, boleh dimodifikasi.
- Qdrant Cloud (managed) berbayar di atas paket gratis — cek harga terbaru di situs resmi.

## SOP keamanan

- **Jangan expose Qdrant tanpa auth.** Secara default Qdrant tanpa API key menerima siapa saja. Selalu set API key (`QDRANT__SERVICE__API_KEY=...`) dan jangan bind ke `0.0.0.0` tanpa firewall.
- Jangan buka port 6333/6334 ke internet publik. Akses hanya via `localhost` atau VPN/Tailscale.
- Simpan API key di environment variable, jangan tulis di file, chat, atau repo.
- Matikan telemetri: set `QDRANT__TELEMETRY_DISABLED=true` sebelum menjalankan server.
- Tes dulu dengan koleksi kecil dan data contoh, jangan langsung indexing data produksi/sensitif.
- Jangan simpan teks rahasia (password, kunci, PII) mentah di payload tanpa alasan jelas.

## Skill terkait

- `duckdb` — analisis data lokal sebelum/sesudah embedding.
- `graphiti` / `lightrag` / `cognee` (PANDUAN SAJA) — pilih SATU sistem memory/RAG; Qdrant bisa jadi vector store di bawah salah satunya.
