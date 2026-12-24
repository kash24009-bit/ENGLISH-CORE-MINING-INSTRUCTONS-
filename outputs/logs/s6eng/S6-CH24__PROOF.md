# S6-CH24 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261223241 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH24 · round 1
scratch: this unit's 115 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH24: 115 CLASSIFY rows · codes used by this unit's origin rows: 25; used once: 12
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH24 | CLASSIFY 115 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 56
  rows decided: 56
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 25
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 115
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223241 · rows decided 56 · sample 8 (10% rounded up, at least 8)
  2024-111-Q08A-ii 2024-153-Q13A 2025-121-Q08B-iii 2025-121-Q08B-iv 2025-143-Q13B 2025C-1S1-Q08A-iii 2026-122-Q11-iii 2026-151-Q11-iii
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH24.csv
