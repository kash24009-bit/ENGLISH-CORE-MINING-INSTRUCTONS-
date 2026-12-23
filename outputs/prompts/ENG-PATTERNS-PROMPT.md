ENGLISH CORE · PATTERN SORTING 2026, 2025 and 2024 · her decisions 2026-12-23

MODEL: Opus 5.6, effort Extra high, for the main session and every reader, start to finish. Readers inherit it (eng-reader: model: inherit), so pass no model or effort in an Agent call. In the boot report write the model and effort this session shows; if they are not shown, write "not visible", never a guess. If it shows another model, stop before step 1 and tell me. If it changes during the run, finish the unit, commit, stop and tell me.

Read CLAUDE.md in full first. It wins over everything here except the decisions this prompt makes.
Work only in this channel: never start a Claude Code session, a scheduled task, a check-in or a wake-up (those bill my plan, not the Duet credit). Never two channels on one vault, never two readers at once. "Stop." = finish the gate step, commit, push, report. "cut it off" = save what is done (ENG-10 §6 step 4) and stop at once.

MY DECISIONS (record them where the kit records her decisions)
- This is my word for "Patterns 2026.", "Patterns 2025." and "Patterns 2024.", done together. Nothing is sorted yet, so each chapter's sheet holds all three years and the 2026-27 sample paper, and one reader decides them side by side.
- Rules E1 to E10 below win over ENG-10 where they differ. ENG-10 was written for Physics.
- No mining, no packs, no mocks, no predictions, no 2027 map here.

0 · START
1. Run the setup (CLAUDE.md §6). Only the English repository is attached, so a warning about missing paper repositories is expected: sorting is text only. The restored vault must have the year checks of B0, 2026, 2025 and 2024 ticked, no open line that is not DEFERRED, and 0 CLASSIFY rows. If not, stop and tell me in one line what you found.
2. Save this prompt word for word as outputs/prompts/ENG-PATTERNS-PROMPT.md, and rules E1 to E10 alone as outputs/prompts/ENG-S6-RULES.md. Commit both. A resumed session reads the first; every sorting reader reads the second.
3. Build and commit three small read-only tools in outputs/tools/. Each reads tables through the kit's own table(), so ERRATA apply.
   - eng_full.py <id> ...: a row's full stem, options, givens, case summary and scoring lines, nothing cut.
   - check_s6.py: ported from https://raw.githubusercontent.com/kash24009-bit/CHEMISTRY-MINING-INSTRUCTIONS/main/outputs/tools/check_s6.py (che_ becomes eng_, CHE becomes ENG; same four commands: prepare, compare, proof, table). Its blind sheet shows full stems and options and points to ENG-S6-RULES.md.
   - eng_pairs.py: every pair of origin rows in one chapter and one format group with close wording (word overlap 0.45 or more) but different codes, any years.
4. Two-line boot report, then work.

E · THE ENGLISH RULES
E1 MARKS NEVER SPLIT A CODE. The schemes changed their split, not the question. Literature short answer: 2024 = content 1, accuracy 0.5, organisation 0.5; 2025-26 = content 1, accuracy 1. Long answer: 2024 = content 3, organisation 1, accuracy 1; 2025-26 = content 3, accuracy 2. Letter, article, report: 2024 = format 1, content 3, organisation 0.5, accuracy 0.5; 2025-26 = format 1, content 2, accuracy 2. Only the CONTENT points decide a code. The skeleton gives the newest split first, then the 2024 split in brackets, both read with `eng_s6.py lines`.
E2 UNSEEN PASSAGES (chapters 01, 02). Code = what the question demands + its format. Never the passage's topic: the next passage will be new.
E3 EXTRACT QUESTIONS (literature rows with a case_id, chapters 07-25). Code = the text + what the question demands + its format. "Tone of the speaker in The Last Lesson (MCQ)" is one code, whichever lines are printed.
E4 SHORT AND LONG ANSWERS (chapters 07-25). Code = the text + the IDEA the content points reward. Same code only when one answer, built from the same content points, earns full content marks in both. The name states the idea, so I could write the answer from it: "Explain why the bangle makers cannot form a cooperative (Lost Spring)". Never "Explain a character's action" or "Discuss a theme".
E5 TWO-TEXT LONG ANSWERS. The code sits in the first-named text's chapter (the kit's convention) and its name carries both texts and the shared idea. Every text in also_chapter= is counted for that text in step C.
E6 WRITING (chapters 03-06). Code = the job the task sets: inviting to an event, lost or found, an appeal, a formal invitation, an informal invitation, accepting, declining, a job application, a letter to the editor, an article, a report. Split only when the content points needed are different. The topic (pollution, exams, a book fair) never makes a code: write it in outputs/logs/s6eng/THEMES.csv (instance_id, theme in 6 words or fewer).
E7 SEEDS. In chapters 01-06 a DRAFT seed that passes the test is promoted. In chapters 07-25 every seed is too broad: leave them all DRAFT and issue new codes.
E8 FORMAT GROUPS AND FAMILIES. MCQ, assertion-reason and written stay separate codes. OBJ, INF, VOC and DVC rows with the same demand may share one written code, because the papers label them unevenly. A family joins the codes of one idea or one demand across formats, never "everything on this text". Each new code's note starts skill=<one word>, from this list only: detail, inference, word-meaning, tone, purpose, main-idea, device, evidence-line, data, comparison, evaluation, application, character, theme, incident, format, other.
E9 READ THE WHOLE QUESTION. The sheet cuts stems at 230 characters and options at 120, and `eng_s6.py lines` cuts them too. Never decide a row that shows "~" without eng_full.py. Where a row has no marks of its own, the sheet prints the whole question's marks ("SAQ 10", "MCQ 6"): its real marks are the sum of its lines.
E10 TRAPS come only from the vault. "No trap printed in the 2024-2026 schemes" when there is none. Some papers print the assertion-reason options in a different order (Q-055, Q-061, Q-073 and others in QQUEUE): that is a trap for those codes, with year and paper. Never copy a passage or an extract into a name, skeleton or trap.

CALIBRATION (every reader checks its codebook against these)
Same code: 2026-121-Q11-i and 2024-141-Q11-i · 2026-113-Q10-iii and 2024-141-Q10-ii · 2026C-171-Q10-i and 2024C-1S3-Q10-iii · 2026-141-Q10-vi and 2025-171-Q10-v · 2026-133-Q10-i and 2025C-1S2-Q10-i · 2025-121-Q09B-i and 2024-141-Q09A-i (extract, tone).
Different codes: 2026-152-Q10-i (what Franz feared) and 2026-133-Q10-i (whom M. Hamel blames).

A · SORT (ENG-10 §6 and §7, one fresh eng-reader per chapter)
1. `eng_s6.py groups` once, then the pilot chapters 08, 01 and 03: one literature text, one passage type, one writing task. All three pass step B before any other chapter starts. If the pilot shows a rule is unclear, sharpen its wording in ENG-S6-RULES.md, log the change, and redo that pilot chapter.
2. Then 02, 04, 05, 06, 07, and 09 to 25 in order. The brief is ENG-10 §6's, plus: "Read outputs/prompts/ENG-S6-RULES.md first; where it differs from ENG-10, it wins."
3. Codebook on disk first, decisions saved topic by topic, a gate commit after every chapter.

B · PROVE EACH CHAPTER BEFORE THE NEXT
1. check_s6.py prepare: the tool and gate checks, coverage, and a blind sample of 10% of its rows, at least 8, fixed seed.
2. A fresh eng-reader codes the sample without seeing any decision. Then compare. Every disagreement is ruled by E1 to E10 with a one-line reason; a wrong code is fixed by an S6-FIX unit through ERRATA.
3. Two or more disagreements in a chapter: correct its codebook, re-decide the rows it touches, and take a second blind sample with a new seed. The proof file keeps both results.
4. eng_pairs.py on the chapter: every pair it lists is ruled, same code or a written reason.
5. The checkpoint message says "blind k of m".

C · AFTER THE LAST CHAPTER
1. S6-REVIEW in parts of at most five chapters (ENG-10 §9): look-alikes, codes used once, merges by alias, splits by expand --any.
2. `eng_s6.py misses --write-notes`; `eng_s6.py coverage` shows 0 to go for 2024, 2025, 2026 and 2027; tick each year's S6 line.
3. outputs/reports/ENG-SKILLS.csv and .md, written by a script: skill by text by year; for each text, its ideas asked in short and long answers with the years and papers; the two-text long answers counted for every text they name; the writing jobs and themes by year. Every count carries the instance ids behind it.
4. S7 for 2026, 2025 and 2024: derive, the year workbook, the observations in notes/Y<year>.md with instance ids.
5. S8 for each year: FILES statuses to DONE by an S8-FILES unit (ERRATA), then year-close, 10 of 10 PASS, its report under outputs/reports/. Tick each line through the gate.

D · FINAL PROOF
outputs/tools/eng_final_check.py, one PASS or FAIL line each: every row coded to a VERIFIED code; every shuffle carries its origin's code; no DRAFT, ALIAS or SPLIT code in use; every row's format group matches its code's (eng_s6.py does not check this); every calibration pair holds; no pair from eng_pairs.py left unruled; every new code has a skill= tag; no code in chapters 07-25 is a promoted seed; every chapter has a proof file; every count in ENG-SKILLS recounted from the vault; three years closed.
Write outputs/reports/ENG-S6-VERIFICATION.md with check_s6.py table: chapter, rows decided, sample, blind agreement, fixes, checks. Open one pull request from your branch to main, give me its link, don't merge it.

REPORT (CLAUDE.md §11, at most 12 lines): model and effort as shown, rows sorted, patterns found, blind agreement in total and the weakest chapter by name, the final-check line, years closed, open items, and the path of the file that proves each claim. Every number from the kit or the gate output.
