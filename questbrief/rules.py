"""Deterministic mission-rule checks for QuestBrief Checker.

Pure Python, no GenLayer imports, so every rule can be unit-tested locally
without Studio, a wallet, or an LLM. The Intelligent Contract in
contracts/questbrief_checker.py reuses the same ideas onchain and adds the
subjective LLM judgment (originality, concrete example) that deterministic
code cannot make.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass
class MissionRules:
    required_mentions: list[str] = field(default_factory=list)
    forbidden_phrases: list[str] = field(default_factory=list)
    brief_example_phrases: list[str] = field(default_factory=list)
    must_not_start_with_mention_or_hashtag: bool = True
    no_em_dash: bool = True
    max_chars: int = 280


@dataclass
class CheckResult:
    verdict: str  # PASS | REVISE | FAIL
    failures: list[str]
    warnings: list[str]

    def to_dict(self) -> dict:
        return {
            "verdict": self.verdict,
            "failures": self.failures,
            "warnings": self.warnings,
        }


def check_draft(draft: str, rules: MissionRules) -> CheckResult:
    failures: list[str] = []
    warnings: list[str] = []
    text = draft.strip()
    lowered = text.lower()

    if not text:
        return CheckResult("FAIL", ["draft is empty"], [])

    if len(text) > rules.max_chars:
        failures.append(f"draft is {len(text)} chars, limit is {rules.max_chars}")

    for mention in rules.required_mentions:
        handle = mention if mention.startswith("@") else f"@{mention}"
        if handle.lower() not in lowered:
            failures.append(f"missing required mention {handle}")

    for phrase in rules.forbidden_phrases:
        if phrase.lower() in lowered:
            failures.append(f"contains forbidden phrase: {phrase!r}")

    if rules.no_em_dash and "\u2014" in text:
        failures.append("contains an em dash")

    if rules.must_not_start_with_mention_or_hashtag and text[:1] in {"@", "#"}:
        failures.append("starts with a mention or hashtag")

    for phrase in rules.brief_example_phrases:
        if phrase.lower() in lowered:
            warnings.append(
                f"echoes the brief's own example angle: {phrase!r} "
                "(originality risk, scored 0 in a real campaign)"
            )

    # A concrete example usually carries a number, a named action, or a
    # first-person situation. This is only a heuristic warning; the
    # contract's LLM layer makes the real judgment.
    has_number = bool(re.search(r"\d", text))
    has_first_person = bool(re.search(r"\b(i|my|me)\b", lowered))
    if not (has_number or has_first_person):
        warnings.append("no concrete example detected (no number, no first-person situation)")

    if failures:
        verdict = "FAIL"
    elif warnings:
        verdict = "REVISE"
    else:
        verdict = "PASS"
    return CheckResult(verdict, failures, warnings)
