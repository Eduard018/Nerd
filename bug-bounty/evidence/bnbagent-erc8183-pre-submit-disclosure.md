# BNB Agent SDK — pre-submit deliverable disclosure

**Status:** Reproduced in a source-derived isolated harness; not yet a submission-ready BNB bounty PoC.

**Programme:** BNB Chain Bug Bounty  
**In-scope asset:** `bnb-chain/bnbagent-sdk` (BNBagent SDK)  
**Policy:** https://bugbounty.bnbchain.org/scope-policy  
**VRC / PoC rules:** https://bugbounty.bnbchain.org/vrc  
**Upstream repository:** https://github.com/bnb-chain/bnbagent-sdk  
**Upstream revision:** `9ccb752beeaabe699810aac748e028dac965d247` (main at investigation time; 2026-12-16)

## Summary

The Python ERC-8183 provider flow stores the deliverable and caches its storage URL **before** calling the on-chain `submit()`. If that transaction fails, the method returns a failure but does not clear the cached URL or remove the local file.

The response resolver checks the cached URL and local file **before** reading the job's on-chain status or checking provider assignment. The reference FastAPI route exposes `GET /erc8183/job/{job_id}/response` without caller authentication; it applies request rate limits, then calls `get_response()`.

Consequently, a caller who knows the public job ID can receive the deliverable while the job is still `FUNDED`, if the upload succeeded but on-chain submission failed.

## Exact source locations

All paths below are in the in-scope upstream repository at the revision above.

1. `python/bnbagent/erc8183/job_ops.py`, around lines 426–435:
   - `self._storage.upload(data, f"erc8183-job-{job_id}.json")`
   - `self._deliverable_urls[job_id] = storage_url`
   - only after those lines, `erc8183.submit(...)` is called.
   - The surrounding exception handler returns failure but does not remove the URL or file.

2. `python/bnbagent/erc8183/job_ops.py`, `_get_response_uncached`, around lines 560–603:
   - first reads `self._deliverable_urls` and returns downloaded data;
   - next reads `.agent-data/erc8183-job-{job_id}.json` when the storage provider exposes `_base`;
   - only afterwards calls `get_job()`, checks provider assignment and rejects `OPEN`/`FUNDED`.

3. `python/bnbagent/storage/local_storage_provider.py`, around lines 21 and 40–47:
   - local provider writes the supplied filename under its storage base directory;
   - `submit_result` supplies the exact `erc8183-job-{id}.json` filename.

4. `python/examples/agent-server/src/erc8183_server.py`, around lines 263–273:
   - public GET route performs per-client and global rate limiting;
   - then calls `state.job_ops.get_response(job_id)`;
   - no caller authentication/dependency is present in this route.

5. `python/examples/agent-server/src/service.py`, around lines 65–68:
   - the reference service selects `LocalStorageProvider.from_env()` as the default backend.

6. `python/examples/agent-server/README.md`, around lines 73–84:
   - server binds to `127.0.0.1` by default and may be deployed behind a reverse proxy;
   - local filesystem storage is the default example option.

7. Existing tests:
   - `python/tests/test_response_lookup_limits.py::test_foreign_provider_is_rejected_before_url_lookup_or_download`
   - `python/tests/test_response_lookup_limits.py::test_unsubmitted_job_does_not_scan_logs`
   - `python/tests/test_response_lookup_limits.py::test_local_submission_bypasses_prior_negative_cache`
   - The first two test no-cache/no-file cases; neither seeds the URL cache or local file while the job remains FUNDED. The third tests the cached URL fast path but does not test a failed on-chain submit.

8. `docs/response-lookup-limits.md` states that remote deliverables are resolved only for jobs assigned to the provider. The early cache/file return path does not enforce that check.

## Attacker prerequisites and scenario

- The provider agent is running the reference HTTP server (or a copied equivalent) and its response route is reachable through a reverse proxy or other public deployment.
- The job ID is known; job IDs and job state are public on-chain data.
- A job is funded to this provider.
- The provider completes its work and calls `submit_result()`.
- The initial `verify_job()` succeeds.
- Storage upload succeeds.
- The subsequent on-chain `submit()` fails (for example, a deadline elapses between verification/upload and transaction execution).
- The job remains `FUNDED`.
- An unauthenticated caller requests `GET /erc8183/job/{id}/response`.

The caller receives the manifest before the resolver checks on-chain status.

A malicious client can potentially choose a short submission deadline, causing the upload/transaction window to be tight. The local harness simulates the post-upload `SubmissionTooLate` failure; a local BSC mainnet-fork test is still needed to validate the full deadline/escrow-refund consequence.

## Reproduction

The committed script `bug-bounty/pocs/bnbagent-erc8183-pre-submit-disclosure.py` is a **source-derived isolated harness**. It does not import the complete upstream SDK package; it mirrors the relevant source ordering and uses synthetic job/storage/chain objects.

Command:

```bash
python bug-bounty/pocs/bnbagent-erc8183-pre-submit-disclosure.py
```

Dependencies: Python 3.10+, FastAPI and httpx (both are used by the upstream reference example).

Observed output from the equivalent executed harness:

```text
PASS: upload succeeded; on-chain submit failed with SubmissionTooLate.
PASS: job remained FUNDED.
PASS: unauthenticated GET returned the confidential deliverable (HTTP 200).
PASS: on-chain status/provider checks were bypassed (status_reads=0).
ARTIFACT: erc8183-job-42.json remained after failed submission.
PASS: negative control without stored deliverable returns not_found.
```

**Execution qualification:** The output above is from the source-derived harness run in this investigation, not from running the full upstream package or its pytest suite. A fresh Git clone failed because the environment could not resolve github.com.

## Impact

Confirmed in the source-derived harness: response content is returned while the synthetic job remains FUNDED and the status/provider checks are not reached.

Potential production impact: premature disclosure of a provider's deliverable. If the job later expires without a successful submission, the client may be able to reclaim escrow while retaining the work. That economic consequence has not yet been demonstrated against a local fork of the deployed ERC-8183 contracts and must not be claimed as confirmed.

Do not assign a bounty severity until the local-fork test and deployment relevance are established. A limited confidentiality impact may be low severity; a reproducible free-work/refund path would strengthen impact.

## Competing explanations / scope caveats

- The FastAPI server is a **reference example**, not a transport shipped as SDK API. BNB docs say users copy and own it. However, the source is inside the explicitly in-scope `bnb-chain/bnbagent-sdk` repository.
- `LocalStorageProvider` is documented for development/testing and the example server binds to loopback by default. Public exposure requires an intentional deployment/reverse proxy.
- The same in-memory cache-first path applies to other configured storage providers. For IPFS, objects are already public by CID; a private/custom backend is a stronger confidentiality case.
- The route is intentionally unauthenticated for clients/voters to retrieve submitted deliverables; the suspected flaw is that the pre-status cache/file fast path can return unsubmitted data.
- No live service, mainnet, or public testnet was contacted.

## Known-issue / duplicate review

- GitHub issue search for `unsubmitted`, `deliverable`, `SRC-1623`, `response lookup`, `pre-submit`, and `cached response` found no matching issue directly describing this cache-before-status disclosure.
- Existing response lookup controls are documented as SRC-1623.
- The current tests cover foreign-provider and unsubmitted-job rejection only when the fast cache/file path is absent.
- No claim is made that no private report or undisclosed duplicate exists.

## Suggested remediation

Before reading a cached URL or local file:
1. Read the current job from chain.
2. Verify the job is assigned to this provider.
3. Require a status in the explicitly permitted response states (at minimum reject OPEN and FUNDED).
4. Only then read cache/storage.
5. On failed submission, remove the in-memory URL and consider deleting/quarantining the local artifact unless a deliberate retry policy retains it privately.

Add regression tests for both cached URL and persisted local file while status is FUNDED, including a failed on-chain submit after successful upload.

## Submission blockers

BNB's current VRC says PoCs should fork mainnet and that unit tests alone are not accepted. The current run has **not** produced that fork PoC. The policy also prohibits AI-generated/automated reports lacking the reporter's own independent analysis. Therefore this evidence pack is research material, not a report to paste or submit as AI-authored text.

Before submission:
- run a local BSC mainnet-fork reproduction using synthetic accounts and no live transactions;
- verify the deadline/expiry/refund consequence locally;
- independently review and author the final report in the researcher's own words;
- submit only through the official BNB bounty platform.

No report has been submitted and no programme has been contacted.


## Additional exact-method execution (20:xx UTC, 16 Dec 2026)

A second isolated run copied the complete upstream method bodies for
`ERC8183JobOps.submit_result()` and
`ERC8183JobOps._get_response_uncached()` from the source revision above into a
Python harness, with only storage, chain, manifest, and RPC dependencies stubbed.
The local-storage filename/write/read behavior was mirrored from
`LocalStorageProvider`. The HTTP route was exercised with FastAPI/HTTPX; no
authentication dependency was added, matching the route implementation. This
is stronger than the earlier simplified harness, but it is still **not** an
import/run of the full upstream package.

Observed output:

```text
[ERC8183JobOps] submit(42) failed: SubmissionTooLate: deadline elapsed after upload
SUBMIT: {'success': False, 'error': 'SubmissionTooLate: deadline elapsed after upload', 'error_code': 'internal_error', 'retryable': True}
HTTP: 200 CONFIDENTIAL-DELIVERABLE
STATUS READS: 0
AFTER RESTART: deliverable returned from local file; status reads: 0
NEGATIVE CONTROL: {'success': False, 'error': 'Response not found for job 42', 'error_code': 'not_found'} status reads: 1
```

Interpretation:
- The exact source method ordering leaves the uploaded URL cached when submit
  fails.
- The exact source resolver returns from that cache before calling `get_job`.
- With the URL cache absent after a simulated restart, the local file fallback
  also returns before calling `get_job`.
- Without either cached URL or local file, the same FUNDED status is rejected.

The test uses a synthetic `SubmissionTooLate` exception; it does not yet
demonstrate that an attacker-controlled short deadline reliably causes the
real deployed contract to revert after upload. It also does not demonstrate
the subsequent escrow refund on a BSC mainnet fork.


## Material eligibility / duplicate caveats found during final review

1. The BNB documentation explicitly describes the FastAPI serving layer as
   **reference example code, not SDK API**. The affected helper
   `ERC8183JobOps` is part of the SDK, but the unauthenticated HTTP route is in
   `python/examples/agent-server/`. The repository itself is explicitly
   in-scope; nevertheless, eligibility of a vulnerability that depends on the
   copied reference server should be confirmed by triage rather than assumed.
   See https://docs.bnbchain.org/developer-kit/bnbagent-sdk/architecture/

2. The cache/status/provider logic was introduced in commit
   `137aa06ecc2baf5eb20c66c98dc245855f20a21b`, whose message says it addresses
   SDK bounty findings including **SRC-1623**. That change added the
   provider/status checks after the cache and local-file fast paths, and added
   tests for foreign providers and unsubmitted jobs without cached/local data.
   The public commit describes SRC-1623 as response-lookup limits; the original
   report is not public in the repository. Because this lead concerns the same
   response-lookup path and may be an incomplete edge of that prior fix, there
   is a material duplicate/known-issue risk. Do not submit until the original
   SRC-1623 scope is clarified or the programme confirms this distinct
   cache-before-status disclosure was not part of the prior finding.

3. BNB's VRC requires a **mainnet-fork PoC** and says unit tests alone are not
   accepted. The executed source-method harness in this evidence pack is not
   that fork PoC. No Anvil/Foundry fork was run in this environment.

4. BNB policy prohibits AI-generated/automated reports that lack the
   researcher's own independent analysis. The notes and harness in this branch
   are internal research material, not a report to submit verbatim.

These caveats are substantive. The finding is **not yet cleared for submission**.
