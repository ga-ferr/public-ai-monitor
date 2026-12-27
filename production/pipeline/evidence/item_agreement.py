"""Agreement between two blind codings of the evidence, item by item (production/method/evidence-scale.md, section 7).

    python -I -X utf8 production/pipeline/evidence/item_agreement.py --sheets KIT [--a FOLDER] [--b FOLDER] [--write FOLDER] [--draws N]

KIT is the folder with the coders' sheets (batch-N-sheet.csv: which record each row stands for). Each coder's answers are
evidence-items-batch-N.csv in a folder of its own: by default Google Gemini 4 Neon's in production/review/gemini, and Anthropic Claude's
in production/review/m3-items-output-claude. Agreement between them is agreement between two model families, not human validation.

Which records. item_records.csv lists the 162 ATRS records. PRIMARY is the 126 that played no part in writing the rules; APART is the 36
that did (`helped_write_rules`). They are never pooled. A row of a sheet whose record is not among the 162 is set aside and counted: the kit
mixes in records of its own to test the coders. This script reads no key to them, and does not say how a coder did on them.

Pairing the items. A record can have several items, and the coders number them freely. Within each record the items are paired so that the
sum of likeness is highest: 4 where the quotes overlap (one holds the other, or they share a run of five words), 2 for the same kind, 1 for
the same outcome, a half for the same tester. Items that share neither a quote nor a kind are not paired. An item without a partner is a
disagreement on whether there is an item. The pairing leans on kind, outcome and tester, so agreement on those three is best read in the
figures on ALL items, where an item without a partner counts.

The figures, for each set of records
    records    has_evidence, evaluation (one or more is reported), rule_c (the class) and level (rule A), worked out from each coder's
               items by adopted_scale.py, and items (how many)
    all items  each field over every item that either coder has: where one has none, its value is "(no item)"
    paired     the same over the paired items only
A field that neither coder fills (na and na) is no agreement on it, and is left out of its units. For each figure: the units, the share with
the same value, Krippendorff's alpha for nominal values (common/stats.py) with a 95% percentile bootstrap interval that draws whole records,
and Gwet's AC1, which does not fall when one value dominates. Alpha is blank where only one value occurs.

--write puts agreement.csv and disagreements.csv, one row for each value on which the coders differ, in FOLDER. Seeded. Stdlib only.
"""
import argparse
import csv
import itertools
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(ROOT)]
import adopted_scale  # noqa: E402
from production.pipeline.common import stats  # noqa: E402
from production.pipeline.common.textnorm import quote_norm  # noqa: E402

RECORDS = Path(__file__).resolve().parent / "item_records.csv"
A, B = ROOT / "production/review/gemini", ROOT / "production/review/m3-items-output-claude"
PRIMARY, APART = "primary: 126 records that played no part in the rules", "apart: 36 records that helped to write the rules"
FIELDS = ("kind", "design", "outcome", "effect", "direction_of_effect", "measurement", "control_variables", "replication", "cost_reported", "setting", "figure",
          "tester", "publication", "evidence_date")
BY_RECORD = ("has_evidence", "evaluation", "rule_c", "level", "items")
NO_ITEM = "(no item)"
FIGURES = ["records", "level", "field", "units", "same", "share_same", "alpha", "alpha_low", "alpha_high", "ac1"]
DIFFERENCES = ["records", "record_id", "level", "field", "value_a", "value_b", "quote_a", "quote_b"]
DRAWS, SEED, MOST_ITEMS = 2000, 20261226, 7


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def sets(path=RECORDS):
    """{record id: PRIMARY or APART}."""
    return {r["record_id"]: APART if r["helped_write_rules"] == "yes" else PRIMARY for r in read(path)}


def sheet_rows(folder):
    """{row of a sheet: record id}."""
    out = {}
    for p in sorted(Path(folder).glob("batch-*-sheet.csv")):
        for r in read(p):
            if out.setdefault(r["row"], r["record"]) != r["record"]:
                raise ValueError(f"row {r['row']} stands for two records")
    if not out:
        raise ValueError(f"no sheets in {folder}")
    return out


def answers(folder, record_of, known):
    """({record id: its items}, the number of other records set aside). Every record has to be answered; 'none' gives an empty list."""
    given = defaultdict(list)
    for p in sorted(Path(folder).glob("evidence-items-batch-*.csv")):
        for r in read(p):
            if r["row"] not in record_of:
                raise ValueError(f"{p.name}: no sheet has row {r['row']!r}")
            given[record_of[r["row"]]].append(r)
    if gone := sorted(set(record_of.values()) - set(given)):
        raise ValueError(f"{folder}: {len(gone)} record(s) without an answer, {gone[0]} first")
    out = {}
    for rid, rows in given.items():
        real = [r for r in rows if r["kind"] != "none"]
        if len(real) not in (0, len(rows)) or (not real and len(rows) > 1):
            raise ValueError(f"{folder}: {rid} has 'none' beside other rows")
        if len(real) > MOST_ITEMS:
            raise ValueError(f"{folder}: {rid} has {len(real)} items, more than can be paired")
        if rid in known:
            out[rid] = real
    if gone := sorted(set(known) - set(out)):
        raise ValueError(f"{len(gone)} of the records are on no sheet, {gone[0]} first")
    return out, len(set(given) - set(known))


# ------------------------------------------------------------------------------------------------------------- pairing
def overlap(a, b):
    x, y = (re.findall(r"\w+", quote_norm(q).lower()) for q in (a, b))
    if not x or not y:
        return False
    runs = lambda w: {tuple(w[i:i + 5]) for i in range(len(w) - 4)}  # noqa: E731
    short, long_ = sorted((" ".join(x), " ".join(y)), key=len)
    return f" {short} " in f" {long_} " or bool(runs(x) & runs(y))


def likeness(a, b):
    near, kind = overlap(a["quote"], b["quote"]), a["kind"] == b["kind"]
    return 0 if not (near or kind) else 4 * near + 2 * kind + (a["outcome"] == b["outcome"]) + 0.5 * (a["tester"] == b["tester"])


def pair(mine, theirs):
    """[(item or None, item or None)]: the pairing with the highest sum of likeness, the first of equals."""
    turned = len(mine) > len(theirs)
    few, many = (theirs, mine) if turned else (mine, theirs)
    like = [[likeness(a, b) for b in many] for a in few]
    best = max(itertools.permutations(range(len(many)), len(few)), key=lambda p: sum(like[i][j] for i, j in enumerate(p)), default=())
    out, left = [], set(range(len(many)))
    for i, j in enumerate(best):
        if like[i][j]:
            out.append((few[i], many[j]))
            left.discard(j)
        else:
            out.append((few[i], None))
    out += [(None, many[j]) for j in sorted(left)]
    return [(b, a) for a, b in out] if turned else out


# ------------------------------------------------------------------------------------------------------------- figures
def by_record(items):
    levels = [adopted_scale.sms(r) for r in items]
    return {"has_evidence": "yes" if items else "no", "evaluation": "yes" if any(r["kind"] == "evaluation" for r in items) else "no",
            "rule_c": adopted_scale.grade_c(items), "level": max(levels, default="") or "none", "items": str(len(items))}


def units(a, b, wanted):
    """{(level, field): {record: [(value of A, value of B, item of A, item of B)]}} for the records in `wanted`."""
    out = {(lv, f): defaultdict(list) for lv, fs in (("records", BY_RECORD), ("all items", FIELDS), ("paired items", FIELDS)) for f in fs}
    for rid in wanted:
        x, y = by_record(a[rid]), by_record(b[rid])
        for f in BY_RECORD:
            out["records", f][rid].append((x[f], y[f], None, None))
        for i, j in pair(a[rid], b[rid]):
            for f in FIELDS:
                u, v = (NO_ITEM if k is None else k[f] for k in (i, j))
                if {u, v} <= {"na", NO_ITEM}:
                    continue
                out["all items", f][rid].append((u, v, i, j))
                if i and j:
                    out["paired items", f][rid].append((u, v, i, j))
    return out


def figure(by_rid, draws, seed):
    """The figures of one field. The bootstrap draws records, each with all its items."""
    cells = {rid: Counter((u, v) for u, v, *_ in us) for rid, us in by_rid.items() if us}
    whole = sum(cells.values(), Counter())
    n, same = sum(whole.values()), sum(k for (u, v), k in whole.items() if u == v)
    point, rng, found = stats.alpha(whole), random.Random(seed), []
    alike = Counter(frozenset(c.items()) for c in cells.values())            # records with the same cells are drawn as one kind
    kinds = [dict(k) for k in sorted(alike, key=lambda k: repr(sorted(k)))]
    often = [alike[frozenset(k.items())] for k in kinds]
    for _ in range(draws if point is not None else 0):
        drawn = Counter()
        for k, times in Counter(rng.choices(range(len(kinds)), often, k=len(cells))).items():
            for pair_, w in kinds[k].items():
                drawn[pair_] += w * times
        value = stats.alpha(drawn)
        if value is not None:
            found.append(value)
    found.sort()
    at = lambda q: found[min(len(found) - 1, int(q * len(found)))] if found else None  # noqa: E731
    ac1 = stats.ac1(whole) if n else None
    show = lambda x: "" if x is None else f"{x:.3f}"  # noqa: E731
    return {"units": n, "same": same, "share_same": show(same / n) if n else "", "alpha": show(point), "alpha_low": show(at(0.025)), "alpha_high": show(at(0.975)), "ac1": show(ac1)}


def compare(a, b, groups, draws=DRAWS):
    """(rows of agreement.csv, rows of disagreements.csv), PRIMARY first."""
    figures, differ = [], []
    for name in (PRIMARY, APART):
        wanted = sorted(r for r, g in groups.items() if g == name)
        for (level, field), by_rid in units(a, b, wanted).items():
            figures.append({"records": name, "level": level, "field": field, **figure(by_rid, draws, SEED)})
            if level != "paired items":
                differ += [{"records": name, "record_id": rid, "level": level, "field": field, "value_a": u, "value_b": v, "quote_a": i["quote"] if i else "",
                            "quote_b": j["quote"] if j else ""} for rid, us in by_rid.items() for u, v, i, j in us if u != v]
    return figures, sorted(differ, key=lambda r: (r["records"] != PRIMARY, r["record_id"], r["level"] != "records"))


def show(figures):
    out = []
    for name in (PRIMARY, APART):
        out.append(f"\n{name}")
        for level in ("records", "all items", "paired items"):
            out.append(f"  {level:<22}{'units':>6}{'same':>8}{'alpha':>8}  95% interval     AC1")
            out += [f"    {r['field']:<20}{r['units']:>6}{r['share_same']:>8}{r['alpha'] or '-':>8}  {r['alpha_low'] or '-':>6} to {r['alpha_high'] or '-':<6}{r['ac1'] or '-':>8}"
                    for r in figures if (r["records"], r["level"]) == (name, level)]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sheets", required=True, help="the folder with batch-N-sheet.csv")
    ap.add_argument("--a", default=str(A), help="the first coder's answers (Google Gemini 4 Neon)")
    ap.add_argument("--b", default=str(B), help="the second coder's answers (Anthropic Claude)")
    ap.add_argument("--write", metavar="FOLDER")
    ap.add_argument("--draws", type=int, default=DRAWS)
    args = ap.parse_args(argv)
    groups = sets()
    try:
        record_of = sheet_rows(args.sheets)
        (a, other), (b, _) = (answers(f, record_of, groups) for f in (args.a, args.b))
    except ValueError as e:
        print(e)
        return 1
    figures, differ = compare(a, b, groups, args.draws)
    print(f"{len(a)} records compared; {other} other record(s) of the sheets set aside")
    print(show(figures))
    if args.write:
        for name, columns, rows in (("agreement.csv", FIGURES, figures), ("disagreements.csv", DIFFERENCES, differ)):
            path = Path(args.write) / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, columns, lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
