# S6-CH08 · S6 verification proof

- Summary: blind 8 of 8 ; 8 of 8 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261223081 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH08 · round 1
scratch: this unit's 141 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH08: 141 CLASSIFY rows · codes used by this unit's origin rows: 26; used once: 13
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH08 | CLASSIFY 141 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 57
  rows decided: 57
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 26
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 141
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223081 · rows decided 57 · sample 8 (10% rounded up, at least 8)
  2024-111-Q09A-iii 2024-143-Q12B 2024-151-Q09A-iv 2024C-1S1-Q09B-iii 2025-111-Q09B-iii 2025-121-Q10-vi 2026-121-Q10-iv 2026-131-Q09A-iv
```

Disagreements and rulings (rules E1 to E10)
None.

## Round 2

- Seed: 20261223082 (Python random.Random(seed).sample over the sorted TODO ids, the first sample's rows left out)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH08 · round 2
scratch: this unit's 141 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH08: 141 CLASSIFY rows · codes used by this unit's origin rows: 29; used once: 15
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH08 | CLASSIFY 141 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 57
  rows decided: 57
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 29
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 141
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223082 · rows decided 57 · sample 8 (10% rounded up, at least 8; rows of the first sample left out)
  2024-111-Q09A-i 2024-121-Q09A-i 2024-151-Q09A-i 2024-151-Q09A-v 2025-141-Q10-ii 2026-122-Q10-iv 2026-131-Q09A-i SQP2627-301-Q10-II
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH08.csv
