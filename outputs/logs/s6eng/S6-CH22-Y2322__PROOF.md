# S6-CH22-Y2322 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261229221 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH22-Y2322 · round 1
scratch: this unit's 16 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH22-Y2322: 16 CLASSIFY rows · codes used by this unit's origin rows: 8; used once: 6
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH22-Y2322 | CLASSIFY 16 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 11
  rows decided: 11
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 8
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 16
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229221 · rows decided 11 · sample 8 (10% rounded up, at least 8)
  2023-113-Q13A 2023-122-Q11-a 2023-123-Q11-c 2023-131-Q11-a 2023-132-Q11-b 2023-141-Q13A 2023-151-Q11-c 2023-152-Q11-c
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH22.csv
