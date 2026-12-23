"""Local demo: run the deterministic checker on three drafts.

Usage: python3 demo/run_demo.py
"""

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from questbrief import MissionRules, check_draft

RULES = MissionRules(
    required_mentions=["@GenLayer", "@alloxdotai"],
    forbidden_phrases=["mainnet"],
    brief_example_phrases=["grading its own homework"],
)

DRAFTS = {
    "scored 0 (missing rules)": "AI should be checked by other AI before it moves money.",
    "scored 0 (brief angle)": (
        "An AI grading its own homework is not a check. @GenLayer and "
        "@alloxdotai are building independent validators for my allocation."
    ),
    "improvement draft": (
        "One chatbot moving my savings with a confident explanation? No "
        "thanks. @alloxdotai lets users confirm an allocation first, and is "
        "building a review layer with @GenLayer: independent "
        "validators using different models check the call, verdict onchain. "
        "Would that earn your trust?"
    ),
}

for name, draft in DRAFTS.items():
    print(name)
    print(json.dumps(check_draft(draft, RULES).to_dict(), indent=2))
    print()
