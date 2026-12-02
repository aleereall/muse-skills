# Stickman Video Director — Video Animasi Stickman via AI Agent

> **PANDUAN SAJA — tidak jalan di VM ini, butuh budget Google Flow/API + langganan agent.**

## Apa itu

Stickman Video Director adalah workflow/agen untuk memproduksi video
animasi stickman (gaya viral Shorts/Reels) dengan bantuan AI —
dari ide/naskah sampai rangkaian adegan video.

- **Repo resmi:** https://github.com/kaomei/stickman-video-director
- **Jalur:** workflow agent + layanan Google (Flow/API). Bukan skill MCP
  murni — baca README repo untuk arsitektur pastinya.
- **Butuh GPU:** tidak (proses di cloud Google), tapi **butuh budget
  Google Flow/API + langganan agent** — ada biaya berjalan.
- **Butuh API key / akun:** ya — akun Google + kredensial Flow/API
  (dan langganan agent bila diminta repo).

## ⚠️ Koreksi klaim

README repo mencantumkan **16 style**, **bukan "20+"**. Jangan klaim
20+ style saat merekomendasikan tool ini.

## Install (di mesin sendiri — BUKAN VM ini)

1. Baca README repo sampai habis — catat prasyarat akun, langganan,
   dan perkiraan biaya.
2. Siapkan akun Google + aktifkan Flow/API sesuai petunjuk repo.
3. Clone repo dan ikuti langkah setup (kredensial, konfigurasi agent).
4. Jalankan dengan 1 proyek percobaan pendek dulu untuk mengukur
   biaya per video sebelum produksi massal.

## SOP keamanan

- **Jangan pernah paste API key / secret / token ke chat, file skill,
  atau repo.** Simpan di environment variable / secret manager.
- Tes di proyek kosong dengan budget kecil dulu; set limit/budget
  di akun Google supaya biaya tidak membengkak.
- Jangan expose kredensial di screenshot/log yang dibagikan.
- Matikan telemetri bila ada; patuhi ToS Google Flow/API dan lisensi
  repo, serta ToS platform tempat video dipublikasikan.

## Batas

- **Tidak jalan di VM ini** (butuh akun + budget + langganan berbayar).
- Biaya per video tidak gratis — hitung dulu sebelum janji ke klien.
- Kualitas/gaya hasil tergantung model Google di baliknya; 16 style
  di README adalah batas yang terdokumentasi.
- Workflow agent bisa berubah mengikuti update repo — cek README
  terbaru sebelum pakai.
