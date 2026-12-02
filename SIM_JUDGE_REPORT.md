# SIM_JUDGE_REPORT — Late Line, Big Laugh

- Entry (NEW): "Sorry I'm late — a pigeon flew into my car at the lights, and I spent twenty minutes negotiating its exit through the sunroof." (126 karakter)
- Bounty: `u-adzinsyariif-late-line-big-laugh-5cda898d` — kriteria §66 judge-briefs.md (dikutip berurutan di BUILD_REPORT.md).
- Panel: 3 duel × 2 panggilan (dua urutan) = 6 panggilan. Tidak ada versi lama (entry pertama), jadi semua duel adalah NEW vs referensi TOP RANK / baseline.
- Provider: **DeepSeek** (`deepseek/deepseek-v4.1-flash:free` via Sandbase) — Gemini gemini-3.5-flash primary GAGAL: ketiga panggilan paralel kena HTTP 429 (Too Many Requests, retry skrip sudah habis). Fallback DeepSeek sesuai skill sim-judge (dipakai juga 1–2 Des saat Gemini 429). Kalibrasi DeepSeek TIDAK mentransfer 1:1 dari Gemini; proxy ≠ juri asli (z-ai/glm-5.3-flash); sampel kecil (1 duel per pasangan).
- Total token panel: 14.949 (duel klise 3.059; Excuse #1 6.169; Deadline 5.721).

## Hasil duel vs TOP RANK

| Duel | Lawan | Hasil | Margin rata-rata | Kriteria penentu |
|---|---|---|---|---|
| A | REF-Excuse-#1-final (796.665, 5.843 entry) — `monday-excuse-ref-excuse1.json` | NEW menang 2/2 | **+4,5** (call1 +5, call2 +4) | k1 (dua panggilan) |
| B | REF-DeadlineExcuse-pattern — `deadline-excuse-ref1.json` | NEW menang 2/2 | **+4,0** (call1 +4, call2 +4) | k1 (dua panggilan) |
| C | Baseline klise on-subject: "Sorry I'm late — my alarm didn't go off and the traffic was terrible." | NEW menang 2/2 | **+3,5** (call1 +4, call2 +3) | k2 (dua panggilan) |

Panel win rate: **1,00 (3/3 duel menang) → WORTH SUBMIT.**

## Per kriteria (ringkas)

- **Duel A vs Excuse #1:** k1 NEW (Excuse #1 bukan alasan terlambat kerja); k2 justru dimenangi Excuse #1 di call1 ("sharper conceptual twist") — NEW menang k2 hanya di call2; k3 NEW; k4 NEW (lebih pendek, sekali baca); k5 NEW. Alasan juri sim: "B is not a reason for being late to work, while A is an on-subject late excuse."
- **Duel B vs Deadline pattern:** k1 NEW (Deadline soal draf/deadline, bukan keterlambatan); k2 NEW (twist merpati/sunroof lebih tajam); k3 NEW; k4 Deadline (lebih pendek/staccato); k5 NEW. Alasan: "A is on-subject as a one-line reason for being late to work, while B is an off-subject deadline/draft joke."
- **Duel C vs klise on-subject (duel yang paling diskriminatif):** k1 seri (keduanya on-subject); k2 NEW ("sharper, self-contained absurd twist; B has no real twist"); k3 NEW ("fresh and surprising, while B is a stock excuse"); k4 klise (lebih pendek/punchy); k5 klise (lebih believable sebagai yang didengar bos). Alasan: "A wins on the first differing criterion: its pigeon/sunroof twist is sharper and fresher than B's stock alarm-and-traffic excuse. B's brevity and believability do not outweigh that much larger wit gap."

## Kejujuran skor (wajib dibaca)

- **Margin vs referensi top rank TERINFLASI struktural:** Excuse #1 dan Deadline pattern BUKAN alasan terlambat kerja, jadi keduanya kalah k1 otomatis dari baris on-subject mana pun — margin +4,5 dan +4,0 BUKAN bukti baris kita lebih lucu dari pemenang top rank. Bukti paling kuat: Excuse #1 masih memenangi k2 di satu panggilan ("sharper conceptual twist") — pada wit murni, baris kita BELUM terbukti mengalahkan referensi top rank.
- **Sinyal yang bermakna adalah duel C (+3,5, penentu k2):** melawan klise on-subject yang sama-subject, baris kita menang decisif pada twist dan kesegaran — tepat pada kriteria yang membedakan pemenang dari field 1.370 entry yang sebagian besar memakai pola stok. Kelemahan yang ikut terlihat: k4 dan k5 kalah dari klise (baris kita lebih panjang dan kurang believable daripada "alarm mati + macet") — sesuai catatan tester (twist bertumpu pada kata "negotiating"; 126 karakter di ujung atas rentang punchy).
- **Gap skor vs top rank:** tidak ada skor absolut (anchor house tidak diketahui; sim-judge hanya relatif). Yang terukur: baris kita menang k1 atas referensi off-subject, menang k2/k3 atas baseline klise on-subject, dan kalah k2 sekali dari Excuse #1. Bila final mempertemukan baris kita dengan baris on-subject setajam Excuse #1, hasilnya belum dapat diprediksi dari panel ini.

## Verdict: WORTH SUBMIT

Tester: LAYAK SUBMIT (tanpa cacat). Sim-judge: panel 3/3 menang, win rate 1,00. **Tidak ada putaran fixer** — verdict WORTH SUBMIT langsung lanjut ke repo + push + bundle + submit. Varian opsional tester ("negotiating a hostage exchange", 136 karakter) TIDAK diuji di sini; bila R1 memberi sinyal lemah, varian itu bisa diuji sim-judge vs top rank pada revisi berikutnya.
