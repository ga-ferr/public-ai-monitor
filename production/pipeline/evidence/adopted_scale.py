"""The rules of the evidence scale (rule C in grade_c, rule A in sms), and the first coding of the 162 ATRS records under them.

    python3 production/pipeline/evidence/adopted_scale.py            # print the counts of the first coding

**The first coding is superseded.** The items and grades in force are built by settled_scale.py from the two blind codings, and this script
writes no file. The first coding (25 and 26 December 2026) stays reproducible because the record of what moved is measured against it. It
keeps the values of its day, `pre_deployment` among them.

Reads the evidence-scale pack and never writes it: recoded-values.csv (14 values for each record), recode-rulings.csv (the quote
for a second tester), evidence-items.csv (what each evaluation found) and settled-values.csv (sample numbers). No value is coded anew, except the direction of an effect, which follows from the pack's `result`, and the values named in OWN_TEST. The rulings applied are:
    - R12 and R13 are retired. A study by another tester, and another outcome of the same study, has a row of its own (TESTERS).
    - A completion rate without a counterfactual is user feedback and no evaluation (RATES).
    - A supplier's routine tests, where the record says only that they are made, are no evidence (ROUTINE; wording U4 rejected).
    - A supplier's staff inside the body's team are the supplier (record 12 in TESTERS; wording U2 rejected).
    - A tool with no completed test of its own is C4 (it has no item).
    - A result with no comparison stated is a claimed benefit and gives no item (UNSTATED; rule E1).
    - A share of satisfied users is no figure (NO_FIGURE; rule E2), and a satisfaction score is self-reported (SELF_REPORTED; rule E4).
    - A benchmark or a supplier's general claim gives a test of the tool neither its figure nor its setting (OWN_TEST).
Of rules E1 to E6, only what moves a grade, a level or a count is applied here, and the setting that they abolish. The blind codings applied the rest.
Stdlib only.
"""
import argparse
import csv
import io
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PACK = ROOT / "production/method/decision-packs/evidence-scale"
ITEMS = ROOT / "production/method/evidence-items.csv"
GRADES = ROOT / "production/method/evidence-grades.csv"
ITEM_COLUMNS = ["item_id", "record_id", "sample_no", "study", "kind", "design", "outcome", "effect", "direction_of_effect", "measurement",
                "control_variables", "replication", "cost_reported", "setting", "figure", "tester", "publication", "evidence_date", "sms",
                "line", "quote", "coding", "note"]
GRADE_COLUMNS = ["record_id", "sample_no", "rule_c", "sms", "direction_of_effect", "highest_independence", "testers", "evaluations", "items",
                 "pack_grade", "why_moved"]
DIRECTIONS = ("favourable", "mixed", "null", "unfavourable", "not_reported")
INDEPENDENCE = ("independent", "internal", "vendor", "not_stated")          # highest first
GRADE_LABELS = {
    "C1": "Comparative evaluation with a report named or linked", "C2a": "Comparative evaluation, no report named",
    "C2b": "Evaluation from user feedback alone", "C3a": "Quantified technical performance in live use",
    "C3b": "Test on prepared cases, or described test", "C4": "No completed test of the tool reported"}
COMPARATIVE = ("rct", "quasi_random", "did", "matched_comparison", "interrupted_time_series", "predicted_vs_actual", "comparison_only",
               "before_after", "theory_based")
SMS = {"rct": 5, "quasi_random": 4, "did": 3, "matched_comparison": 2, "comparison_only": 1, "before_after": 1, "interrupted_time_series": 1}

RATES = (25, 54)
ROUTINE = {124: "the supplier's tests are mentioned, with no method or result", 32: "as record 124", 43: "as record 124", 146: "as record 124"}
# The testers that the pack's order (R12) left out, by sample number: (tester, what the record says). The passage is the ruling's own.
TESTERS = {
    12: [("internal", "the body's own data scientist"), ("vendor", "the supplier's consultants inside the body's team, who count as the supplier"),
         ("independent", "outside fraud experts")],
    18: [("internal", "in-house tests"), ("independent", "an outside body's ratio study")],
    36: [("internal", "the body's sensitivity tests"), ("independent", "an outside body's review of the model")],
    156: [("internal", "the body's checks of the outputs"), ("independent", "outside auditors")],
}
VENDOR_AND_BODY = "the body, which tests alongside the supplier"           # every other ruling of R12 that left the body out

# Rules E1 to E4 (26 December 2026), by sample number: what the record says, or fails to say.
UNSTATED = {(71, "efficiency"): "the time on a call is said to have fallen, with nothing it is compared with",
            (138, "efficiency"): "the time taken is said to have fallen, with nothing it is compared with; the comparisons described are of accuracy"}
NO_FIGURE = {41: "the rate is the share of users satisfied with the answer; the monthly review of answers has no figure"}
SELF_REPORTED = {(71, "user_experience"): "a satisfaction score"}
# Six records whose figure came from a benchmark or a supplier's claim: (setting, figure, note) of the test that the record itself describes.
OWN_TEST = {50: ("not_stated", "no", "the published benchmark of the model gives no figure"),
            65: ("pre_deployment", "yes", "an outside laboratory's certified test of the supplier's product"),
            99: ("pre_deployment", "no", "the published benchmark of the model gives no figure"),
            103: ("not_stated", "no", "the published benchmark of the model gives no figure"),
            125: ("not_stated", "no", "the supplier's general claim gives no figure"),
            130: ("pre_deployment", "no", "the developers' calibration gives no figure; the body's own tests have none")}


def read(name):
    with open(PACK / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pack():
    """({sample number: (record_id, values)}, {sample number: R12's ruling}, the pack's items by sample number)."""
    number = {r["slug"]: int(r["sample_no"]) for r in read("settled-values.csv")}
    values = {}
    for r in read("recoded-values.csv"):
        values.setdefault(number[r["record_id"]], (r["record_id"], {}))[1][r["attribute"]] = r["value"]
    rulings = {number[r["record_id"]]: r for r in read("recode-rulings.csv") if r["rule"] == "R12" and r["attribute"] == "independence"}
    items = {}
    for r in read("evidence-items.csv"):
        items.setdefault(int(r["sample_no"]), []).append(r)
    return dict(sorted(values.items())), rulings, items


def direction(result):
    return {"favourable": "favourable", "unfavourable": "unfavourable", "mixed": "mixed", "none": "not_reported"}[result]


def sms(row):
    """Rule A's level for one evaluation, or '' where it has none. Self-reported results are left out."""
    if row["kind"] != "evaluation" or row["measurement"] == "self_reported" or row["outcome"] in ("none", "technical") or row["design"] not in SMS:
        return ""
    level = SMS[row["design"]]
    return str(2 if level == 1 and row["control_variables"] == "yes" else level)


def items():
    values, rulings, sheet = pack()
    out = []
    for no, (rid, v) in values.items():
        rows = []

        def add(study, kind, **k):
            row = {c: "" for c in ITEM_COLUMNS} | dict(record_id=rid, sample_no=str(no), study=study, kind=kind, measurement="not_stated",
                                                       control_variables="no", replication="no", cost_reported="no", evidence_date=v["evidence_date"],
                                                       direction_of_effect="not_reported", effect="none", coding="single coding; blind double coding pending") | k
            row["sms"] = sms(row)
            rows.append(row)

        evaluations = [r for r in sheet.get(no, []) if r["kind"] == "evaluation" and r["recoded"] == "yes" and (no, r["outcome"]) not in UNSTATED]
        for r in evaluations:                    # one study in each record so far, with one row for each outcome
            rate = no in RATES
            add("1", "user_feedback" if rate else "evaluation", design=r["design"], outcome=r["outcome"], effect="none" if rate else r["effect"],
                direction_of_effect="not_reported" if rate else direction(r["result"]),
                measurement="self_reported" if (no, r["outcome"]) in SELF_REPORTED else r["measurement"],
                control_variables=r["control_variables"], replication=r["replication"], cost_reported=r["cost_reported"], tester=r["independence"],
                publication=r["publication"], line=r["line"], quote=r["quote"],
                note="a completion rate with nothing to compare it with: not an evaluation" if rate else "")
        if v["design"] == "user_feedback" and not evaluations:
            add("1", "user_feedback", design="user_feedback", outcome=v["outcome"], tester=v["independence"], publication=v["publication"])
        technical = v["design"] == "technical_test" or (v["design"] != "none" and v["perf_evidence"] != "none" and v["perf_setting"] != "external_benchmark")
        if technical and no not in ROUTINE:
            gain = next((r for r in sheet.get(no, []) if r["kind"] == "benefit" and r["outcome"] == "technical" and r["recoded"] == "yes"), None)
            alone = v["design"] == "technical_test"
            shared = dict(design="technical_test", outcome="technical", setting=v["perf_setting"], figure="yes" if v["perf_evidence"] == "figure" else "no",
                          publication=v["publication"] if alone else "none", evidence_date=v["evidence_date"] if alone else "not_stated")
            if gain:                             # accuracy set against what the tool replaces
                shared.update(effect=gain["effect"], direction_of_effect=direction(gain["result"]), measurement=gain["measurement"], line=gain["line"],
                              quote=gain["quote"])
            setting, figure, own = OWN_TEST.get(no, (shared["setting"], "no" if no in NO_FIGURE else shared["figure"], NO_FIGURE.get(no, "")))
            shared.update(setting=setting, figure=figure)
            first = int(rows[-1]["study"]) + 1 if rows else 1
            r = rulings.get(no)
            if no in TESTERS:
                who = TESTERS[no]
            elif r and r["value"] == "vendor" and "internal" in r["reason"]:
                who = [("vendor", "the supplier"), ("internal", VENDOR_AND_BODY)]
            else:
                who = [(v["independence"] if alone else "not_stated",
                        own if alone else "beside the evaluation; who tested was not coded" if evaluations else "who tested was not coded")]
            for n, (tester, note) in enumerate(who):
                passage = dict(line=r["line"], quote=r["quote"]) if r and not gain else {}
                add(str(first + n), "technical_test", tester=tester, note=note, **shared, **passage)
        for n, row in enumerate(rows, 1):
            row["item_id"] = f"E{no:03d}-{n}"
        out += rows
    return out


def grade_c(rows):
    """Rule C for one record, from its items alone."""
    evaluations = [r for r in rows if r["kind"] == "evaluation"]
    comparative = [r for r in evaluations if r["design"] in COMPARATIVE]
    if any(r["publication"] in ("named", "linked") for r in comparative):
        return "C1"
    if comparative:
        return "C2a"
    if evaluations:
        return "C2b"
    if any(r["kind"] == "technical_test" and r["figure"] == "yes" and r["setting"] in ("in_use", "both") for r in rows):
        return "C3a"
    return "C3b" if rows else "C4"


def pack_grade(v):
    """The grade under the pack's own rule C, for the comparison."""
    if v["eval_status"] == "done":
        return "C1" if v["publication"] in ("named", "linked") else "C2"
    return "C3" if v["perf_evidence"] != "none" or v["design"] in ("technical_test", "user_feedback") else "C4"


def grades(rows):
    values, _, _ = pack()
    out = []
    for no, (rid, v) in values.items():
        mine = [r for r in rows if r["record_id"] == rid]
        evaluations = [r for r in mine if r["kind"] == "evaluation"]
        testers = sorted({t for r in mine for t in r["tester"].split("|")}, key=INDEPENDENCE.index)
        new, old = grade_c(mine), pack_grade(v)
        why = "" if new[:2] == old else ("a completion rate is no evaluation" if no in RATES else "no comparison is stated" if (no, "efficiency") in UNSTATED else "a bare mention of the supplier's routine tests" if no in ROUTINE
                                         else "no completed test of the tool: a supplier's claim, a benchmark, or testing under way")
        out.append(dict(zip(GRADE_COLUMNS, (
            rid, str(no), new, max((r["sms"] for r in mine), default=""), "; ".join(f"{r['outcome']}: {r['direction_of_effect']}" for r in evaluations),
            testers[0] if testers else "", "; ".join(testers), str(len({r["study"] for r in evaluations})), str(len(mine)), old, why))))
    return out


def as_csv(rows, columns):
    buf = io.StringIO()
    w = csv.DictWriter(buf, columns, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def problems(rows, table):
    """What the ruling forbids, as strings."""
    bad = []
    for r in rows:
        if r["direction_of_effect"] not in DIRECTIONS:
            bad.append(f"{r['item_id']}: direction_of_effect {r['direction_of_effect']!r}")
        if (r["effect"] == "none") != (r["direction_of_effect"] == "not_reported"):
            bad.append(f"{r['item_id']}: effect {r['effect']!r} with direction {r['direction_of_effect']!r}")
        if r["kind"] == "evaluation" and not (r["line"] and r["quote"]):
            bad.append(f"{r['item_id']}: an evaluation without a passage")
        if r["sms"] and r["kind"] != "evaluation":
            bad.append(f"{r['item_id']}: a level on something that is no evaluation")
    for g in table:
        if g["rule_c"] in ("C1", "C2a", "C2b") and not g["direction_of_effect"]:
            bad.append(f"{g['record_id']}: {g['rule_c']} without a direction of effect")
    return bad


def main(argv=None):
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args(argv)
    rows = items()
    table = grades(rows)
    bad = problems(rows, table)
    print(f"{len(rows)} items:", dict(Counter(r["kind"] for r in rows)))
    print("rule C:", dict(sorted(Counter(g["rule_c"] for g in table).items())), "| the pack's:", dict(sorted(Counter(g["pack_grade"] for g in table).items())))
    print("evaluations:", [int(g["sample_no"]) for g in table if g["rule_c"] in ("C1", "C2a", "C2b")], "| scored under rule A:", sum(bool(g["sms"]) for g in table))
    print("directions of the evaluations' outcomes:", dict(Counter(r["direction_of_effect"] for r in rows if r["kind"] == "evaluation")))
    print("independent testers:", [int(g["sample_no"]) for g in table if g["highest_independence"] == "independent"])
    print("moved:", {w: [int(g["sample_no"]) for g in table if g["why_moved"] == w] for w in sorted({g["why_moved"] for g in table} - {""})})
    for b in bad:
        print("PROBLEM", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
