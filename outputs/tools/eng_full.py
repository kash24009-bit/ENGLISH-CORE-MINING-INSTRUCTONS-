#!/usr/bin/env python3
"""eng_full.py - one row or several, printed whole (her prompt of 2026-12-23, step 0.3; rule E9). Read only.

  python3 eng_full.py <instance_id> [...]     full stem, options, givens, unknown, extra, case summary, figure and
                                              scoring lines (a shuffle prints its origin's lines); nothing is cut
  python3 eng_full.py --unit S6-CH08          every row on work/S6-CH08__TODO.csv
  python3 eng_full.py --unit S6-CH08 --cut    only that unit's rows whose sheet line or scoring lines show "~"

Tables are read through the kit's own table(), so ERRATA apply.
"""
import csv, importlib.util, os, sys

V = os.environ.get("ENG_VAULT", "/home/claude/vault")
KIT = os.environ.get("ENG_KIT", "/home/claude/pyqkit.py")
_s = importlib.util.spec_from_file_location("pyqkit", KIT)
K = importlib.util.module_from_spec(_s)
_s.loader.exec_module(K)


def tables():
    I = {r["instance_id"]: r for r in K.table(V, "l1/INSTANCES.csv")}
    steps, figs = {}, {}
    for s in K.table(V, "l1/STEP-AWARDS.csv"):
        steps.setdefault(s["instance_id"], []).append(s)
    for f in K.table(V, "l1/FIGURES.csv"):
        figs.setdefault(f["instance_id"], []).append(f)
    cases = {c["case_id"]: c for c in K.table(V, "l1/CASES.csv")}
    return I, steps, figs, cases


def one_line(s):
    return " ".join((s or "").split())


def show(iid, T, seen_cases):
    I, steps, figs, cases = T
    r = I.get(iid)
    if not r:
        print(f"## {iid}: no such row\n")
        return
    L = steps.get(iid, [])
    src = iid
    if not L and r["rel"] == "shuffle":
        src = r["rel_to"]
        L = steps.get(src, [])
    total = sum(K.fnum(s["marks"]) or 0 for s in L)
    mk = r["marks_part"] or f"none printed on the part (question {r['q_marks_printed']}); its lines add up to {total:g}"
    print(f"## {iid} · {r['year']} {r['exam']} · {r['q_type']} · chapter {r['chapter']} {r['topic_id']} · marks: {mk}"
          + (f" · shuffle of {r['rel_to']}" if r["rel"] == "shuffle" else ""))
    print("STEM: " + one_line(r["stem"]))
    for k, lab in (("options", "OPTIONS"), ("givens", "GIVENS"), ("unknown", "ASKS"), ("extra", "EXTRA")):
        if one_line(r[k]):
            print(f"{lab}: {one_line(r[k])}")
    if r["case_id"] and r["case_id"] in cases:
        if r["case_id"] in seen_cases:
            print(f"CASE {r['case_id']}: as above")
        else:
            seen_cases.add(r["case_id"])
            print(f"CASE {r['case_id']}: {one_line(cases[r['case_id']]['context'])}")
    for f in figs.get(iid, []):
        print(f"FIGURE {f['figure_id']}: {one_line(f['description'])}" + (f" · values: {one_line(f['values'])}" if f["values"] else ""))
    print("LINES" + (f" (from {src})" if src != iid else "") + ":" + ("" if L else " none"))
    for s in L:
        print(f"  {s['marks'] or '-':>4} {s['step_kind']}: {one_line(s['step_text'])}"
              + (f" | ALSO ACCEPTED: {one_line(s['alt_accepted'])}" if s["alt_accepted"] else "")
              + (f" | {s['provenance']}" if s["provenance"] and s["provenance"] != "PRINTED" else ""))
    if one_line(r["note"]):
        print("NOTE: " + one_line(r["note"]))
    print()


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    T = tables()
    if a[0] == "--unit":
        W = os.path.join(V, "work")
        with open(os.path.join(W, f"{a[1]}__TODO.csv"), newline="", encoding="utf-8") as f:
            ids = [r["instance_id"] for r in csv.DictReader(f)]
        if "--cut" in a:
            cut = {ln[2:].split(" · ", 1)[0] for ln in open(os.path.join(W, f"{a[1]}__SHEET.md"), encoding="utf-8")
                   if ln.startswith("- ") and "~" in ln}
            ids = [i for i in ids if i in cut or any(len(one_line(s["step_text"])) > 160 or len(one_line(s["alt_accepted"])) > 120
                                                     for s in T[1].get(i, []))]
    else:
        ids = a
    seen = set()
    for i in ids:
        show(i, T, seen)
    print(f"({len(ids)} row(s))")


if __name__ == "__main__":
    main()
