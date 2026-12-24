# S6-CH16 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 2 (made one code 0, kept apart 2)

## Round 1

- Seed: 20261223161 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH16 · round 1
scratch: this unit's 208 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH16: 208 CLASSIFY rows · codes used by this unit's origin rows: 34; used once: 15
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH16 | CLASSIFY 208 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 75
  rows decided: 75
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 34
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 208
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223161 · rows decided 75 · sample 8 (10% rounded up, at least 8)
  2024-152-Q12A 2025-111-Q07A-i 2025-121-Q07B-iv 2025-171-Q10-vi 2026-111-Q07A-i 2026-141-Q10-iv 2026C-171-Q07B-iii 2026C-171-Q07B-v
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
2 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH16.csv
