# S6-CH15-Y2322 · S6 verification proof

- Summary: blind 7 of 8 · fixes 0 · close pairs ruled 2 (made one code 0, kept apart 2)

## Round 1

- Seed: 20261229151 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 7 of 8 = 87.5%
- Disagreements: 1 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH15-Y2322 · round 1
scratch: this unit's 96 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH15-Y2322: 96 CLASSIFY rows · codes used by this unit's origin rows: 14; used once: 5
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH15-Y2322 | CLASSIFY 96 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 33
  rows decided: 33
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 14
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 96
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229151 · rows decided 33 · sample 8 (10% rounded up, at least 8)
  2023-111-Q07A-iii 2023-111-Q07A-vi 2023-121-Q07A-iv 2023-141-Q07B-i 2023-141-Q07B-iv 2023-141-Q07B-v 2023C-1C1-Q07A-iii 2023C-1C1-Q07A-iv
```

Disagreements and rulings (rules E1 to E10)
- 2023-111-Q07A-vi: first EN-15-016, blind EN-15-017 -> ruling EN-15-016 (first decision right). Nothing is named to conclude, and the accepted answers are the poet's hidden feelings (hiding emotions, fear of separation, hope of meeting again): character by S11, which S21 now also says for 'explain the statement'. 2024-151-Q07B-v and 2024C-1S1-Q07B-i, with like keys, were proved on EN-15-016 last week (S16). Evidence: scoring lines of the three rows

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
2 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH15.csv
