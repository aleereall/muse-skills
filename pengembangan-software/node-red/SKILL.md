# Node-RED — Workflow Visual (Low-Code)

## Apa itu
Node-RED adalah alat workflow/automation visual berbasis Node.js: lo sambungin node-node (input, proses, output) di editor berbasis browser jadi flow — tanpa nulis banyak kode. Dipakai buat IoT, integrasi API, webhook, cron job, sampai dashboard sederhana.

- **Repo resmi:** https://github.com/node-red/node-red
- **Situs:** https://nodered.org
- **Jalur:** aplikasi server (Node.js) + editor web — bukan MCP. Ada node komunitas yang bisa manggil LLM/API, tapi intinya adalah runtime flow.
- **Lisensi:** Apache-2.0 — bebas dipakai, termasuk komersial.
- **Catatan verifikasi:** URL repo di atas terverifikasi sebagian (via direktori sekunder); sebelum install, cek dulu repo masih aktif dan rilis terbarunya di halaman GitHub tersebut.

## Butuh apa
- Node.js 18+ (atau Docker) — jalankan di laptop/server sendiri.
- RAM ringan untuk flow sederhana; flow berat (banyak node + data besar) butuh lebih.
- Tidak butuh GPU. API key hanya kalau flow lo manggil layanan eksternal (mis. OpenAI, Telegram) — simpan di credentials Node-RED, bukan di file flow.

## Cara pakai

### 1. Install & jalankan (laptop)
```bash
npm install -g --unsafe-perm node-red
node-red
# Buka http://localhost:1880
```

### 2. Pakai flow
- Drag node dari palet kiri ke kanvas, sambungin, klik **Deploy**.
- Contoh flow: `inject` (trigger tiap menit) → `http request` (GET API) → `function` (olah data) → `debug` (lihat hasil).
- Install node tambahan dari menu **Manage Palette** (mis. `node-red-contrib-telegrambot`, `node-red-node-email`).

### 3. Simpan & backup
- Flow tersimpan di `~/.node-red/flows.json`. Backup file itu + `settings.js` + `package.json`.

## ⚠️ WAJIB: amankan sebelum expose
Editor Node-RED **tanpa login by-default = RCE** (siapa pun yang bisa buka editor bisa jalanin kode sembarangan di mesin lo). Jangan pernah expose port 1880 ke internet tanpa auth.

```js
// Di ~/.node-red/settings.js — aktifkan adminAuth:
adminAuth: {
  type: "credentials",
  users: [{
    username: "admin",
    // hash bcrypt dari password — buat dengan: node -e "console.log(require('bcryptjs').hashSync('PASSWORD_KUAT', 8))"
    password: "$2a$08$...",
    permissions: "*"
  }]
},
```

- Jalankan di balik reverse proxy + HTTPS kalau perlu diakses remote.
- Batasi akses network (firewall) hanya dari IP yang lo percaya.

## SOP keamanan
- Tes di folder/mesin kosong dulu; jangan install di mesin yang nyimpen secret.
- Jangan taruh secret/key/token/password di node `function` atau di flow JSON — pakai credentials bawaan Node-RED (terenkripsi di `flows_cred.json`).
- Jangan expose editor ke internet tanpa `adminAuth` + HTTPS.
- Matikan telemetri: Node-RED tidak mengirim telemetri by-default.
- Jangan auto-approve tool tulis/eksekusi untuk flow yang mengontrol komputer/browser — review tiap node sebelum Deploy.

## Catatan
- Runtime TIDAK diinstall di VM ini (RAM ~900 MB, tanpa Chrome) — skill ini panduan install di laptop.
