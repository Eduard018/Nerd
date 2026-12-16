# Bug bounty research log — 2026-12-16 18:38 UTC

## Lead: ERC-8183 response endpoint may serve an uploaded but unsubmitted local deliverable

**Status:** plausible confidentiality weakness; NOT reproduced; NOT submission-ready.

### Programme and authorization
- Programme: BNB Chain Bug Bounty.
- Exact in-scope asset: `bnb-chain/bnbagent-sdk` (BNBagent SDK).
- Policy: https://bugbounty.bnbchain.org/scope-policy
- VRC / PoC rules: https://bugbounty.bnbchain.org/vrc
- Policy explicitly lists the SDK. It requires a reproducible PoC and production-impact explanation. It prohibits mainnet/public-testnet testing and AI-generated reports lacking independently established evidence.
- No live systems, testnets, accounts, user data or funds were touched.

### Source revision and locations
- Repository default branch: `main`.
- Code-search result pinned to revision: `9ccb752beeaabe699810aac748e028dac965d247`.
- `python/bnbagent/erc8183/job_ops.py`: `submit_result()` uploads to storage, assigns `self._deliverable_urls[job_id] = storage_url`, then invokes `erc8183.submit(...)`. The exception handler returns an error but does not visibly remove the cached URL or uploaded file.
- Same file: `_get_response_uncached()` checks `_deliverable_urls` and downloads it, then checks the local `erc8183-job-{job_id}.json` file, and only after those paths calls `get_job(job_id)` to verify provider and status.
- `python/examples/agent-server/src/erc8183_server.py`: unauthenticated GET route `/job/{job_id}/response` applies rate limits then calls `state.job_ops.get_response(job_id)`.
- `python/bnbagent/storage/local_storage_provider.py`: local files are stored under `.agent-data`; upload writes the named JSON file and returns a `file://` URL. The HTTP endpoint is the documented public fallback for local file URLs.
- Relevant tests: `python/tests/test_response_lookup_limits.py` tests foreign-provider rejection and unsubmitted jobs without a local cached deliverable; it does not appear to cover the combination of local cached deliverable + on-chain FUNDED status.
- Current source README documents LocalStorageProvider and `ERC8183_AGENT_URL` fallback. LocalStorageProvider source describes it as development/testing storage, which is a material competing explanation / deployment limitation.

### Hypothesis and invariant
Expected invariant: a public response endpoint must not disclose a deliverable until the associated job has reached an on-chain state in which the deliverable is submitted and authorized for retrieval.

Potential sequence:
1. Provider owns an on-chain FUNDED job.
2. Provider runs `submit_result()` with LocalStorageProvider.
3. Upload succeeds, placing manifest in local file and `_deliverable_urls`.
4. On-chain `submit()` fails (e.g. transaction revert or pending/error after upload).
5. Before any retry succeeds, an unauthenticated caller who knows/guesses the sequential job ID requests `GET /erc8183/job/{id}/response`.
6. `_get_response_uncached()` may return the cached file before reading on-chain status.
Potential impact: premature disclosure of a deliverable and circumvention of the intended submission/escrow disclosure boundary. This is a confidentiality impact, not demonstrated asset theft.

### Competing explanations / exclusions
- The returned data belongs to a job assigned to this provider because `submit_result()` calls `verify_job()` before upload. A foreign-provider leak has not been shown.
- LocalStorageProvider is documented as development/testing storage; production use may be discouraged. However the SDK supports the public URL fallback, so actual exposure depends on deployment configuration.
- IPFS/public storage is already public once uploaded; the strongest case is the local-storage HTTP fallback.
- A job ID must be known or guessed; sequential IDs may make discovery plausible, but this has not been tested.
- No evidence yet that the server intentionally promises confidentiality before submission, or that this exposure violates programme severity requirements.
- No prior issue/known-issue match established beyond review of current repository tests and docs. Further issue/PR/history review is required.

### Reproduction
Not executed. Intended isolated test should use actual package code and synthetic job/storage:
- Construct ERC8183JobOps with LocalStorageProvider and an isolated temp directory.
- Mock only the chain client at the narrow `erc8183.submit` boundary to raise after upload; retain actual `submit_result()`, `get_response()`, storage provider, and FastAPI response route.
- Assert job remains `FUNDED` in mocked chain state.
- Request the local response route without authentication.
- Compare whether it returns the manifest (suspected) or rejects before disclosure.
- Add control: same job ID without a local file must return not_found.
No command/output is claimed because source checkout and test execution were blocked.

### Exact attempted command and output
```bash
git clone --depth 1 https://github.com/bnb-chain/bnbagent-sdk.git /tmp/bnbagent-sdk
```
Output:
```
Cloning into '/tmp/bnbagent-sdk'...
fatal: unable to access 'https://github.com/bnb-chain/bnbagent-sdk.git/':
Could not resolve host: github.com
```
Therefore pytest / local PoC was NOT run.

### Confidence and next validation
- Static path confidence: medium-high (the ordering is explicit in current source).
- Exploitability confidence: medium-low until the combined failed-submit/local-cache/unauthenticated-route case is reproduced.
- Severity: do not assign yet; likely confidentiality impact only if the output is sensitive and the deployment pattern is supported.
- Next step: obtain a local checkout, run the isolated regression test above, inspect recent PRs/issues for prior fixes, and verify whether production guidance permits LocalStorageProvider with the public response endpoint.
- No submission, programme contact, testnet/mainnet interaction, or spending performed.
