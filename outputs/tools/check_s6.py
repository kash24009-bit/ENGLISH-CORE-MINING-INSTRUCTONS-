#!/usr/bin/env python3
"""check_s6.py - verification of committed S6 pattern-sorting units, English Core (step B of her prompt, 2026-12-23).
Ported 2026-12-23 from CHEMISTRY-MINING-INSTRUCTIONS outputs/tools/check_s6.py (her plan of 2026-12-12).

It only reads the vault, through the kit's own table() so ERRATA apply. It writes only under outputs/logs/s6eng/ and
a scratch copy under /tmp/s6check/. Every count it prints or writes is computed here from the vault's files.

  prepare <unit> [2]   B1 the two checks re-run on a scratch copy, B2 coverage, B3 the blind sample (round 2: a new
                       seed, after a codebook correction) -> <unit>__CHECKS.txt, <unit>__BLINDSHEET.md,
                       <unit>__BLIND-TEMPLATE.csv (round 2 files are <unit>-R2__...)
  compare <unit> [2]   the blind codes (<unit>__BLIND.csv) against the decisions (round 1: as first decided;
                       round 2: as the vault stands) -> <unit>__DISAGREE.csv
  proof <unit>         <unit>__PROOF.md from CHECKS, BLIND, ADJUDICATE of both rounds and PAIRS-CH<cc>.csv
                       (every disagreement and every close pair must be ruled)
  table                the verification table over every unit that has a PROOF, as markdown to stdout

Differences from the Chemistry edition: tables through table(); the blind sheet prints whole stems, options, case
summaries and scoring lines (eng_full.py) and points to outputs/prompts/ENG-S6-RULES.md; a second round with its own
seed, kept beside the first in the proof; the close pairs of eng_pairs.py are part of the proof.
Edition 2026-12-29 (2023 and 2022): units S6-CH<cc>-Y2322 with a seed base of their own; the table reads the rows
decided from CHECKS.txt when a unit's part files are gone (they live only on the machine that made them), and adds
each round of years up.
"""
import csv, importlib.util, io, json, math, os, random, re, shutil, subprocess, sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("eng_full", os.path.join(HERE, "eng_full.py"))
F = importlib.util.module_from_spec(_s)
_s.loader.exec_module(F)
K, VAULT = F.K, F.V
_s = importlib.util.spec_from_file_location("eng_s6_rules", os.path.join(HERE, "eng_s6_rules.py"))
R = importlib.util.module_from_spec(_s)
_s.loader.exec_module(R)
ENV = "/home/claude/eng_env.json"
S6 = "/mnt/project/eng_s6.py"
GATE = "/home/claude/eng_gate.py"
OUT = os.path.join(json.load(open(ENV))["outputs"], "logs", "s6eng")
RULES = os.path.join(json.load(open(ENV))["outputs"], "prompts", "ENG-S6-RULES.md")
SEED_BASE = {"": 20261223, "-Y2322": 20261229}  # seed of a unit = base * 1000 + chapter * 10 + round; written into every file


def seed_base(unit):
    return SEED_BASE[unit[len("S6-CH00"):]]


def rd(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def wr(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def done_dir(unit):
    d = os.path.join(VAULT, "work", "done", unit + "-OTHER")
    if not os.path.isdir(d):
        sys.exit(f"REFUSED: {d} not found (unit not committed)")
    return d


def chapter_of(unit):
    m = re.match(r"S6-CH(\d\d)", unit)
    if not m:
        sys.exit("REFUSED: unit must be S6-CH<cc> or S6-CH<cc>-<part>")
    return m.group(1)


def tag(unit, rnd):
    return unit if rnd == 1 else f"{unit}-R{rnd}"


def run(cmd, env=None):
    p = subprocess.run(cmd, capture_output=True, text=True, env=env)
    return (p.stdout + p.stderr).strip()


def scratch_checks(unit):
    """B1: re-run eng_s6.py check and eng_gate.py check on a scratch copy of the vault in which this unit's CLASSIFY
    rows (and every ERRATA row on them) are taken back out and its part files put back, as before its commit; each row of
    the CLASSIFY part file carries the code the vault gives it now, so a corrected chapter is checked as corrected."""
    d = done_dir(unit)
    root = f"/tmp/s6check/{unit}"
    if os.path.exists(root):
        shutil.rmtree(root)
    os.makedirs(root)
    sv = os.path.join(root, "vault")
    shutil.copytree(VAULT, sv, ignore=shutil.ignore_patterns("done"))
    os.makedirs(os.path.join(sv, "work"), exist_ok=True)
    cls = rd(os.path.join(d, f"{unit}__CLASSIFY.csv"))
    ids = {r["instance_id"] for r in cls}
    p = os.path.join(sv, "j", "CLASSIFY.csv")
    with open(p, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    keep = [rows[0]] + [r for r in rows[1:] if r[0] not in ids]
    removed = len(rows) - len(keep)
    with open(p, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(keep)
    p2 = os.path.join(sv, "l1", "ERRATA.csv")
    with open(p2, newline="", encoding="utf-8") as f:
        rows2 = list(csv.reader(f))
    h = rows2[0]
    fi, ri = h.index("file"), h.index("row_id")
    with open(p2, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(
            [h] + [r for r in rows2[1:] if not (r[fi] == "j/CLASSIFY.csv" and r[ri] in ids)])
    for fn in os.listdir(d):
        shutil.copy(os.path.join(d, fn), os.path.join(sv, "work", fn))
    now = {r["instance_id"]: r for r in K.table(VAULT, "j/CLASSIFY.csv")}
    with open(os.path.join(sv, "work", f"{unit}__CLASSIFY.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(cls[0]))
        w.writeheader()
        w.writerows({**r, **{k: now[r["instance_id"]][k] for k in ("code", "family", "cog_level", "competency",
                                                                  "difficulty", "confidence")}} for r in cls)
    ej = json.load(open(ENV))
    ej["vault"] = sv
    for k in ("outputs", "packs_dir", "logs_dir", "reports_dir"):
        ej[k] = os.path.join(root, "out", k)
        os.makedirs(ej[k], exist_ok=True)
    ep = os.path.join(root, "eng_env.json")
    json.dump(ej, open(ep, "w"))
    env = dict(os.environ, ENG_VAULT=sv, ENG_ENV=ep)
    a = run(["python3", S6, "check", "--unit", unit], env)
    b = run(["python3", GATE, "check", unit, "--stage", "OTHER"], env)
    shutil.rmtree(root)
    return removed, a, b


def coverage(unit):
    d = done_dir(unit)
    todo = [r["instance_id"] for r in rd(os.path.join(d, f"{unit}__TODO.csv"))]
    dec = rd(os.path.join(d, f"{unit}__DECISIONS.csv"))
    cls = rd(os.path.join(d, f"{unit}__CLASSIFY.csv"))
    reg = {r["code"]: r for r in K.table(VAULT, "j/REGISTRY.csv")}
    now = {r["instance_id"]: r["code"] for r in K.table(VAULT, "j/CLASSIFY.csv")}
    dec_ids = [r["instance_id"] for r in dec]
    missing = [i for i in todo if i not in set(dec_ids)]
    extra = [i for i in dec_ids if i not in set(todo)]
    dup = len(dec_ids) - len(set(dec_ids))
    pending = [r["instance_id"] for r in dec if not r["code"].strip() or "PENDING" in r["code"]]
    codes = {now[r["instance_id"]] for r in cls if r["instance_id"] in now}
    unknown = sorted(c for c in codes if c not in reg)
    badstat = sorted(f"{c}:{reg[c]['status']}" for c in codes if c in reg and reg[c]["status"] != "VERIFIED")
    unmerged = [r["instance_id"] for r in cls if r["instance_id"] not in now]
    out = [("rows on the TODO list", len(todo)), ("rows decided", len(dec_ids)),
           ("TODO rows without a decision", len(missing)), ("decisions not on the TODO list", len(extra)),
           ("duplicate decisions", dup), ("decisions PENDING or blank", len(pending)),
           ("codes these rows carry in the vault now", len(codes)), ("codes not in REGISTRY", len(unknown)),
           ("codes not VERIFIED (DRAFT, ALIAS, SPLIT)", len(badstat)), ("unit CLASSIFY rows", len(cls)),
           ("unit CLASSIFY rows not in the vault's CLASSIFY", len(unmerged))]
    broken = R.check(unit)[0]
    out.append(("English rules broken (eng_s6_rules.py: format group, skill tag, seeds, names, calibration)", len(broken)))
    ok = not (missing or extra or dup or pending or unknown or badstat or unmerged or broken) and len(todo) == len(dec_ids)
    return ok, out, {"broken": broken, "missing": missing, "extra": extra, "pending": pending, "unknown": unknown, "badstat": badstat,
                     "unmerged": unmerged[:20]}, todo


def prepare(unit, rnd):
    os.makedirs(OUT, exist_ok=True)
    cc = chapter_of(unit)
    t = tag(unit, rnd)
    removed, a, b = scratch_checks(unit)
    ok_cov, cov, detail, todo = coverage(unit)
    a_pass, b_pass = "CHECK PASS" in a, "CHECK PASS" in b
    seed = seed_base(unit) * 1000 + int(cc) * 10 + rnd
    n = max(8, math.ceil(0.10 * len(todo)))
    pool = sorted(todo)
    if rnd > 1:                                   # a second sample never repeats a row of the first
        seen = {r["instance_id"] for r in rd(os.path.join(OUT, f"{unit}__BLIND.csv"))}
        pool = [i for i in pool if i not in seen]
    sample = sorted(random.Random(seed).sample(pool, min(n, len(pool))))
    with open(os.path.join(OUT, f"{t}__CHECKS.txt"), "w", encoding="utf-8") as f:
        f.write(f"unit {unit} · round {rnd}\nscratch: this unit's {removed} CLASSIFY rows taken back out, part files restored\n")
        f.write(f"B1 eng_s6.py check: {'PASS' if a_pass else 'FAIL'}\n  {a.splitlines()[-1] if a else ''}\n")
        f.write(f"B1 eng_gate.py check: {'PASS' if b_pass else 'FAIL'}\n  " + " | ".join(
            l.strip() for l in b.splitlines() if "CHECK" in l or "validate" in l)[:400] + "\n")
        f.write(f"B2 coverage: {'PASS' if ok_cov else 'FAIL'}\n")
        for k, v in cov:
            f.write(f"  {k}: {v}\n")
        for k, v in detail.items():
            if v:
                f.write(f"  {k}: {v}\n")
        f.write(f"B3 seed {seed} · rows decided {len(todo)} · sample {len(sample)} (10% rounded up, at least 8"
                + ("; rows of the first sample left out" if rnd > 1 else "") + ")\n")
        f.write("  " + " ".join(sample) + "\n")
    reg = [r for r in K.table(VAULT, "j/REGISTRY.csv") if r["chapter"] == cc and r["status"] == "VERIFIED"]
    buf = io.StringIO()
    with redirect_stdout(buf):
        T, seen_cases = F.tables(), set()
        for i in sample:
            F.show(i, T, seen_cases)
    with open(os.path.join(OUT, f"{t}__BLINDSHEET.md"), "w", encoding="utf-8") as f:
        f.write(f"# {t} blind sheet · seed {seed} · {len(sample)} rows · decisions hidden\n\n")
        f.write(f"Read {RULES} first (rules E1 to E10), then ENG-10 §3; where they differ, E1 to E10 win.\n")
        f.write("Give each row one VERIFIED code below, or NONE if no code passes the test. Stems, options, case summaries "
                "and scoring lines are printed whole.\n\n## Codebook of the chapter\n")
        for r in reg:
            f.write(f"- {r['code']} · {r['q_type']} · {r['family']} · {r['name']} · {r['asks_you_to']} · skeleton: {r['skeleton']}\n")
        f.write("\n## Rows\n\n" + buf.getvalue())
    wr(os.path.join(OUT, f"{t}__BLIND-TEMPLATE.csv"), ["instance_id", "blind_code", "confidence", "reason"],
       [[i, "", "", ""] for i in sample])
    print(f"{t}: B1 eng_s6 {'PASS' if a_pass else 'FAIL'} · B1 gate {'PASS' if b_pass else 'FAIL'} · "
          f"B2 coverage {'PASS' if ok_cov else 'FAIL'} ({len(todo)} on TODO, {len(todo) - len(detail['missing'])} decided) · "
          f"B3 seed {seed}, sample {len(sample)}")


def compare(unit, rnd):
    t = tag(unit, rnd)
    bl = rd(os.path.join(OUT, f"{t}__BLIND.csv"))
    want = [r["instance_id"] for r in rd(os.path.join(OUT, f"{t}__BLIND-TEMPLATE.csv"))]
    if sorted(r["instance_id"] for r in bl) != sorted(want):
        sys.exit("REFUSED: the blind file does not cover exactly the sampled rows")
    if rnd == 1:
        fc = {r["instance_id"]: r["code"] for r in rd(os.path.join(done_dir(unit), f"{unit}__DECISIONS.csv"))}
    else:
        fc = {r["instance_id"]: r["code"] for r in K.table(VAULT, "j/CLASSIFY.csv")}
    dis = [r for r in bl if r["blind_code"].strip() != fc.get(r["instance_id"], "?")]
    wr(os.path.join(OUT, f"{t}__DISAGREE.csv"), ["instance_id", "first_code", "blind_code", "blind_reason"],
       [[r["instance_id"], fc.get(r["instance_id"], "?"), r["blind_code"], r["reason"]] for r in dis])
    agree = len(bl) - len(dis)
    print(f"{t}: blind {agree} of {len(bl)} · disagree {len(dis)} · agreement {100.0 * agree / len(bl):.1f}%")
    reg = {r["code"]: r["name"] for r in K.table(VAULT, "j/REGISTRY.csv")}
    for r in dis:
        a, b = fc.get(r["instance_id"], "?"), r["blind_code"].strip()
        print(f"  {r['instance_id']}: first {a} ({reg.get(a, '?')}) · blind {b} ({reg.get(b, '?')}) · {r['reason']}")


def round_text(unit, rnd):
    t = tag(unit, rnd)
    if not os.path.exists(os.path.join(OUT, f"{t}__BLIND.csv")):
        return None
    checks = open(os.path.join(OUT, f"{t}__CHECKS.txt"), encoding="utf-8").read()
    bl = rd(os.path.join(OUT, f"{t}__BLIND.csv"))
    dis = rd(os.path.join(OUT, f"{t}__DISAGREE.csv"))
    adp = os.path.join(OUT, f"{t}__ADJUDICATE.csv")
    adj = {r["instance_id"]: r for r in rd(adp)} if os.path.exists(adp) else {}
    unruled = [r["instance_id"] for r in dis if r["instance_id"] not in adj]
    if unruled:
        sys.exit(f"REFUSED: disagreements without a ruling in {t}: {unruled}")
    if not os.path.exists(adp):
        wr(adp, ["instance_id", "first_code", "blind_code", "ruling_code", "first_was", "reason", "evidence"], [])
    fixes = [r for r in adj.values() if r["first_was"].strip().lower() == "wrong"]
    agree = len(bl) - len(dis)
    seed = re.search(r"B3 seed (\d+)", checks).group(1)
    allpass = all(x in checks for x in ("eng_s6.py check: PASS", "eng_gate.py check: PASS", "B2 coverage: PASS"))
    L = [f"## Round {rnd}", "", f"- Seed: {seed} (Python random.Random(seed).sample over the sorted TODO ids"
         + (", the first sample's rows left out)" if rnd > 1 else ")"),
         f"- Sample size: {len(bl)}", f"- Agreement: {agree} of {len(bl)} = {100.0 * agree / len(bl):.1f}%",
         f"- Disagreements: {len(dis)} · decision ruled wrong: {len(fixes)}",
         f"- Checks: {'all PASS' if allpass else 'NOT ALL PASS'}", "", "Check results", "```", checks.rstrip(), "```", "",
         "Disagreements and rulings (rules E1 to E10)"]
    if not dis:
        L.append("None.")
    for r in dis:
        a = adj[r["instance_id"]]
        L.append(f"- {r['instance_id']}: first {r['first_code']}, blind {r['blind_code']} -> ruling {a['ruling_code']} "
                 f"(first decision {a['first_was']}). {a['reason']} Evidence: {a['evidence']}")
    return "\n".join(L), agree, len(bl), len(dis), len(fixes), allpass


def proof(unit):
    cc = chapter_of(unit)
    pp = os.path.join(OUT, f"PAIRS-CH{cc}.csv")
    if not os.path.exists(pp):
        sys.exit(f"REFUSED: {pp} is missing: run eng_pairs.py --chapter {cc} --write")
    pairs = rd(pp)
    open_pairs = [r for r in pairs if not r["ruling"].strip() or not r["reason"].strip()]
    if open_pairs:
        sys.exit(f"REFUSED: {len(open_pairs)} close pair(s) without a ruling in {pp}")
    rounds = [x for x in (round_text(unit, 1), round_text(unit, 2)) if x]
    if not rounds:
        sys.exit("REFUSED: no blind file")
    with open(os.path.join(OUT, f"{unit}__PROOF.md"), "w", encoding="utf-8") as f:
        f.write(f"# {unit} · S6 verification proof\n\n")
        f.write("- Summary: blind " + " ; ".join(f"{r[1]} of {r[2]}" for r in rounds)
                + f" · fixes {sum(r[4] for r in rounds)} · close pairs ruled {len(pairs)} (made one code "
                  f"{sum(1 for r in pairs if r['ruling'] == 'same')}, kept apart {sum(1 for r in pairs if r['ruling'] != 'same')})\n\n")
        f.write("\n\n".join(r[0] for r in rounds))
        f.write(f"\n\n## Close pairs (eng_pairs.py, word overlap 0.45 or more, different codes)\n"
                f"{len(pairs)} pair(s), every one ruled: outputs/logs/s6eng/PAIRS-CH{cc}.csv\n")
    print(f"{unit}: PROOF written · " + " ; ".join(f"round {i}: blind {r[1]} of {r[2]}, disagreements {r[3]}, fixes {r[4]}, "
          f"checks {'PASS' if r[5] else 'FAIL'}" for i, r in enumerate(rounds, 1)) + f" · pairs ruled {len(pairs)}")


def decided(unit):
    """rows decided in a unit, from its CHECKS file (written from the part files at `prepare`)"""
    t = open(os.path.join(OUT, f"{unit}__CHECKS.txt"), encoding="utf-8").read()
    return int(re.search(r"^  rows decided: (\d+)$", t, re.M).group(1))


def table():
    names = {r["chapter"]: r["name"] for r in chapter_names()}
    units = [fn[:-len("__PROOF.md")] for fn in os.listdir(OUT) if fn.endswith("__PROOF.md")]
    grand = [0] * 7
    for suffix, years in (("", "2024 to 2026 and the 2026-27 sample paper"), ("-Y2322", "2023 and 2022")):
        mine = sorted(u for u in units if u[len("S6-CH00"):] == suffix)
        if not mine:
            continue
        print(f"### Rows of {years}\n")
        print("| Chapter | Unit | Rows decided | Blind sample | Blind agreement | Second sample | Disagreements | Fixes | Close pairs ruled | Checks |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        tot = [0] * 7
        for u in mine:
            cc = chapter_of(u)
            r1, r2 = round_text(u, 1), round_text(u, 2)
            dec = decided(u)
            np_ = int(re.search(r"close pairs ruled (\d+)", open(os.path.join(OUT, f"{u}__PROOF.md"), encoding="utf-8").read()).group(1))
            second = f"{r2[1]} of {r2[2]}" if r2 else "-"
            dis, fx = r1[3] + (r2[3] if r2 else 0), r1[4] + (r2[4] if r2 else 0)
            ok = r1[5] and (not r2 or r2[5])
            for k, v in enumerate((dec, r1[2], r1[1], r2[2] if r2 else 0, r2[1] if r2 else 0, dis, fx)):
                tot[k] += v
                grand[k] += v
            print(f"| {cc} {names.get(cc, '')} | {u} | {dec} | {r1[2]} | {r1[1]} of {r1[2]} = {100.0 * r1[1] / r1[2]:.1f}% | {second} | "
                  f"{dis} | {fx} | {np_} | {'all PASS' if ok else 'NOT ALL PASS'} |")
        total("All", tot)
        print()
    total("All years", grand)


def total(name, t):
    if t[1]:
        print(f"{'| ' + name + ' | |' if name == 'All' else name + ':'} {t[0]}{' |' if name == 'All' else ' rows decided, blind sample'} {t[1]}"
              + (f" | {t[2]} of {t[1]} = {100.0 * t[2] / t[1]:.1f}% | " + (f"{t[4]} of {t[3]}" if t[3] else "-") + f" | {t[5]} | {t[6]} | | |"
                 if name == "All" else f", agreement {t[2]} of {t[1]} = {100.0 * t[2] / t[1]:.1f}%, disagreements {t[5]}, fixes {t[6]}."))


def chapter_names():
    out = {}
    for s in K.table(VAULT, "j/SYLLABUS.csv"):
        out.setdefault(s["chapter"], {"chapter": s["chapter"], "name": s.get("chapter_name") or s.get("chapter_title") or ""})
    return list(out.values())


if __name__ == "__main__":
    a = sys.argv[1:]
    rnd = int(a[2]) if len(a) == 3 and a[2].isdigit() else 1
    if a and a[0] in ("prepare", "compare") and len(a) in (2, 3):
        {"prepare": prepare, "compare": compare}[a[0]](a[1], rnd)
    elif a and a[0] == "proof" and len(a) == 2:
        proof(a[1])
    elif a == ["table"]:
        table()
    else:
        sys.exit(__doc__)
