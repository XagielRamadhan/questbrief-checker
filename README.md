# QuestBrief Checker

An Intelligent Contract that checks a quest/campaign post draft against its
mission rules **before** the author spends points or fees submitting it.

## Why this exists

In December 2026 I ran GenLayer's Rally campaign "Who Checks the AI?" and
scored 0 twice:

1. The first draft missed required elements (quote-post, a required
   mention, a concrete example) that were only stated in the full brief,
   not in the summary I drafted from.
2. The fix reused the brief's own suggested angle ("grading its own
   homework") and scored 0 for originality.

Both failures were knowable before submitting. A third draft with a
personal, concrete angle scored 208. This project turns those lessons
into a reusable pre-check that anyone running a campaign can point at
their draft.

## How it works

The check is split by what kind of judgment each rule needs:

| Layer | Rules | How |
|---|---|---|
| Deterministic | required mentions, forbidden phrases (e.g. claiming "mainnet"), em dash, leading mention/hashtag, length | Plain code. Same input, same answer on every validator. Unit-tested locally. |
| Subjective | Is there one concrete example? Is the angle original, or copied from the brief's own examples? | LLM inside a non-deterministic block. Validators independently re-run the judgment and agree only on the small label `PASS` / `REVISE` / `FAIL`, never on free text (Equivalence Principle). |

The verdict and reasons are stored onchain (`get_last_report()`), so the
pre-check is public and reproducible instead of one person's or one
model's say-so. That is the GenLayer point: subjective judgment, agreed
by independent validators, recorded onchain.

## Repository layout

```
contracts/questbrief_checker.py   Intelligent Contract (GenVM Python)
questbrief/rules.py               Deterministic rule engine, pure Python
tests/test_rules.py               Unit tests using the real 0-score drafts as fixtures
demo/run_demo.py                  Local demo, no wallet or network needed
TEST_RESULTS.txt                  Recorded local test run
demo/DEMO_OUTPUT.txt              Recorded demo output
SUBMISSION.md                     Draft Portal submission fields (not submitted)
```

## Run it locally

```bash
python3 demo/run_demo.py
python3 -m pytest tests/ -v        # or run the test functions directly
```

The demo replays the three real drafts: the two that scored 0 come back
`FAIL` and `REVISE` with the exact reasons, and the improvement draft
comes back `PASS`. Building the demo also caught that the improvement
draft was originally 282 characters, over the 280 limit; the fixture
here is the shortened version.

## Deploy (next step, not done yet)

1. Open GenLayer Studio (studio.genlayer.com) or install the CLI:
   `npm install -g genlayer`
2. Lint: `genvm-lint check contracts/questbrief_checker.py`
3. Deploy to Studionet/Bradbury and record the contract address here.
4. Call `check_draft(...)` with a real brief + draft, then read
   `get_last_report()` and paste the transaction link here as evidence.

## Honest limitations

- The deterministic layer cannot verify quote-post targets or likes;
  those live on X, outside the contract. It checks the draft text only.
- The subjective layer is an LLM judgment agreed by validators, not a
  guarantee of any campaign score. It flags the known failure modes.
- Prompt injection: a draft could try to talk the LLM into PASS. The
  label allow-list and independent validator re-run limit the damage,
  and deterministic failures still force FAIL, but this is a pre-check,
  not a security boundary.
- Not yet deployed. Until there is a contract address and a real
  transaction, this is a tested local project, not a live dApp.

## What I learned building it

I join a lot of Web3 quests and campaign missions, and I learned the hard
way that a good post can still score zero. In GenLayer's "Who Checks the
AI?" campaign on Rally, my first post scored 0 because I missed required
mentions and the quote-post, and my second attempt also scored 0 because
the angle was too close to the brief's own suggestion. Only the third try,
written from a personal angle, scored 208. That is why I built QuestBrief
Checker: I want to check a draft against the mission rules before spending
points to submit it, with validators judging the parts that code alone
cannot.
