# Tone.js — Synth, Beat & SFX di Browser (Web Audio)

## Apa itu

Tone.js adalah framework Web Audio untuk membuat musik interaktif di browser: synthesizer siap pakai, sampler, efek, dan transport/penjadwalan presisi seperti DAW. Arsitekturnya dibuat familier untuk musisi dan audio programmer.

- Repo resmi: https://github.com/Tonejs/Tone.js
- Docs & contoh: https://tonejs.github.io (API: https://tonejs.github.io/docs/)
- Status (diverifikasi 2026-11-27): MIT, versi 15.x (15.5.62 tercatat di third-party notices), oleh Yotam Mann. Aktif dirawat.

## Lisensi

**MIT** — gratis termasuk komersial, tanpa batas tim, tanpa paid tier.

Perhatian: paket sampel instrumen terpisah (`tonejs-instruments`) berlisensi **CC BY 3.0** — bila memakai sampel itu, wajib atribusi. Synth murni Tone.js (oscillator) tidak butuh atribusi.

## Kebutuhan

- Browser dengan Web Audio API (semua browser modern, desktop + mobile). Tanpa GPU khusus, tanpa API key/akun/secret.
- **AudioContext butuh gestur pengguna** (klik) di browser biasa — untuk render video, pakai `Tone.Offline()` (lihat bawah), bukan playback realtime.
- Bukan DAW dan bukan renderer video — output akhirnya WAV yang di-mux ke MP4 dengan FFmpeg.

## Cara install

```bash
npm install tone
```

CDN:

```html
<script src="https://cdn.jsdelivr.net/npm/tone@15/build/Tone.js"></script>
```

## Pola kanonik

```js
import * as Tone from 'tone';

// 1. Synth sederhana (wajib .toDestination())
const synth = new Tone.Synth().toDestination();
synth.triggerAttackRelease('C4', '8n'); // notasi: '8n' = seperdelapan

// 2. Polifonik + jenis synth lain
const poly = new Tone.PolySynth(Tone.Synth).toDestination();
poly.triggerAttackRelease(['C4', 'E4', 'G4'], '4n');
const fm = new Tone.FMSynth().toDestination();      // bass/tebal
const membrane = new Tone.MembraneSynth().toDestination(); // kick/drum
const noise = new Tone.NoiseSynth().toDestination(); // hi-hat / whoosh

// 3. Efek (rangkai berantai)
const reverb = new Tone.Reverb({ decay: 2 }).toDestination();
synth.connect(reverb);

// 4. Transport & penjadwalan (notasi musikal: '4n', '8t', '1m')
Tone.getTransport().bpm.value = 120;
const seq = new Tone.Sequence((time, note) => {
  synth.triggerAttackRelease(note, '8n', time);
}, ['C4', 'E4', 'G4', 'B4'], '8n').start(0);
Tone.getTransport().start();
```

Notasi waktu Tone.js: detik (`0.5`), notasi (`'4n'`, `'8t'`, `'1m'`), atau transport (`'0:0:0'`). `Tone.Time`, `Tone.Frequency` mengonversi antar format.

## Render offline ke WAV — INI CARA PAKAI UNTUK VIDEO

Audio realtime **tidak bisa ditangkap** oleh render frame-by-frame HyperFrames. Render dulu secara offline, lalu mux:

```js
// Render 8 detik komposisi ke AudioBuffer, tanpa perlu klik/play
const buffer = await Tone.Offline(({ transport }) => {
  const synth = new Tone.Synth().toDestination();
  const seq = new Tone.Sequence((time, note) => {
    synth.triggerAttackRelease(note, '8n', time);
  }, ['C4', 'E4', 'G4', 'C5'], '8n').start(0);
  transport.bpm.value = 120;
  transport.start();
}, 8); // durasi detik

// buffer -> WAV (pakai utilitas encode WAV, mis. audiobuffer-to-wav) -> simpan bgm.wav
```

Lalu gabung ke video:

```bash
ffmpeg -i video.mp4 -i bgm.wav -i vo.wav -filter_complex "[1:a][2:a]amix=inputs=2:duration=longest[a]" -map 0:v -map "[a]" -c:v copy -shortest out.mp4
```

## Cocok / tidak cocok untuk proyek video user

Cocok:

- **Jingle/SFX khas sendiri** untuk Shorts: blip, pop, whoosh synth, stinger logo, loop beat pendek — konsisten antar episode, tanpa masalah lisensi stok musik.
- Beat/BGM prosedural sederhana (loop 8–10 detik pas untuk Shorts 10 detik) — render offline lalu mux.
- Efek suara yang sinkron dengan animasi: jadwalkan bunyi pada detik yang sama dengan event visual di timeline (transport = jam yang sama dengan frame).
- Preview interaktif di halaman web (klik → bunyi).

Tidak cocok:

- BGM musikal kompleks/realistis (orkestra, band) — Tone.js adalah synth, bukan band; untuk itu pakai Openverse (CC0) atau generator lain.
- Vokal/lirik — tidak ada.
- Rekaman langsung dari playback browser saat render video — harus offline render dulu (lihat atas).
- Satu-satunya sumber BGM untuk video 55–70 detik — loop synth 70 detik cepat membosankan; kombinasikan dengan musik CC0.

## Hubungan dengan pipeline

- HyperFrames / Remotion: Tone.js berada di **jalur audio, terpisah dari render visual**. Visual di-render ke MP4 bisu → audio (Tone.js offline + VO) di-mux dengan FFmpeg.
- Openverse (`openverse` skill): SFX/musik stok CC0 — Tone.js adalah pelengkap (bikin sendiri yang tidak ada di stok), bukan pengganti.
- MusicGen (`musicgen` skill): MusicGen untuk BGM melodis non-komersial; Tone.js untuk jingle/SFX yang komersial-aman (MIT) dan deterministik.
