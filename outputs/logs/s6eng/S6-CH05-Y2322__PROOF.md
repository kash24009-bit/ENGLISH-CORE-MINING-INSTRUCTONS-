# S6-CH05-Y2322 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261229051 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH05-Y2322 · round 1
scratch: this unit's 54 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH05-Y2322: 54 CLASSIFY rows · codes used by this unit's origin rows: 2; used once: 0
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH05-Y2322 | CLASSIFY 54 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 48
  rows decided: 48
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 2
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 54
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229051 · rows decided 48 · sample 8 (10% rounded up, at least 8)
  2023-111-Q05B 2023-113-Q05B 2023-122-Q05B 2023-131-Q05A 2023-143-Q05B 2023-152-Q05A T2-2022-131-Q04A T2-2022C-161-Q04A
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH05.csv
