# Multi-platform bug bounty iteration — 2026-12-17 21:38 UTC

## Outcome

No new confirmed exploitable/reportable vulnerability. No PoC or local test was run. This ledger records a source review and scope clarification, not a finding.

## NAVI Protocol Web — HackenProof

- Programme: https://hackenproof.com/programs/navi-protocol-web
- Current exact in-scope assets on the page updated 2026-12-17: `https://naviprotocol.io`, `https://app.naviprotocol.io`.
- Programme status: active; PoC required; rewards shown $100–$10,000; last updated 2026-12-17.
- Rules: no automated/active exploit tools or high-traffic scanners; only own accounts; no user data; no DoS; report within 24 hours exclusively through HackenProof; no public/partial disclosure.
- Primary page: https://hackenproof.com/programs/navi-protocol-web.md
- Scope caveat: NAVI's documentation at https://docs.naviprotocol.io/docs/protocol/security/bug-bounty still says web app and APIs are not in scope, but explicitly says the HackenProof page is the source of truth. The later HackenProof page revision (17 Dec) lists both web assets. Treat the current HackenProof page as the controlling scope; if any uncertainty remains before testing, obtain written clarification through the programme, without testing meanwhile.
- Submission count shown: 133; total rewards shown: $100; do not infer that a specific issue is undisclosed from these aggregate counters.

### NAVI web-source access

- Connected GitHub repository search for NAVI frontend returned no repository.
- The public `naviprotocol/naviprotocol-monorepo` link referenced in protocol materials is an SDK repository, not evidence of the actual production web frontend source.
- No account was created; no requests were sent to either in-scope web asset; no live testing performed.
- Status: scope verified on platform; source mapping unavailable; no vulnerability hypothesis advanced.

## NAVI Protocol smart contracts — separate HackenProof programme

- Programme: https://hackenproof.com/programs/navi-protocol
- In-scope code: `lending_core` and `oracle`; `incentive.move` and `incentive_v2.move` excluded unless impact lands on an in-scope contract.
- Official docs: https://docs.naviprotocol.io/docs/protocol/security/bug-bounty
- Current mainnet package versions in repository README: lending_core v26, package ID `0x512f28261c1a293f49416d8885b8d5d32bde6dd68a99a0be36fe42b248e6833a`; oracle v5, package ID `0x4837ae94425107554c8847721cf9954c1ad8e10520433b9e37dc11c507148bea`.
- Source commit reviewed: `db60087a454c84279c285bbd29c8e0e2543e1c07` (latest public commit returned by connected GitHub search; 2026-11-18).
- Source repository: https://github.com/naviprotocol/navi-smart-contracts/tree/db60087a454c84279c285bbd29c8e0e2543e1c07
- Exact files reviewed: `SECURITY.md`, `README.md`, `lending_core/sources/logic.move`, `lending_core/sources/lending.move`, `lending_core/sources/storage.move`, `lending_core/sources/validation.move`, `lending_core/sources/dynamic_calculator.move`.
- Security policy: report via HackenProof; no public GitHub vulnerability issue; coordinated disclosure permits publication 30 days after on-chain fix; SEAL Safe Harbor covers deployed lending_core/oracle package families on Sui mainnet. Do not rescue/move assets absent the programme's explicit process.

### Source path and rejected hypothesis

1. `lending.move::base_liquidation_call` deposits the supplied debt balance into the debt pool, converts it to normal amount, then calls `logic::execute_liquidate`.
2. `logic::execute_liquidate` checks debt/collateral membership, updates indexes, validates token types, checks user unhealthy, and calls `calculate_liquidation`.
3. `calculate_liquidation` caps liquidation value by collateral liquidation ratio, supplied repay value, and current loan value; computes bonus/treasury/excess; converts values back to debt/collateral units.
4. The caller reduces borrower debt by calculated debt amount, removes loan asset when fully liquidated, transfers collateral/bonus, deposits treasury share and returns excess debt coin.

- Reviewed invariant: debt reduction, collateral removal, bonus, treasury and excess repayment must all be derived from the same capped liquidation value.
- No concrete mismatch or attacker-controlled bypass was established in this static pass. The calculations appear internally consistent for the examined branches; no claim of correctness beyond those branches.
- Competing explanation: pool normalization and rounding may explain apparent unit differences; must be modelled with actual Move execution before alleging loss.
- Known-issue/audit check: official audit directory lists Asymptotic Sep 2026 formal verification of lending/oracles/incentives/E-Mode; MoveBit Jul 2026 Pyth Pro oracle audit; Veridise and MoveBit Feb/Jan 2026 E-Mode audits; OtterSec Dec 2025 vSUI Pool Manager; OtterSec May 2025 NAVI protocol; plus older audits. Audit directory: https://docs.naviprotocol.io/docs/protocol/security/audit-report
- Prior known audit items include stale oracle update interval and generic CoinType validation, documented as fixed in prior audits. Do not resubmit those without evidence of regression in v26.
- Status: static review only; no reproduced vulnerability.

### Dynamic calculator false-positive check

- In `lending_core/sources/dynamic_calculator.move`, `dynamic_liquidation_threshold` appends the estimated asset to its local collateral vector even when `is_increase == false`, unlike adjacent dynamic collateral/loan aggregation functions.
- For estimate-borrow paths this can add a zero-valued collateral entry; in E-Mode it may also query E-Mode asset factors for that asset. This appears capable of causing a calculator abort for an unsupported E-Mode asset, but the inspected function is a calculator/read path and no state-changing financial impact was shown.
- Rejected as a bounty lead: no meaningful fund loss, unauthorized state transition, or security boundary impact demonstrated. Do not promote without a demonstrated protocol-level consequence.

### Local execution status

- Environment check command: `command -v sui || true; command -v move || true; command -v cargo || true; git --version; df -h . | tail -1`
- Exact observed output:
  - no path printed for `sui`, `move`, or `cargo`;
  - `git version 2.47.3`;
  - filesystem `overlay 32G 5.3M 30G 1% /`.
- Consequently, `sui move build` and `sui move test` were not run. No test output is claimed. Need a Sui CLI/toolchain matching the repository lockfile before any PoC can be executed.
- No local fork/harness created this iteration.

## Telenor Sweden — YesWeHack

- Programme: https://yeswehack.com/programs/telenor-sweden-public-bug-bounty-program
- Current listing: public, 20 scopes, €50–€6,000; last updated 2026-12-16.
- Policy change allows multiple accounts owned by the researcher for user/role authorization tests; no shared test accounts; never access other users' data; no volumetric availability testing; qualifying reports must be filed within 24 hours exclusively through YesWeHack.
- Source: https://huntdeck.io/changes/16814
- No assets tested; scope list needs exact per-host exclusion review before choosing an asset.

## BNB Chain

- Official policy: https://bugbounty.bnbchain.org/scope-policy
- In-scope repos include `bnb-chain/bsc`, `bnb-chain/reth`, `bnb-chain/reth-bsc`; DoS and known issues excluded; reports must be independently authored (AI-generated reports prohibited).
- Current BSC v1.8.3 release published 2026-12-17; Chapel testnet activation 2026-12-21 06:30 UTC; mainnet activation not scheduled in this release.
- Reth-BSC open PR review: #696 BSC capability handshake, #695 blob hash/fee-cap admission, #693 Docker/Engine RPC credentials code-scan fix. No new independent exploit path established; no tests run.
- BSC open PRs include #3936 oversized transaction rejection (DoS-related/excluded), #3933 Amsterdam-gated double-sign evidence hashing, and PtolemyII EIP-8141 frame transaction draft. Previously reviewed PRs are not retested absent new evidence.

## Platform sweep

- HackerOne: December 2026 changelog confirms public-launch freeze through 2027-01-11 UTC; campaigns booked before freeze can continue.
- Intigriti: Hostinger Sprint remains active through 2027-01-17; seven assets include hpanel, builder, ecommerce, payments, reach, ai-builder, mail. Full policy is required before testing; no Hostinger access/test this run.
- Bugcrowd: Capable for Confluence public engagement; customer instances/data prohibited, isolated researcher namespace is the intended test environment.
- YesWeHack: Louis Vuitton, Telenor Sweden and FDJ United visible in current public listings; no new target tested.
- Cantina: one public Cantina bounty listed; no fresh source-level target selected.
- Sherlock: no verified active contest selected in this run.
- Code4rena: official site says closed.
- Hats Finance: no new current source-backed candidate selected.
- HackenProof: current listings include Unitus V2 (updated 17 Dec), NonKyc.io (updated 17 Dec), Bitunix Web (updated 17 Dec), NAVI Web (updated 17 Dec), Ticko Testnet (updated 16 Dec). Programme-level rules must be checked before research.
- Immunefi excluded as instructed.

## Final status

- Confirmed new vulnerabilities: 0.
- Source-level hypotheses promoted to reportable: 0.
- Tests/builds executed: 0.
- Production requests/interactions: 0.
- Reports submitted: 0.
- Money spent: $0.
- Next best research directions: (1) clarify NAVI Web scope precedence before any manual testing, (2) use an installed Sui toolchain to run the published v26 test suite and add narrowly scoped liquidation/accounting regression tests, (3) select a Telenor asset only after exact exclusion review, (4) continue Hostinger only after satisfying its account and AI-tool policy.

No finding should be submitted from this iteration.
