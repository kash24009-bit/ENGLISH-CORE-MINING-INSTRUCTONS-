# S6-CH04 · S6 verification proof

- Summary: blind 10 of 10 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261223041 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 10
- Agreement: 10 of 10 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH04 · round 1
scratch: this unit's 116 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH04: 116 CLASSIFY rows · codes used by this unit's origin rows: 7; used once: 0
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH04 | CLASSIFY 116 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 96
  rows decided: 96
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 7
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 116
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223041 · rows decided 96 · sample 10 (10% rounded up, at least 8)
  2024-113-Q04A 2024-122-Q04B 2024-132-Q04A 2024-151-Q04B 2025-121-Q04B 2025-162-Q04A 2026-113-Q04A 2026-123-Q04A 2026-132-Q04B 2026-143-Q04B
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH04.csv
