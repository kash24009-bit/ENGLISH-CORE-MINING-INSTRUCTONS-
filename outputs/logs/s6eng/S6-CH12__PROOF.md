# S6-CH12 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261223121 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH12 · round 1
scratch: this unit's 187 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH12: 187 CLASSIFY rows · codes used by this unit's origin rows: 30; used once: 11
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH12 | CLASSIFY 187 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 74
  rows decided: 74
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 30
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 187
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223121 · rows decided 74 · sample 8 (10% rounded up, at least 8)
  2024-151-Q09B-i 2025-151-Q09A-i 2025C-1S1-Q09A-ii 2026-111-Q09A-i 2026-122-Q10-vi 2026-133-Q10-v 2026C-171-Q09A-vi SQP2627-301-Q09B-VI
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH12.csv
