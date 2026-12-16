# Bug bounty research log — 2026-12-16 15:38 UTC

## Outcome
No confirmed reportable vulnerability. No submission, external contact, payment, live testing, or production interaction.

## Programme and authorization
- Programme: BNB Chain Bug Bounty.
- Asset: `bnb-chain/bnbagent-sdk` (SDK).
- Current official scope: https://bugbounty.bnbchain.org/scope-policy
- Current VRC: https://bugbounty.bnbchain.org/vrc
- The current policy explicitly lists the BNB Agent SDK. It requires a reproducible PoC and independent human analysis; automated, scripted, or AI-generated reports are prohibited.
- Immunefi excluded.

## Source baseline and files
Public GitHub source retrieved from `bnb-chain/bnbagent-sdk`:
- `python/bnbagent/x402/signer.py` (main-branch file; blob SHA `1d6c8106bb8d57ea972e12e5b0400895609f230e`)
- `python/bnbagent/x402/budget.py` (blob SHA `840dec64fe873d27343991f1cbdbe3d22ae355ae`)
- `typescript/src/x402/signer.ts` (blob SHA `b6f34139d9b7f5c2401dd9b0d521f50e21694a17`)
- `typescript/src/x402/budget.ts` (blob SHA `3854d0e7b717812cc5fbc95970fd7aeb53d229c0`)
- `README.md` (blob SHA `c47eea5fc058d7124d82ebf68de417a325ac670e`)
- GitHub code search also returned revision `9ccb752beeaabe699810aac748e028dac965d247`; this commit is dated 2026-12-03. The search index showed the current TypeScript tests at `typescript/tests/x402Signer.test.ts` and the Python tests at `python/tests/test_x402_signer.py`.

## Lead: mutable budget tracker exposed by X402Signer
- Classification: static API-design concern; not a confirmed vulnerability.
- Observation: Python `X402Signer.budget` returns the underlying `SessionBudgetTracker`; TypeScript also has a public `budget` getter. The tracker exposes `rollback(token, amount)`.
- Relevant path: `X402Signer.sign_payment/signPayment` validates route, EIP-712 shape, recipient, value and wallet sender; reserves budget; then signs; on signing exception it rolls back the reservation. The tracker serializes reservation updates (Python lock; TypeScript synchronous mutation without await).
- Security invariant intended: signed payment value in a signer session should remain within configured per-token budget.
- Potential concern: code holding the signer object can call its public budget tracker and roll back reservations.
- Attacker prerequisites: caller must already have direct access to the in-process signer object and invoke its public API. No remote challenge-to-method invocation path was established. A malicious agent tool or compromised host with arbitrary code access would already have an application-level capability not shown to be attacker-controlled by this SDK.
- Competing explanation: explicit public getter and shared tracker use may be intended for observability and coordinating multiple signers; API users are trusted code. This is not an independent remote bypass.
- Known-issue check: GitHub issue search for `x402 budget rollback` returned no matching issues. Code search found explicit tests for shared `SessionBudgetTracker` instances and a documented design around reservation/rollback.
- Reproduction: no test against the actual package was run. Arithmetic-only demonstrations are not evidence of a security vulnerability.
- Impact: not established. Potential local misuse/agent-integration guardrail weakening only.
- Confidence: low as a bounty finding; reject for submission.
- Next validation: only revisit if a supported SDK agent integration exposes an attacker-controlled tool-call route that can invoke `budget.rollback` without arbitrary code execution.

## Other checks
- Current BNB Chain scope and VRC retrieved.
- Public bounty landscape searched: HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Sherlock, Code4rena, Hats Finance, and BNB Chain. Immunefi excluded.
- New-program tracker dated 2026-12-15 lists Mezzanine (Sherlock, 2026-12-14, $250k max), Ticko Testnet Web (HackenProof, 2026-12-09, $200k max), and other launches. Aggregator data used only for discovery, not authorization.
- HackerOne December changelog confirms public-launch freeze 2026-12-03 through 2027-01-11 UTC; previously launched programmes continue.
- No additional programme was tested because no newly discovered target's current detailed rules/source were validated in this run.

## Execution record
- Public web searches: completed.
- GitHub source fetches: completed.
- GitHub code search: completed.
- GitHub issue search: completed (no matching issues).
- Actual package install/build/tests: not executed.
- Local PoC: not created.
- Production/testnet interaction: none.
- Reports submitted: none.
- Funds spent: none.

## Next step
Prioritize a fresh source review of a different explicitly in-scope BNB component or a fully policy-verified newly listed programme. Do not submit the budget-getter observation as a vulnerability without a concrete attacker-controlled path and impact.
