# Deploy evidence

## Local GenLayer Studio (2026-12-24)

Deployed and exercised end to end on the local GenLayer Studio network
(not Bradbury Testnet; no public testnet address yet).

- Contract address (local): `0xD63a5471557479601a9Be10555Dc74F1B3551d7e`
- Deploy tx (local, FINALIZED): `0x9e558da3a1c7dd1de169d224feac310210f62a51010ae47477cd6b3b3f89c162`
- check_draft tx (local, FINALIZED): `0x233e3ca1c9cb61f28e7455e253cd610ddd14f3e2b9e691d375cb9fefef91c9e0`
- Verdict: **PASS**
- get_last_report(): `{"deterministic_failures": [], "subjective_label": "PASS", "subjective_reason": "The draft provides a concrete example (moving savings) and presents an original angle.", "verdict": "PASS"}`

## Bradbury Testnet

Pending: the deployer wallet holds 0 test GEN and the faucet claim did
not complete (faucet requires at least 0.1 ETH total on a listed
network, captcha, once per week). Studio also showed "Could not load
contract schema" on Bradbury. Bradbury address and tx will be recorded
here once deployed.
