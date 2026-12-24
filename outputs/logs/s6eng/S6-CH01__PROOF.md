# S6-CH01 · S6 verification proof

- Summary: blind 19 of 19 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261223011 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 19
- Agreement: 19 of 19 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH01 · round 1
scratch: this unit's 562 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH01: 562 CLASSIFY rows · codes used by this unit's origin rows: 29; used once: 1
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH01 | CLASSIFY 562 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 185
  rows decided: 185
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 29
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 562
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223011 · rows decided 185 · sample 19 (10% rounded up, at least 8)
  2024-111-Q01-ix 2024-151-Q01-vii 2024C-1S1-Q01-iv 2025-121-Q01-vi 2025-141-Q01-iv 2025-151-Q01-ii 2025-151-Q01-vi 2025-161-Q01-vii 2025-171-Q01-i 2025C-1S1-Q01-vi 2026-111-Q01-iii 2026-111-Q01-ix 2026-111-Q01-x 2026-141-Q01-ix 2026-151-Q01-iv 2026-151-Q01-x 2026C-171-Q01-vii SQP2627-301-Q01-I SQP2627-301-Q01-X
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH01.csv
