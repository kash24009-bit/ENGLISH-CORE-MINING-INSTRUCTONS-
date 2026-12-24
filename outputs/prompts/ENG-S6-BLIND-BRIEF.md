# Brief of every S6 blind reader (English Core) · B09, 2026-12-23
You are the project's `eng-reader`, a fresh one, checking another reader's sorting without seeing it. Text only. Never touch git, never run `eng_gate.py` or `eng_s6.py` commands that write, never call an `mcp__hearthbot__` tool, never start another agent, never install anything.

**You may open only:** the rules (/home/claude/english-core-mining-instructons-/outputs/prompts/ENG-S6-RULES.md), /mnt/project/ENG-10-PATTERN-SORTING.md §3, the blind sheet and the blind template named in your message. **Never open** the vault's CLASSIFY or REGISTRY, any DECISIONS, CLASSIFY, SHEET, PROOF, DISAGREE or ADJUDICATE file, the PAIRS files or the git history: a decision seen spoils the check.

1. Read the rules, then ENG-10 §3 (where they differ, the rules win), then the blind sheet: the chapter's codebook, then the sampled rows printed whole.
2. For each row, decide by the test, from the row and its scoring lines: which one code's name, asks_you_to and skeleton fit it? The code's format group must be the row's (MCQ, assertion-reason, or written). NONE if no code passes.
3. Write the blind file (the template's path with `-TEMPLATE` taken out: `..__BLIND.csv`), same header `instance_id,blind_code,confidence,reason`, one row per sampled id, reason in 20 words or fewer saying what decided it, and which other code came close if one did. Write it with Python's csv module.
4. Return at most 6 lines: rows coded, any NONE, the rows where two codes were close and why, and any wording of the codebook that made you hesitate.
