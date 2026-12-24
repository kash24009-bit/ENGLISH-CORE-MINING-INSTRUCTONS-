# S6-CH15 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 2 (made one code 0, kept apart 2)

## Round 1

- Seed: 20261223151 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH15 · round 1
scratch: this unit's 126 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH15: 126 CLASSIFY rows · codes used by this unit's origin rows: 28; used once: 18
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH15 | CLASSIFY 126 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 50
  rows decided: 50
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 28
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 126
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223151 · rows decided 50 · sample 8 (10% rounded up, at least 8)
  2024-131-Q07A-ii 2024-151-Q07B-i 2024-151-Q07B-iv 2025-141-Q07B-iv 2026-132-Q10-ii 2026-133-Q10-ii 2026-142-Q10-iv 2026C-171-Q12A
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
2 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH15.csv
