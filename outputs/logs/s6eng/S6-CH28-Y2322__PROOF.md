# S6-CH28-Y2322 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261229281 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH28-Y2322 · round 1
scratch: this unit's 22 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH28-Y2322: 22 CLASSIFY rows · codes used by this unit's origin rows: 11; used once: 8
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH28-Y2322 | CLASSIFY 22 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 15
  rows decided: 15
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 11
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 22
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229281 · rows decided 15 · sample 8 (10% rounded up, at least 8)
  T2-2022-111-Q06-ii T2-2022-113-Q06-ii T2-2022-122-Q06-iii T2-2022-132-Q06-ii T2-2022-133-Q06-ii T2-2022-141-Q05-vi T2-2022-143-Q05-iv T2-2022C-163-Q05-vi
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH28.csv
