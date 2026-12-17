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
  - Custom smart contracts are explicitly out of scope. POC required. No test fee listed in the Sherlock tracker; confirm official live policy before any submission.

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
Important source comparison: at the bounty-pinned commit, `api.ts` calls `assertApprovalCalldata()` for each approval step. It decodes ERC-20 calldata, requires `approve(spender, requiredAmount)`, and compares against canonical ABI encoding to reject trailing bytes. The same quote invariant function binds refresh wallet, input amount, requested assets, chain metadata, provider, slippage, and referral fields.
Decision: the documented historical concern is materially addressed in this pinned snapshot for approval calldata. No report.
Source lines (approx.): `api.ts:2269-2415`, `api.ts:2415-2485`.

### Lead B — hosted execution transaction semantics
The decoder validates the execution transaction's source chain and sender using `assertPreparedTransaction()`, but the source reviewed here does not locally decode/semantically constrain the execution-step recipient and calldata in the same way it constrains approval calldata. The hosted API returns transaction data that the SDK later turns into a wallet execution plan.
This is only an unresolved trust-boundary question, not a demonstrated vulnerability: the SDK is explicitly a hosted-swap client and the Osero API is a first-party quote/route authority; a malicious or compromised API response is not yet shown to be within the threat model. No user wallet signed or broadcast anything. Do not report without proving a realistic attacker-controlled API response path that does not require compromising Osero's own trusted service, and without showing meaningful impact under the published policy.
Relevant source: `packages/client/src/lib/api.ts` (`assertSwapQuoteInvariants`, `assertPreparedTransaction`, `prepareHostedWorkflow`).

### Lead C — execution plan account/chain binding
The public v1 release findings document describes an earlier account-binding concern. The pinned source's `validateExecutionPlan()` validates every step, rejects mixed-account plans, and rejects mixed-chain plans unless explicit chain transitions are required. `validateExecutorBinding()` checks the executor against the first step, which is sufficient for the common account because the plan validator already enforces one account across all steps.
Decision: no bypass demonstrated; historical concern is addressed by plan-wide validation.

## Tests / reproduction
- Exact source files retrieved via connected GitHub; no repository clone or package install.
- No unit tests, build, fork, API requests or testnet transactions were executed.
- No command/output exists for an exploit reproduction; do not claim otherwise.

## Other platform checks
- HackenProof live listings: https://hackenproof.com/programs
  - Ticko Testnet Web selected for possible authorized testnet work.
  - Corda remains source-access gated and was not pursued this run.
- Intigriti: Hostinger Sprint listed 16 Dec with seven web assets, $100–$25,000; only tracker details were available in this pass, so no testing.
- Cantina: current public listings checked; no new target selected.
- Bugcrowd: Capable for Confluence newly listed; full programme rules not validated this run.
- YesWeHack, Sherlock, Code4rena, Hats Finance and BNB Chain listings/policy checked. No new code target with a fully established source + policy + test route was selected beyond Osero.
- BNB official scope/policy: https://bugbounty.bnbchain.org/scope-policy. AI-generated/automated reports are prohibited; known issues, prior audit findings, DoS and no-impact issues excluded. Prior BNB hypotheses not repeated without new evidence.

## Final status
- Confirmed new vulnerabilities: 0
- Osero source files inspected: 6
- Reproduced exploit tests: 0
- Mainnet-fork tests: 0
- Production interactions: 0
- Reports submitted: 0

## Next validation priorities
1. Read the complete official Sherlock Osero policy before any active API test. If testing hosted API, stay strictly within the five named endpoints and request an API key only through the policy's designated channel; do not make unsolicited contact.
2. Continue white-box analysis of the pinned SDK's quote refresh, status recovery and execution-plan recovery logic. Treat any concern already documented in `docs/osero-sdk/v1-release-findings.md` as known unless materially new evidence establishes a distinct flaw.
3. Ticko remains an option only after obtaining the published access code through its stated authorized process; test with two researcher-controlled wallets only.
4. Keep Hostinger and Capable on hold until full official rules, allowed methods and exclusions are verified.

