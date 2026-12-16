# Multi-platform bug bounty research — 2026-12-16 17:38 UTC

## Outcome
No confirmed, submission-ready vulnerability. One new static lead was identified in the BNB Agent SDK ERC-8183 deliverable retrieval path. It is not yet reproduced and must not be submitted as a confirmed finding.

## Programme and scope
- Programme: BNB Chain Bug Bounty
- Exact in-scope asset: `bnb-chain/bnbagent-sdk` (BNBagent SDK)
- Official policy: https://bugbounty.bnbchain.org/scope-policy
- Official VRC: https://bugbounty.bnbchain.org/vrc
- The policy explicitly lists the SDK repository. It requires a runnable PoC and impact explanation; AI-generated/automated reports without sufficient independent evidence are prohibited. No report was submitted.

## Source baseline
- Repository: https://github.com/bnb-chain/bnbagent-sdk
- Source revision surfaced by GitHub code search: `9ccb752beeaabe699810aac748e028dac965d247`
- Python: `python/bnbagent/erc8183/job_ops.py`
- HTTP example: `python/examples/agent-server/src/erc8183_server.py`
- Regression tests: `python/tests/test_response_lookup_limits.py`

## Lead L-01 — deliverable can be served before on-chain submission is confirmed
Classification: static lead / plausible race; not reproduced; not reportable yet.

### Source path
1. `ERC8183JobOps.submit_result()` calls `verify_job(job_id)`.
2. It builds the manifest and, if storage is configured, uploads it.
3. It sets `self._deliverable_urls[job_id] = storage_url` before calling `erc8183.submit(...)`.
4. `get_response()` invokes `_get_response_uncached()`.
5. `_get_response_uncached()` first checks `_deliverable_urls`, then local storage file `erc8183-job-{job_id}.json`, before fetching on-chain job state and checking provider identity/status.
6. The example HTTP server exposes unauthenticated `GET /job/{job_id}/response` and returns `get_response()`.

### Security invariant to test
A deliverable should only be exposed by the public response endpoint after the corresponding on-chain job is confirmed SUBMITTED (or later) and belongs to this provider.

### Possible prerequisites and impact
- Provider runs the SDK HTTP example with public response endpoint and local or remote storage.
- A legitimate funded job is processed.
- Storage upload succeeds but the subsequent on-chain submit fails or becomes stale (for example, an expiry race during upload).
- A requester who knows the job ID queries the public response endpoint.
- Potential impact: premature disclosure of provider work / unpaid service output. This is not established as material; deliverables may be intentionally public and failure timing may be narrow.

### Competing explanations / controls
- `submit_result()` performs a second `verify_job()` immediately before upload, after application callback work.
- The on-chain submit itself enforces state/authorization.
- A race between verification, upload and transaction remains possible, but no realistic reliable attacker-controlled trigger has been established.
- Existing test `test_foreign_provider_is_rejected_before_url_lookup_or_download` covers the on-chain fallback path.
- Existing test `test_unsubmitted_job_does_not_scan_logs` covers an unsubmitted job when no local URL/file is present.
- Existing test `test_local_submission_bypasses_prior_negative_cache` covers the local URL fast path but not cleanup after failed submit.
- The test file does not prove exploitation; absence of a failure-cleanup test is not itself a vulnerability.

### Reproduction
Not executed. Required next test:
1. Use the actual repository revision and existing Python test harness.
2. Construct `ERC8183JobOps` with synthetic provider, fake/local storage and mocked chain client.
3. Make `verify_job` pass; make storage upload succeed; make `erc8183.submit` fail deterministically.
4. Invoke `get_response(job_id)` through the actual implementation and determine whether it returns the pre-submission manifest while the chain status remains FUNDED.
5. Repeat with local storage and remote storage.
6. Assess whether the programme considers the returned content confidential and whether a realistic untrusted party can obtain it.
No test command or output is claimed because no local checkout/test runner was available in this run.

## Other source findings rejected
- x402 session-budget rollback: no untrusted remote route to the in-process tracker was found.
- ERC-8183 submit-time budget and assignment checks: current code re-verifies state and signed quote before submission.
- Permissionless settle/refund: explicitly documented protocol design, not a vulnerability by itself.

## Platform intelligence
- HackerOne: official December changelog says new public launches are frozen 3 Dec 2026 through 11 Jan 2027 UTC; campaigns booked before freeze may still run: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- Intigriti: Hostinger Sprint Program (POV) was newly listed 16 Dec 2026 with seven scope items; authoritative researcher policy/eligibility was not confirmed, so no testing: https://bugbountytips.org/changes
- Cantina: Plasma One includes smart contracts added 13 Dec 2026; policy prohibits mainnet/public-testnet testing without prior authorization and requires local/private setups: https://bugbounty.fyi/programs/plasma-one
- Bugcrowd / YesWeHack: public change feeds reviewed; listings and scope changes are not proof of authorization for any particular target.
- HackenProof / Sherlock / Code4rena / Hats Finance: current public discovery listings reviewed; no fresh target advanced to source-level testing this run.
- Immunefi excluded.

## Execution record
- Web searches: executed successfully on 16 Dec 2026.
- GitHub connected search: executed successfully.
- Exact source files retrieved: `job_ops.py`, `erc8183_server.py`, `test_response_lookup_limits.py`, ERC-8183 README and architecture documentation.
- Local clone/build/tests: not executed.
- Production interactions: none.
- PoC: none.
- Report submission/contact/payment: none.

## Next validation
Obtain a local checkout and run the deterministic failure-path test described above. If the endpoint returns a pre-submit manifest, determine whether the behaviour is an intended public-deliverable feature or a genuine confidentiality/security boundary violation before considering a report.
