# English Core pattern sorting: verification, 2024 to 2026 and the 2026-27 sample paper

Written by `outputs/tools/eng_final_check.py --write`. Every number is counted from the vault or from the proof files in `outputs/logs/s6eng/`.

## Every chapter, checked blind

A second reader coded a fixed-seed sample of each chapter from the codebook alone, before the review below. The column Fixes counts wrong codes that a blind sample found. Chapters corrected before their last blind sample: 04 (unit S6-FIX-04, 12 rows), 08 (unit S6-FIX-08, 33 rows).

| Chapter | Unit | Rows decided | Blind sample | Blind agreement | Second sample | Disagreements | Fixes | Close pairs ruled | Checks |
|---|---|---|---|---|---|---|---|---|---|
| 01 Unseen passage | S6-CH01 | 185 | 19 | 19 of 19 = 100.0% | - | 0 | 0 | 1 | all PASS |
| 02 Case-based factual passage | S6-CH02 | 152 | 16 | 16 of 16 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 03 Notice | S6-CH03 | 96 | 10 | 10 of 10 = 100.0% | - | 0 | 0 | 8 | all PASS |
| 04 Invitation and reply | S6-CH04 | 96 | 10 | 10 of 10 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 05 Letters | S6-CH05 | 112 | 12 | 12 of 12 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 06 Article and report | S6-CH06 | 92 | 10 | 10 of 10 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 07 The Last Lesson | S6-CH07 | 55 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 08 Lost Spring | S6-CH08 | 57 | 8 | 8 of 8 = 100.0% | 8 of 8 | 0 | 0 | 0 | all PASS |
| 09 Deep Water | S6-CH09 | 25 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 10 The Rattrap | S6-CH10 | 45 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 1 | all PASS |
| 11 Indigo | S6-CH11 | 58 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 1 | all PASS |
| 12 Poets and Pancakes | S6-CH12 | 74 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 13 The Interview | S6-CH13 | 72 | 8 | 7 of 8 = 87.5% | - | 1 | 0 | 1 | all PASS |
| 14 Going Places | S6-CH14 | 48 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 15 My Mother at Sixty-Six | S6-CH15 | 50 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 2 | all PASS |
| 16 Keeping Quiet | S6-CH16 | 75 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 2 | all PASS |
| 17 A Thing of Beauty | S6-CH17 | 82 | 9 | 9 of 9 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 18 A Roadside Stand | S6-CH18 | 60 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 19 Aunt Jennifer's Tigers | S6-CH19 | 54 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 2 | all PASS |
| 20 The Third Level | S6-CH20 | 51 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 21 The Tiger King | S6-CH21 | 58 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 22 Journey to the End of the Earth | S6-CH22 | 64 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 23 The Enemy | S6-CH23 | 51 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 0 | all PASS |
| 24 On the Face of It | S6-CH24 | 56 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 1 | all PASS |
| 25 Memories of Childhood | S6-CH25 | 58 | 8 | 8 of 8 = 100.0% | - | 0 | 0 | 1 | all PASS |
| All | | 1826 | 230 | 229 of 230 = 99.6% | 8 of 8 | 1 | 0 | | |

## The review after the last chapter

The review came after the blind samples: it changed the code of 14 questions (34 rows with their shuffles), and the changes are in ERRATA. A code can be ruled in more than one line (as a code used once, and again as an item of the list), so the table counts rulings, not codes. Every ruling with its reason: `outputs/logs/s6eng/S6-REVIEW-1__RULINGS.csv` to `-5`.

| Part | Chapters | Items ruled | Kept | Merged | Moved | Split | Reworded |
|---|---|---|---|---|---|---|---|
| 1 | 01 to 05 | 40 | 24 | 1 | 2 | 0 | 13 |
| 2 | 06 to 10 | 94 | 82 | 0 | 0 | 1 | 11 |
| 3 | 11 to 15 | 126 | 109 | 0 | 2 | 0 | 15 |
| 4 | 16 to 20 | 153 | 126 | 4 | 0 | 0 | 23 |
| 5 | 21 to 25 | 148 | 135 | 4 | 0 | 0 | 9 |
| All | | 561 | 476 | 9 | 4 | 1 | 71 |

- Questions whose code changed: 2024-111-Q10-ii 2024-131-Q13B 2025-113-Q13A 2025-123-Q11-iii 2025-123-Q13B 2025-141-Q02-i 2025-141-Q10-iii 2025-141-Q10-v 2026-111-Q09A-vi 2026-121-Q01-vii 2026-121-Q09A-v 2026-151-Q02-viii 2026-151-Q11-ii SQP2627-301-Q09B-V
- Merged codes (ALIAS), the two of unit S6-FIX-04 included: EN-02-032 into EN-02-003, EN-04-006 into EN-04-003, EN-04-007 into EN-04-005, EN-17-026 into EN-17-025, EN-18-030 into EN-18-029, EN-23-018 into EN-23-017, EN-23-021 into EN-23-020, EN-25-032 into EN-25-031

## Final check

```
PASS | every row is coded to a VERIFIED code | 4103 rows, 624 codes
PASS | every shuffle carries its origin's code | 2224 shuffles
PASS | no DRAFT, ALIAS or SPLIT code is in use | registry: ALIAS 8, DRAFT 66, SPLIT 1, VERIFIED 624
PASS | every row's format group matches its code's | AR 72 rows, MCQ 1142 rows, written 2889 rows
PASS | every calibration pair holds | 6 same, 1 different
PASS | no close pair is left unruled | 20 pairs, 0 unruled
PASS | every new code has a skill= tag | 633 codes that are not idle seeds
PASS | no code in chapters 07 to 25 is a promoted seed | 65 seeds in chapters 07 to 25, all idle
PASS | every chapter has a proof file | 25 chapters
PASS | every count in ENG-SKILLS agrees with the vault | 1563 counts in the csv, 1156 lines of the md
PASS | three years are closed | 2026, 2025, 2024, 10 of 10 each
FINAL CHECK: 11 of 11 PASS
```
