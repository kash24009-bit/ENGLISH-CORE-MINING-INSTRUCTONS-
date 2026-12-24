# S6-CH17 · S6 verification proof

- Summary: blind 9 of 9 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261223171 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 9
- Agreement: 9 of 9 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH17 · round 1
scratch: this unit's 217 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH17: 217 CLASSIFY rows · codes used by this unit's origin rows: 32; used once: 17
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH17 | CLASSIFY 217 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 82
  rows decided: 82
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 32
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 217
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223171 · rows decided 82 · sample 9 (10% rounded up, at least 8)
  2024-112-Q12A 2024-151-Q10-v 2025-151-Q07B-ii 2025-161-Q07B-iv 2025-171-Q07B-v 2026-141-Q07A-i 2026-141-Q07A-iii 2026-151-Q07B-ii SQP2627-301-Q07A-IV
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH17.csv
