# Aptos Network mainnet scope triage — 2026-12-15

## Programme and exact scope
- Programme: Aptos Network on HackenProof, listed active on 2026-12-15.
- Programme URL: https://hackenproof.com/programs/aptos-network
- Scope: https://github.com/aptos-labs/aptos-core/tree/mainnet
- Explicit exclusions: consensus/src/dag, experimental, keyless/pepper, AIP-103 Permissioned Signer, AIP-104 Account Abstraction.
- Local-only testing. Mainnet, testnet and devnet live systems prohibited. $100 submission fee and KYC are listed; no fee paid and no report submitted.

## Current research context
- Aptos core release listing includes testnet v1.50.1-rc released 2026-11-10; changes include consensus full-LedgerInfo commit-vote matching, execution teardown state-sync draining, and Move verifier/runtime changes. These are context only, not asserted vulnerabilities.
- Public issue activity around 2026-12-09 to 2026-12-11 includes numerous Move Prover soundness issues. These concern verification tooling; they are not automatically mainnet VM vulnerabilities and must not be conflated with consensus/runtime security.
- Public PR activity includes move-verifier reference-liveness and mono-move lowering changes. Need inspect whether each path is actually present in the mainnet branch and enabled in deployed configuration before proposing a hypothesis.

## Decision
Aptos is a promising fresh/underexplored target because its programme explicitly accepts local reproduction and high-impact VM, cryptographic, consensus, and fund-safety issues. However, no concrete vulnerability has been established in this triage pass.

## Reproduction / tests
- No local checkout or build performed.
- No test command executed.
- No live systems contacted.
- No PoC claimed.

## Next validation
1. Pin current mainnet branch SHA.
2. Compare the recent Move verifier / mono-move changes with deployed feature flags and mainnet configuration.
3. Exclude Move Prover-only false-proof issues unless they demonstrably cause an on-chain verifier/runtime acceptance flaw.
4. Build a minimal local bytecode or VM test against the exact in-scope mainnet code before claiming impact.

## Evidence status
Static programme/scope review only. Confidence in programme eligibility: high, subject to rechecking the live policy at submission. Confidence in any vulnerability: none at this stage.
