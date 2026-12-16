# 2026-12-16 — BNB Agent SDK x402 signing and budget triage

## Authorization and policy
- Programme: official BNB Chain Bug Bounty.
- Exact in-scope asset: `https://github.com/bnb-chain/bnbagent-sdk` (listed under BNBagent SDK in the current policy).
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Policy expressly excludes known issues and previously disclosed audit findings; DoS is out of scope. It also prohibits automated, scripted, or AI-generated reports. No report was prepared or submitted in this review.
- Work performed: public source review only. No live chain/API testing, no transactions, no production interaction.

## Source snapshot and files
Current default-branch source was fetched through the connected GitHub integration. Relevant blob SHAs:
- `python/bnbagent/signing/policy.py`: `1fe0d43496a091798fa068c60e26e821bcb79a4a`
- `python/bnbagent/signing/checks.py`: `d537c2d23cef7268e4f49839ae52d86a114a015d`
- `python/bnbagent/x402/budget.py`: `840dec64fe873d27343991f1cbdbe3d22ae355ae`
- `python/bnbagent/x402/signer.py`: `1d6c8106bb8d57ea972e12e5b0400895609f230e`
- `python/bnbagent/x402/assets.py`: `16a5f8741f501be92bcd52fc8cc34403a91583b6`
- `python/bnbagent/wallets/intents.py`: `8f85ef481b5bd80e30a71eb653fe6d2927009635`
- `python/bnbagent/wallets/local_executor.py`: `5a7d7c53a62384cc5ef8715cbf9610d4e842e88e`
- `python/tests/test_x402_signer.py` was fetched; it explicitly labels the negative-value flaw SRC-1314 and includes regression tests for negative amounts, altered int256 EIP-3009 schema, recipient binding, sender binding, and cumulative budget enforcement.

## Lead A — negative EIP-3009 value / budget corruption
- Status: REJECTED — already fixed and regression-tested.
- Evidence: `X402Signer.sign_payment()` rejects negative `message['value']`; `SessionBudgetTracker.reserve()` applies `_non_negative()`; canonical EIP-3009 field shape is pinned in both the x402 path and SigningPolicy.
- Test evidence: source test `python/tests/test_x402_signer.py` contains explicit regression cases and labels the issue SRC-1314. The test suite was not executed in this run.
- Duplicate/known issue: explicit source-level regression labels establish this is not a new finding.

## Lead B — mutable budget tracker exposure
- Observation: Python `X402Signer.budget` returns the mutable `SessionBudgetTracker`; the tracker exposes public `rollback(token, amount)`, which does not authenticate a matching prior reservation.
- Hypothesis: code holding the signer object could call `signer.budget.rollback(token, amount)` to lower the tracked spend and then make further `sign_payment()` calls beyond the configured cumulative cap.
- Preconditions: caller must already possess an in-process reference to the signer (and therefore execute Python code with access to its public object graph). This is not a demonstrated remote/attacker-controlled path.
- Competing explanation: the budget object is a local SDK utility and Python callers are trusted application code; an arbitrary in-process caller can also introspect private attributes or bypass the wrapper. The cap may be a cooperative application guard, not a security boundary against hostile Python code.
- Impact: at most circumvention of an in-process spend guard by code already holding the object; no independent unauthorized wallet signature path or remote attacker path established.
- Decision: REJECT as a bounty finding for now — insufficient attacker model and impact. Do not report as a vulnerability without evidence of an untrusted agent/plugin boundary that can call the public property but cannot access the underlying wallet or other process capabilities.
- Suggested hardening (not a finding): avoid exposing the mutable tracker; expose read-only spend/cap accessors and make rollback internal/tokenized.

## Other checks
- `X402Signer` binds expected catalog route, EIP-712 domain, canonical EIP-3009 schema, recipient, wallet sender, per-call cap, and session budget before signing.
- `SigningPolicy` defaults fail-closed for domain/type, denies unbounded Permit variants, pins canonical EIP-3009 field shape, and validates authorization windows.
- `SessionBudgetTracker.reserve()` performs atomic check-and-increment under a lock; negative values are rejected.
- Architecture docs describe the SDK as the security-critical capability layer and say agent tool functions should receive scoped signers rather than raw wallet providers.
- Recent public releases identify audit remediation PR #80 and #81; these fixes were treated as prior art, not new findings.

## Reproduction and test status
- No local repository checkout or dependency environment was available in this run.
- No command was run; no tests are claimed as executed.
- No PoC created because neither lead met the reportability gate.
- Next validation only if new evidence changes the threat model: inspect the documented agent/tool isolation boundary and determine whether untrusted tool code can invoke public budget mutators without access to wallet internals. Otherwise leave rejected.

## Platform discovery (16 Dec 2026)
- BNB Chain policy checked directly: https://bugbounty.bnbchain.org/scope-policy
- HackerOne December holiday freeze: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog (new public launches/private-to-public launches paused 3 Dec 2026–11 Jan 2027).
- Public change feed: https://bugbountytips.org/changes (15 Dec 2026 snapshot: DataCamp listed again; NVIDIA scope addition; GoodRx added www.scriptdrop.co; Capable for Confluence added 15 assets).
- Public scope-change summary: https://bugbounty.fyi/research/bug-bounty-scope-changes (15 Dec 2026 snapshot: 93 programmes added targets and 66 removed targets in preceding 30 days; Immunefi entries excluded from target selection).
- Corda Smart Contracts (HackenProof) is listed active, but exact repository access requires request via Discord; do not inspect protected code or proceed without access: https://hackenproof.com/programs/corda-smart-contracts/

## Outcome
- New confirmed vulnerabilities: 0.
- Runtime tests executed: 0.
- PoCs: 0.
- Reports submitted: 0.
- No live testing or spending.
