# S6-CH18-Y2322 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261229181 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH18-Y2322 · round 1
scratch: this unit's 51 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH18-Y2322: 51 CLASSIFY rows · codes used by this unit's origin rows: 16; used once: 14
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH18-Y2322 | CLASSIFY 51 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 18
  rows decided: 18
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 16
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 51
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229181 · rows decided 18 · sample 8 (10% rounded up, at least 8)
  2023-121-Q07B-i 2023-121-Q07B-iv 2023-121-Q07B-v 2023-121-Q07B-vi 2023-141-Q07A-iv 2023-141-Q07A-v 2023-151-Q12B 2023-152-Q10-b
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH18.csv
