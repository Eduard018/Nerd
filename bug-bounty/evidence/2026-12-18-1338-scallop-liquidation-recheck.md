# Bug bounty research ledger — 2026-12-18 13:38 UTC

## Outcome
No confirmed reportable vulnerability. One Scallop liquidation path was re-reviewed against public source; static reasoning did not establish an attacker-profitable accounting violation. No local Move build or exploit test was run.

## Scallop Protocol — HackenProof
- Programme: https://hackenproof.com/programs/scallop-protocol-smart-contract
- Current listing: active; 100 reputation points and runnable PoC required; advertised range $30–$300,000. The scope is the core smart-contract repository.
- Repository: https://github.com/scallop-io/sui-lending-protocol
- Deployment-oriented branch previously identified: `mainnet-v1.8`, commit `7b8f003abdb7dc6e7998b8d1bad47b0452c79c63`.
- GitHub compare: `mainnet-v1.8` vs `main` reports main is 24 commits behind the branch (branch contains 24 commits not in main). Compare result status `behind`, ahead_by 0, behind_by 24.
- Exact pinned branch source retrieval by guessed paths returned 404 in this run; do not claim fresh source contents at that SHA were inspected here.
- Current default-branch source was retrieved at commit `334e93a1232a1d9417466080ae24491be3f7b27c`, including:
  - `contracts/protocol/sources/evaluator/liquidation_evaluator.move`
  - `contracts/protocol/sources/user/liquidate.move`
  - `contracts/protocol/liquidation-mechanism.md`
  - `contracts/protocol/docs/safety.md`
- The default-branch source is useful for understanding current design but is not a substitute for the deployment-oriented branch.

### Static path reviewed (default branch commit 334e93a...)
`liquidate_entry` -> `liquidate` -> version/market whitelist/obligation-lock checks -> interest accrual -> `calculate_liquidation_amounts` -> withdraw collateral -> decrease debt -> market accounting -> return remainder and liquidator collateral.

The evaluator:
1. Checks liquidatability by comparing weighted debt value with liquidation-adjusted collateral value.
2. Calculates 20% of total unweighted debt USD value per call, converted to the selected debt token, unless total debt value is at or below $10 (dust exception).
3. Converts repayment to liquidator/protocol collateral shares.
4. If required collateral exceeds available collateral, scales repayment and liquidator share using integer `mul_div`; protocol share receives the remaining collateral units.

### Hypothesis disposition
- Multi-debt cap: not a demonstrated bypass. The source and mechanism document describe a per-call cap; sequential calls are an intended gradual liquidation mechanism. No invariant breach established.
- Insufficient-collateral scaling: integer rounding allocates residual collateral to protocol share; no evidence of excess liquidator payout or under-collateralized debt reduction was demonstrated.
- Liquidator whitelist: prior source/test review found checks inside shared `liquidate`, not merely the entry wrapper; no bypass established.
- $10 threshold wording: code's `!gt(total_debts_value, threshold)` means less-than-or-equal; prose elsewhere sometimes says below. No meaningful security impact established.

### Reproduction status
No command or Move test was executed. No test output exists. Static source inspection only.

### Authorization and constraints
The programme's current page was freshly checked. No mainnet/public testnet interactions were performed. Any further executable testing must use a private test environment consistent with programme rules. Do not submit or contact the programme without explicit user approval.

### Next validation
1. Fetch the exact `mainnet-v1.8` source tree at commit `7b8f003abdb7dc6e7998b8d1bad47b0452c79c63` using the actual paths from that branch (the paths differ from current default branch).
2. Inspect deployment package metadata and map the source commit to the deployed package independently.
3. If a private Move test harness is available, test multi-debt liquidations, repeated calls, dust boundary ($10 exactly), and collateral-scaling rounding with synthetic coins. A passing test is not a vulnerability unless it demonstrates a security invariant violation.

## Other current programme checks
- Ticko Testnet Web (HackenProof): active, only `https://testnet.ticko.xyz` in scope; testnet accounts/wallets and mock USDT controlled by researcher; two researcher-controlled accounts for cross-account tests. No invitation requested and no app tested. https://hackenproof.com/programs/ticko-testnet-web
- NAVI Protocol (HackenProof): active; `lending_core` and `oracle` in scope; incentive modules excluded unless impact lands on in-scope contract. Version-27 source mapping remains unresolved. https://hackenproof.com/programs/navi-protocol
- BNB Chain: Hooke precompiles documentation checked; no new exploit established. https://docs.bnbchain.org/announce/hooke-bsc/

## Platform sweep
Fresh web search covered HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Sherlock, Code4rena, Hats Finance and BNB Chain. Immunefi and its programmes were excluded from target selection. New HackenProof listings observed: Hsuite Web DualDefense (9–30 Dec), Beldex Audit Contest (9–30 Dec), and Bitcoin Hyper L2 DualDefense (1–22 Dec). Beldex contest has a submission fee; no entry or fee was made. No code-level candidate from these listings was validated this run.

## Execution accounting
- Local builds: 0
- Local exploit tests: 0
- Production/testnet interactions: 0
- Reports submitted: 0
- Programme contacts: 0
- Fees/spend: $0
