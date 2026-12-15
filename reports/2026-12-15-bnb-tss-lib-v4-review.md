# Research iteration: BNB tss-lib v4 review (2026-12-15)

## Programme and scope
- Programme: BNB Chain Bug Bounty.
- Exact asset: https://github.com/bnb-chain/tss-lib (cryptography).
- Official policy: https://bugbounty.bnbchain.org/scope-policy
- Current policy requires independently researched, evidence-backed reports and a PoC. AI-generated/automated reports lacking independent analysis are prohibited. Mainnet/public-testnet contract testing and DoS are excluded.
- Repository default branch observed: master. Repository metadata: updated 2026-12-10; latest push 2026-09-23.

## Review target and version
- Repository: bnb-chain/tss-lib
- Latest observed master commit: f204718ae5950ac8bf9e1a8c1a5a3f0261121bf6
- Major security-hardening PR: https://github.com/bnb-chain/tss-lib/pull/332
- Recent security-related commits:
  - e47faf895c6a860a4b38493f56d42c4e7a7bc356 — reject non-canonical/overlong ECDSA round-4 theta.
  - bf0ac21ed3dfbcacaefe3fcd6faa9af3c49a4f7e — document SessionNonce secrecy and per-resharing-instance uniqueness obligations.
  - b872835a8c2a73c793e1b468bb23b5f13e68b621 — validate ECDSA signing round-9 decommitment EC points; remove stray self-index write in EdDSA keygen.
  - f204718ae5950ac8bf9e1a8c1a5a3f0261121bf6 — merge v4 security fixes/hardening.

## Findings ledger

### Lead A — SessionNonce reuse permits transcript adoption across resharing instances
- Source: tss/params.go, SetSessionNonce documentation; ecdsa/resharing/round_2_new_step_1.go, oldSSIDUnanimous.
- Repository documentation explicitly states that reusing a nonce allows a captured old-committee transcript to be adopted by a second independent new-committee instance, deriving share material for the same public key without live old-committee participation.
- Preconditions: caller reuses the same secret nonce preimage across distinct resharing instances and the attacker obtains/can replay the old committee transcript. The library explicitly assigns secrecy and uniqueness to the caller and does not enforce cross-instance nonce consumption.
- Competing explanation: this is a documented caller security obligation, not a demonstrated implementation bypass. It requires caller misuse and is already explicitly described in current source documentation.
- Reproduction: not run. No local Go checkout/build was performed in this iteration.
- Impact: the documented scenario is serious if an integration violates the nonce contract, but no independent flaw in the library's enforced protocol was established.
- Duplicate/known-issue check: current source documentation and commit bf0ac21 already describe the scenario in detail.
- Verdict: reject as a bounty lead; do not submit.

### Lead B — recent cryptographic verifier hardening
- PR #332 describes a broad audit pass over Paillier, NTilde ModProof, DLN/FacProof, MtA, EC subgroup checks, Fiat-Shamir domains, VSS, PartyID/Lagrange invariants, message decoding, and resharing/session binding.
- The changes are already present on master and documented in the PR. They are known fixes, not fresh findings.
- Verdict: do not re-report these fixes or infer vulnerabilities from their existence.

## Commands and test evidence
- No test command was executed in this iteration. GitHub source/commit/issue metadata was inspected through the connected GitHub integration.
- Therefore there is no runtime PoC, no test output, and no claim of exploit reproduction.

## Next validation
- A new candidate must be distinct from PR #332's enumerated fixes and must be reproduced against a real in-scope revision in a local test harness.
- Do not treat caller misuse of documented SessionNonce secrecy/uniqueness as a library vulnerability without a separate attacker-controlled path that violates the documented contract.
