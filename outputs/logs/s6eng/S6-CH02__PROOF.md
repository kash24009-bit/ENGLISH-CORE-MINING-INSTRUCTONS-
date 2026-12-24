# S6-CH02 · S6 verification proof

- Summary: blind 16 of 16 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261223021 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 16
- Agreement: 16 of 16 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH02 · round 1
scratch: this unit's 467 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH02: 467 CLASSIFY rows · codes used by this unit's origin rows: 33; used once: 14
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH02 | CLASSIFY 467 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 152
  rows decided: 152
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 33
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 467
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223021 · rows decided 152 · sample 16 (10% rounded up, at least 8)
  2024-131-Q02-vi 2024-131-Q02-vii 2024-141-Q02-iv 2025-141-Q02-viii 2025-161-Q02-ii 2025-161-Q02-iii 2025-171-Q02-v 2025C-1S1-Q02-i 2026-111-Q02-ii 2026-111-Q02-iii 2026-111-Q02-v 2026-121-Q02-iv 2026-121-Q02-viii 2026-141-Q02-viii 2026-151-Q02-ii 2026C-171-Q02-ii
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH02.csv
