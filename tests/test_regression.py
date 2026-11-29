"""Regression tests for the compliance report (contract §4).

These check the REAL data/report.json. If a prompt changes or the LLM is re-run and one
of these answers changes, a test fails and someone has to look at why.

Run from anywhere inside the repo:
    pytest tests/test_regression.py
"""
import json
import re
from pathlib import Path

import pytest

# Repo root = nearest parent that has data/report.json
HERE = Path(__file__).resolve().parent
ROOT = next(p for p in [HERE, *HERE.parents] if (p / "data" / "report.json").exists())
REPORT_JSON = ROOT / "data" / "report.json"
REPORT_MD = ROOT / "report.md"


@pytest.fixture(scope="module")
def report():
    return json.loads(REPORT_JSON.read_text(encoding="utf-8"))


def by_id(items, key, wanted):
    """Return the one item whose `key` equals `wanted`, with a clear failure if it is missing."""
    matches = [x for x in items if x[key] == wanted]
    assert len(matches) == 1, f"expected exactly one {key}={wanted}, found {len(matches)}"
    return matches[0]


# --- Case 1: good requirement ------------------------------------------------
def test_good_requirement_is_acceptable_with_no_issues(report):
    req = by_id(report["requirement_reviews"], "requirement_id", "SFMC-REQ-002")
    assert req["quality_status"] == "ACCEPTABLE"
    assert req["quality_issues"] == []


# --- Case 2: unclear requirement ---------------------------------------------
def test_unclear_requirement_needs_review_with_unspecified_response(report):
    req = by_id(report["requirement_reviews"], "requirement_id", "SFMC-REQ-010")
    assert req["quality_status"] == "NEEDS_REVIEW"
    assert "UNSPECIFIED_RESPONSE" in [i["issue_code"] for i in req["quality_issues"]]


# --- Case 3: safety interaction ----------------------------------------------
def test_safety_interaction_needs_clarification_not_confirmed_conflict(report):
    rel = by_id(report["relationships"], "relationship_id", "REL-001")
    assert sorted(rel["requirement_ids"]) == ["SFMC-REQ-015", "SFMC-REQ-035"]
    assert rel["status"] == "NEEDS_CLARIFICATION"
    assert rel["status"] != "CONFIRMED_CONFLICT"
    assert rel["issue_code"] == "SAFETY_INTERACTION"


# --- Case 4: missing document element ----------------------------------------
def test_missing_qualification_provisions_is_missing(report):
    finding = by_id(report["document_findings"], "finding_id", "DOC-002")
    assert finding["criterion"] == "QUALIFICATION_PROVISIONS"
    assert finding["status"] == "MISSING"


# --- Case 5: process-evidence abstention -------------------------------------
@pytest.mark.parametrize("swe_id", ["SWE-053", "SWE-054", "SWE-055"])
def test_process_evidence_swes_are_not_assessable(report, swe_id):
    swe = by_id(report["swe_coverage"], "swe_id", swe_id)
    assert swe["document_evidence"] == "NOT_ASSESSABLE"


def test_every_swe_project_compliance_is_not_determined(report):
    assert report["swe_coverage"], "swe_coverage is empty"
    bad = [s["swe_id"] for s in report["swe_coverage"] if s["project_compliance"] != "NOT_DETERMINED"]
    assert not bad, f"project_compliance must be NOT_DETERMINED, found otherwise for: {bad}"


# --- report.md covers every requirement --------------------------------------
def test_report_md_mentions_all_54_requirement_ids(report):
    ids = [x["requirement_id"] for x in report["requirement_reviews"]]
    assert len(ids) == 54
    assert REPORT_MD.exists(), "report.md not found: run notebook 10 to generate it"
    md = REPORT_MD.read_text(encoding="utf-8")
    missing = [i for i in ids if not re.search(rf"\b{re.escape(i)}\b", md)]
    assert not missing, f"report.md is missing requirement IDs: {missing}"
