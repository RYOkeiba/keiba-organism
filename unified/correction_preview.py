"""Explicit, read-only preview for a possible official race-result correction.

This is not a polling job. It neither edits an existing receipt nor applies
an adjustment to any dashboard. A disagreement between two official reads
is a hard error, not implicit correction evidence.
"""
import argparse
import hashlib
from pathlib import Path

from . import core as c, paper, pipeline
from .source import Fetch


def _canonical_answer(answer):
    if not isinstance(answer,dict) or set(answer)!={"finish","paper"} or answer["paper"] is None:
        raise ValueError("Official provider did not return a complete final result")
    pay=paper.validate_official(answer["paper"])
    finish=[] if not answer["finish"] and paper.all_pools_void(pay) else c.validate_finish(answer["finish"])
    normalized={"payouts":{k:sorted(pay["payouts"][k],key=lambda row:row["numbers"]) for k in paper.KINDS},
                "refunds":{k:sorted(pay["refunds"][k]) for k in paper.KINDS},"void_types":sorted(pay["void_types"])}
    return {"finish":finish,"paper":normalized}


def preview(root, version, expected_result_sha256, provider, fetch_factory, clock=c.now):
    """Look up the exact version and verify the same final answer twice."""
    state=c.inspect(root)
    previous=next((r for r in state["effective_results"] if c.race_version(r)==version),None)
    if previous is None or previous.get("paper") is None or previous["sha256"]!=expected_result_sha256:
        raise ValueError("No exact official predecessor for this correction")
    plan=c.validated_plan(root)
    tasks=[r for r in plan["races"]+plan.get("retained_pending",[]) if c.race_version(r)==version]
    if len(tasks)!=1:
        raise ValueError("Exact trusted official race locator is absent or ambiguous")
    task=tasks[0]
    tickets=[t for t in state["paper_tickets"] if c.race_version(t)==version]
    settled={s["ticket_sha256"] for s in state["paper_settlements"]}
    if not {t["sha256"] for t in tickets}<=settled:
        raise ValueError("Complete original settlement is required before a correction")
    at=clock()
    if at<c.stamp(previous["captured_utc"]):
        raise ValueError("Correction verification precedes its predecessor")
    answers=[]
    for _ in range(2):
        answers.append(_canonical_answer(provider.result(fetch_factory(),task)))
    captured=clock()
    if captured<at or captured<=c.stamp(previous["captured_utc"]):
        raise ValueError("Untrustworthy official correction observation time")
    if answers[0]!=answers[1]:
        raise ValueError("Two official result observations disagree")
    digest=hashlib.sha256(c.canonical(answers[0]).encode()).hexdigest()
    if answers[0]==_canonical_answer({k:previous[k] for k in ("finish","paper")}):
        return {"status":"unchanged","official_evidence_sha256":digest}
    replacement=c.signed({**{k:v for k,v in previous.items() if k!="sha256"},
                          **answers[0],"captured_utc":c.iso(captured)})
    return {"status":"preview_only","official_evidence_sha256":digest,
            "correction":paper.correction(previous,replacement,tickets)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("domain",choices=c.DOMAINS)
    parser.add_argument("race_id")
    parser.add_argument("scheduled_start_utc")
    parser.add_argument("expected_result_sha256")
    parser.add_argument("--root",type=Path,default=Path("unified"))
    a=parser.parse_args()
    version=(a.domain,a.race_id,c.iso(c.stamp(a.scheduled_start_utc)))
    print(c.canonical(preview(a.root,version,a.expected_result_sha256,pipeline.providers()[a.domain],Fetch)))


if __name__=="__main__":
    main()
