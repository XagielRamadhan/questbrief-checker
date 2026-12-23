"""Unit tests for the deterministic layer, using the real failure modes
from the Dec 2026 GenLayer Rally campaigns as fixtures."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from questbrief import MissionRules, check_draft

WHO_CHECKS_RULES = MissionRules(
    required_mentions=["@GenLayer", "@alloxdotai"],
    forbidden_phrases=["mainnet"],
    brief_example_phrases=["grading its own homework"],
)


def test_missing_mention_fails():
    # First real 0-score: required mention/example only in the full brief.
    draft = "AI should be checked by other AI before it moves money."
    result = check_draft(draft, WHO_CHECKS_RULES)
    assert result.verdict == "FAIL"
    assert any("@alloxdotai" in f for f in result.failures)


def test_brief_example_angle_warns():
    # Second real 0-score: angle copied from the brief's own suggestion.
    draft = (
        "An AI grading its own homework is not a check. @GenLayer and "
        "@alloxdotai are building independent validators, and my savings "
        "allocation is exactly where I want that second look."
    )
    result = check_draft(draft, WHO_CHECKS_RULES)
    assert result.verdict == "REVISE"
    assert any("originality" in w for w in result.warnings)


def test_forbidden_mainnet_claim_fails():
    draft = (
        "Now live on mainnet, @GenLayer validators check @alloxdotai "
        "allocations like the one I confirmed yesterday."
    )
    result = check_draft(draft, WHO_CHECKS_RULES)
    assert result.verdict == "FAIL"
    assert any("mainnet" in f for f in result.failures)


def test_em_dash_and_leading_mention_fail():
    draft = "@GenLayer \u2014 check my @alloxdotai allocation, 2 validators minimum."
    result = check_draft(draft, WHO_CHECKS_RULES)
    assert result.verdict == "FAIL"
    assert len(result.failures) >= 2


def test_clean_draft_passes():
    draft = (
        "One chatbot moving my savings with a confident explanation? No "
        "thanks. @alloxdotai lets users confirm an allocation first, and is "
        "building a review layer with @GenLayer: independent "
        "validators using different models check the call, verdict onchain. "
        "Would that earn your trust?"
    )
    result = check_draft(draft, WHO_CHECKS_RULES)
    assert result.verdict == "PASS", result.to_dict()


def test_generic_draft_warns_no_example():
    draft = (
        "Independent validation is important for AI systems. @GenLayer and "
        "@alloxdotai understand that trust matters for the future."
    )
    result = check_draft(draft, WHO_CHECKS_RULES)
    assert result.verdict == "REVISE"
    assert any("concrete example" in w for w in result.warnings)
