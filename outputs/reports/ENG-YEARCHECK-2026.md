# Year check · 2026 · batch B03
*Written by eng_gate.py 2026-12-15 on 2026-12-17T08:32:09Z from the vault and the check files; every number is computed.*

## Tier 1 · every row, by script
- findings: lint-scheme-sum 1, options 75, scheme 1, text-layer 18

## Tier 2 · blind re-reading
- question rows re-read: 159 (options 75, sample 66, text-layer 18); scheme parts re-read: 67
- values compared: 834; mismatches: 54
- decisions: extractor_right 56, part_fixed 4
- real errors found and fixed: 4 (2026-131-Q08A-iii, 2026-151-Q07A-v, 2026-151-Q07A-vi, CS-2026-151-Q07A)
- FIX errata of this check: 6 (ER-B03-009 to ER-B03-014)

## Main session · guards and queue (B03, appended after the compare exited 0; counts by script)
- G8 · image-only file: the 1/1/1 scheme FL-0594f9f215 (2026-111's scheme; pages 2-23 are images, no text layer). Its S5 sample took 7 scheme parts from 6 questions (Q1, Q3, Q5, Q7, Q10, Q11); all 7 were read on the images by the S5 checker and agreed with the vault. Every 2026 question paper is born-digital.
- G7 · the question checker was given the 159 sampled instance_ids as the only parts it could report missing; it reported none missing. The split rule went only to the S5 checker.
- Where the 54 mismatches came from: 41 word limits the checker counted as numbers (the vault keeps them as words= in the row's extra field), 5 curly against straight apostrophes, 8 scheme-side readings of the compare (stray letters taken for keys, point lines with no mark of their own, a year kept in alt_accepted, the 1/3/1 Q8(a)(iii) with no printed answer). None was a misread value.
- The 4 real errors came from two queue items this check was asked to settle, not from the sample: Q-033 (2026-151 Q7(a)(v)-(vi) and its case cited p12; printed on p11) and Q-043 (the 1/3/1 scheme prints no key for Q8(a)(iii); the 1/3/2 and 1/3/3 schemes print '(D) fear', 1 mark, now carried as a TRANSFERRED line). No sampled row of any paper held a real error, so no paper goes to a second round (Y§11 step 4).
- Queue items closed by this check: Q-007, Q-033, Q-043. Open queue items now: 47; none of them names this year check.
