# Javanese Village Services QA — Adaption Dataset Challenge

Solo entry by Endra Teguh Setyawan (Indonesia). Deadline 15 Dec 2026 23:59 IST.
Full write-up: `SUBMISSION.md`.

## Problem and users
Village residents in East Java ask about civil-administration services (KTP, KK,
birth/death certificates, SKTM, business letter, event permits, BPJS, PKH) in
Javanese mixed with Indonesian — a low-resource language mix poorly served by
existing instruction-tuning datasets. This dataset trains an assistant to answer
in the same mix, naming exact required documents plus the next step.

## Contents
- `seed.jsonl` — original dataset: 80 instruction/response pairs (CC0), validated
  by `validasi.py` (80/80 unique, avg response 25.0 words).
- `holdout.jsonl` — 10 held-out evaluation questions, 0 overlap with seed.
- `SUBMISSION.md` — decisions, limits, before/after evaluation.

## Improved dataset (Adaption Adaptive Data, 14 Dec 2026)
https://adaptionlabs.ai/app/dataset/51ecc045-2b4e-4993-96ed-d85ad5b22af6
- Rows 80 → 240, score 5.0 → 5.9 (+18.0%), grade D → C.
- No model fine-tuned (optional per FAQ).

## Demo (sample pairs from seed)
1. Q: "Kula badhe ndamel KTP enggal, syaratipun menapa mawon?"
   A: "Syarat ndamel KTP enggal: KK asli, surat pengantar RT/RW, lan pas foto.
   Mangga tindak dhateng balai desa rumiyin kangge surat pengantar, lajeng
   dhateng kecamatan kangge perekaman."
2. Q: "Piye carane ngurus KK nek bar nikah?"
   A: "Sawise nikah, gawa buku nikah, KK wong tuwa loro-lorone, lan KTP bojo.
   Nyuwun surat pengantar RT/RW, banjur diajokake menyang balai desa kanggo KK anyar."
3. Q: "Anak kula nembe lair, ndamel akta kelahiran pripun?"
   A: "Syarat akta kelahiran: surat keterangan lahir saking bidan/RS, KK, KTP
   tiyang sepuh kekalih, lan buku nikah. Sedaya dipunbeta dhateng balai desa,
   lajeng dipunterusaken dhateng Disdukcapil."

License: CC0 for original seed and holdout.
