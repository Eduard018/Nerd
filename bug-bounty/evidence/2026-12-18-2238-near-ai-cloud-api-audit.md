# Multi-platform bug bounty iteration — 2026-12-18 22:38 UTC

## Outcome
No confirmed exploitable/reportable vulnerability. NEAR AI is the strongest new target because its live HackenProof scope includes `cloud-api.near.ai` and its current public source repository is discoverable. Source-to-deployment correspondence is not verified; no production requests or account actions were performed.

## Lead A — NEAR AI Cloud API: internal usage attribution boundary
- Programme: NEAR AI, HackenProof; active as checked 2026-12-18.
- Policy: https://hackenproof.com/programs/near-ai
- In-scope asset: `https://cloud-api.near.ai` (Inference API); related platform API is separately listed as `https://cloud-platform.near.ai`.
- Source repository: https://github.com/nearai/cloud-api
- Source ref inspected: `9b16f5ffc82e481a6e1480be8920cf486f9fad0d` (latest commit surfaced in connected GitHub search, 2026-12-18 19:19 UTC).
- Files/locations:
  - `crates/api/src/routes/internal_usage.rs`: `RecordUsageInternalRequest`, `verify_internal_usage_token`, `record_usage_internal`.
  - `crates/api/src/lib.rs`: `build_internal_routes`, mounted under `/v1/internal/*`.
  - `crates/config/src/types.rs`: `CLOUD_API_USAGE_TOKEN` parser, minimum 32 bytes.
  - `crates/api/src/middleware/auth.rs`, `crates/api/src/middleware/authorize.rs`: caller API-key authorization and tenant identity.
  - `crates/api/src/routes/attestation.rs`: route auth classification and signature-read policy.
  - Companion repo `nearai/inference-proxy`, ref `90369069c17ed643dabe7091c280746721551343`: `src/auth.rs`, `src/proxy.rs`; identity fields are populated from Cloud API key-check response and injected by `complete_usage_body`.
- Hypothesis: internal usage endpoint trusts org/workspace/API-key IDs in the request body and permits up to the configured internal discount. If an untrusted caller could obtain the shared service token, this could permit fabricated cross-tenant usage attribution/discounts.
- Source trace / competing explanation: handler requires exact `Authorization: Bearer CLOUD_API_USAGE_TOKEN` checked constant-time; unset token disables endpoint (503); configured token must be >=32 bytes. Comments state token is held only by trusted inference-proxy CVMs. Inference proxy injects identity obtained from successful `/v1/check_api_key`; its customer-facing API-key path is distinct from trusted-config-token routes. Public deployment YAML shows the secret injected as an environment variable; CI allowlist marks it `egress:false`. Thus trusting the IDs is an explicit service-to-service trust boundary, not an unauthenticated IDOR.
- Known issue / duplicate: source comments explicitly document this trust model and the removal of the older API-key-authenticated usage endpoint. No independent bypass found.
- Reproduction: none. No tests/builds executed. The source includes unit/e2e tests for service-token acceptance/rejection and report publication, but those tests were inspected, not run.
- Impact if trust boundary were bypassed: potentially fraudulent usage ledger entries and cross-tenant attribution; not demonstrated.
- Confidence: static lead only; rejected as a reportable issue absent evidence of service-token disclosure or an untrusted route into the trusted proxy path.
- Next safe step: review only public source/deployment diffs for accidental exposure of the service secret or a customer-reachable route that can influence the proxy's trusted reporter; do not probe production.

## Lead B — NEAR AI prior SGLang incident
- Official incident report: https://near.ai/blog/security-incident-report-sglang-vulnerability
- Published 2026-11-09, updated 2026-11-25; NEAR AI says the SGLang RCE path was fixed across inference servers and credentials rotated.
- The report explains proxy-to-engine routing allowed an SGLang operator API call; old admin-key protection had gaps and deployment did not require an admin key. This is historical/known and fixed; do not retest the old path or treat it as a new finding.
- Current bounty permits critical/high impact in-scope vulnerabilities; prompt injection only where researcher-controlled content reaches another user's data or bypasses a control, shown with two researcher-owned accounts. No testing performed.

## Current programme / platform checks
- NEAR AI (HackenProof): active; scope, focus, exclusions, KYC, PoC and fee requirements checked. Live page currently states $20,000–$50,000 critical; a third-party tracker reported a reward-cap reduction to $10,000 on 18 Dec. Treat reward amount as disputed and rely on live programme terms at submission.
- Beldex Audit Contest (HackenProof): active through 2026-12-30; exact target commit `51bdf70...`; private-testnet-only rules and $5 fee; no test run this iteration.
- Unitus V2 (HackenProof): active; deployment scope limited to Ethereum mainnet and Conflux eSpace as of 2026-12-15; no chain interaction.
- HSuite DualDefense (HackenProof): active through 2026-12-30; only critical reward; testnet/access documentation conflict remains; no app/API testing.
- Mezzanine (Sherlock): current public policy summary checked; no new source execution.
- RedStone Settle (HackenProof): current exclusions remain important; no new fork tests.
- BNB Chain: official Hooke docs checked; Chapel testnet activation 2026-12-21 06:30 UTC; mainnet mid-to-late January 2027 target. No testnet interaction.
- Platform families searched: HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Code4rena, Sherlock, Hats Finance, BNB Chain. Immunefi excluded.

## Fresh changes / alerts
- NEAR AI cloud-api source repo is public and contains current multi-tenant API/auth code. Latest inspected commit includes recent System One changes and a recent architecture shift away from a local DB to Cloud Platform for key authorization and catalog data.
- NEAR AI API docs distinguish `cloud-api` inference credentials from `cloud-platform` session credentials; do not interchange them.
- Scope-change trackers report Fiserv and John Deere additions on HackerOne and several Bugcrowd/Intigriti listings or scope changes on 18 Dec; no exact eligible asset/source candidate validated this run.

## Execution ledger
- Public web searches executed: yes.
- Connected GitHub repository search/fetch executed: yes.
- Source files fetched: cloud-api and inference-proxy auth, internal usage, routing, config, cache and attestation paths.
- Exact test commands executed: none.
- Local builds executed: none.
- PoC executed: none.
- Production/testnet interactions: none.
- Reports/contact/submission fees: none.
- Durable source-to-deployment matching: not established.

## Next validation priorities
1. Match `nearai/cloud-api` inspected ref to the production build/image attestation before treating it as deployed.
2. Continue static review of API key revocation/cache semantics and signature/receipt authorization, respecting documented cross-workspace signature visibility.
3. Inspect public deployment configuration and inference-proxy trust boundary for any unintentional exposure of `CLOUD_API_USAGE_TOKEN`; no secret values or production access.
4. Continue fresh scope review across requested platforms.
