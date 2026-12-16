# Bug bounty research log — 2026-12-16 19:38 UTC

## Summary
A new source-level lead exists in BNB Chain's explicitly in-scope `bnb-chain/bnbagent-sdk`: the ERC-8183 response endpoint can consult a process-local cached deliverable URL before checking the current on-chain job status. In `submit_result`, the URL is cached immediately after storage upload and before the on-chain `submit` transaction is awaited. If that transaction fails, the cache entry is not visibly removed in the inspected path. This is a plausible confidentiality issue, not a confirmed vulnerability: no local reproduction was possible in this run.

## Programme and authorization
- Programme: BNB Chain Bug Bounty.
- Exact asset: `bnb-chain/bnbagent-sdk` (listed under BNBagent SDK).
- Policy: https://bugbounty.bnbchain.org/scope-policy
- VRC: https://bugbounty.bnbchain.org/vrc
- Policy retrieved 2026-12-16. It requires PoC evidence, excludes known issues and issues without security impact, prohibits mainnet/public-testnet contract testing, and disallows AI-generated/automated reports lacking genuine independent research. This document is an internal research ledger, not a bounty report. Any eventual submission must be independently authored and comply with the policy.
- Immunefi excluded.

## Source revision and locations
- Repository default branch current source examined at commit: `9ccb752beeaabe699810aac748e028dac965d247` (latest commit returned by GitHub connector; committed 2026-12-03).
- `python/bnbagent/erc8183/job_ops.py`
  - `ERC8183JobOps.submit_result`: verifies job; uploads manifest; assigns `self._deliverable_urls[job_id] = storage_url`; then awaits `erc8183.submit(...)`.
  - `ERC8183JobOps._get_response_uncached`: first reads `self._deliverable_urls.get(job_id)` and downloads/returns that content; only after that does it call `get_job` and check provider/status.
- `python/examples/agent-server/src/erc8183_server.py`
  - GET `/job/{job_id}/response` invokes `state.job_ops.get_response(job_id)`; no endpoint-level authentication is visible in this route.
- `python/bnbagent/storage/local_storage_provider.py`
  - LocalStorageProvider is explicitly described as development/testing storage; stores JSON files with owner-only permissions. This limits production applicability if only LocalStorageProvider is used.
- `python/tests/test_response_lookup_limits.py`
  - `test_unsubmitted_job_does_not_scan_logs` checks a FUNDED job without a cached local URL.
  - `test_local_submission_bypasses_prior_negative_cache` checks cache invalidation behavior for a local submission, but does not test a failed on-chain submit after successful upload.
- `python/README.md`
  - Describes LocalStorageProvider as a quick-start/development pattern and describes IPFS/custom storage options.

## Attack preconditions and proposed scenario
1. Provider's legitimate job passes `verify_job` (assigned provider, FUNDED, accepted routing/quote checks).
2. Provider creates a confidential manifest.
3. Storage upload succeeds.
4. `_deliverable_urls[job_id]` is set in memory.
5. On-chain `submit` fails or reverts after upload.
6. During the same process lifetime, a remote unauthenticated caller who knows the public job ID requests `GET /erc8183/job/{job_id}/response`.
7. If `get_response` reaches the local cache branch, the response may be returned despite the job still being FUNDED.

Invariant under test: response content should not be disclosed through the public response route unless the job has reached the on-chain submitted state (or another explicitly authorized state).

## Evidence status
- Static path traced in actual current source: YES.
- Attacker-controlled remote route identified in example HTTP server: YES.
- Realistic confidentiality impact: plausible, conditional on application deployment and sensitive deliverable content.
- Reproduced against actual implementation: NO.
- Exact test command/output: none; tests not run.
- Local checkout attempt:
  `git clone --depth 1 https://github.com/bnb-chain/bnbagent-sdk.git /tmp/bnbagent-sdk`
  Output: `fatal: unable to access 'https://github.com/bnb-chain/bnbagent-sdk.git/': Could not resolve host: github.com`
- No live/testnet/mainnet interactions; no real data; no report submitted.

## Competing explanations / false-positive checks
- The example endpoint is designed to let clients/voters retrieve deliverables, so unauthenticated access after successful submission may be intentional.
- LocalStorageProvider is documented for development/testing; do not claim production impact solely from that backend.
- The issue may still apply to other storage providers because `_deliverable_urls` is populated for any configured storage provider and the early cache branch calls `self._storage.download(url)`; this must be verified with an actual supported non-local backend and deployment model.
- The upload may be public by design for some storage backends; the security question is whether SDK's own response endpoint exposes content before on-chain submit, not whether an already-public IPFS object can be fetched directly.
- Existing tests cover unsubmitted jobs without a cache entry, not the upload-success/submit-failure state.
- GitHub issue search for “deliverable response cache”, “submit_result storage failure response”, and “disclosure response endpoint” returned no matching issues. This is not a complete duplicate check.

## Next validation
1. Obtain a local checkout or materialize the exact repository snapshot.
2. Add a focused test using the real `ERC8183JobOps` and FastAPI route with synthetic job data and temporary storage.
3. Arrange for `verify_job` to pass, storage upload to succeed, and `erc8183.submit` to raise a deterministic exception.
4. Call the actual response route as an unauthenticated test client while job status remains FUNDED.
5. Assert whether the route returns the manifest. Also test a supported IPFS/custom backend (mock only at the network boundary) and verify the returned content.
6. If reproduced, assess whether supported production deployments expose confidential content and whether the issue is in scope/not documented; otherwise reject.

## Multi-platform intelligence checked 2026-12-16
- BNB Chain official scope/policy: https://bugbounty.bnbchain.org/scope-policy
- New programme directory: https://bugbountytips.org/programs/new (3 programs first seen 9–16 Dec: Capable for Confluence on Bugcrowd, Hostinger Sprint and Sqills on Intigriti).
- YesWeHack public directory: https://yeswehack.com/programs (Telenor Sweden, FDJ United, EZVIZ updated 16 Dec; Infomaniak and Kiteworks updated 15 Dec).
- HackenProof directory: https://hackenproof.com/programs (Ticko Testnet Web and Current Smart Contracts updated 16 Dec; Ticko requires careful review of testnet authorization before any test).
- Sherlock/other crypto programme launch index: https://bugbounty.fyi/research/new-bug-bounty-programs (Mezzanine listed 14 Dec; Ticko 9 Dec; RedStone Settle and Plasma One among recent launches; Immunefi entries excluded).
- HackerOne live directory snapshot remains 213; its source coverage is fresher than several other aggregator snapshots: https://veigapunk.github.io/open-bug-bounties/
- Bugcrowd policy change: Signal announcement dated 2 Dec 2026: https://www.bugcrowd.com/blog/introducing-signal-protect-triage-speed-and-reward-quality-research/

## Outcome
One plausible, unconfirmed information-disclosure lead. No exploit PoC, no test execution, no report, no payment, no production access. Do not submit on this evidence.
