# S6-CH01-Y2322 · S6 verification proof

- Summary: blind 10 of 10 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261229011 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 10
- Agreement: 10 of 10 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH01-Y2322 · round 1
scratch: this unit's 342 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH01-Y2322: 342 CLASSIFY rows · codes used by this unit's origin rows: 14; used once: 2
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH01-Y2322 | CLASSIFY 342 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 91
  rows decided: 91
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 14
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 342
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229011 · rows decided 91 · sample 10 (10% rounded up, at least 8)
  2023-111-Q01-i 2023-111-Q01-vii 2023-121-Q01-iii 2023-141-Q01-ii 2023-141-Q01-ix 2023-151-Q01-v T2-2022-111-Q01-9 T2-2022-121-Q01-viii T2-2022-141-Q01-ii T2-2022-153-Q01-ii
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH01.csv
