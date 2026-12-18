# Multi-platform bug bounty iteration — 2026-12-18 07:38 UTC

## Outcome
No confirmed exploitable/reportable vulnerability. Osero SDK v1.1.0 exact pinned source was retrieved and reviewed. One resume-state trust-boundary hypothesis was rejected as caller-controlled local state / documented custom-executor behavior. No API requests, production interactions, reports, or payments.

## Osero SDK and Swap API — Sherlock
- Status: accepting reports; public policy snapshot retrieved 2026-12-18.
- Policy/scope: https://bugbounty.fyi/programs/osero-sdk-and-swap-api (mirror of Sherlock policy; official program linked there). Sherlock source listing: https://app.sherlock.xyz/bug-bounty/455
- Exact white-box scope: `@osero/client 1.1.0`, `osero-io/kit`, `packages/client/src`, commit `63f918f27851b2a547f2d39bafba1e7c3ea14a5c`.
- Hosted API scope: `https://api.osero.org` limited to GET /v1/swap/assets, POST /v1/swap/quote, POST /v1/swap/quote/refresh, GET /v1/swap/status/:txHash, GET /health. Staging `https://api-dev.osero.org` is testing-only for approved intrusive proofs; no requests sent.
- In-scope high/critical concerns include transaction recipient/calldata/value/approval mutation accepted by SDK, quote/plan invariant bypass, expired quote execution, malicious API responses accepted by SDK, and slippage-bound bypass.
- Testing rules: POC required; no automated fuzzers, load testing, credential stuffing, other-user data access, DoS, out-of-scope API paths, third-party infrastructure or smart contracts. Black-box requests limited to 10/min and must use the required X-Bug-Bounty header and own API key/test data. API intrusive testing only on staging and stop at first proof. Public disclosure prohibited before fix and permission.
- SDK source exact commit: `63f918f27851b2a547f2d39bafba1e7c3ea14a5c` (verified commit API response; release commit 2026-11-17T18:12:45Z).
- Relevant source files fetched at that exact commit:
  - `packages/client/src/lib/validation.ts`
  - `packages/client/src/lib/plan.ts`
  - `packages/client/src/lib/adapters.ts`
  - `packages/client/src/lib/actions/prepareSwap.ts`
  - `packages/client/src/lib/actions/prepareSwap.test.ts`
  - `packages/client/src/lib/plan.test.ts`
  - `packages/client/src/lib/api.test.ts`
  - `docs/osero-sdk/v1-release-findings.md`

### Hypothesis examined: caller-supplied resume state can skip prior plan steps
- Suspected invariant: resume must never skip a step that was not actually completed.
- Path: `runExecutionPlan()` in `packages/client/src/lib/adapters.ts` calls `resumeExecutionPlan()`; this uses `validateResumeState()` in `validation.ts`, then starts execution at `confirmed.length`.
- Observation: `validateResumeState()` checks planId, ordered prefix, step ID/index/operation, success status and hash string consistency, but does not independently query a chain receipt or cryptographically prove completion.
- Potential impact considered: crafted persisted resume state could mark a prior approval/swap step complete and cause the executor to skip it.
- Competing explanation / rejection: resume state is caller-supplied local execution context, not a server-authenticated proof. Skipping a user's own step generally causes later dependent steps to fail or changes the caller's own execution flow; no attacker-controlled route to make another wallet sign a malicious transaction was established. The release findings document F04 as fixed and says resume skips only steps proven complete; it also explicitly describes limits for custom executors that report completed steps without confirmations. The custom executor is itself a caller-trusted execution boundary. This is not presently a reportable finding.
- Known issue check: F01–F21 from `docs/osero-sdk/v1-release-findings.md` reviewed for resume/receipt/confirmation references. F04 is the directly related prior finding and marked fixed; its stated limitation is relevant. No claim of a bypass.
- Confidence: high that current static observation alone is insufficient; no exploit demonstrated.
- Next validation: if continuing, inspect every bundled adapter's failure-to-resume derivation at the pinned commit and confirm all use the completed prefix produced by adapter receipt handling; only promote if a remote attacker-controlled API/plan input can bypass those checks and cause a malicious transaction to be signed.

### Reproduction and execution
- No local tests or builds executed.
- GitHub exact commit metadata and recursive tree were fetched successfully.
- Relevant source and test files were fetched through connected GitHub.
- Attempted local shallow clone of `osero-io/kit` at the pinned commit; failed before checkout because the container could not resolve github.com (`Could not resolve host: github.com`). No test output is claimed.
- No live API calls, staging calls, wallets, keys, or funds used.

## Current programme checks (fresh web search 2026-12-18)
### Ticko Testnet Web — HackenProof
- Active; exact in-scope target `https://testnet.ticko.xyz`; live since 2026-12-09, policy updated 2026-12-16.
- Reward ceiling $200,000; PoC required; $1 submission fee and 100 reputation points.
- Only researcher-controlled testnet accounts/wallets/mock USDT. Mainnet beta, other environments, mobile, nodes, smart contracts and third parties out of scope. Cross-account tests must use two accounts controlled by researcher. Public balances/positions by wallet address are intended.
- Focus: deposits, withdrawals, transfers, orders, margin, liquidation, settlement, permissions and transaction integrity.
- Source: https://hackenproof.com/programs/ticko-testnet-web
- No access code requested; no testnet interactions performed.

### BNB Chain
- Official scope currently includes bsc, reth, reth-bsc, tss-lib and specified smart-contract repositories.
- DoS, known issues and no-impact issues excluded. Reports must reflect independent researcher analysis; automated/scripted/AI-generated reports prohibited.
- Policy: https://bugbounty.bnbchain.org/scope-policy
- No tests performed.

### Other platform sweep
- HackerOne: holiday freeze for new public launches through 2027-01-11; existing programmes may continue.
- Intigriti: Hostinger Sprint remains active and seven new assets were listed, including ai-builder.hostinger.com from 2026-12-17.
- Bugcrowd: Capable for Confluence public engagement checked; current change feed also shows new/relisted programmes requiring exact scope verification.
- YesWeHack: public programme directory and 2026-12-18 Hacktivity refreshed.
- Cantina: Paxos remains a listed public bounty candidate.
- Sherlock: Osero and Mezzanine checked; Mezzanine's `woof-software/mezzanine-sc` was removed from scope and is not researched.
- Code4rena: closure confirmed by public listings; historical reports only.
- Hats Finance: no new exact source/scope candidate verified this iteration.
- HackenProof: Ticko, RedStone and current live directory refreshed.
- Immunefi excluded as instructed.

## Evidence / sources
- Osero official program policy snapshot (policy text mirrored and checked): https://bugbounty.fyi/programs/osero-sdk-and-swap-api
- Osero exact source commit: https://github.com/osero-io/kit/commit/63f918f27851b2a547f2d39bafba1e7c3ea14a5c
- Osero validation source: https://github.com/osero-io/kit/blob/63f918f27851b2a547f2d39bafba1e7c3ea14a5c/packages/client/src/lib/validation.ts
- Osero adapter source: https://github.com/osero-io/kit/blob/63f918f27851b2a547f2d39bafba1e7c3ea14a5c/packages/client/src/lib/adapters.ts
- Osero known findings: https://github.com/osero-io/kit/blob/63f918f27851b2a547f2d39bafba1e7c3ea14a5c/docs/osero-sdk/v1-release-findings.md
- Ticko policy: https://hackenproof.com/programs/ticko-testnet-web
- BNB policy: https://bugbounty.bnbchain.org/scope-policy
- HackerOne December changelog: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- YesWeHack public directory: https://yeswehack.com/programs
- Daily changes feed: https://bugbounty.fyi/changes

## Final status
- Confirmed vulnerabilities: 0
- Static hypothesis rejected as insufficient: 1
- Local tests/builds executed: 0
- Production/staging interactions: 0
- Reports submitted: 0
- Money spent: $0
