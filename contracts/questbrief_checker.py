# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
"""QuestBrief Checker: an Intelligent Contract that checks a quest/campaign
post draft against its mission rules before the author spends points or
fees submitting it.

Why this exists (real experience, Dec 2026): in GenLayer's Rally campaign
"Who Checks the AI?", a draft scored 0 twice, first for missing required
elements (quote-post, mention, concrete example) that were only in the full
brief, then for originality because it reused the brief's own suggested
angle. Both failures were knowable before submitting. This contract splits
the check in two:

1. Deterministic rules (required mentions, forbidden phrases, em dash,
   length, leading mention/hashtag) run as plain code. Same input, same
   answer, on every validator.
2. Subjective rules (is the example concrete? is the angle original or
   copied from the brief?) go to an LLM inside a non-deterministic block.
   Validators independently re-run the judgment and only agree on the
   small decision label (PASS / REVISE / FAIL), never on free text.

The verdict and reasons are stored onchain, so a community can point to a
public, reproducible pre-check instead of trusting one person's or one
model's say-so.

Status: draft prepared locally with unit tests for the deterministic layer
(see ../tests). Not yet deployed; deployment to Studionet/Bradbury and the
contract address are the next step before Portal submission.
"""

import json

from genlayer import *

LABELS = ("PASS", "REVISE", "FAIL")
MAX_DRAFT_CHARS = 1000


def _deterministic_failures(draft: str, required_mentions: str, forbidden: str) -> list:
    failures = []
    lowered = draft.lower()
    if len(draft) > MAX_DRAFT_CHARS:
        failures.append("draft too long")
    for raw in required_mentions.split(","):
        handle = raw.strip()
        if not handle:
            continue
        if not handle.startswith("@"):
            handle = "@" + handle
        if handle.lower() not in lowered:
            failures.append("missing required mention " + handle)
    for raw in forbidden.split(","):
        phrase = raw.strip()
        if phrase and phrase.lower() in lowered:
            failures.append("contains forbidden phrase: " + phrase)
    if "\u2014" in draft:
        failures.append("contains an em dash")
    stripped = draft.strip()
    if stripped[:1] in ("@", "#"):
        failures.append("starts with a mention or hashtag")
    return failures


class QuestBriefChecker(gl.Contract):
    last_verdict: str
    last_report: str
    checks_done: u256

    def __init__(self):
        self.last_verdict = ""
        self.last_report = ""
        self.checks_done = u256(0)

    @gl.public.write
    def check_draft(
        self,
        draft: str,
        mission_brief: str,
        required_mentions: str,
        forbidden_phrases: str,
    ) -> str:
        failures = _deterministic_failures(draft, required_mentions, forbidden_phrases)

        def leader_fn() -> str:
            prompt = (
                "You are checking a campaign post draft against its mission brief.\n"
                "Judge only two subjective things:\n"
                "1. Does the draft give one concrete example (a specific action, "
                "number, or situation), not a generic claim?\n"
                "2. Is the angle original, or does it copy an example angle or "
                "slogan suggested inside the brief itself?\n\n"
                "MISSION BRIEF:\n" + mission_brief[:4000] + "\n\n"
                "DRAFT:\n" + draft[:MAX_DRAFT_CHARS] + "\n\n"
                'Reply with JSON only: {"label": "PASS" | "REVISE" | "FAIL", '
                '"reason": "one short sentence"}. '
                "PASS = concrete and original. REVISE = one of the two is weak. "
                "FAIL = neither, or the draft copies the brief."
            )
            result = gl.nondet.exec_prompt(prompt, response_format="json")
            if not isinstance(result, dict) or result.get("label") not in LABELS:
                raise gl.vm.UserError("LLM returned an off-list label")
            return json.dumps(
                {"label": result["label"], "reason": str(result.get("reason", ""))[:240]},
                sort_keys=True,
            )

        def validator_fn(leader_result) -> bool:
            if not isinstance(leader_result, gl.vm.Return):
                return False
            try:
                leader = json.loads(leader_result.calldata)
            except Exception:
                return False
            if leader.get("label") not in LABELS:
                return False
            mine = json.loads(leader_fn())
            return mine["label"] == leader["label"]

        subjective = json.loads(gl.vm.run_nondet_unsafe(leader_fn, validator_fn))

        if failures:
            verdict = "FAIL"
        else:
            verdict = subjective["label"]

        report = {
            "verdict": verdict,
            "deterministic_failures": failures,
            "subjective_label": subjective["label"],
            "subjective_reason": subjective["reason"],
        }
        self.last_verdict = verdict
        self.last_report = json.dumps(report, sort_keys=True)
        self.checks_done = u256(int(self.checks_done) + 1)
        return self.last_report

    @gl.public.view
    def get_last_report(self) -> str:
        return self.last_report

    @gl.public.view
    def get_checks_done(self) -> u256:
        return self.checks_done
