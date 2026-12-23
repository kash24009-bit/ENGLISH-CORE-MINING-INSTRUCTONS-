# S6-CH05 · S6 verification proof

- Summary: blind 12 of 12 · fixes 0 · close pairs ruled 0 (made one code 0, kept apart 0)

## Round 1

- Seed: 20261223051 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 12
- Agreement: 12 of 12 = 100.0%
- Disagreements: 0 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH05 · round 1
scratch: this unit's 116 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH05: 116 CLASSIFY rows · codes used by this unit's origin rows: 2; used once: 0
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH05 | CLASSIFY 116 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 112
  rows decided: 112
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 2
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 116
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261223051 · rows decided 112 · sample 12 (10% rounded up, at least 8)
  2024-142-Q05A 2025-113-Q05B 2025-143-Q05B 2025-152-Q05A 2025-153-Q05A 2025-162-Q05B 2026-111-Q05A 2026-111-Q05B 2026-113-Q05B 2026-132-Q05A 2026-153-Q05B 2026C-173-Q05B
```

Disagreements and rulings (rules E1 to E10)
None.

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
0 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH05.csv
