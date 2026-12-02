# tldraw — Kanvas Tanpa Tepi untuk Merencanakan Setiap Scene

## Apa itu

SDK kanvas tak terbatas (infinite canvas) untuk membangun aplikasi papan tulis/gambar di React: menggambar, diagram, teks kaya, panah, snapping, ekspor gambar, kolaborasi real-time, dan API runtime untuk menggerakkan kanvas dari kode. Dipakai sebagai fondasi produk kanvas oleh Google, Shopify, BlackRock, Autodesk, ClickUp, Replit, Runway, dan banyak lagi.

- Repo resmi: https://github.com/tldraw/tldraw
- Docs: https://tldraw.dev/docs — Quick start: https://tldraw.dev/quick-start — Contoh: https://tldraw.dev/examples
- Versi saat dicek: 5.6.2 (npm `tldraw`)
- Status repo (diverifikasi 2026-11-28): publik, dibuat 2021-05-09, ~51.644 stars, 3.616 forks, 7.067 commit, 144 releases. Sangat matang dan aktif.

Untuk workflow video, kegunaan utamanya adalah **papan perencanaan**: susun storyboard, peta adegan, diagram alur, dan anotasi frame di satu kanvas tanpa tepi — lalu ekspor sebagai gambar untuk referensi saat membangun scene HyperFrames/GSAP/Remotion.

## Lisensi

**BUKAN MIT, BUKAN open source bebas — lisensi proprietary tldraw (file `LICENSE.md`).** Ini jebakan terbesar repo ini, baca baik-baik:

- **Gratis hanya di Development Environment** (pengembangan, testing, staging internal, tidak diakses end user).
- **DILARANG dipakai di Production Environment** tanpa lisensi terpisah — produksi di sini artinya deployment apa pun yang melayani end user/publik.
- Produksi butuh **license key** lewat trial atau perjanjian komersial (lihat https://tldraw.dev/pricing, hubungi sales@tldraw.com).
- Ada **technical enforcement**: SDK memverifikasi license key, mendeteksi environment deployment, menegakkan batasan pemakaian, menampilkan watermark, dan **dapat mengumpulkan + mengirim data pemakaian ke tldraw** untuk kepatuhan lisensi.
- Tidak boleh mendistribusikan tldraw sebagai produk standalone — hanya sebagai bagian dari aplikasi lain; wajib menyertakan salinan lisensi verbatim; patuhi kebijakan merek dagang tldraw.
- Starter kits-nya (`npx create-tldraw`) adalah **MIT** — itu kode contoh, bukan SDK-nya.
- Metadata GitHub menampilkan lisensi sebagai "Other (NOASSERTION)" — konsisten dengan lisensi custom ini.

**Implikasi praktis untuk user ini:** pakai tldraw untuk papan storyboard internal (development) itu gratis dan sah. Mempublikasikan aplikasi web yang berisi kanvas tldraw untuk publik = butuh license key berbayar. Mengekspor gambar storyboard lalu memakainya di video sendiri tidak sama dengan men-deploy SDK ke produksi — tapi kalau ragu, cek `LICENSE.md` dan halaman pricing sebelum mempublikasikan apa pun yang mengandung SDK tldraw.

## Kebutuhan

- **React** — tldraw adalah komponen React (`<Tldraw />`), bukan library vanilla JS.
- **Node.js ^20.0.0** (untuk pengembangan repo; pemakaian via npm cukup Node modern).
- Browser modern apa pun (desktop, touch, tablet, mobile).
- Multiplayer butuh `@tldraw/sync` + server self-hosted (Cloudflare Durable Objects di starter kit).
- Tidak butuh GPU atau API key LLM. **License key hanya dibutuhkan untuk production** (lihat Lisensi di atas).
- Repo ini tidak menerima kontribusi eksternal saat ini (hanya issue).

## Cara install & pakai

```bash
npm i tldraw
```

Pola kanonik (dari README resmi):

```tsx
import { Tldraw } from 'tldraw'
import 'tldraw/tldraw.css'

export default function App() {
	return (
		<div style={{ position: 'fixed', inset: 0 }}>
			<Tldraw />
		</div>
	)
}
```

Starter kits (kode contoh MIT — multiplayer, agen AI, workflow/node builder, chat, image pipeline, branching chat, shader):

```bash
npx create-tldraw@latest
```

Fitur utama yang relevan untuk perencanaan video:

- **Drawing & diagramming** — gambar sensitif tekanan, bentuk geometris, teks kaya, panah, snapping, edge scrolling, dukungan gambar & video, ekspor gambar.
- **Runtime API (Editor API)** — gerakkan kanvas dari kode: buat/pindah bentuk, atur kamera, baca isi kanvas secara programatik.
- **AI integrations** — primitif kanvas untuk membangun dengan LLM (agen bisa membaca, menafsir, dan mengubah isi kanvas).
- **Multiplayer** — kolaborasi real-time self-hostable via `@tldraw/sync`.
- **DOM canvas** — bisa menanam website (YouTube, Figma, GitHub, dll.) sebagai bentuk embed.
- **Sepenuhnya bisa diperluas** — custom shapes, tools, bindings, komponen UI, side effect, dan event hook.

### Alur kerja yang benar untuk proyek video

1. Buat papan storyboard di tldraw (satu frame = satu kartu/bentuk, panah = alur adegan, teks = narasi/VO per adegan).
2. Gunakan sebagai **papan perencanaan internal** — ini pemakaian development, gratis dan sah.
3. Ekspor frame sebagai gambar (fitur ekspor bawaan) untuk referensi saat membangun scene di HyperFrames/GSAP.
4. Jangan men-deploy papan tldraw sebagai halaman publik tanpa license key.
5. Alternatif bebas-lisensi untuk papan publik: Excalidraw (MIT) — kurang kaya fitur, tapi tanpa jebakan lisensi produksi.

## Batasan — baca dulu

- **Lisensi produksi berbayar + enforcement + telemetri pemakaian.** Ini bukan "open source gratis" meski repo-nya publik dan bintang 51 ribu. Jangan pernah mengklaim tldraw itu MIT.
- **Bukan alat animasi/video.** tldraw adalah kanvas perencanaan — tidak ada timeline, keyframe, atau render video.
- **React-only.** Tidak bisa ditempel mentah ke halaman HTML HyperFrames tanpa bundler React.
- **Kontribusi eksternal tidak diterima** — kalau ada bug, hanya bisa lapor issue.
- **Tidak ada jaminan harga trial/komersial tetap** — cek https://tldraw.dev/pricing sebelum merencanakan deployment produksi.

## Kapan cocok / tidak cocok

**Cocok:**
- Papan storyboard & perencanaan adegan internal (development) — ini kegunaan yang dimaksud post @flxrnc ("a canvas with no edges for planning every scene").
- Whiteboard kolaborasi internal, diagram alur produksi video, anotasi frame.
- Prototipe aplikasi kanvas dengan fitur AI (agen membaca/mengubah kanvas).

**Tidak cocok:**
- Dipublikasikan sebagai bagian aplikasi web publik tanpa license key berbayar.
- Sebagai pengganti timeline/animasi — tldraw tidak menganimasikan apa pun.
- Proyek yang menuntut dependensi 100% open source (pilih Excalidraw sebagai gantinya).

## SOP keamanan

- Jangan pernah men-deploy SDK tldraw ke production tanpa license key yang sah — ada enforcement teknis + watermark.
- Jangan tulis secret/key/token apa pun (termasuk license key tldraw) di file proyek, chat, atau repo publik. License key disimpan lewat mekanisme konfigurasi resmi, bukan di-hardcode.
- Perhatikan bahwa SDK dapat mengirim data pemakaian ke tldraw — jangan pakai untuk papan berisi materi rahasia/sensitif.
