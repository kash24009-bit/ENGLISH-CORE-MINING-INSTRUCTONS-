# S6-CH24-Y2322 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261229241 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH24-Y2322 · round 1
scratch: this unit's 94 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH24-Y2322: 94 CLASSIFY rows · codes used by this unit's origin rows: 27; used once: 17
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH24-Y2322 | CLASSIFY 94 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 46
  rows decided: 46
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 27
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 94
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229241 · rows decided 46 · sample 8 (10% rounded up, at least 8)
  2023-121-Q08B-iv 2023-131-Q08B-i 2023-131-Q08B-ii 2023-131-Q08B-iv 2023-143-Q11-b T2-2022-111-Q05-v T2-2022-132-Q05-v T2-2022-133-Q05-v
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH24.csv
