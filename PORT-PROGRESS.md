# Port progress · English Core (301), from the Physical Education (048) instructions

Ported on 2026-12-15 from `phe-instructions` (main at its B03 checkpoint, with the gate and kit of its branch `claude/pe-b06-audit-fixes`, editions 2026-12-14b). PE was chosen because it is her newest mining port and already carries the Maths and Physics rules, her decisions of 2026-12-04 (papers only, patterns later, packs in `MINING-INSTRUCTOR`) and the counting of questions answered in part; the Maths machinery for sets and siblings, which English needs again, is in it unchanged.

- [x] 1. Copied every PE instruction, tool and helper, renamed PHE → ENG and `phe_` → `eng_`. The PE vault, logs and reports are not copied: English starts its own vault at Batch 0.
- [x] 2. Kit (`pyqkit.py`, edition 2026-12-15b) for English:
  - **Codes.** Q.P. Code `1/<series>/<set>` with any separator; `1/S/x` and the series S7PQR are compartment papers; the 2025 `1/7/x` stays main. Paper ids such as `2026-111`, `2026C-171`, `2025C-1S1`, `SQP2627-301`.
  - **Years.** The printed series line is recorded, and a paper that prints no year takes the year of the scheme with the same series and code.
  - **Inventory.** English Elective files are OTHER; image-only papers take kind and code from the file name with a "confirm on page 1" note; `.rar` and `.7z` files are skipped with a warning; a question paper is recognised before the syllabus test, and the sample paper's scheme as SQP-MS.
  - **"Any five of the following six."** BLUEPRINTS `choice_rule` takes `Q<n>:any<N>`; the paper check counts only N parts, flags missing or unequal parts, and (15b, found in the rehearsal) refuses a rule or a printed split (`5x2 = 10`) that disagree.
  - **Question types** OBJ, VOC, DVC, INF, SAQ, LAQ, GRF and the writing formats NTC, INV, RPL, JOB, EDT, ART, RPT; scheme line kinds `point`, `format`, `organisation`, `content`, `accuracy`; registers R01–R08 rebuilt for English; blueprint class E13 and one mock slot per question.
- [x] 3. The other tools:
  - **Gate (`eng_gate.py`, edition 2026-12-15).** Three-part codes make series as in Maths (set 1 the origin, the others S4 siblings); `read_from` may be `sibling` (a page recovered from a sibling set).
  - **`eng_s6.py`.** Pattern codes are `EN-<chapter>-<serial>`.
  - **`eng_marks.py`.** It reads the English scheme heading.
  - **Paper and scheme worksheets.** English footers (`1/1/1-1`, `2301-1`, `1/S/1`) and the "SECTION A: READING SKILLS" heading.
- [x] 4. Documents:
  - **CLAUDE.md.** English facts, the truth rule on what must come from the image (names, quotes, word limits, attempt instructions), her paper date and the work order: Batch 0, then 2026 → 2025 → 2024 → older, on English's own track.
  - **ENG-00 and ENG-02.** English notation, passages and extracts as cases, question types, the writing-task marking split, blueprint class E13 and the any-N rule.
  - **RULE-CARD.** Section B-ENG: how an English page is read.
  - **Reader agent.** Reads section B-ENG; summarises passages, never copies them.
  - **ENG-03, ENG-07, ENG-08 and ENG-10.** They keep every procedure and lesson, marked as carried history. ENG-08 Y§2 has the English intake notes: the image-only papers, the web-page 1/1/1 scheme, the July 2026 compartment, the 2025 1/7 main series, the 2024 compartment year, the RAR copy and the Elective scheme.
- [x] 5. ENG-05 syllabus: 28 chapters and 61 topic rows, VERIFIED from the official 2026-27 PDF (the split of each text into topic rows is this project's convention), with three DELETED texts for older papers. ENG-06: 88 DRAFT patterns.
- [x] 6. ENG-04 (every fact labelled VERIFIED, REPORTED or RECALLED: the syllabus, the sample paper and its scheme, the scheme instructions and series words read from her files' text layers), ENG-09 work plan, README. The official 2026-27 syllabus, sample paper and marking scheme are in the repository root, downloaded from cbseacademic.nic.in.
- [x] 7. Batch 0 rehearsed in a sandbox on copies of her six English repositories and a local remote. Nothing reached GitHub.
  - **Setup.** It stops without `--init` (exit 4). With `--init` it starts batch 0 with the rule card in notes/. Seed: 61 syllabus rows and 88 patterns; validate 16/16.
  - **Inventory.** 57 question papers and 56 scheme files over 2024–2026, the sample paper and its scheme, the syllabus, the Elective scheme as OTHER, the RAR skipped with its warning. One file unknown (the web-page 1/1/1 scheme of 2026) and the image-only papers flagged for page 1, as Y§2 says.
  - **Gate.** A stand-in S1 identity unit went through commit, pack and push. The 2026 plan: six series origins (the July compartment included), six sibling lines, 18 scheme lines, the year check, S6–S8 DEFERRED. The 2025 plan: seven origins with 1/7 as a main series.
  - **Paper check.** A stand-in sample-paper unit (71 rows, 8 cases, sides A/B, `Q10:any5;Q11:any2`) passed with 13/13 questions and 80/80, no lint warning, and was committed and pushed. Two missing Q10 parts are refused; a wrong rule `Q10:any4` was not caught when the part marks are printed only as "5x2 = 10", so kit 15b now checks the rule against the printed split (both faults refused on the rerun).
  - **Marks helper and worksheets.** The marks list reads a real 2026 scheme; the scheme locator finds all 13 questions in three real 2026 schemes and in the sample paper's; the paper worksheet reads a real 2026 paper.
  - **New session.** It restored the vault as B01 (16/16), and `--init` was then refused (exit 7).
- [ ] 8. Merged by her pull request. Then Batch 0, in a new session (README, "How it starts").
