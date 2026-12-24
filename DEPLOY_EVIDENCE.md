# Deploy evidence

## Local GenLayer Studio (2026-12-24)

Deployed and exercised end to end on the local GenLayer Studio network
(not Bradbury Testnet; no public testnet address yet).

- Contract address (local): `0xD63a5471557479601a9Be10555Dc74F1B3551d7e`
- Deploy tx (local, FINALIZED): `0x9e558da3a1c7dd1de169d224feac310210f62a51010ae47477cd6b3b3f89c162`
- check_draft tx (local, FINALIZED): `0x233e3ca1c9cb61f28e7455e253cd610ddd14f3e2b9e691d375cb9fefef91c9e0`
- Verdict: **PASS**
- get_last_report(): `{"deterministic_failures": [], "subjective_label": "PASS", "subjective_reason": "The draft provides a concrete example (moving savings) and presents an original angle.", "verdict": "PASS"}`

## Studionet (2026-12-24)

Deployed and exercised on Studionet (GenLayer Studio chain 61999,
gasless; publicly visible on the Studionet explorer, not Bradbury).

- Contract address: `0xA8EEEED739F6D80cb33e40150b45d5A409717771`
- Deploy tx (FINALIZED): https://explorer-studio.genlayer.com/tx/0x69dafadf396854575cad9920b1ffef0a3da3a787f78e7596f6e88b7d62ac86ee
- check_draft tx (ACCEPTED): https://explorer-studio.genlayer.com/tx/0xa1d89bb3896e98ff811bffb6604c78ac5ad3e72feeb538566c94b9e21b4c424b
- Verdict: **PASS**
- get_last_report(): `{"deterministic_failures": [], "subjective_label": "PASS", "subjective_reason": "The savings-allocation scenario is concrete, and its user-control angle is not copied from the brief.", "verdict": "PASS"}`

## Bradbury Testnet

Pending: the deployer wallet holds 0 test GEN and the faucet claim did
not complete (faucet requires at least 0.1 ETH total on a listed
network, captcha, once per week). Studio also showed "Could not load
contract schema" on Bradbury. Bradbury address and tx will be recorded
here once deployed.
