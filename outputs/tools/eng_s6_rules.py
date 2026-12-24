#!/usr/bin/env python3
"""eng_s6_rules.py - the English rules a script can check on one S6 unit (E3, E5, E7, E8, E10 and the calibration
pairs of her prompt of 2026-12-23). Read only. Run it after `eng_s6.py registry` and the DECISIONS file, before the commit.

  python3 eng_s6_rules.py S6-CH08

Reads work/<unit>__DECISIONS.csv (or work/done/<unit>-OTHER/ once committed) and the REGISTRY as it stands.
"""
import csv, importlib.util, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("eng_full", os.path.join(HERE, "eng_full.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
K, V = F.K, F.V
SKILLS = ("detail inference word-meaning tone purpose main-idea device evidence-line data comparison evaluation "
          "application character theme incident format other").split()
SAME = [("2026-121-Q11-i", "2024-141-Q11-i"), ("2026-113-Q10-iii", "2024-141-Q10-ii"),
        ("2026C-171-Q10-i", "2024C-1S3-Q10-iii"), ("2026-141-Q10-vi", "2025-171-Q10-v"),
        ("2026-133-Q10-i", "2025C-1S2-Q10-i"), ("2025-121-Q09B-i", "2024-141-Q09A-i")]
DIFFERENT = [("2026-152-Q10-i", "2026-133-Q10-i")]


def group(q):
    return q if q in ("MCQ", "AR") else "written"


def skill_of(g):
    m = re.match(r"skill=([a-z-]+)\b", (g.get("note") or "").strip())
    return m.group(1) if m else ""


def code_problems(c, g):
    p = []
    if g["status"] != "VERIFIED":
        p.append(f"{c}: status {g['status']}")
    if skill_of(g) not in SKILLS:
        p.append(f"{c}: note must start skill=<one word of the E8 list> (now '{(g.get('note') or '')[:40]}')")
    if int(g["chapter"]) >= 7 and g["issued_batch"] == "seed":
        p.append(f"{c}: a promoted seed in chapters 07-25 (E7)")
    end = {"MCQ": "(MCQ)", "AR": "(A-R)"}.get(group(g["q_type"]))
    if end and not g["name"].strip().endswith(end):
        p.append(f"{c}: name must end {end}")
    if not end and re.search(r"\((MCQ|A-R)\)$", g["name"].strip()):
        p.append(f"{c}: a written code named as {g['name'].strip()[-5:]}")
    if re.match(r"FAM-\d\d-01 ", g["family"]) and int(g["chapter"]) >= 7:
        p.append(f"{c}: family {g['family']} is the seeds' whole-text family (E8)")
    if re.search(r"\b(20\d\d|SQP2627)C?-\w+-Q\d", g["name"] + " " + g["skeleton"] + " " + g["asks_you_to"]):
        p.append(f"{c}: a row id inside the name, asks_you_to or skeleton")
    return p


def check(unit):
    p = os.path.join(V, "work", f"{unit}__DECISIONS.csv")
    if not os.path.exists(p):
        p = os.path.join(V, "work", "done", f"{unit}-OTHER", f"{unit}__DECISIONS.csv")
    with open(p, newline="", encoding="utf-8") as f:
        dec = {r["instance_id"].strip(): r["code"].strip() for r in csv.DictReader(f)}
    vault = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    if "/done/" in p:                                  # committed: the vault's codes count, corrections included
        dec = {i: vault.get(i, c) for i, c in dec.items()}
    codes = {**vault, **dec}
    I = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
    reg = {r["code"]: r for r in K.table(V, "j/REGISTRY.csv")}
    bad, n = [], Counter()
    for i, c in dec.items():
        g = reg.get(c)
        if not g:
            bad.append(f"{i}: code {c} not in REGISTRY")
            continue
        n[c] += 1
        if group(g["q_type"]) != group(I[i]["q_type"]):
            bad.append(f"{i}: a {group(I[i]['q_type'])} row on a {group(g['q_type'])} code {c} (E8)")
    for c in sorted(n):
        bad += code_problems(c, reg[c])
    for a, b in SAME:
        if a in codes and b in codes and (a in dec or b in dec) and codes[a] != codes[b]:
            bad.append(f"calibration: {a} ({codes[a]}) and {b} ({codes[b]}) must share a code")
    for a, b in DIFFERENT:
        if a in codes and b in codes and (a in dec or b in dec) and codes[a] == codes[b]:
            bad.append(f"calibration: {a} and {b} must not share {codes[a]}")
    fam = defaultdict(set)
    for c in n:
        fam[reg[c]["family"]].add(c)
    return bad, len(dec), n, fam


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    bad, rows, n, fam = check(sys.argv[1])
    for x in bad:
        print("  x " + x)
    print(f"{'RULES FAIL' if bad else 'RULES PASS'} {sys.argv[1]}: {rows} rows on {len(n)} codes in {len(fam)} families; "
          f"codes used once {sum(1 for v in n.values() if v == 1)}")
    sys.exit(2 if bad else 0)


if __name__ == "__main__":
    main()
