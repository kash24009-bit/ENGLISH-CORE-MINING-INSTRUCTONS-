# S6-CH20 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261223201 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH20 · round 1
scratch: this unit's 101 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH20: 101 CLASSIFY rows · codes used by this unit's origin rows: 31; used once: 21
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH20 | CLASSIFY 101 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 51
  rows decided: 51
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 31
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 101
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223201 · rows decided 51 · sample 8 (10% rounded up, at least 8)
  2024-141-Q11-ii 2024C-1S1-Q13A 2025-123-Q11-ii 2025-173-Q11-iii 2025C-1S1-Q11-i 2025C-1S3-Q11-i 2026-141-Q08B-iv 2026-151-Q08A-ii
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH20.csv
