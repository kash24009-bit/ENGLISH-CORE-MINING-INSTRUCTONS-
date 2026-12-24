# S6-CH19 · S6 verification proof

- Summary: blind 8 of 8 · fixes 0 · close pairs ruled 2 (made one code 0, kept apart 2)

## Round 1

- Seed: 20261223191 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 8 of 8 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH19 · round 1
scratch: this unit's 138 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH19: 138 CLASSIFY rows · codes used by this unit's origin rows: 30; used once: 16
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH19 | CLASSIFY 138 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 54
  rows decided: 54
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 30
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 138
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223191 · rows decided 54 · sample 8 (10% rounded up, at least 8)
  2024-111-Q07B-vi 2024-131-Q10-v 2024-133-Q12A 2024-141-Q07B-v 2024C-1S2-Q10-iv 2026-141-Q07B-ii 2026-141-Q07B-v 2026-141-Q07B-vi
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
2 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH19.csv
