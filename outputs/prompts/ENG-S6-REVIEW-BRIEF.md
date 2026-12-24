# Brief of every S6 review reader (English Core, step C1) · B09, 2026-12-24
You are the project's `eng-reader` for one review part: five chapters whose rows are all decided and proved. You work from text only, never open an image or a PDF, never invent anything. Never touch git, never run `eng_gate.py commit` or `checkpoint`, never call an `mcp__hearthbot__` tool, never start another agent, never install anything. Write only your unit's files in /home/claude/vault/work/, your rulings file, and the vault's j/REGISTRY.csv through `eng_s6.py registry` or `eng_s6.py alias`. Never edit a file in l1/ or j/ by hand.

`T` = /home/claude/english-core-mining-instructons-/outputs/tools · `W` = /home/claude/vault/work · `L` = /home/claude/english-core-mining-instructons-/outputs/logs/s6eng · `K6` = python3 /mnt/project/eng_s6.py

## Read, in this order
1. /home/claude/english-core-mining-instructons-/outputs/prompts/ENG-S6-RULES.md, whole: E1 to E10 and S1 to S14. S9 to S14 were written after some of your chapters were sorted: looking for rows they change is part of your job.
2. /mnt/project/ENG-10-PATTERN-SORTING.md §3 (its Physics examples are history), §8 and §9.
3. Your chapters' sections of `W/S6-REVIEW.md` (codes used once, look-alike codes).
4. Your chapters' VERIFIED codes in /home/claude/vault/j/REGISTRY.csv (all fields).
5. Rows: `python3 T/eng_full.py <id> ...` prints a row whole with its scoring lines (send long output to a file under /tmp). /home/claude/vault/j/CLASSIFY.csv says which rows carry a code; a row whose instance is a shuffle or a repeat follows its origin.

## Decide
The codes are proved, so the burden is on a change: change only what E1 to E10 (with S1 to S14) require, never what is only a matter of taste. No quota for merges or for codes used once.
1. **Codes used once and look-alikes:** for each, is there another code of the same chapter and format group that one skill used the same way (E2, E3), or one prepared answer (E4, S2), would also serve? If yes, merge the newer into the older. If no, keep. Read the rows' scoring lines before you merge short or long answers.
2. **Codes with several rows:** does every row pass the same test? A row that does not is moved to the right code, or gets a new one.
3. **The list in your message:** rule every item.
4. **S9 to S14 sweep:** look through your chapters' extract and passage rows for demands those lines settle differently from the code they have (a purpose coded as reason, a repeated word coded as word meaning, a relationship coded as character, a line that "showcases" an attitude, "the role of" a person: detail when the lines state what the person does, character when the key gives a quality, inference when it is only hinted).
5. **Wording:** rewrite a name, asks_you_to, skeleton or trap only when it is wrong, when it would send a new question to the wrong code, when it copies a stem, a key or an extract (S6, S13, E10), or when an item of your list says so. Limits as before: name 12 words or fewer (letters, digits, spaces, commas, straight apostrophes, hyphens, brackets), asks_you_to starting "Asks you to", 30 words or fewer, note starting `skill=<word of E8's list>`; skeletons and traps name no row id, traps name year and paper.

## Do, all in the one unit named in your message (S6-REVIEW-n)
- **Rulings file** `L/<unit>__RULINGS.csv`, header `kind,code_a,code_b,rows,ruling,reason`, one line per item: kind = once, lookalike, list or sweep; ruling = keep, merge, move, split or reword; a one-line reason that names the rule or the scoring points. Every once and look-alike line of your chapters gets a line. Write it as you go.
- **Rewording:** full REGISTRY rows of the codes you change in `W/<unit>__REGISTRY.csv` (exact header of j/REGISTRY.csv, written with Python's csv module, every field you do not change copied exactly, issued_batch and first_instance kept), then `K6 registry --unit <unit>`. New codes (next free serial, issued_batch B09, status VERIFIED) go in the same file. Codes under chapters 07 to 25 are never promoted seeds.
- **Moves and splits:** `W/<unit>__DECISIONS.csv`, header `instance_id,code,cog_level,competency,difficulty,confidence`, only the origin rows that change (their other fields copied from j/CLASSIFY.csv unless wrong), then `K6 expand --unit <unit> --any`; it writes the ERRATA. A code left with no row: give it status SPLIT (its rows went to two codes) or use `alias` (they all went to one).
- **Merges:** `K6 alias --unit <unit> --from X --to Y --reason "<why ENG-10 §3.1 passes>"`, same chapter and same q_type only; if the q_types differ inside one format group, set X's q_type to Y's through the registry file first. Run merges after the moves, and check that both kinds of ERRATA are still in `W/<unit>__ERRATA.csv` and `W/<unit>__CLASSIFY.csv` afterwards (a later command must not have replaced an earlier one's rows; if it did, say so and put all changes through DECISIONS and `expand --any` instead).
- If `K6 check --unit <unit>` asks for a TODO file, `W/<unit>__TODO.csv` with the header only (or the ids you re-decided) serves.
- Nothing to change in the rows: then only the registry file and the rulings.
- Checks, until they pass: `K6 check --unit <unit>`; `python3 /home/claude/eng_gate.py check <unit> --stage OTHER`; `python3 T/eng_s6_rules.py <cc>` or the form the script's own usage line gives for a chapter; `python3 /home/claude/pyqkit.py validate /home/claude/vault | tail -3` (V14 may name a code only while your unit is not committed: say so).

## Return (at most 14 lines, plain text)
Items ruled (once, look-alike, list, sweep); merges with both codes; rows moved, from and to; new codes; codes reworded; what you kept against the list and why, in a few words; anything you could not settle; the check lines; the exact model ID your system prompt names.
