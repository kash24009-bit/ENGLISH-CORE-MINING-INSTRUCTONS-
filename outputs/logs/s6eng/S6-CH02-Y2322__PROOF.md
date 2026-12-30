# S6-CH02-Y2322 · S6 verification proof

- Summary: blind 10 of 10 · fixes 0 · close pairs ruled 8 (made one code 0, kept apart 8)

## Round 1

- Seed: 20261229021 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 10
- Agreement: 10 of 10 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH02-Y2322 · round 1
scratch: this unit's 321 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH02-Y2322: 321 CLASSIFY rows · codes used by this unit's origin rows: 16; used once: 2
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH02-Y2322 | CLASSIFY 321 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 98
  rows decided: 98
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 16
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 321
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229021 · rows decided 98 · sample 10 (10% rounded up, at least 8)
  2023-131-Q02-i 2023-141-Q02-i 2023-141-Q02-ix 2023-141-Q02-x 2023C-1C1-Q02-ii 2023C-1C1-Q02-ix 2023C-1C1-Q02-viii T2-2022-111-Q02-v T2-2022-131-Q02-iv-VI T2-2022-151-Q02-vi
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
8 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH02.csv
