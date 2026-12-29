#!/usr/bin/env python3
"""eng_codes.py - the VERIFIED codes of one chapter, printed whole, with the origin rows each holds in every year
(her pattern phase of 2026-12-29: 2023 and 2022 join the codes of 2024 to 2026). Read only.

  python3 eng_codes.py 08              every VERIFIED code of chapter 08
  python3 eng_codes.py EN-08-012 ...   only these codes
"""
import importlib.util, os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("eng_full", os.path.join(HERE, "eng_full.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
K, V = F.K, F.V


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    code = {r["instance_id"]: r["code"] for r in K.table(V, "j/CLASSIFY.csv")}
    rows = defaultdict(lambda: defaultdict(list))
    for r in K.table(V, "l1/INSTANCES.csv"):
        if r["rel"] == "origin" and r["instance_id"] in code:
            rows[code[r["instance_id"]]][r["year"]].append(r["instance_id"])
    reg = K.table(V, "j/REGISTRY.csv")
    pick = [g for g in reg if g["status"] == "VERIFIED" and (g["code"] in a or g["chapter"] == a[0].zfill(2))]
    for g in pick:
        print(f"## {g['code']} · {g['q_type']} · {g['family']} · {g['name']}")
        for k in ("asks_you_to", "skeleton", "traps", "note"):
            print(f"{k}: {g[k]}")
        for y in sorted(rows[g["code"]], reverse=True):
            print(f"  {y}: " + " ".join(sorted(rows[g["code"]][y])))
        print()
    if a[0].isdigit():
        used = sorted(g["code"] for g in reg if g["chapter"] == a[0].zfill(2))
        fam = sorted({g["family"] for g in reg if g["chapter"] == a[0].zfill(2)})
        print(f"({len(pick)} VERIFIED codes; highest number ever used in the chapter: {used[-1] if used else 'none'}; "
              f"families: {'; '.join(fam) or 'none'})")


if __name__ == "__main__":
    main()
