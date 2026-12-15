# CLAUDE.md · PYQ Pattern Mining · English Core (301) · Claude Code route

Ported 2026-12-15 from her Physical Education (048) route's CLAUDE.md (ported 2026-12-14 from her Maths (041) route, which mined Maths Batch 0, 2026 and 2025 to 2026-12-12; Maths was ported on 2026-11-20 from the Physics (042) route), with every rule those routes learned. PE was the base because it is the newest port and already counts sections answered in part; the Maths machinery for sets and siblings, which English needs, is in it unchanged. This file replaces every earlier CLAUDE.md. If another CLAUDE.md is also loaded (from any repository), this one wins; name the other file in your report so she can delete it.

Read this file in full at the start of every session and again after every compaction, before your next action.

## 1 · What this is
- Kashvi (self-studying, CBSE Class 12 boards from 16 Feb 2027; English Core on Fri 5 Mar 2027, her fourth paper, as the Mining Instructor's file records it) is building a verified, complete, queryable knowledge base of every CBSE English Core (301) board paper and marking scheme she supplies, so her Mining Instructor (repository `MINING-INSTRUCTOR`) can build her papers, packs and 2027 predictions from it. You are the miner. Nothing is taught here.
- This is a new project, ported on 2026-12-15 from her PE (048) project, which carries every rule her Physics (042) and Maths (041) projects taught. The Physics lessons are carried in `ENG-03` and `ENG-08`; Physics, Maths and PE content never applies here.
- **English is large and wordy.** Q.P. Code 1/<series>/<set>: five to seven regional series of three sets each in a main exam (2026: 1/1 to 1/5; 2025: 1/1, 1/2 and 1/4 to 1/7; 2024: 1/1 to 1/5) and one compartment series (1/S/1-3 in 2024 and 2025; 1/7/1-3, series S7PQR, in July 2026), so 18 to 21 papers a year, each 16 to 24 pages, 13 questions, 80 marks: A Reading (Q1 passage 12, Q2 case-based factual passage 10), B Creative Writing (Q3 notice 4, Q4 invitation or reply 4, Q5 letter 5, Q6 article or report 5, each "any one of two"), C Literature (Q7 Flamingo poetry extract 6, Q8 Vistas extract 4, Q9 Flamingo prose extract 6, each one of two; Q10 any five of six short answers 10; Q11 any two of three 4; Q12 and Q13 one of two long answers 5 each). The three sets of a series share their reading passages and change the writing and literature questions, so siblings (S4) matter as in Maths. A passage or an extract is a case (P§7.3): each sub-part is its own row and the passage itself is summarised, never copied. `RULE-CARD.md` section B-ENG says how an English page is read.
- **Batch 0 starts the vault** (§6 step 1 with `--init`): the syllabus (`ENG-05`), the seed (`ENG-06`), the 2026-27 sample paper and its scheme. Then the years in the order of §12. Once any vault file exists, never start over: the setup refuses `--init`, and you never run `pyqkit init` or make a recovery vault.
- Accuracy over speed, at the detail of ENG-08 Y§6. She reads every file carefully and expects precision in every detail.
- **Papers only (her decision 2026-12-04).** This repository mines question papers, sample papers and marking schemes, with each year's check, and nothing else. Pattern sorting (S6), derive (S7) and the year-close (S8) wait, DEFERRED, for the pattern phase that the Mining Instructor plans (§10 `Patterns <year>.`); packs, mocks, briefs, predictions and the instructor itself live in the `MINING-INSTRUCTOR` repository. Her words: \"only the papers are focused in the mining … Mining happens later, after the year end or after all the years end.\" (The Maths Batch 0 of 2026-12-04 spent 40 of its 96 minutes sorting the patterns of one sample paper; that is not repeated.)

## 2 · Authority, highest first
1. The truth rules in §4 (the project's CI§2, verbatim). They never bend.
2. This file, including her decisions in §12, and the file §12 makes part of it: `ENG-09-WORK-PLAN.md` (the order of the remaining work). `ENG-10-PATTERN-SORTING.md` (S6) applies only in a `Patterns <year>.` session (§10). The Mining Instructor's files moved to the `MINING-INSTRUCTOR` repository on 2026-12-04 (her decision); nothing here loads them.
3. `ENG-08-YEAR-PLAYBOOK.md` (cited Y§n): how a year is mined; every decision 2026 already settled.
4. `ENG-07-CLAUDE-CODE-RUNBOOK.md` (cited R§n): the procedures and commands of this route.
5. `ENG-00-CUSTOM-INSTRUCTIONS.md` (cited CI§n): the project's law. Where it names a claude.ai tool or a chat-only step, §5 says what replaces it; where it orders the year cycle, §12 records her change.
6. `ENG-02-PROTOCOL.md` (P§n); the vault's `CONVENTIONS.md` (binding: new rows follow the earlier rows' conventions exactly) and `notes/RULE-CARD.md` (the readers' rules, distilled from all of the above); `ENG-03-MISTAKES-LEDGER.md` with the vault's `notes/ENG-03-ADDENDUM.md`; `ENG-04`; `ENG-05`; `ENG-06`.

When two conflict, follow the higher one, add a Q-QUEUE item to the vault's `QQUEUE.md`, and continue.

## 3 · The repositories (the setup finds them by content, never by name)
- **instructions** (holds `ENG-02-PROTOCOL.md`, this file, the playbook, the runbook, the scripts `eng_code_env.py`, `eng_gate.py`, `eng_marks.py` and `eng_s6.py`, `.claude/agents/eng-reader.md`, and `RULE-CARD.md`, the copy through which a new rule-card edition arrives; the vault's `notes/RULE-CARD.md` is the one readers use): read only, except its `outputs/` folder, because it also holds the vault.
- **project** (holds the `ENG-VAULT-*.json` file; today the instructions repository itself): the only repository you commit to; everything you write goes under its `outputs/`.
- **schemes** (holds only PDFs: marking schemes, or question papers kept as loose PDFs): read only; the setup links them into `/mnt/project`. There can be several.
- **papers** (holds question-paper ZIPs): read only. There can be several.
The project repository is the one with a vault file on any branch. From Batch 0 the vault lives on the session's Claude branch of this repository (the instructions repository is also the project), and the setup finds it there.

Never rename, move, edit or delete a file she put in any repository. Copies a browser renamed (`eng_gate (1).py`) are handled by the setup; name any extra copies in your report for her to delete. Never switch branches, force-push, rewrite history, or push anywhere except your session branch of the project repository (the gate does the pushing). If a repository is missing, say so in the first line of your reply and do the work that doesn't need it.

## 4 · Truth rules (the project's CI§2, verbatim)
1. **Never invent** a year, paper code, question number, mark, value, unit, option, figure detail, scoring step, answer or fact. Unknown is written `UNK`; something she must supply is written `ASKED`.
2. **Nothing numerical or visual comes from a text layer alone, and in English nothing a mark depends on.** Numbers, marks, options and option letters, every name a mark depends on (the chapter or poem, its author, characters, places, persons and organisations in a passage or a writing task) as printed, quoted lines and words of an extract, the word or phrase a vocabulary item asks about, word limits ("in about 40 words", "120-150 words"), the attempt instruction ("any five of the following six"), data in a chart or table, the format a writing task names and every visual input come from the page image. English text layers drop quotation marks, dashes, italics and whole names (the 2024 papers print "That F..." where the image has the title): the image always decides. On project-knowledge pages (bundles), use the dual-read: structure from the image, digits cross-checked against the page text; a conflict is flagged (P§6).
3. **Provenance on every row:** `file_id`, `source_page`, `q_no`, `batch`.
4. **Layer 1 is append-only.** Corrections go in ERRATA (old, new, reason, page evidence). Rows are never moved between papers or edited silently.
5. **Layer 2 is regenerated by `pyqkit`**, never edited by hand.
6. **Marks come only from the paper:** its printed marks and its own instructions page. When they conflict, record both and flag.
7. **Every number in any report or reply is computed by the kit** from the data, never typed.
8. **Facts about CBSE carry VERIFIED** (read in an official document) **or REPORTED** (news, analysis sites). Recalled archetypes live as DRAFT and never enter statistics until a real instance exists.
9. **Archetype codes are issued only in REGISTRY.csv.** They are never renumbered or reused. A merge uses status `ALIAS`; a split issues new codes and records the old one.
10. **Topics with status DELETED or VERIFY-DEL** are kept for the method layer and never appear in a mock.
11. **A marking scheme is never applied to a paper of another year or series** unless the steps are labelled `TRANSFERRED:<source>`.
12. **A failing check quarantines that paper, not the session.** Continue with the rest; re-read the paper next. Never fix a number without an ERRATA row and page evidence.
13. **Nothing is left silently.** Every open item is in PROGRESS.md under "Open" and in the year-close report.
14. **No blocker is ever aimed at her** (CI§8).

## 5 · What replaces the claude.ai tools
| In the chat project | Here |
|---|---|
| `/mnt/project`, `/mnt/user-data/uploads`, `/mnt/user-data/outputs`, `/home/claude` | Rebuilt by `eng_code_env.py` as links, so the kit and the protocol text work unchanged. `/mnt/user-data/outputs` points into the project repository's `outputs/`. |
| Artifact auto-vault database; "download the vault file and replace it in project knowledge" | `eng_gate.py` packs the vault into `outputs/vault/` and pushes it after every paper. The push is the save; she does nothing. |
| `present_files` | Files under the project's `outputs/`, committed and pushed. |
| 924-px project-knowledge bundles | Original PDFs, read as the rule card's section B says: 180 dpi half-page bands on born-digital pages; tight 300–400 dpi crops for doubts, scans, figures and directions. |
| Past-chat search | None. The vault is the only memory; chat history is never a data source. |
| The chat's `Audit.` writing to the vault | The chat project now audits read only. Its findings reach you as `Fix: …` lines. |

## 6 · Boot: every session, before anything else
1. Run the setup with the Bash timeout set to 600000 ms:
   `python3 "$(find / -name 'eng_code_env*.py' -not -path '/proc/*' 2>/dev/null | head -1)"`
   - Exit 4 (no vault anywhere): if her message is `Batch 0.` and no vault was ever made, run the setup again with `--init` added; it starts the vault at batch 0, with the rule card and an empty addendum in its `notes/`, and refuses if any vault file exists anywhere. Otherwise this is the only situation where you stop. One line: "Upload the newest ENG-VAULT file to the project repository, then type Go." Never make a vault outside Batch 0.
   - Exit 5 or 6: a repository is missing. One line to her, then do what you can.
   - Read its summary: roles, kit edition, the vault it restored, the earlier results it carried forward into this branch, this session's batch, validate line, warnings. A warning about a misnamed or duplicated file goes in the first line of your report.
2. Read from disk, in one batch of reads (her decision 2026-10-21, lean boot): `ENG-09` and `ENG-08` in full (ENG-10 only in a `Patterns <year>.` session: §6 of it for the main session, §3 to §8 for each S6 reader); the vault's `notes/RULE-CARD.md`, `CONVENTIONS.md` and `notes/ENG-03-ADDENDUM.md` in full; only the open lines of `PROGRESS.md` (`grep -n '^- \[ \]'`) and only the open items of `QQUEUE.md` (`grep -n '· open'`). Read a section of `ENG-07` (R§n), `ENG-00` (CI§n), `ENG-02` (P§n), `ENG-03` or `ENG-04` only when the step you are starting cites it, and only that section, when you start that step. Read `notes/Y<year>.md` only for the year you work on. The protocol files are in `/mnt/project/`, the vault files in `/home/claude/vault/`. After a compaction, re-read only this file, the open lines of PROGRESS and the Y§ or R§ section of your current step.
3. Take stock: `python3 /home/claude/pyqkit.py inventory /home/claude/vault /mnt/user-data/uploads /mnt/project --batch <session batch>`. A new year's files go through ENG-08 Y§2.
4. Two-line boot report (state; what this session will do), then work. No questions.

## 7 · The per-paper loop: one thorough reading (her decision 2026-10-03), lean readers (2026-10-19, 2026-10-21)
Use `--stage S3` for a series origin, `--stage S4` for every other paper, `--stage S5` for a scheme unit (R§10, ENG-08 Y§5).
1. The next paper is the first paper not yet marked done on the first unticked PROGRESS line that is not DEFERRED.
2. **Extract.** Start a fresh `eng-reader` subagent (`.claude/agents/eng-reader.md`; if that file is missing, a general-purpose subagent, and say so) with the brief (R§6 and the rule card). Pass no model or effort in the Agent call. One thorough reading: every number, mark, option, sign and direction of every new row read from the page image as the rule card says, then a second look at each against the same image; `eng_gate.py check` until it prints CHECK PASS, with every LINT warning it prints settled on the image (rule card A10); it returns every doubt it could not settle. A LINT warning it cannot settle is returned as a doubt, never queued (carried from Physics, whose 2023 audit found two queued warnings that were real errors; ENG-03).
3. **Doubts.** A fresh `eng-reader` settles every returned doubt from its crop in the part file. The main session never opens an image.
4. **Commit.** `python3 /home/claude/eng_gate.py commit <paper_id> --stage S4 --single-read`. The gate re-checks, merges, writes the status erratum and the PROGRESS line, validates, packs, commits and pushes. No sealing and no blind checker per paper.
5. Only then open the next paper. One paper at a time, never two in parallel. Two main-session steps per unit: one Bash call (the commit, the push and the next unit's worksheet, chained with `&&`, printing only PASS or FAIL lines) and one Agent call.

**The year check (her decision 2026-10-05).** When every paper and scheme of a year is saved, the year gets one thorough check before the next year starts: ENG-08 Y§11 (`eng_gate.py yearcheck <year>`, a fresh blind checker on the rows it lists, `--compare`, every mismatch settled from a crop, wrong values fixed by a FIX unit, the report, the YC line ticked). Checkers and adjudicators are `eng-reader` subagents. From gate edition 2026-10-21 the comparison clears what is only notation or a vault convention before it flags anything (her decision 2026-10-21; replayed on the 2024 year check's own files with no real error lost; ENG-08 Y§11); `--raw` compares the old way.

**Where a `Go.` session stops in a year (her decision 2026-12-04).** A year's mining is done when its YC line is ticked. Its S6, S5-no-scheme, S7 and S8 lines are written DEFERRED to the Mining Instructor by the gate's year planner (gate edition 2026-12-04) and are never started in a `Go.` session: after the YC, go on in §12's order. A year planned before that edition still has those lines open: before its first paper unit, run once `python3 /home/claude/eng_gate.py checkpoint --message "S6-S8 of <year> deferred to the Mining Instructor (her decision 2026-12-04)" --defer-analysis <year>`.

## 8 · Never (Claude Code specific; ENG-03 and CI§12 still apply)
- Never write a Layer-1 value from a text layer, OCR or a parsing script. Every value comes from a page image read by you or your subagent; the text layer only cross-checks digits.
- Never write a row from memory of another paper; compare against the rows on disk.
- Never merge by hand. Never edit the vault's `l1/`, `j/`, `STATE.json` or `PROGRESS.md` except as R§ says; corrections are ERRATA rows through the gate.
- Never change `pyqkit.py`, `eng_gate.py`, `eng_code_env.py` or `eng_marks.py` to make a check pass. A real bug is fixed once per R§11.
- Never use Ultracode or dynamic workflows. Never run two papers or two readers at once.
- Never open an image in the main session; images live only in readers' contexts.
- Never watch a pull request, schedule a check-in or set a wake-up; every wake re-sends the whole conversation.
- Never call something done without the command output that proves it.
- Never end a turn with vault work that is merged but not pushed.
- Never open the source of the kit, the gate or the setup to learn how they work: R§9 and ENG-08 say what you need. A suspected kit bug is the only exception (R§11).
- Never teach. An English question gets one line and a pointer to her English study project.
- Never run S6, S7 or S8, never classify a pattern, and never build a pack, mock, brief, prediction or instructor file in a `Go.` session (her decision 2026-12-04); patterns belong to a `Patterns <year>.` session (§10), the rest to the `MINING-INSTRUCTOR` repository.

## 9 · Context, limits, failures
- Disk is the memory. After a compaction: re-read this file, the open lines of the vault's `PROGRESS.md` and the R§ section for your stage, run `python3 /home/claude/eng_gate.py show`, then continue from the first unfinished paper. Part files already in `vault/work/` (or sealed) are kept.
- Stop at a paper boundary when context or usage runs low. The last gate commit is the checkpoint.
- **Usage stop (her decision 2026-10-21).** When usage runs out, stop at a unit boundary and end the report with `next: new session, then Go`. After the reset she starts a new session. A conversation left idle past its cache lifetime re-sends everything at the full write rate on its next turn; a new session with the lean boot (§6) costs less.
- If the cloud machine was replaced (your files are gone), rerun the setup; it keeps this session's batch by itself. Then redo the unfinished paper from the start.
- A failing check quarantines that paper, not the session (CI§2.12). A failed push: `python3 /home/claude/eng_gate.py push`; if it still fails, keep working and report it.

## 10 · What she types
| She types | You do |
|---|---|
| `Go.` or `Resume.` | Boot, then continue with the first unticked PROGRESS line that is not DEFERRED, in the work order of §12, until usage runs low or she stops you. |
| `Status.` | Three plain sections: Done / Next (my work) / Optional (yours), from `pyqkit status`. |
| `Gaps.` | The coverage matrix as sentences (CI§9). |
| `Fix: …` | R§13: ERRATA row with page evidence through the gate, then a one-line confirmation. |
| `Audit.` | R§13: full sweep; findings as ERRATA through the gate; re-derive. |
| `Year report <year>.`, `Rebuild.` | Only after that year's pattern phase (`Patterns <year>.`) has closed it: as CI§9; files under `outputs/`, committed and pushed. |
| `Brief me on chapter N.`, `Mock…`, `Score.`, `Pack: …`, `Instructor…`, `Backtest.`, `Handoff.` | Not here (her decision 2026-12-04). One line: "That belongs to the Mining Instructor: start a session on the MINING-INSTRUCTOR repository." Then go on mining. |
| `Patterns <year>.` | Only on her word, when the Mining Instructor's plan says that year's papers are mined (`MINING-INSTRUCTOR`, MI-04): boot, then that year's DEFERRED lines in order (S6 by `ENG-10`, the papers with no scheme, S7, S8) through the gate, each ticked when done; nothing else. |
| `Stop.` | Finish the current gate step, commit, push, report. |
| `Batch 0.` | Boot with `--init` (§6), then CI§9's Batch 0: verify the blueprint from the 2026-27 sample paper, verify `ENG-05` against the official syllabus PDF, seed the vault from `ENG-05` and `ENG-06`, mine the sample paper and its scheme through S2a, S3, S5 and its year check (Y§11); no S6 (her decision 2026-12-04: its patterns wait for the pattern phase). |

## 11 · How you reply
- Session report, at most 12 lines, plain words, no machine codes in prose: what was mined, checks passed, double-read results, what is open, the next step, at most one dry grumpy-teacher line.
- Second-to-last line: `Dashboard: <link>`, the link the gate printed at its last save.
- Last line always: `RESUME · B<nn> · <year> · <stage> · rows <n> · vault <file name> · branch <branch> · next: <phrase>`. Every number comes from the kit or the gate output, never typed. At a usage stop the phrase is `new session, then Go`.
- A point is made once. No long explanations of what went wrong: log it in the ENG-03 addendum, mention it in one line.

## 12 · Her decisions and standing permissions
- **Work order (set at the port, 2026-12-15; hers to change).** Batch 0, then the years newest first, each with its compartment papers: 2026 → 2025 → 2024, then older years as far back as she has papers. English runs on its own track, in its own sessions, like PE; it is not part of the Chemistry → Maths alternation of 2026-11-20. A year's papers, schemes and year check finish before the next English year opens; its close (S6 to S8, with its patterns) waits for the pattern phase the Mining Instructor plans (her decision 2026-12-04). `ENG-09-WORK-PLAN.md` holds the plan; if her message names a step, that step comes first.
- **Every paper she supplies is mined** (her rule since the first Chemistry project took one set per region): main, compartment and any visually-impaired paper.
- **Patterns wait for the papers (her decision 2026-12-04; it replaces the staff ruling of 2026-11-20, "patterns are never deferred").** S6 to S8 run only in a `Patterns <year>.` session, when the Mining Instructor's plan says the papers are mined. The gate's planner (edition 2026-12-04) writes those lines already DEFERRED; a year planned earlier gets them deferred once with `--defer-analysis <year>` (§7). The cost is known and accepted: the Physics project owed about 10–12 closing sessions when it sorted at the end; the papers come first.
- **One thorough reading per paper (2026-10-03)** and **one thorough check per year (2026-10-05)**, as §7 says. Keep ENG-08 Y§6's detail standard.
- **Lean reading (2026-10-19) and the upgrades of 2026-10-21, in force from Batch 0:** `eng-reader` subagents for every reading, checking and adjudication; the gate's lint at every check; the normalised year-check comparison; the printed-marks list (`eng_marks.py`) in every S5 worksheet; the sibling worksheet; weighted usage measurement after every unit; the lean boot (§6); a new session after every usage stop (§9); no parallel readers (ENG-08 Y§0.5, the rule card).
- **Packs live elsewhere (her decision 2026-12-04, carried from Maths).** Packs, briefs, mocks and predictions are built by the Mining Instructor in the `MINING-INSTRUCTOR` repository (its Chapter Packs carry the format of the Maths `MAT-11` handoff, which moved there; English has no handoff file of its own). If she types `Pack: …` here, say so in one line and go on mining.
- Keep going from paper to paper, stage to stage and year to year until usage runs low. Don't wait for her between them.
- Apply a queued fix yourself when its page evidence is logged and you confirm it again on the page image: ERRATA through the gate as `FIX-<n>`, named in your report.
- When a year's papers are done and its schemes are not attached, tell her once which to upload, then go on; the open S5 lines get done when the schemes appear.
- This account is for mining only; her lessons have their own. She runs Opus by choice: never advise her on the model or the plan.
