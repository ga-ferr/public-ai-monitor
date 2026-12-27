"""Check the tables and figures of release v0.1-alpha against each other, from the released files alone.

    python -I -X utf8 production/pipeline/release_v01_alpha/verify_release.py [--data FOLDER] [--numbers FILE]

FOLDER holds the nine tables and SHA256SUMS.txt; FILE is numbers.json. Without them the script looks in data/ and numbers.json at the top of
the copy it stands in. It needs nothing else, and works out again
    the hashes        every table against SHA256SUMS.txt;
    the records       the same 162 in every table that has one row for each;
    the status        every row of the three coded tables, and numbers.json, say that they come before any right of reply and what they rest on;
    the grades        the class (rule C), the level (rule A), the direction and the counts of each record, from its evidence items;
    the agreement     Krippendorff's alpha, its 95% bootstrap interval and Gwet's AC1 between the two blind codings, on the fields whose
                      values the tables hold for each coder;
    the figures       the headline counts of numbers.json, counted again from the tables.
Prints one line for each part. Exit 0 when all agree, else 1. Stdlib only.
"""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from production.pipeline.evidence import adopted_scale, item_agreement  # noqa: E402

TABLES = ("atrs_core_facts_162.csv", "atrs_evidence_grades.csv", "atrs_evidence_items.csv", "atrs_owner_crosswalk.csv", "atrs_suppliers_162.csv", "bibliography.csv", "bodies.csv",
          "inter_family_agreement.csv", "schema_comparison_summary.csv")
BY_RECORD = ("atrs_core_facts_162.csv", "atrs_evidence_grades.csv", "atrs_owner_crosswalk.csv", "atrs_suppliers_162.csv")
CODERS = ("google_gemini_4_neon", "anthropic_claude")
CORE = {"result": "derived", "counted_t1": "derived", "technique_family": "facts", "party": "facts", "public": "facts", "internal": "facts", "aggregate": "facts"}
EVALUATED = ("C1", "C2a", "C2b")
CODED = ("atrs_core_facts_162.csv", "atrs_evidence_grades.csv", "atrs_evidence_items.csv")
STATUS = {"review_status": "pre_right_of_reply", "source_basis": "published_atrs_2026-12-13"}
SEEDS = {"evidence": 20261226, "core_facts": 20261227}                       # of the two published bootstraps
FIGURES = ("alpha", "alpha_low", "alpha_high")


def load(folder):
    out = {}
    for name in TABLES:
        with open(folder / name, encoding="utf-8", newline="") as f:
            out[name] = list(csv.DictReader(f))
    return out


def hashes(folder):
    listed = dict(reversed(line.split("  ", 1)) for line in (folder / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines())
    bad = [f"{n}: the hash differs" for n, h in listed.items() if hashlib.sha256((folder / n).read_bytes()).hexdigest() != h]
    return bad + [f"{n}: in the list or in the folder, and not in both" for n in sorted(set(listed) ^ set(TABLES))]


def records(t):
    ids = {n: [r["record_id"] for r in t[n]] for n in BY_RECORD}
    first = ids[BY_RECORD[0]]
    bad = [f"{n}: not one row for each of the same 162 records" for n, v in ids.items() if len(v) != 162 or len(set(v)) != 162 or v != first]
    return bad + [f"items of an unknown record: {r}" for r in sorted({i["record_id"] for i in t["atrs_evidence_items.csv"]} - set(first))]


def status(t, n):
    bad = [f"{name}, row {i}: {k} is {r.get(k)!r}, not {want!r}" for name in CODED for i, r in enumerate(t[name], 2) for k, want in STATUS.items() if r.get(k) != want]
    return bad + [f"numbers.json: {k} is {n.get(k)!r}, not {want!r}" for k, want in STATUS.items() if n.get(k) != want]


def grades(t):
    items, bad = {}, []
    for i in t["atrs_evidence_items.csv"]:
        items.setdefault(i["record_id"], []).append(i)
        if adopted_scale.sms(i) != i["sms"]:
            bad.append(f"{i['item_id']}: rule A gives {adopted_scale.sms(i)!r}, not {i['sms']!r}")
    for g in t["atrs_evidence_grades.csv"]:
        mine = items.get(g["record_id"], [])
        judged = [i for i in mine if i["kind"] == "evaluation"]
        want = {"class": adopted_scale.grade_c(mine), "level": max((i["sms"] for i in mine), default=""), "items": str(len(mine)), "evaluations": str(len({i["study"] for i in judged})),
                "direction_of_effect": "; ".join(f"{i['outcome']}: {i['direction_of_effect']}" for i in judged),
                "study_named": ("yes" if any(i["study_named"] == "yes" for i in judged) else "no") if judged else "", "class_label": adopted_scale.GRADE_LABELS[g["class"]]}
        bad += [f"{g['record_id']}: {k} is {g[k]!r}, and the items give {v!r}" for k, v in want.items() if g[k] != v]
    return bad


def agreement(t):
    """The published row of each field whose values are held for both coders, worked out again."""
    published = {(r["coding"], r["records"], r["level"], r["field"]): r for r in t["inter_family_agreement.csv"]}
    named = {"rule_c": lambda v: v, "evaluation": lambda v: "yes" if v in EVALUATED else "no", "has_evidence": lambda v: "no" if v == "C4" else "yes"}
    todo = [(("evidence", which, "records", f), {g["record_id"]: tuple(map(value, (g[f"class_{c}"] for c in CODERS))) for g in t["atrs_evidence_grades.csv"] if g["agreement_set"] == which})
            for which in ("held_out_126", "apart_36") for f, value in named.items()]
    dual = [r for r in t["atrs_core_facts_162.csv"] if r["coding"] == "dual_coded_settled"]
    todo += [(("core_facts", "held_out_108", level, f), {r["record_id"]: tuple(r[f"{f}_{c}"] for c in CODERS) for r in dual}) for f, level in CORE.items()]
    bad = []
    for key, pairs in todo:
        got, want = item_agreement.figure({r: [p] for r, p in pairs.items()}, item_agreement.DRAWS, SEEDS[key[0]]), published[key]
        have = {"units": str(got["units"]), "same": str(got["same"]), **{k: got[k] for k in FIGURES}, "gwet_ac1": got["ac1"]}
        bad += [f"{' '.join(key)}: {k} is {want[k]}, and the codes give {v}" for k, v in have.items() if want[k] != v]
    return bad


def figures(t, n):
    core, graded = t["atrs_core_facts_162.csv"], {g["record_id"]: g for g in t["atrs_evidence_grades.csv"]}
    supply = {s["record_id"]: s for s in t["atrs_suppliers_162.csv"]}
    c, e, s, b = n["core_facts"], n["evidence"], n["suppliers"], n["body_frame"]
    count = lambda rows, k: dict(Counter(r[k] for r in rows))  # noqa: E731
    some = lambda d: {k: v for k, v in d.items() if v}  # noqa: E731
    inside, counted = [r for r in core if r["result"] == "in"], [r for r in core if r["counted_t1"] == "yes"]
    scope = [r for r in t["bodies.csv"] if r["in_scope"] == "yes"]
    judged = [i for i in t["atrs_evidence_items.csv"] if i["kind"] == "evaluation"]
    pairs = [("records and tools", (c["records"], c["tools"]), (len(core), sum(int(r["tools"]) for r in core))),
             ("coding", some(c["records_by_coding"]), count(core, "coding")), ("inclusion", some(c["result"]["all"]), count(core, "result")),
             ("census date", (c["counted_on_census_date"]["lower"], c["counted_on_census_date"]["upper"]), (len(counted), len(counted) + sum(r["upper_t1"] == "yes" for r in core))),
             ("in, not counted", c["in_not_counted_on_census_date"]["total"], len(inside) - len(counted)),
             ("families", some(c["technique_family"]["all_records"]["all"]), count(core, "technique_family")), ("families, in", some(c["technique_family"]["in"]), count(inside, "technique_family")),
             ("families, census date", some(c["technique_family"]["counted_on_census_date"]), count(counted, "technique_family")),
             ("classes", e["classes"], count(graded.values(), "class")), ("levels", e["levels"], count([g for g in graded.values() if g["level"]], "level")),
             ("evaluations", (e["records_with_an_evaluation"], e["of_which_name_the_study"]), (sum(g["class"] in EVALUATED for g in graded.values()), sum(g["study_named"] == "yes" for g in graded.values()))),
             ("directions", some(e["direction_of_effect"]), count(judged, "direction_of_effect")),
             ("audited and in scope", (b["audited"], b["in_scope"]), (len(t["bodies.csv"]), len(scope))),
             ("excluded by the functional filter", b["excluded_by_functional_filter"], sum(r["excluded_at"] == "functional filter" for r in t["bodies.csv"])),
             ("strata", {k: v["bodies"] for k, v in b["strata"].items()}, count(scope, "stratum")), ("owner check", n["atrs_audit"]["owner_check"], count(t["atrs_owner_crosswalk.csv"], "owner_check")),
             ("templates", some(n["atrs_audit"]["templates"]), count(t["atrs_owner_crosswalk.csv"], "template_version")), ("works", n["bibliography"]["works"], len(t["bibliography.csv"]))]
    pairs += [(f"make or buy, {k}", some(s[k]["reading"]), count([supply[r["record_id"]] for r in rows], "reading"))
              for k, rows in (("all_records", core), ("in", inside), ("generative_ai", [r for r in core if r["technique_family"] == "generative_ai"]))]
    for key, field in (("class_by_result", "result"), ("class_by_technique_family", "technique_family")):
        for v, row in e[key].items():
            pairs.append((f"{key}, {v}", {k: row[k] for k in adopted_scale.GRADE_LABELS if row[k]}, count([graded[r["record_id"]] for r in core if r[field] == v], "class")))
    return [f"{name}: numbers.json has {said}, and the tables give {found}" for name, said, found in pairs if said != found]


def verify(folder, numbers):
    """{part: [problems]}."""
    folder = Path(folder)
    t, n = load(folder), json.loads(Path(numbers).read_text(encoding="utf-8"))
    return {"hashes": hashes(folder), "records": records(t), "status": status(t, n), "grades": grades(t), "agreement": agreement(t), "figures": figures(t, n)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", default=str(ROOT / "data"))
    ap.add_argument("--numbers", default=str(ROOT / "numbers.json"))
    a = ap.parse_args(argv)
    found = verify(a.data, a.numbers)
    for part, bad in found.items():
        print(f"{part}: {'agree' if not bad else f'{len(bad)} problem(s)'}")
        for b in bad[:20]:
            print("   ", b)
    return 1 if any(found.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
