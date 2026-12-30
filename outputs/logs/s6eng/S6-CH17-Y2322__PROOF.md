# S6-CH17-Y2322 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 7 (made one code 0, kept apart 7)

## Round 1

- Seed: 20261229171 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH17-Y2322 · round 1
scratch: this unit's 54 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH17-Y2322: 54 CLASSIFY rows · codes used by this unit's origin rows: 12; used once: 7
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH17-Y2322 | CLASSIFY 54 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 31
  rows decided: 31
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 12
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 54
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229171 · rows decided 31 · sample 8 (10% rounded up, at least 8)
  2023-121-Q10-f 2023-151-Q07A-iii 2023-151-Q07A-iv 2023C-1C1-Q10-d T2-2022-112-Q06-i T2-2022-121-Q06-ii T2-2022-142-Q05-iii T2-2022C-162-Q05-iv
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
7 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH17.csv
