# Multi-platform bug bounty research — 2026-12-17 05:38 UTC

## Run outcome
No new confirmed, submission-ready vulnerability. Immunefi excluded. No programme contacted, no production endpoint probed, no funds moved, and no report submitted.

## Fresh platform intelligence (web checked 2026-12-17)
- New listing feed: https://bugbountytips.org/changes
  - KAYAK (HackerOne) added an out-of-scope iCal path on 17 Dec; no target selected.
  - Fing (Intigriti) no longer listed on 17 Dec; not eligible as an active target.
  - Lightspark removed `https://github.com/buildonspark/spark` from scope on 16 Dec; do not test that repository under that programme.
  - GoDaddy VDP no longer listed on 16 Dec.
  - HackerOne holiday freeze continues 3 Dec 2026–11 Jan 2027; existing campaigns can continue.
- New-programme overview: https://bugbounty.fyi/research/new-bug-bounty-programs
- Ticko Testnet Web official programme: https://hackenproof.com/programs/ticko-testnet-web
  - Active; exact in-scope target is https://testnet.ticko.xyz. Mainnet Beta, mobile, nodes, smart contracts and third parties are explicitly out of scope.
  - Requires Discord access code; researcher-controlled wallets/accounts/test funds only; two controlled accounts for cross-account tests. Public wallet balances/positions are intentional. Do not test other Ticko environments.
  - No access code obtained and no testnet activity performed.
- Osero SDK and Swap API Sherlock programme snapshot: https://bugbounty.fyi/programs/osero-sdk-and-swap-api
  - Active; in-scope source is `osero-io/kit`, package `@osero/client@1.1.0`, exact commit `63f918f27851b2a547f2d39bafba1e7c3ea14a5c`.
  - API scope is only GET /v1/swap/assets, POST /v1/swap/quote, POST /v1/swap/quote/refresh, GET /v1/swap/status/:txHash and GET /health on api.osero.org and api-dev.osero.org.
  - Custom smart contracts are explicitly out of scope. Public policy snapshot indicates a 250 USDC submission deposit for paid reports; no deposit paid and no report attempted.

## Osero source review (actual pinned commit)
Repository tree retrieved through connected GitHub integration at commit `63f918f27851b2a547f2d39bafba1e7c3ea14a5c`. Files inspected:
- `packages/client/src/lib/api.ts`
- `packages/client/src/lib/actions/quoteSwap.ts`
- `packages/client/src/lib/actions/prepareSwap.ts`
- `packages/client/src/lib/plan.ts`
- `packages/client/src/lib/validation.ts`
- `packages/client/package.json`
- `docs/osero-sdk/v1-release-findings.md`

### Lead A — hosted quote approval calldata
The public release-findings document describes F03: hosted quote approval calldata integrity. Treat that as a publicly documented known issue / duplicate risk, not a fresh discovery.
At the bounty-pinned commit, `api.ts` calls `assertApprovalCalldata()` for each approval step. It decodes ERC-20 calldata, requires `approve(spender, requiredAmount)`, and compares against canonical ABI encoding to reject trailing bytes. Quote invariants also bind refresh wallet, input amount, requested assets, chain metadata, provider, slippage, and referral fields.
Decision: the historical approval-calldata concern is materially addressed in this pinned snapshot. No report.
Source: `api.ts` around lines 2269–2485.

### Lead B — hosted execution transaction semantics (duplicate confirmed)
The SDK validates the hosted execution transaction's source chain and sender but does not apply the same semantic calldata constraints to its recipient/calldata as it does to approval steps. This initially appeared worth investigating.
GitHub issue search then found an existing public report:
- https://github.com/osero-io/kit/issues/120 — opened 27 Nov 2026; describes insufficient validation of the hosted execution-step transaction and an attacker-chosen destination. This is the same lead and predates this run.
Decision: reject as a known/duplicate finding. Do not reproduce or resubmit.

### Lead C — quote minimum-output/slippage binding (duplicate confirmed)
The pinned `assertSwapQuoteInvariants()` checks that minimumOutput is no greater than expectedOutput and checks the requested slippage value, but the inspected block does not derive and compare the minimumOutput floor to the requested slippage tolerance.
GitHub issue search found:
- https://github.com/osero-io/kit/issues/127 — opened 6 Dec 2026; specifically reports minimumOutput not being validated against requested slippage, including a claimed 1-wei floor at 5 bps.
Decision: reject as known/duplicate. The public issue predates this run; no reproduction performed.

### Lead D — cross-chain recovery transaction binding (duplicate confirmed)
GitHub issue search found:
- https://github.com/osero-io/kit/issues/122 — opened 30 Nov 2026; reports recovery transaction not bound to the transfer being recovered.
- https://github.com/osero-io/kit/issues/125 — opened 2 Dec 2026; separately reports recovery transaction content not validated against recovery context.
Decision: reject both as already publicly disclosed leads; no reproduction performed.

### Lead E — aggregate approval exposure (duplicate confirmed)
GitHub issue search found:
- https://github.com/osero-io/kit/issues/135 — opened 15 Dec 2026; reports aggregate approval exposure in the SDK swap flow.
Decision: reject as duplicate/known; no reproduction performed.

### Lead F — execution plan account/chain binding
The public v1 release findings document describes an earlier account-binding concern. The pinned source's `validateExecutionPlan()` validates every step, rejects mixed-account plans, and rejects mixed-chain plans unless explicit chain transitions are required. `validateExecutorBinding()` checks the executor against the first step; plan validation already enforces one account across all steps.
Decision: no bypass demonstrated; historical concern is addressed by plan-wide validation.

## Tests / reproduction
- Exact source files and pinned Git tree retrieved via connected GitHub.
- GitHub issue search performed against `osero-io/kit`; five public security issue leads were compared and rejected as prior disclosures.
- No repository clone, package install, unit tests, build, fork, API requests or testnet transactions were executed.
- No command/output exists for an exploit reproduction; do not claim otherwise.

## Other platform checks
- HackenProof live listings: https://hackenproof.com/programs
  - Ticko Testnet Web selected for possible authorized testnet work.
  - Corda remains source-access gated and was not pursued this run.
- Intigriti: Hostinger Sprint listed 16 Dec with seven web assets, $100–$25,000; only tracker details were available in this pass, so no testing.
- Cantina: Plasma One is listed with a $25,000 ceiling and a 30 USDC report deposit. Current listing indicates a smart-contract asset was added, but its contract repository/addresses and complete local test material were not verified. Its policy prohibits mainnet/public-testnet testing without prior authorization; no test performed.
- Bugcrowd: Capable for Confluence newly listed; full programme rules not validated this run.
- YesWeHack: BoursoBank active; six scoped assets and strict PII/data-handling restrictions. No authenticated testing performed.
- Sherlock, Code4rena, Hats Finance and BNB Chain listings/policy checked. BNB official policy: https://bugbounty.bnbchain.org/scope-policy. AI-generated/automated reports are prohibited; known issues, prior audit findings, DoS and no-impact issues excluded. Prior BNB hypotheses not repeated without new evidence.
- Platform change feed: https://bugbountytips.org/changes. HackerOne holiday freeze details: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog

## Final status
- Confirmed new vulnerabilities: 0
- Osero source files inspected: 6
- Public duplicate security leads identified: 5
- Reproduced exploit tests: 0
- Mainnet-fork tests: 0
- Production interactions: 0
- Reports submitted: 0

## Next validation priorities
1. Ticko is the strongest available controlled web testnet target, but requires the programme's access code; use two researcher-controlled wallets only, and stay on `testnet.ticko.xyz`.
2. Plasma One is a fresh smart-contract opportunity only after obtaining the exact scoped contract sources/addresses and checking the complete official Cantina bounty outline. Use local/private tests; no mainnet/public-testnet interaction without prior authorization.
3. Continue white-box review of Osero only for a genuinely distinct issue not covered by public issues #120, #122, #125, #127, or #135. Treat the public reports as known/duplicate leads.
4. Keep Hostinger and Capable on hold until full official rules, allowed methods and exclusions are verified.
