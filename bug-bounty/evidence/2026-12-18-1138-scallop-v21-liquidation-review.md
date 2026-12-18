# Multi-platform bug bounty research — 2026-12-18 11:38 UTC

## Outcome
No confirmed reportable vulnerability this iteration. Two Sui lending targets were reviewed at source level. The NAVI source/deployment mismatch was confirmed; Scallop's exact deployed package branch was located and its liquidation/flash-loan paths reviewed. No exploit was reproduced and no tests/builds were run.

## Lead A — Scallop Protocol (HackenProof)
- Programme: https://hackenproof.com/programs/scallop-protocol-smart-contract
- Status: active listing verified 18 Dec 2026; exact in-scope asset is https://github.com/scallop-io/sui-lending-protocol (core smart-contract protocol).
- Reward ceiling: $300,000. PoC required, 100 reputation points, platform-only confidential disclosure; no submission fee noted in current programme result.
- Exact deployed source branch: `mainnet-v1.8`
- Branch commit: `7b8f003abdb7dc6e7998b8d1bad47b0452c79c63`
- Commit date/message: 2026-12-08 11:09:57 UTC, `feat: add liquidator whitelist`.
- `contracts/protocol/Move.mainnet.toml` published-at: `0x41b449cbd50bab1065d63642b156755395ecd9d010de2a8276af3eb78f6905e6`. This matches the SuiWire tracker’s current v21 package prefix `0x41b4…05e6`; tracker records v20→v21 on 2026-11-20, transaction `DqsAuu…c3HP`.
- Files inspected:
  - `contracts/protocol/sources/evaluator/liquidation_evaluator.move`
  - `contracts/protocol/sources/user/liquidate.move`
  - `contracts/protocol/sources/user/flash_loan.move`
  - `contracts/protocol/sources/user/withdraw_collateral.move`
  - `contracts/protocol/sources/market/market.move`
  - `contracts/libs/coin_decimals_registry/sources/coin_decimals_registry.move`
  - `contracts/protocol/Move.mainnet.toml`
- Attack preconditions considered: ordinary permissionless liquidator; unhealthy obligation; supported debt/collateral pair; valid oracle prices and decimals registry; no privileged configuration changes.
- Path reviewed: liquidate → accrue market/obligation → calculate_liquidation_amounts → max_repay_amount → debt_to_collateral_amount → collateral cap/proportional scaling → obligation debt/collateral mutation → reserve/market accounting.
- Invariants: repayment cannot exceed the per-call debt cap; collateral paid out is bounded by the obligation’s available collateral; debt reduction must correspond to the repayment coin; flash-loan hot-potato must be consumed with principal+fee.
- Static observations: 20% per-call portfolio debt cap; dust threshold permits full repayment for <=$10 positions; insufficient collateral scales repayment and collateral portions proportionally; protocol receives rounding remainder. This appears internally consistent in reviewed code. No attacker-controlled way to alter CoinMetadata for an already-created coin type was identified; permissionless decimals registration uses the unique CoinMetadata<T> and is first-write-only.
- Competing explanations: documented soft-liquidation/dust policy; rounding remainder intentionally allocated to protocol; liquidator whitelist is an admin-configurable feature and not attacker-controlled.
- Known issues/audits: programme and repository expose historical audit/fix branches; this iteration did not retrieve and reconcile every historical audit PDF. No claim of duplicate clearance.
- Reproduction: none. No Move build, unit test, fork or Sui CLI command executed.
- Confidence: no current finding. Next step: compare v21 branch against prior audit snapshots and inspect exact branch changes, especially liquidator whitelist and new liquidation accounting, before selecting any test hypothesis.

## Lead B — NAVI Protocol (HackenProof)
- Programme: https://hackenproof.com/programs/navi-protocol
- Exact in-scope source: `naviprotocol/navi-smart-contracts/tree/main/lending_core` and `.../oracle`; `incentive.move` and `incentive_v2.move` excluded.
- Public repo main commit inspected: `db60087a454c84279c285bbd29c8e0e2543e1c07`; `lending_core/Published.toml` declares v26 and package `0x512f28261c1a293f49416d8885b8d5d32bde6dd68a99a0be36fe42b248e6833a`.
- Current deployed v27 reported by SuiWire: package prefix `0xb3e3…0089`, upgrade 2026-11-26, tx `5Nb6Z6…xYtt`.
- Official upgrade notice: https://docs.naviprotocol.io/docs/developer/smart-contract-overview/release-history/navi-lending-protocol-upgrade-announcement-2026-11-26
- Files inspected: lending_core flash_loan, logic, storage, plus other user/validation/pool modules in prior retrieval.
- Flash-loan path and repayment checks reviewed; no underpayment or pool-drain path established.
- Key current-v27 changes per official notice: per-operation pause, USD outflow limits for withdraw/borrow, composite LST oracle feeds, dust/zero withdrawal handling, parameter validation. Existing shared objects and positions carry over.
- Three audit providers named by NAVI: Asymptotic, MoveBit, Veridise; repo includes 2026 E-Mode MoveBit and Veridise PDFs and Asymptotic formal-verification PDF.
- Disposition: source-to-deployment mapping remains unresolved. Do not claim v26 source findings apply to v27. Official docs state packages are published on Move Registry; Sui source verification should be used to match deployed package.
- Reproduction: none; no Sui CLI, Move build, fork or tests executed.
- Next step: obtain v27 source through Move Registry/source verification and reconcile all three upgrade audits before testing composite-oracle and rate-limit interactions.

## Other programme checks (fresh search 18 Dec 2026)
- HackerOne: December changelog says public campaign launches/private-to-public launches frozen 3 Dec 2026–11 Jan 2027; existing campaigns continue.
- Intigriti: Hostinger Sprint remains newly expanded; Aikido and current programme listings checked.
- Bugcrowd: ClickHouse activity showed accepted reports on 11, 13 and 14 Dec 2026.
- YesWeHack: Hacktivity showed fresh entries on 18 Dec 2026 (XXE, authentication, open redirect, business logic).
- Cantina: Paxos remains a public programme candidate; no source review this run.
- Sherlock: newest listings checked; no new target selected.
- Code4rena: closure status checked.
- Hats Finance: no newly verified source-level target selected.
- HackenProof: Ticko Testnet Web remains active; only `https://testnet.ticko.xyz` is in scope. Access requires Discord invite, researcher-owned accounts/wallets, mock USDT; mainnet beta, smart contracts, mobile and third parties excluded.
- BNB Chain: current scope/policy checked. Hooke testnet scheduled 2026-12-21 06:30 UTC; mainnet not scheduled. BNB policy excludes known issues and forbids AI-generated/automated reports. No BNB tests executed.
- Immunefi explicitly excluded.

## Execution ledger
- Source files retrieved: NAVI and Scallop via connected GitHub integration.
- Static paths reviewed: Scallop liquidation, flash loan, withdrawal; NAVI flash-loan/accounting.
- Local builds: 0.
- Local exploit tests: 0.
- Exact test commands/output: none; no test run.
- Production/testnet interactions: 0.
- Reports submitted/contact made: 0.
- Money spent: $0.
- GitHub repository: Eduard018/Nerd. This report is stored on a new research branch only.
