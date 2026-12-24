# S6-CH13 · S6 verification proof

- Summary: blind 7 of 8 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261223131 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 7 of 8 = 87.5%
- Disagreements: 1 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH13 · round 1
scratch: this unit's 161 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH13: 161 CLASSIFY rows · codes used by this unit's origin rows: 31; used once: 13
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH13 | CLASSIFY 161 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 72
  rows decided: 72
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 31
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 161
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223131 · rows decided 72 · sample 8 (10% rounded up, at least 8)
  2025-113-Q12A 2025-141-Q10-iv 2025-151-Q09B-ii 2025-171-Q09B-v 2026-112-Q10-i 2026-122-Q10-i 2026C-171-Q09B-v 2026C-171-Q10-v
```

Disagreements and rulings (rules E1 to E10)
- 2026C-171-Q09B-v: first EN-13-006, blind EN-13-005 -> ruling EN-13-006 (first decision right). The question names nothing to conclude, but the key and all four options are attitudes of the speaker (disgust), so S1 lets the key decide: character, not word meaning; now written as S11. Evidence: stem, options and key line of the row (eng_full.py)

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH13.csv
