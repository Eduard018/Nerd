# Multi-platform bug bounty research — 2026-12-18 06:38 UTC

## Outcome
No confirmed reportable vulnerability. No PoC or test execution is claimed. No programme contacted, no submission made, no fees paid, and no live production interaction performed.

## Lead A — Osero SDK and Swap API (Sherlock)

- Programme: Osero SDK and Swap API, Sherlock; advertised maximum $15,000.
- Official programme: https://app.sherlock.xyz/ (search Osero SDK and Swap API).
- Exact in-scope white-box asset: `osero-io/kit/packages/client/src`, package `@osero/client@1.1.0`, pinned commit `63f918f27851b2a547f2d39bafba1e7c3ea14a5c`.
- Exact API assets: `https://api.osero.org` and staging `https://api-dev.osero.org`, only the five documented endpoints in policy. API source is private.
- Rules: SDK testing local with Vitest/fork/mock fixtures; API testing requires dedicated researcher API key, max 10 requests/minute/environment and `X-Bug-Bounty: sherlock-<handle>`; intrusive findings only on staging; no fuzzing, load tests, third-party infrastructure, other users' data, or DoS. API keys are issued via the designated contact; no key requested. Report exclusively via Sherlock, no public disclosure.
- Public repository located through connected GitHub: https://github.com/osero-io/kit
- Pinned release commit fetched successfully via GitHub commit API. Commit message: `chore(release): version packages (#111)`.
- Files inspected from repository main: `packages/client/src/lib/api.ts`, `packages/client/src/lib/validation.ts`, `packages/client/src/lib/plan.ts`, `packages/client/src/lib/actions/prepareSwap.ts`, `packages/client/src/lib/actions/quoteSwap.ts`, `packages/client/src/lib/api.test.ts`, and `packages/client/package.json`. Note: some file contents were fetched from current main, not the pinned release commit; do not treat main content as exact pinned-version evidence.
- Pinned commit diff explicitly documents security fixes already included in v1.1.0:
  1. Non-canonical ERC-20 approval calldata (trailing bytes) rejected by exact canonical re-encoding.
  2. Cancelled/replaced transactions no longer counted as confirmed; different replacement prevents later step broadcast.
  3. EIP-5792 batch error classification and partial-revert handling tightened.
  4. Malformed Privy plans return ValidationError rather than throwing.
  5. Receipt/confirmation and progress reporting corrections.
  6. Allowance reads after approval pinned to a fresh block and at least the approval receipt block, avoiding stale-cache repeat approvals.
  7. Resume-state checks strengthened, and additional API/plan validation fixes.
- Security paths inspected: `validateTransactionRequest`, `validateApprovalIntegrity`, `validateExecutionPlan`, `validateExecutorBinding`, `validateResumeState`, hosted API response types, `prepareSwap`, and `quoteSwap`.
- Hypothesis screened: generic transaction plan fields permit arbitrary transaction targets/data for non-approval operations. This is not enough to establish a flaw: the SDK intentionally permits custom execution plans, wallet authorization is still required, and API decoding/quote-specific constraints must be considered. No attacker-controlled hosted response was shown to bypass validation and cause an unauthorized transaction.
- Hypothesis screened: resume state is locally serialized and includes confirmed transaction metadata. Shape validation alone is not proof of on-chain execution, but this is caller-supplied local continuation state; no remote trust boundary or meaningful attacker impact was established. No finding.
- Known-issue/duplicate check: pinned release commit explicitly says it closes v1 audit gaps and describes the fixes above. These must not be reported as current vulnerabilities.
- Exact test command/output: none. No test or build executed in this run.
- Status: static review; no vulnerability established.
- Next step: if continuing, inspect all decoder and adapter files at the exact pinned commit and run the repository's existing Vitest suite locally; test only deterministic malformed-response fixtures, never live API without the dedicated key and policy process.

## Lead B — Mezzanine (Sherlock)

- Programme launched 14 Dec 2026; advertised maximum $250,000.
- Official programme entry: https://app.sherlock.xyz/ (Mezzanine).
- Public tracker shows scope removal on 15 Dec 2026: `https://github.com/woof-software/mezzanine-sc` removed. Do not test that removed repository as in-scope.
- Protocol description: tranche-based yield vaults; Hastra Optimizer uses senior/junior (and potentially mezzanine) tranches. Public audit by ChainSecurity completed 30 Apr 2026.
- Sources: https://mezz.finance/ ; https://www.chainsecurity.com/security-audit/mezzanine-finance/
- Exact currently retained source/contract scope was not independently verified from the official Sherlock page in this run. Therefore no source-level testing initiated.
- Status: discovery only; blocked on current exact scope confirmation and source mapping. The removal is a scope change, not a vulnerability.

## Lead C — Ticko Testnet Web (HackenProof)

- Programme active, launched 9 Dec 2026; policy last updated 16 Dec 2026; advertised maximum $200,000.
- Exact in-scope asset: `https://testnet.ticko.xyz` only.
- Explicitly out of scope: mainnet beta `app.ticko.xyz`, `api.ticko.xyz`, `ws.ticko.xyz`, `unit-api.ticko.xyz`; smart contracts, mobile apps, nodes, third-party wallet/login/RPC/analytics services.
- Test only with researcher-owned accounts/wallets and mock funds. Access requires joining Ticko Discord and obtaining an invite code; no invitation requested or access attempted.
- Cross-account issues must be shown using two accounts controlled by the researcher. Public balances/positions are intentionally visible. No testing of other users' data. No automated exploit tools, load testing or DoS.
- Official policy: https://hackenproof.com/programs/ticko-testnet-web/
- Status: eligible testnet scope verified; no account access or tests performed.

## Platform sweep
- HackerOne: holiday freeze on new public launches/private-to-public campaigns runs 3 Dec 2026–11 Jan 2027; existing campaigns continue. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- Intigriti: Aikido programme active; only `app.aikido.dev` in scope, `*.aikido.dev` out. Requires `@intigriti.me` trial account, max 5 req/s, custom header. No account created or testing performed. https://app.intigriti.com/programs/aikido/aikido/detail
- Bugcrowd: Capable for Confluence engagement checked previously; no new verified code-level target selected this run.
- YesWeHack: public Hacktivity shows new reports on 18 Dec; these are report categories, not proof of any particular programme scope. https://yeswehack.com/hacktivity
- Cantina: public Paxos bounty remains a candidate; exact scope not revalidated in this iteration.
- Sherlock: Mezzanine newly launched; Osero remains a suitable source-code programme. Active Sherlock audit contest tracker showed zero active audit contests; bug bounties are separate. https://bugbounty.fyi/platforms/sherlock
- Code4rena: official site says closed. https://code4rena.com/
- Hats Finance: no new exact active asset independently verified this run.
- HackenProof: Ticko Testnet Web active; RedStone Settle and Current listings checked.
- BNB Chain: current scope/policy checked. Scope includes bsc, reth, reth-bsc, tss-lib and listed contracts; DoS, known audit findings, no-impact issues excluded. Automated/scripted/AI-generated reports prohibited. https://bugbounty.bnbchain.org/scope-policy and https://bugbounty.bnbchain.org/vrc
- Immunefi excluded as instructed.

## Execution summary
- Connected GitHub access: successful; Eduard018/Nerd branch created.
- Public Osero repository: located; pinned commit metadata/diff retrieved.
- Osero files: 7 relevant files inspected, with pinned-vs-main distinction noted above.
- Local builds/tests: 0.
- Live API requests: 0.
- Ticko account/testnet actions: 0.
- Production interactions: 0.
- Reports submitted: 0.
- Money spent: $0.

## Next validation priorities
1. Osero: obtain exact pinned tree files (not current-main substitutes), inspect all API decoders and wallet adapters, then run local Vitest cases against v1.1.0.
2. Mezzanine: confirm current official Sherlock scope after 15 Dec removal before selecting retained contracts.
3. Ticko: only proceed after independently obtaining the official access invite; use two synthetic researcher-controlled accounts and stop at first proof.
4. Continue platform rotation; do not revisit known Osero v1.1.0 fixes, removed Mezzanine scope, or prior rejected consensus hypotheses without new evidence.
