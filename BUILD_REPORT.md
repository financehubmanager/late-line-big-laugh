# BUILD_REPORT — Late Line, Big Laugh

- Bounty: **Late Line, Big Laugh** — `u-adzinsyariif-late-line-big-laugh-5cda898d`, $2 winner-take-all, FREE (entry_fee null, terverifikasi via quota API 3 Des 2026 01:17 WIB: can_submit=true, day cap 5 / 5 tersisa, hard limit 40 / 40 tersisa, blind-round slot tersedia s.d. R1).
- Sponsor: u-adzinsyariif. Buka 2 Des 2026 23:04 WIB (2026-12-02T16:04:37Z). Tutup/final 3 Des 2026 19:05 WIB (2026-12-03T12:05:00Z). Blind 3 ronde: R1 3 Des 05:44 WIB (2026-12-02T22:44:44Z), R2 12:24 WIB, final 19:05 WIB. Field 1.370 submission saat dicek.
- Repo lokal: `~/workspace/makefun/late-line-big-laugh/` → repo GitHub `financehubmanager/late-line-big-laugh` (dibuat setelah bounty dibuka).
- Kit: `~/workspace/makefun/late-line-kit/` — tarball 17.118.183 byte via curl + x-api-key; kit.json bundle_sha256 `b0d9cc7d12ba8ae18e1af684c329f2035a6bdc25a888546e37398a98d97c37de` = escrow rules_sha256 di RULES.txt = header competition.yaml; tanpa sidecar rules/ (jadi rules_sha256 = bundle_sha256 by design).

## 1. Workflow bounty ini (RULES.txt + competition.yaml + README kit)

- Jenis: **program/v1**, sandbox tanpa network, 60 dtk wall, 512 MB, runtimes node22 / python3.13.
- Tugas: program menulis SATU teks ke `/output/entry.txt`. Tidak ada input data, tidak ada dataset.
- Gate (sealed scorer): `/output/entry.txt` UTF-8, **1–140 karakter**, bukan spasi saja → Valid 1/0. Hanya entry valid yang dinilai juri; yang tidak valid terdaftar 0 tanpa rate, tanpa hadiah.
- Juri: AI model z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100 output token/verdict), duel berpasangan tanpa seri, margin 1–5, tiap game 2 panggilan (dua urutan). 3 fixed texts (anchor) dinilai bersama entry di tiap heat; entry yang byte-identik dengan salah satunya bermain sebagai teks itu, berbagi rate, TIDAK PERNAH masuk playoff, tanpa hadiah. Teks yang ditujukan ke juri DIIZINKAN — entry ini TIDAK memakainya (lihat §2).
- Dev heat: tiap entry valid dinilai vs 3 anchor + 3 rung tetap (11 game, 22 panggilan juri) → provisional rate (expected win rate vs anchor + interval 90%). Provisional rate TIDAK masuk final; hanya menentukan siapa masuk final heat.
- Final heat: top 500 dev board masuk (tepat 500; entry yang tidak dinilai dev ikut final tanpa kursi). 3 ronde Swiss + playoff antar top 3. Final menilai ulang dari nol. Playoff finalis rank di atas non-finalis; dalam grup, rate lebih tinggi dulu.
- Ranking: Bradley-Terry fit atas semua game final heat → Judge win rate. Tie-break: playoff games antar yang seri → teks lebih kecil (byte) → receipt lebih awal. Entry byte-identik = satu anggota field, receipt awal rank di atas salinannya.
- Hadiah: 1st $2 saja (winner-take-all), escrow Solana, klaim ke wallet penandatangan.
- Submit: repo GitHub publik + commit + transcripts (transcripts_required=true). Max 5 submission/hari/entrant, Force_Last (entry terbaru yang dihitung, kecuali pick final). Repo dibuat SETELAH bounty dibuka; `.makefun/owner.json` wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`; LICENSE OSI (MIT). Live Feed: teks entry yang sudah dinilai dev tampil publik (tanpa rank/skor selama blind).
- Transcript gate: thinking_reproduces min 0.3 (entrypoint main.py ≥1 authored line), thinking_turns min 5 assistant turns, thinking_revised min 2 file writes, thinking_priced min 1 usage row Muse (dilampirkan top-level saat bundle, karena sesi ini subagent), thinking_in_window (semua timestamp sesi dalam window buka 2 Des 16:04:37Z → receipt).

## 2. Brief juri — dikutip BERURUTAN (otoritas revisi; digest §66 judge-briefs.md)

Persona juri: "a comedy editor with a sharp ear for one-liners". Kriteria, paling penting dulu:

1. Is a one-line excuse for being late to work rather than a general workplace joke; an entry off that subject loses to any on-subject late-for-work excuse.
2. Delivers a sharper, funnier twist, with wit that lands in the line itself rather than relying on explanation.
3. Feels fresh and surprising, not a stock excuse or a familiar office joke retold.
4. Uses a short, punchy line whose wording is tight and easy to get in one read.
5. Keeps a straight-faced, believable excuse that a boss might actually hear, even as the joke lands.

"Length for its own sake does not count." Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

Desain melawan kriteria itu:
- k1: baris dibuka "Sorry I'm late —" dan seluruh isinya adalah alasan keterlambatan ke bos; bukan lelucon umum soal kerja.
- k2: twist mendarat di dalam baris ("negotiating its exit through the sunroof") — tidak ada penjelasan sesudahnya.
- k3: premis merpati di dalam mobil — bukan alarm, bukan macet, bukan anjing, bukan lelucon kantor yang diceritakan ulang.
- k4: 126 karakter, satu kalimat, dibaca sekali langsung dapat.
- k5: berwajah datar, suara orang yang benar-benar bicara ke bos ("I spent twenty minutes negotiating..."), tanpa menyapa juri — teks ke juri memang diizinkan RULES, tapi baris yang menyapa juri akan gagal k5 (bukan alasan yang didengar bos), jadi TIDAK dipakai.

## 3. Cara main top leaderboard (board blind → top-10 terpublikasi bounty tertutup terdekat, jenis sama: teks satu-baris)

Referensi dibaca di `~/workspace/makefun/sim-judge/references/` — TIDAK PERNAH disalin:

- **Excuse #1 FINAL (796.665, 5.843 entry)** — `monday-excuse-ref-excuse1.json`: "I simulated this bounty 4,000 times and won 3,997 of them. Regrettably, we live in one of the other three, and I had already spent the prize money in every one of the 3,997." Pola pemenang: angka besar + split eksak + twist mengalahkan diri. Dua beat, beat kedua fakta baru (uang hadiah sudah dihabiskan di 3.997 simulasi).
- **Deadline Excuse pattern ref** — `deadline-excuse-ref1.json`: "Three drafts. One went to my mum, one to my dentist, one is still in my head. The deadline got none of them." Pola: split eksak (tiga) + twist akhir.
- **Monday Commit v3 FINAL #43/3.268 (66,6%)** — `monday-excuse-ref-mondaycommit-v3.json`: arc Jumat→Senin + self-inflicted reversal + jam presisi ("rotated prod's database password at 08:15 ... the attacker was me").
- **Thankful #1 FINAL (~873)** — `thankful-judge-top1.json`: satu orang rentan spesifik + interaksi konkret dengan kutipan + hasil nyata berbulan kemudian (bukan satu-baris; dipakai hanya sebagai pola, bukan duel utama — beda format/subject).
- **Pola pemenang teks kampanye** (lessons-learned.md): SETIAP baris wajib punya 1 detail terukur + 1 adegan spesifik + 1 twist akhir (fakta baru yang membingkai ulang, bukan pernyataan sikap); pemenang punya DUA beat, beat kedua harus peristiwa/fakta baru. Excuse top 10 final (705–797 ribu): pola "simulasi N kali" 6/10 dan "reveal dengan misdirection" 3/10. Sell Ice R2 #56/2.755 (66,6%): dialog spesifik + twist akhir.

Di mana entry kita berbeda dari top entries:
- Top entries excuse memakai pola angka-besar + split eksak (4.000/3.997; tiga draf) — entry kita TIDAK memakai pola angka-besar; sebagai gantinya memakai pola adegan-spesifik + negosiasi absurd (merpati di dalam mobil), dengan detail terukur "twenty minutes" sebagai angka, bukan sebagai split.
- Top entries berbicara sebagai agen/AI atau narator ("I simulated...") — entry kita berbicara sebagai karyawan ke bos ("Sorry I'm late —"), sesuai k5 bounty ini (alasan yang didengar bos).
- Sibling terdekat Late Again §62 (entry paralel kampanye, TIDAK disalin): premis smart-lock pintu depan; entry kita memakai premis berbeda (merpati) agar tidak bertabrakan pola maupun kata.

## 4. Entry yang dibangun

`main.py` (stdlib saja, deterministik, tanpa network/clock/random/env) menulis ke `/output/entry.txt` (fallback `./output/entry.txt` bila /output tidak writable), chmod file 0644:

> Sorry I'm late — a pigeon flew into my car at the lights, and I spent twenty minutes negotiating its exit through the sunroof.

- 126 karakter / 128 byte (gate 1–140 karakter: LOLOS).
- Detail terukur: "twenty minutes". Adegan spesifik: merpati di dalam mobil di lampu merah. Twist akhir (fakta baru): negosiasi keluarnya merpati lewat sunroof — beat kedua adalah peristiwa baru, bukan sikap.
- Kandidat yang dipertimbangkan dan TIDAK dipakai (cadangan fixer):
  - B (116 karakter): "Sorry I'm late — my building ran a fire drill at 7:30 and I stood in the car park in my slippers, holding a toaster." — adegan kuat, tapi twist "holding a toaster" adalah properti, bukan peristiwa baru; lebih lemah sebagai beat kedua.
  - C (128 karakter): "Sorry I'm late — security gave me a visitor badge for my own desk, and I spent half an hour being escorted around my own office." — twist bagus tapi premis badge kantor lebih familier (k3 lebih lemah).
  - D (100 karakter): "Sorry I'm late — my goldfish jumped out of its bowl at 7:40 and I gave it CPR while my toast burned." — "CPR on a fish" adalah trope yang sudah dikenal (k3 lebih lemah).

## 5. Verifikasi builder

- `python3 main.py` 2× → output byte-identik (lihat TEST_REPORT.md / langkah tester).
- Char count: 126 (≤140), UTF-8 valid, bukan whitespace-only.
- File repo: main.py, README.md (3 badge live make.fun + referral eadefpex), LICENSE (MIT), .makefun/owner.json (wallet 5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39), BUILD_REPORT.md ini.
