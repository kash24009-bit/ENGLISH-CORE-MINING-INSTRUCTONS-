# S6-CH11 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261223111 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH11 · round 1
scratch: this unit's 129 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH11: 129 CLASSIFY rows · codes used by this unit's origin rows: 31; used once: 17
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH11 | CLASSIFY 129 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 58
  rows decided: 58
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 31
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 129
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223111 · rows decided 58 · sample 8 (10% rounded up, at least 8)
  2024-111-Q09B-iii 2024-132-Q12A 2024-141-Q09B-ii 2024C-1S1-Q10-i 2025-112-Q12A 2026-131-Q09B-i 2026-131-Q10-vi 2026C-172-Q10-vi
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH11.csv
