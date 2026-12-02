# PANDUAN SAJA — tidak jalan di VM ini, butuh RAM min. 2 GB (praktis 8 GB) + Python

# Docling — Baca Dokumen Lengkap (PDF/DOCX/PPTX)

## Apa itu
Docling mengubah PDF, DOCX, PPTX, HTML, dan format dokumen lain jadi representasi terstruktur (Markdown/JSON) — lengkap dengan tabel, layout, dan hierarki heading. Cocok buat RAG, arsip dokumen, dan ekstraksi data dari laporan.

- **Repo resmi:** https://github.com/docling-project/docling
- **Catatan repo:** repo lama `DS4SD/docling` sudah pindah ke `docling-project/docling` — pakai URL yang baru ini.
- **Jalur:** library Python + CLI (`docling`); ada juga MCP server komunitas (`docling-mcp`) kalau mau dipakai dari agen.
- **Lisensi:** MIT — bersih, bebas dipakai termasuk komersial.

## Butuh apa
- Python 3.10+, pip.
- **RAM min. 2 GB, praktis 8 GB** — model layout/table butuh memori besar. Jangan coba di VM ini (RAM available ~900 MB).
- Tidak butuh GPU (CPU cukup, lebih lambat). Tidak butuh API key/akun.

## Cara pakai (laptop)

```bash
pip install docling

# Konversi satu file
docling dokumen.pdf --to md --output hasil/

# Via Python
from docling.document_converter import DocumentConverter
converter = DocumentConverter()
doc = converter.convert("dokumen.pdf").document
print(doc.export_to_markdown())
```

Opsi model: Docling bisa pakai model OCR/layout lokal; untuk PDF yang sudah punya teks (bukan hasil scan), prosesnya cepat tanpa OCR.

## SOP keamanan
- Tes di folder kosong dulu, dengan dokumen dummy, sebelum dipakai di dokumen asli.
- Jangan taruh secret/key/token/password di dokumen yang dikonversi atau di script.
- Jangan expose service Docling ke internet — jalankan lokal saja.
- Matikan telemetri: Docling tidak mengirim telemetri by-default.
- Jangan auto-approve tool tulis/eksekusi untuk pipeline yang memproses dokumen otomatis — periksa dulu isi dokumennya.

## Perbandingan singkat
Untuk kebanyakan kasus, Docling (MIT bersih) lebih aman daripada MinerU yang lisensinya bersyarat + telemetri on by-default.
