# S6-CH13-Y2322 · S6 verification proof

- Summary: blind 7 of 8 · fixes 0 · close pairs ruled 1 (made one code 0, kept apart 1)

## Round 1

- Seed: 20261229131 (Python random.Random(seed).sample over the sorted TODO ids)
- Sample size: 8
- Agreement: 7 of 8 = 87.5%
- Disagreements: 1 · decision ruled wrong: 0
- Checks: all PASS

Check results
```
unit S6-CH13-Y2322 · round 1
scratch: this unit's 54 CLASSIFY rows taken back out, part files restored
B1 eng_s6.py check: PASS
  CHECK PASS S6-CH13-Y2322: 54 CLASSIFY rows · codes used by this unit's origin rows: 8; used once: 1
B1 eng_gate.py check: PASS
  CHECK PASS | S6-CH13-Y2322 | CLASSIFY 54 | no check-paper at this stage | validate 16/16 checks pass
B2 coverage: PASS
  rows on the TODO list: 18
  rows decided: 18
  TODO rows without a decision: 0
  decisions not on the TODO list: 0
  duplicate decisions: 0
  decisions PENDING or blank: 0
  codes these rows carry in the vault now: 8
  codes not in REGISTRY: 0
  codes not VERIFIED (DRAFT, ALIAS, SPLIT): 0
  unit CLASSIFY rows: 54
  unit CLASSIFY rows not in the vault's CLASSIFY: 0
  English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration): 0
B3 seed 20261229131 · rows decided 18 · sample 8 (10% rounded up, at least 8)
  2023-111-Q09B-i 2023-111-Q09B-iii 2023-111-Q09B-iv 2023-131-Q09A-i 2023-131-Q09A-iv 2023-131-Q09A-vi 2023-141-Q09A-ii 2023-141-Q09A-iv
```

Disagreements and rulings (rules E1 to E10)
- 2023-131-Q09A-vi: first EN-13-016, blind EN-13-014 -> ruling EN-13-016 (first decision right). The stem names what the fact shows (Kipling broke his own view of interviewing) and asks for the fact: evidence line. 2026C-171-Q09B-iv asks the same thing, has the same key and was proved on EN-13-016 last week (S16); S20 now says how such a blank is read. Evidence: scoring lines SA of both rows: he had himself interviewed Mark Twain

## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)
1 pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH13.csv
