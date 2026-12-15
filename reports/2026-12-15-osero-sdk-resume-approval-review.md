# Osero SDK and Swap API — iteration 7 evidence ledger

Date: 2026-12-15

## Programme and scope
- Programme: Osero SDK and Swap API, Sherlock bounty #455.
- Public listing: https://bugbounty.fyi/programs/osero-sdk-and-swap-api
- Official programme entry: https://audits.sherlock.xyz/bug-bounties/455 (not accessible to web fetch in this run).
- In-scope source target indicated by public scope snapshots: github.com/osero-io/kit, selected client source files:
  - packages/client/src/lib/hostedSwap.ts
  - packages/client/src/lib/plan.ts
  - packages/client/src/lib/routes.ts
  - packages/client/src/lib/validation.ts
  - packages/client/src/lib/math.ts
- Public listing says live, up to 15,000 USDC, $0 submission fee; it reports a 250 USDC deposit per report. Confirm exact terms in Sherlock before any submission. Private hosted API source is unavailable; no black-box calls made.
- Scope snapshot: https://bbradar.io/program/Sherlock%3Abounty-455 (Dec 8–9 2026).

## Source revision
- Repository: https://github.com/osero-io/kit
- Inspected commit: 4b3e010bcb71e5acc7e50c38d9690784dbe46b69 (latest commit returned by GitHub API during this run; dated 2026-11-23).
- The pinned commit is consistent with the published 1.1.0 source path referenced by the programme's public summary; exact scope SHA should be reconfirmed against Sherlock before submission.

## Lead A — resume state and transaction replay
- Source: packages/client/src/lib/plan.ts; packages/client/src/lib/validation.ts.
- Hypothesis: serialized resume state might let an untrusted caller skip pending financial steps.
- Source trace: resume state is explicitly shape-validated on deserialize; resumeExecutionPlan invokes validateResumeState against a validated plan; adapters document preflight and resume-proof checks.
- Competing explanation: resume is intentionally caller-controlled local state, and callers must not trust untrusted resume artifacts. Adapter proof checks may bind receipts to plan/step. No bypass found in inspected sections.
- Status: rejected as unproven; no attacker-controlled path to skip or forge a confirmed transaction established.
- Confidence: low.

## Lead B — approval calldata integrity
- Source: packages/client/src/lib/plan.ts and packages/client/src/lib/validation.ts.
- Hypothesis: custom approval metadata could disagree with ERC-20 approve calldata, allowing an approval to be misrepresented.
- Source trace: createApprovalTransaction encodes approve(spender, amount); createPreparedApprovalTransaction routes through validateTransactionRequest; validation decodes ERC-20 calldata and checks authorization metadata, sender, token target, zero native value and amount.
- Competing explanation: implementation contains explicit binding checks. No bypass established.
- Status: rejected; no PoC.

## Lead C — unprotected slippage routes
- Source: packages/client/src/lib/routes.ts; public programme description.
- The route type documents enforcedBy='none' and says prepareSwap requires allowUnprotectedSlippage=true; caller-opted-in loss on those routes is explicitly excluded. Public programme summary says bypassing that opt-in is in scope.
- No route implementation or test was fully traced in this run, so no bypass claim is made.
- Status: plausible future test direction only, not a finding.

## Runtime validation
- No local checkout, package install, build, or tests were run in this automation turn.
- No production/staging API requests were made.
- Exact commands/output: none; no test execution claimed.

## Known issues and prior work
- Reviewed docs/osero-sdk/v1-release-findings.md: it describes F01–F21 as release findings and implementation guidance, not all necessarily completed fixes. Must not treat its list as proof every finding is fixed.
- Reviewed docs/osero-sdk/adapters.md: documents preflight, whole-plan validation, quote-expiry checks, and adapter-specific resume/replacement semantics.
- Latest commit message says tests were pruned where they could not catch regressions and expected values pinned to literals; this improves test quality but is not itself a vulnerability.
- Public programme summary says SDK audit findings F01–F21 are fixed in 1.1.0; remaining limitation/deferred sections are excluded. Verify exact current official policy before further work.

## Conclusion
No reproduced vulnerability. No submission-ready report. No report submitted and no fee paid.

## Next validation
1. Confirm official Sherlock scope commit and AI/tool policy.
2. Obtain a local checkout of the exact in-scope commit.
3. Trace prepareSwap's allowUnprotectedSlippage gate through every exported entry point and hosted/local route selection.
4. Add tests using deterministic mocked quote data and assert that no unprotected route can be prepared or executed without explicit opt-in.
5. Only escalate if an actual caller-controlled bypass is reproduced and causes meaningful value loss or authorization impact.


## Additional exact-output check — allowUnprotectedSlippage
- Searched repository references to allowUnprotectedSlippage and prepareSwap.
- Exact source: packages/client/src/lib/actions/prepareSwap.ts at commit 4b3e010bcb71e5acc7e50c38d9690784dbe46b69.
- Search result exposes guard: when quoted.value.slippageEnforcedBy === 'none' and request.allowUnprotectedSlippage !== true, prepareSwap returns an error.
- Exact test: packages/client/src/lib/actions/prepareSwap.test.ts contains test setup passing allowUnprotectedSlippage true for the positive path; routes.test.ts asserts the missing-opt-in error field.
- Documentation: docs/osero-sdk/upgrading-0-to-1.md explicitly states USDC→USDS and USDC→sUSDS deployed contracts cannot enforce the quoted minimum, and that opting in is an explicit application decision.
- Programme summary explicitly excludes loss on a route after the caller opts in, but says a way to prepare or execute such a route without opt-in is in scope.
- Assessment: no bypass visible in static evidence. The direct guard and existing negative test point against the hypothesis. Do not submit. A real validation requires running the pinned test suite and checking every exported prepare/hosted path, which was not possible here.
