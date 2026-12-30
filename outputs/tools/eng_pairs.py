#!/usr/bin/env python3
"""eng_pairs.py - close wording, different codes (her prompt of 2026-12-23, steps 0.3 and B.4). Read only on the vault.

Lists every pair of origin rows of one chapter and one format group (MCQ / assertion-reason / written) whose stems
share 0.45 or more of their words (shared words / all words of the two, words of three letters or more, the same
word list eng_s6.py uses for repeats) but which carry different codes, in any years.

  python3 eng_pairs.py [--chapter 08]            the pairs, printed (all chapters without --chapter)
  python3 eng_pairs.py --chapter 08 --write      the pairs -> outputs/logs/s6eng/PAIRS-CH08.csv, with empty
                                                 ruling and reason columns; rulings already written are kept
                                                 (a pair that now shares one code stays with ruling "same")
  python3 eng_pairs.py --unruled                 pairs with no ruling on file, all chapters (0 lines = none)
  python3 eng_pairs.py --chapter 08 --unit S6-CH08-Y2322    before the commit (2026-12-29): the pairs as they will stand
                                                 with work/<unit>__CLASSIFY.csv, only those no ruling covers yet ->
                                                 work/PAIRS-<unit>.csv, for the sorting reader to rule
  python3 eng_pairs.py --chapter 08 --write --take S6-CH08-Y2322    as --write, and the reader's rulings are filed

ruling: "same" (the pair was given one code) or "different" (kept apart); reason: one line, by rules E1 to E10.
"""
import argparse, csv, importlib.util, json, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("eng_full", os.path.join(HERE, "eng_full.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
K, V = F.K, F.V
_s = importlib.util.spec_from_file_location("eng_s6", "/mnt/project/eng_s6.py")
S6 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S6)
OUT = os.path.join(json.load(open("/home/claude/eng_env.json"))["outputs"], "logs", "s6eng")
COLS = ["row_a", "row_b", "overlap", "code_a", "code_b", "ruling", "reason"]
LIMIT = 0.45


def group(q):
    return q if q in ("MCQ", "AR") else "written"


def pairs(chapter=None, unit=None):
    cls = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    if unit:
        with open(os.path.join(V, "work", f"{unit}__CLASSIFY.csv"), newline="", encoding="utf-8") as f:
            cls.update({r["instance_id"]: r["code"] for r in csv.DictReader(f)})
    pool = defaultdict(list)
    for r in K.table(V, "l1/INSTANCES.csv"):
        if r["rel"] == "origin" and r.get("vi_alt") != "y" and r["instance_id"] in cls and chapter in (None, r["chapter"]):
            pool[(r["chapter"], group(r["q_type"]))].append((r["instance_id"], S6.toks(r["stem"]), r["stem"]))
    out = []
    for key, L in sorted(pool.items()):
        L.sort()
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                a, b = L[i], L[j]
                if cls[a[0]] == cls[b[0]]:
                    continue
                u = len(a[1] | b[1])
                o = len(a[1] & b[1]) / u if u else 0
                if o >= LIMIT:
                    out.append({"chapter": key[0], "row_a": a[0], "row_b": b[0], "overlap": f"{o:.2f}",
                                "code_a": cls[a[0]], "code_b": cls[b[0]], "sa": a[2], "sb": b[2]})
    return out


def on_file(cc):
    p = os.path.join(OUT, f"PAIRS-CH{cc}.csv")
    if not os.path.exists(p):
        return {}
    with open(p, newline="", encoding="utf-8") as f:
        return {(r["row_a"], r["row_b"]): r for r in csv.DictReader(f)}


def write(cc, found, take=None):
    old = on_file(cc)
    p = os.path.join(V, "work", f"PAIRS-{take}.csv")
    if take and os.path.exists(p):
        with open(p, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                k = (r["row_a"], r["row_b"])
                if r["ruling"].strip() == "different" and r["reason"].strip() and not old.get(k, {}).get("ruling"):
                    old[k] = r
    cls = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    rows, keys = [], set()
    for x in found:
        k = (x["row_a"], x["row_b"])
        keys.add(k)
        o = old.get(k, {})
        rows.append({**{c: x.get(c, "") for c in COLS}, "ruling": "" if o.get("ruling") == "same" else o.get("ruling", ""),
                     "reason": "" if o.get("ruling") == "same" else o.get("reason", "")})
    for k, o in old.items():                      # a pair now on one code: kept as history, ruled same
        if k not in keys:
            rows.append({**o, "code_a": cls.get(k[0], ""), "code_b": cls.get(k[1], ""), "ruling": "same",
                         "reason": o["reason"] or "now one code"})
    rows.sort(key=lambda r: (r["row_a"], r["row_b"]))
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"PAIRS-CH{cc}.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return sum(1 for r in rows if not r["ruling"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chapter")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--unruled", action="store_true")
    ap.add_argument("--unit")
    ap.add_argument("--take")
    a = ap.parse_args()
    cc = a.chapter.zfill(2) if a.chapter else None
    found = pairs(cc, a.unit)
    if a.unit:
        old = on_file(cc)
        found = [x for x in found if not old.get((x["row_a"], x["row_b"]), {}).get("ruling")]
        with open(os.path.join(V, "work", f"PAIRS-{a.unit}.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
            w.writeheader()
            w.writerows({**{c: x.get(c, "") for c in COLS}, "ruling": "", "reason": ""} for x in found)
    if a.unruled:
        n = 0
        for x in found:
            o = on_file(x["chapter"]).get((x["row_a"], x["row_b"]))
            if not o or o["ruling"] != "different" or not o["reason"].strip():
                n += 1
                print(f"UNRULED {x['chapter']} {x['row_a']} ({x['code_a']}) · {x['row_b']} ({x['code_b']}) · {x['overlap']}")
        print(f"pairs {len(found)} · unruled {n}")
        sys.exit(1 if n else 0)
    for x in found:
        print(f"{x['row_a']} {x['code_a']} · {x['row_b']} {x['code_b']} · {x['overlap']}\n    A: {' '.join(x['sa'].split())}\n    B: {' '.join(x['sb'].split())}")
    print(f"pairs {len(found)}")
    if a.write:
        if not cc:
            sys.exit("--write needs --chapter")
        print(f"PAIRS-CH{cc}.csv written · {write(cc, found, a.take)} waiting for a ruling")


if __name__ == "__main__":
    main()
