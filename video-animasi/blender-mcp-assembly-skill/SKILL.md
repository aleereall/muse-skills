# blender-mcp-assembly-skill — Aturan Assembly Geometri via MCP (Anti Model "Meledak")

> **PANDUAN SAJA — tidak jalan di VM ini. Ini lapisan aturan kerja di atas `blender-mcp` (server MCP yang sudah ada), bukan server/aplikasi sendiri; butuh Blender di laptop + server MCP yang sudah jalan. Jangan coba di VM ini.**

## Apa itu

Skill workflow (satu file `SKILL.md`) untuk agen AI yang membuat geometri di Blender **lewat MCP**: mencegah kesalahan modeling yang paling sering dibuat agen — part tidak tersambung ("meledak"/terpisah), skala salah, silinder terputar ke arah yang salah, dan transform yang tidak di-apply — dengan cara merencanakan sambungan dulu, memakai konvensi ukuran yang konsisten, dan memverifikasi dengan pengukuran nyata sebelum dianggap selesai.

- Repo resmi: https://github.com/ProfRino/Blender-MCP-Assembly-Skill (nama repo tertulis "Assemply" — typo dari pembuatnya)
- Status repo (diverifikasi 2026-12-01): publik, dibuat 2026-04-26, **~108 stars**, 10 forks, **11 commit**, 1 release. Repo kecil, isinya hanya `README.md` + `SKILL.md` + gambar Before/After + tutorial YouTube. Tidak ada kode server/add-on — murni panduan.
- Tidak ada klaim versi Blender di README; aturannya memakai `bpy`/`bmesh` dasar yang berlaku di Blender 4.x dan 5.x. Cocok dipakai bersama `blender-mcp` di Blender 5.3.0 laptop user.

## Lisensi — PERINGATAN

**Repo ini TIDAK menyertakan file LICENSE** (isi root: `.github/`, `Before vs After.png`, `README.md`, `SKILL.md`). Artinya secara hukum repo tersebut **bukan open source** — hak cipta penuh di tangan pembuat, dan tidak ada izin redistribusi yang dinyatakan.

- Skill ini **ditulis ulang dengan kata-kata sendiri dari aturan yang dijelaskan di README publik repo**, bukan salinan `SKILL.md` repo tersebut. Jangan menyalin `SKILL.md` asli repo ini ke tempat lain.
- Pakai skill ini sebagai referensi kerja internal; **jangan mendistribusikan ulang** isi repo aslinya.
- Kalau pembuatnya suatu saat menambahkan lisensi (mis. MIT), catatan ini bisa diperbarui.

## Bedanya dengan skill Blender yang sudah ada

| Skill | Isinya |
|---|---|
| `blender` (sudah ada) | Panduan memakai aplikasi Blender itu sendiri |
| `blender-mcp` (sudah ada) | Server MCP (ahujasid) — konektor agen ↔ Blender |
| `blender-skills` (sudah ada) | 28 workflow spesialis + skrip `bpy` teruji (modeling, rigging, animasi, export Roblox, QA) |
| `blender-mcp-assembly-skill` (**ini**) | **Disiplin assembly khusus untuk geometri yang dibuat agen via MCP**: rencana sambungan → konvensi ukuran → verifikasi bounds/overlap → audit akhir. Bukan workflow modeling umum dan bukan skrip siap pakai — ini checklist + helper yang dipakai *di dalam* sesi MCP, sebelum/during/setelah `blender-skills` dipakai |

Tidak duplikat: `blender-skills` mengajarkan *cara* memodelkan (bevel, boolean, retopology); skill ini mengajarkan *cara agen tidak salah rakit* saat menulis kode geometri lewat MCP — masalah yang persis muncul di proyek Roblox user (part melayang, skala tidak konsisten, sambungan tidak nyambung).

## Alur kerja (4 tahap, wajib berurutan)

### 1. Rencanakan sambungan SEBELUM menulis kode

Sebelum satu baris `bpy` pun ditulis, petakan bagaimana tiap part tersambung secara fisik:

- Sendi (joint), face yang bersentuhan (contact faces), dan **overlap minimum** antar part.
- Tulis rencana ini sebagai daftar eksplisit (mis. "kaki kursi menembus 2 cm ke dalam dudukan; rel menempel penuh di sisi balok").
- Tujuan: model yang tersambung bersih, bukan kumpulan part yang melayang/terpisah seperti gambar "Before" di repo (kursi yang part-partnya tidak nyambung) vs "After" (kursi yang rakitannya rapat).

### 2. Aturan pembuatan geometri

- **Kubus: pakai `size=2`.** Primitif kubus Blender default berukuran 2 (dari -1 ke +1), jadi dengan `size=2` nilai scale sama dengan setengah ukuran (half-extents) sebenarnya — tidak ada faktor 2 yang tersembunyi.
- **Jangan pakai rotasi Euler untuk silinder / part berarah.** Rotasi Euler gampang salah sumbu; orientasikan silinder dan part directional dengan cara yang deterministik (quaternion / vektor arah), bukan menebak sudut Euler.
- **Balok, penyangga, rel, pipa, kaki — pakai geometri berbasis `bmesh`** untuk elemen yang harus membentang di antara dua titik. Jangan mengandalkan primitif + rotasi manual untuk bentangan.
- **Apply transform segera setelah scaling, terutama di dalam loop.** Blender bisa menerapkan perubahan ke objek yang salah kalau transform menumpuk tanpa di-apply — sumber klasik bug "tiba-tiba objek lain ikut berubah ukuran".

### 3. Verifikasi dengan pengukuran, bukan tebakan

Sediakan dan pakai helper verifikasi (tulis sendiri di sesi MCP, mengikuti pola repo):

- **`verify_bounds()`** — ukur ukuran dan posisi world-space sebenarnya dari tiap part.
- **`verify_overlap()`** — periksa apakah part yang seharusnya bersentuhan memang overlap / bersentuhan.
- **Ukur geometri yang sudah ada, lalu turunkan dimensi baru dari bounds yang terverifikasi** — jangan menebak dimensi dari kepala. Kalau part A berakhir di Z=1,4 (terukur), part B harus mulai dari sana, bukan dari angka yang dikira-kira.

### 4. Finalisasi & audit

- **`finalize()`** — apply semua transform, set origin, haluskan (smooth) geometri.
- **`audit_all()`** — konfirmasi semua objek mesh punya nilai rotasi dan scale yang bersih (tidak ada scale 0,9997 atau rotasi sisa yang tidak disengaja).
- Hasil akhir: model yang tersambung dengan benar, berukuran tepat, dan mudah diperiksa/diubah lagi.

## Cara pakai

Skill ini didefinisikan di `SKILL.md` repo aslinya. Cara pemakaian menurut README:

- **GitHub Copilot:** salin `SKILL.md` ke repo dan referensikan dari `.github/copilot-instructions.md` ("When creating geometry in Blender via MCP, follow the workflow in SKILL.md").
- **Agen AI lain:** letakkan file skill di folder skill agen (field `description` di YAML front matter dipakai agen yang mendukung skill routing untuk memanggil skill ini otomatis saat menulis kode geometri Blender via MCP).
- **Manual:** tempel bagian yang relevan ke system prompt / ke sesi Blender MCP sebelum meminta agen membuat geometri.
- **Di koleksi ini:** skill ini sudah terpasang sebagai `blender-mcp-assembly-skill` — pakai bersama `blender-mcp` (koneksi) dan `blender-skills` (workflow + skrip). Tutorial video YouTube pembuatnya tertaut di README repo.

## Kapan cocok / tidak cocok (proyek Muhammad)

**Cocok:**
- Setiap kali agen membuat geometri lewat MCP — terutama **prop/karakter Roblox** (kursi, rumah, perabot, struktur kota "In This Town") yang rakitannya harus rapat dan ukurannya konsisten (R6: torso 2×2×1 stud, lengan/kaki 1×2×1, 1 stud = 0,28 m).
- Debugging model "meledak": part melayang, kaki tidak menyentuh lantai, sambungan bergeser — jalankan tahap 3–4 (verify + audit) sebelum render.
- Sebagai checklist sebelum `blender-asset-qa` (skill `blender-skills`): assembly benar dulu, QA visual sesudahnya.

**Tidak cocok:**
- Bukan pengganti `blender-mcp` (tidak ada server di sini) atau `blender-skills` (tidak ada skrip modeling siap pakai).
- Animasi/rigging/render — di luar cakupan skill ini.
- Shorts 2D reguler (HyperFrames/GSAP) — tidak ada geometri Blender di sana.
- Render di VM ini — Blender tidak ada di VM.

## SOP keamanan

- Tes di file `.blend` kosong dulu; helper verifikasi/audit hanya membaca dan meng-apply transform — jangan jalankan `finalize()`/`audit_all()` di file produksi sebelum paham apa yang di-apply.
- Jangan tulis secret/key/token apa pun di file proyek atau SKILL.md.
- File `.blend` pihak ketiga bisa berisi skrip auto-run — buka dengan "Trusted Source" dimatikan bila ragu.
- Pin versi/commit eksak dari repo; jangan pakai `main` yang bergerak.
- Blender sendiri GPL — hasil karyamu (model/scene/render) tetap milikmu, tapi perhatikan GPL kalau mendistribusikan ulang add-on/skrip turunan kode Blender.
