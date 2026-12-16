# Multi-platform bug-bounty research log — 2026-12-16 12:38 UTC

## Outcome

No confirmed reportable vulnerability. No report submitted, no programme contacted, no funds spent, and no production or public-testnet interaction.

## Programme and asset investigated

- Programme: BNB Chain official Bug Bounty.
- Policy/scope: https://bugbounty.bnbchain.org/scope-policy
- Exact in-scope asset: https://github.com/bnb-chain/bnbagent-sdk (BNBagent SDK).
- Current source revision observed in GitHub code-search URLs: `9ccb752beeaabe699810aac748e028dac965d247`.
- Repository permissions: public source; research repository write permission separately confirmed.
- Programme policy requires a genuine independent analysis and runnable PoC; AI-generated/bulk reports without genuine evidence are prohibited. Mainnet/public-testnet testing is prohibited. Use local code/fork tests only.

## Source paths reviewed

- `python/bnbagent/x402/signer.py`: `X402Signer.budget` returns the underlying `SessionBudgetTracker`; `sign_payment` reserves the amount before calling the wallet and rolls back on failure.
- `python/bnbagent/x402/budget.py`: `reserve` validates non-negative amounts and performs an atomic check/increment under a lock; `rollback` subtracts the supplied amount and floors at zero.
- `typescript/src/x402/signer.ts`: public `budget` getter returns the tracker.
- `typescript/src/x402/budget.ts`: corresponding public `rollback` method.
- `python/bnbagent/signing/policy.py` and `python/bnbagent/signing/checks.py`: strict EIP-3009 domain/type/validity checks.
- `python/bnbagent/x402/signer.py`: route binding, canonical EIP-712 domain and field-shape checks, expected recipient check, wallet `from` binding, non-negative amount check, per-call cap, session cap.

## Lead: mutable budget tracker exposed by scoped signer

Classification: static design lead; source-equivalent arithmetic behaviour reproduced; NOT confirmed exploitable/reportable.

Observed source behaviour:
1. `X402Signer.budget` publicly returns the mutable `SessionBudgetTracker`.
2. The tracker exposes `rollback(token, amount)`.
3. An integrator holding the signer can call the public rollback method with a reservation amount, reducing tracked spend. A subsequent payment reservation can then fit under the configured cap even though the cumulative value of successful payments exceeds that cap.

Source-equivalent isolated arithmetic check (not execution of the repository package):
- Cap: 100 synthetic units.
- Reserve 100: tracked spend becomes 100.
- Call the exposed tracker's rollback for 100: tracked spend becomes 0.
- Reserve another 100: accepted; cumulative reservations in the scenario are 200 while tracked spend is 100.
- The equivalent minimal Python model was executed in the analysis runtime and printed:
  `{'cap': 100, 'spent_after_first_reservation': 100, 'spent_after_public_rollback': 0, 'second_reservation_allowed': True, 'spent_after_second_reservation': 100}`

Attacker prerequisites / competing explanation:
- The caller must already possess a live `X402Signer` object and be able to invoke its public `budget.rollback` method.
- The remote 402 challenge itself cannot invoke Python/TypeScript methods. No path was found from untrusted challenge fields to `rollback`.
- The API is designed to expose budget information and allow shared trackers; rollback is intended for internal reservation recovery.
- If the adversary has arbitrary code execution in the integrator process, the wallet/signing object and process are already within that trust boundary. Therefore this is presently an API encapsulation concern, not a demonstrated remote attacker exploit.
- No unauthorized signature or on-chain transfer was demonstrated.
- No known issue/duplicate search result identified this exact concern, but absence of a public issue is not proof of novelty.

Decision: reject as a bounty submission at this stage. Suggested hardening for maintainers would be a read-only budget view from the signer and an internal/private reservation handle so public callers cannot release arbitrary reservations. This is a design recommendation, not a reportable finding.

## Existing hardening / duplicate review

- Release notes for `bnbagent v0.5.1` / `@bnbagent/sdk v0.6.1` cite fixes for prior SDK bounty findings: SRC-1333, SRC-1348, SRC-1356, SRC-1399, SRC-1544, SRC-1609, SRC-1634, SRC-1359, SRC-1623, SRC-1635, SRC-1659, SRC-1661, SRC-1368, SRC-1332/1483, SRC-1628/1633.
- Current code contains explicit mitigations for negative amounts, canonical EIP-3009 field shape, expected recipient, sender binding, domain binding and atomic budget reservation.
- Official security documentation: https://docs.bnbchain.org/developer-kit/bnbagent-sdk/security/

## Execution record

- GitHub source and test files retrieved through the connected GitHub integration.
- Source-level tracing completed.
- A small source-equivalent arithmetic model executed successfully; it is not the actual SDK package.
- Actual `bnbagent` package is not installed in the local Python runtime.
- Repository clone / full project test suite not executed.
- No Foundry, Hardhat, pytest or TypeScript project tests executed.
- No fork or deployment created.
- No live service interaction.

## Other programme checks

- Corda Smart Contracts (HackenProof): listing says live since 16 October 2026, last updated 2 December 2026, but its terms identify it as a private programme requiring invitation/acceptance and confidentiality. No invitation was available, so no code testing or programme participation was attempted. Listing: https://hackenproof.com/programs/corda-smart-contracts/
- Plasma One (Cantina): listed public; smart-contract asset added 13 December 2026. Its policy requires local/private test environments and prior authorization for public testnet/mainnet deployments. No repository/harness was established this run. Programme summary: https://bountyhunte.rs/programs/plasma-95c90aa2
- HackerOne: current changelog says public launches/private programmes going public are frozen 3 December 2026 through 11 January 2027; existing programmes can continue.
- Intigriti, Bugcrowd, YesWeHack, Sherlock, Code4rena, Hats Finance and HackenProof directories were included in current platform intelligence searches. No additional candidate was promoted to testing this run.
- Immunefi excluded.

## Next validation step

Only reconsider the budget-tracker lead if a concrete supported integration pattern gives untrusted/agent-facing code access to the signer object and demonstrates a realistic route to call `rollback` without arbitrary process code execution. Otherwise treat it as an API-hardening suggestion, not a bounty finding. Prioritise other in-scope BNBagent SDK trust boundaries and fresh, public programmes.
