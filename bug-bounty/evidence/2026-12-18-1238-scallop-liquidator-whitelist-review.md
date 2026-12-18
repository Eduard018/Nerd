# Bug bounty evidence ledger — 2026-12-18 12:38 UTC

## Run outcome
No confirmed reportable vulnerability. No local build or exploit test was executed. Static source review only.

## Lead A — Scallop Protocol (HackenProof)
- Programme: https://hackenproof.com/programs/scallop-protocol-smart-contract
- Exact asset: `scallop-io/sui-lending-protocol`, branch `mainnet-v1.8`
- Exact commit: `7b8f003abdb7dc6e7998b8d1bad47b0452c79c63` (2026-12-08 11:09:57Z)
- Published package in `contracts/protocol/Move.mainnet.toml` and `publish-result.mainnet.json`: `0x41b449cbd50bab1065d63642b156755395ecd9d010de2a8276af3eb78f6905e6`.
- Relevant files:
  - `contracts/protocol/sources/user/liquidate.move`
  - `contracts/protocol/sources/evaluator/liquidation_evaluator.move`
  - `contracts/protocol/sources/app/app.move`
  - `contracts/protocol/sources/test/test_cases/liquidator_whitelist_test.move`
  - `contracts/protocol/sources/market/market_dynamic_keys.move`
- Static path: `liquidate_entry` delegates to `liquidate`; `liquidate` checks protocol version, market whitelist, caller's sender address against optional per-market liquidator whitelist, then computes repayment/collateral via `calculate_liquidation_amounts`. It withdraws collateral, decreases debt, books inflow/liquidation accounting, and returns remainder plus collateral.
- New functionality in commit: admin-cap-gated add/remove/toggle liquidator whitelist. Unset switch defaults off. Empty whitelist cannot be enabled; last member cannot be removed while enabled. The sender is checked inside shared `liquidate`, so both public and entry wrappers inherit the gate.
- Existing Move tests explicitly cover permissionless default, add-before-enable, allowed/blocked liquidator, removal, entry wrapper, toggle off/on, frozen market and empty-list safeguards.
- Hypothesis screened: bypass via alternate public wrapper. Rejected statically: entry wrapper delegates to same guarded `liquidate` function. No alternate unguarded liquidation path identified in retrieved user module list.
- Attacker preconditions for a real bypass would require an externally callable liquidation path that skips the shared guard; none established.
- Impact: none demonstrated.
- Known issue/duplicate: this is a documented feature and tests directly cover intended authorization behavior; no vulnerability claim.
- Reproduction: none; Move CLI unavailable/not invoked. No command/output is claimed.
- Confidence: high that this specific wrapper-bypass hypothesis is not supported by this source. Remaining scope: inspect all package entry points and actual deployed bytecode/source correspondence, then review audit findings.
- Next validation: local `sui move test` after obtaining the pinned repository and toolchain; specifically add a negative test only if a second public liquidation route is found.

## Lead B — BNB Chain Hooke (official programme)
- Scope/policy: https://bugbounty.bnbchain.org/scope-policy
- Official current upgrade docs: https://docs.bnbchain.org/announce/hooke-bsc/
- Fresh 2026-12-17 announcement: https://www.bnbchain.org/en/blog/introducing-hooke-hardfork-testnet-changes-post-quantum-security
- Chapel activation: 2026-12-21 06:30 UTC; Geth v1.8.3 and Reth-BSC v1.0.1 listed. Mainnet not scheduled in this release.
- Static cross-client consistency was previously reviewed; this run rechecked fresh official docs and release notes. No new source-level exploit or divergence established.
- No builds, test vectors, or network interactions executed.

## Programme intelligence checked
- Ticko Testnet Web (HackenProof): active; only https://testnet.ticko.xyz in scope. Rules require Discord access code, researcher-owned accounts/wallets and mock USDT; cross-account tests must use two accounts controlled by researcher. Mainnet beta, contracts, mobile apps, other environments and third parties excluded. Source: https://hackenproof.com/programs/ticko-testnet-web
- BNB Hooke: Chapel activation schedule confirmed by official docs.
- Public platform searches: HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Sherlock, Code4rena, Hats Finance and BNB Chain. Immunefi excluded.
- No external target was tested, no accounts were created, no live or testnet interaction occurred, no report submitted, no money spent.

## Exact execution record
- GitHub repository tree/source reads succeeded through the connected GitHub integration.
- Scallop mainnet branch ref resolved to commit `7b8f003abdb7dc6e7998b8d1bad47b0452c79c63`.
- Files retrieved: liquidation entry module, liquidation evaluator, admin app module, whitelist Move tests, mainnet package manifest and publish-result metadata.
- Local builds: 0.
- Exploit tests: 0.
- Confirmed vulnerabilities: 0.

## Overall disposition
No submission-ready finding. Do not submit. Continue with Scallop full entry-point inventory and authorized Ticko testnet access only if access is independently granted under its rules.
