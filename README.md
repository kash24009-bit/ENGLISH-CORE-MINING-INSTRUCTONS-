# PYQ Pattern Mining · English Core (301)

Every CBSE Class 12 English Core (301) board paper and marking scheme she supplies, mined into a verified question ledger. Ported on 2026-12-15 from her Physical Education (048) mining project, itself ported from her Maths (041) project (Batch 0, 2026 and 2025 mined and year-checked), which carries every rule her Physics (042) project learned. Like Maths and PE, this repository mines papers, sample papers and marking schemes only; patterns wait for the pattern phase, and packs, mocks and predictions are the Mining Instructor's, in the `MINING-INSTRUCTOR` repository.

## Files
| File | What it is |
|---|---|
| `CLAUDE.md` | Read first by every session: authority, truth rules, boot, the per-paper loop, her decisions |
| `ENG-00-CUSTOM-INSTRUCTIONS.md` | The project's law (CI§) |
| `ENG-02-PROTOCOL.md` | Schemas, reading rules for an English page, blueprint class E13 with its "any five of six" questions, registers (P§) |
| `ENG-03-MISTAKES-LEDGER.md` | Every lesson from the Physics project, carried as history |
| `ENG-04-CBSE-INTELLIGENCE.md` | What is known of English Core (301) papers and CBSE's rules, each fact labelled VERIFIED, REPORTED or RECALLED |
| `ENG-05-SYLLABUS-2026-27.csv` | The syllabus: 28 chapters (reading, writing, every Flamingo and Vistas text, three DELETED texts), 61 topic rows, read from the official 2026-27 PDF |
| `ENG-06-ARCHETYPE-SEED.csv` | 88 DRAFT patterns to start from; none counts until a real question verifies it |
| `ENG-07-CLAUDE-CODE-RUNBOOK.md` | Procedures and commands (R§) |
| `ENG-08-YEAR-PLAYBOOK.md` | How a year is mined (Y§), with the English intake notes in Y§2 |
| `ENG-09-WORK-PLAN.md` | The order of work and its arithmetic |
| `ENG-10-PATTERN-SORTING.md` | How every row gets its pattern (S6): only in a `Patterns <year>.` session, when the Mining Instructor plans it |
| `RULE-CARD.md` | The readers' rules, with section B-ENG for reading English |
| `.claude/agents/eng-reader.md` | The reader subagent |
| `pyqkit.py`, `eng_code_env.py`, `eng_gate.py`, `eng_marks.py`, `eng_s6.py` | The kit and tools, tested on copies of her real English papers at the port |
| `outputs/tools/` | Claude Code's own helpers: page bands, crop sheets, the paper and scheme worksheets, the usage measure, the notes filer |
| `English_core_SecP2_2026-27.pdf`, `EnglishCore-SQP.pdf`, `EnglishCore-MS.pdf` | The official 2026-27 syllabus, sample paper and its marking scheme, from cbseacademic.nic.in |
| `PORT-PROGRESS.md` | What the port did, step by step |

## What is different from PE
- **Sets and series again**, as in Maths: Q.P. Code `1/<series>/<set>`, five to seven series of three sets in a main exam and one compartment series (`1/S/x`; `1/7/x` in July 2026). Set 1 of each series is its origin; the other sets are siblings, and they share the reading passages.
- **Passages and extracts are cases**, summarised and never copied; each part is a row. Names, quotes, word limits and the attempt instructions come from the page image, because English text layers drop them.
- **"Any five of the following six"** (Q10) and **"any two of three"** (Q11): written `Q10:any5;Q11:any2` in the blueprint's choice rule, so the kit totals each paper to 80.
- **New question types** for reading, literature and writing (OBJ, VOC, DVC, INF, SAQ, LAQ, NTC, INV, RPL, JOB, EDT, ART, RPT), and scheme line kinds `format`, `organisation`, `content`, `accuracy` for the writing tasks; registers rebuilt for English.

## How it starts
1. Nothing to add: the official files are in this repository, and her papers and schemes are in `eng-core-2026-pyqs-`, `eng-core-2026-ms`, `eng-core-2025-pyqs-main-and-comp.`, `eng-core-2025-ms-`, `eng-core-2024-pyqs-and-comp.` and `eng-core-2024-ms-`.
2. In a session on this repository, with those six repositories added, she types `Batch 0.`; then `Go.` each session after that.
3. Patterns (only when the Mining Instructor plans them): `Patterns <year>.` in a session on this repository. Packs, mocks, tests and predictions: a session on the `MINING-INSTRUCTOR` repository.
