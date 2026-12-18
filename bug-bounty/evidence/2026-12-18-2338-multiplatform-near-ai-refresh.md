# Multi-platform bug bounty iteration — 2026-12-18 23:38 UTC

## Outcome
No confirmed exploitable/reportable vulnerability. Fresh public searches and connected GitHub lookups were completed. NEAR AI remains the most promising current web bounty, but the prior internal-usage trust-boundary hypothesis remains rejected. Beldex and BNB Hooke are time-sensitive research opportunities; no builds or PoCs were executed in this run.

## Lead A — NEAR AI Cloud API internal usage attribution
- Programme: NEAR AI, HackenProof; live page checked 2026-12-18.
- Policy/scope: https://hackenproof.com/programs/near-ai
- In-scope assets include cloud-api.near.ai, cloud.near.ai, agent.near.ai, cloud-platform.near.ai and cloud-admin.near.ai. Other listed restrictions and exclusions are on the live policy.
- Public source refs previously inspected: nearai/cloud-api @ 9b16f5ffc82e481a6e1480be8920cf486f9fad0d; nearai/inference-proxy @ 90369069c17ed643dabe7091c280746721551343.
- Relevant locations: cloud-api crates/api/src/routes/internal_usage.rs, middleware/auth.rs, middleware/authorize.rs, crates/config/src/types.rs; inference-proxy src/auth.rs and src/proxy.rs.
- Hypothesis: a caller able to forge internal usage reports could alter cross-tenant attribution/discount accounting.
- Trace/attacker prerequisites: internal endpoint requires CLOUD_API_USAGE_TOKEN, minimum 32 bytes, constant-time comparison; unset token disables route. Proxy derives org/workspace/key identity from successful API-key authorization and injects usage payload. The shared secret is an explicit trusted service boundary.
- Competing explanation: customer-controlled request fields do not establish the trusted internal reporter identity. No public evidence found of a customer-accessible route to the secret or trusted proxy path.
- Status: static lead rejected as reportable; no exploit path established.
- Reproduction: none. No test/build executed.
- Next validation: review public source/config diffs and cache/revocation semantics; do not probe production or access secrets.

## Lead B — NEAR AI deployment/source correspondence
- Current live programme page: https://hackenproof.com/programs/near-ai
- Live page result: active; assets and exclusions displayed; 100 reputation points, KYC, runnable PoC, $5 fee. It states reports must be filed within 24 hours and exclusively on HackenProof; no public disclosure without mutual approval.
- Reward page lists $100–$50,000 overall and $20,000–$50,000 critical. Treat any third-party reward discrepancy as unresolved; verify live terms before any submission.
- The connected GitHub installed-repository search was executed for nearai cloud-api and returned no installed NEAR AI source repository. A global repository search returned only rstkit/nearai-cloud-api, a third-party mirror/fork, not an authoritative deployment mapping.
- Production image/commit correspondence remains unverified. Do not claim inspected source is deployed.
- Historical SGLang incident report: https://near.ai/blog/security-incident-report-sglang-vulnerability (published 2026-11-09, updated 2026-11-25). Treat the described RCE and remediation as known/historical, not a new finding.

## Lead C — Beldex privacy token contest
- Policy: https://hackenproof.com/audit-programs/beldex-audit-contest
- Exact in-scope target: Beldex-Coin/beldex, commit 51bdf7030e724e7e6defac0c103024432be80188.
- Active 9–30 December 2026; only listed impacts such as theft/loss, unauthorized transactions, transaction/price/balance manipulation, fee bypass and consensus flaws qualify. Private testnet only; KYC, PoC and $5 non-refundable fee.
- Earlier static review covered token proof, descriptor and validation paths; five previously fixed vulnerability classes are documented in tests/TOKEN_SECURITY.md. No new issue established.
- Exact CI workflow commands are recorded in prior evidence; they were not run this iteration.
- Next step: run pinned C++ regression suite when exact checkout is available; inspect full transaction admission integration without repeating known fixed classes.

## Lead D — BNB Chain Hooke
- Official upgrade page: https://docs.bnbchain.org/announce/hooke-bsc/
- Current schedule: Chapel testnet 2026-12-21 06:30 UTC; mainnet target mid-to-late January 2027, exact time TBD.
- BSC-Geth v1.8.3 and BSC-Reth v1.0.1 required for Chapel. BEP-736 adds ML-DSA-65 at 0x71 and SLH-DSA-SHA2-128s at 0x72.
- Official blog: https://www.bnbchain.org/en/blog/introducing-hooke-hardfork-testnet-changes-post-quantum-security (2026-12-17).
- Next step: local differential tests of both clients on malformed inputs and encoding boundaries. No public testnet interactions performed.

## Other current programme/platform checks
- HackenProof audit directory: https://hackenproof.com/audit-programs/ — HSuite and Beldex active through 2026-12-30; Bitcoin Hyper through 2026-12-22. No new source-validated issue.
- NEAR company listing: https://hackenproof.com/companies/near/ — NEAR Web live; NEAR Protocol paused; NEAR Intents SDK live.
- Mezzanine policy summary: https://bugbounty.fyi/programs/mezzanine — public summary says policy copied from Sherlock 2026-12-16; verify original Sherlock page before testing.
- Cantina Paxos: https://www.paxos.com/blog/paxos-launches-1m-bug-bounty-on-cantina — $1M USDG critical programme announced 2026-03-27; live scope must be checked before target selection.
- HackerOne, Intigriti, Bugcrowd, YesWeHack, Cantina, Sherlock, Code4rena, Hats Finance, HackenProof and BNB Chain searched. Immunefi excluded.
- No fresh verified source-level candidate from Code4rena or Hats Finance in this search.

## Exact execution ledger
- Public web search performed: yes; fresh multi-platform and programme queries.
- Connected GitHub app used: yes.
- Installed-repository search for Eduard018/Nerd: successful; repository is accessible with push permission.
- Installed-repository search for nearai cloud-api: no installed match.
- Global repository search nearai cloud-api: returned third-party mirror rstkit/nearai-cloud-api only.
- Prior evidence ledger fetched from Eduard018/Nerd and reviewed.
- New research branch created: research/2026-12-18-2338-near-ai-review.
- Local builds: 0.
- Exploit tests: 0.
- Exact test commands executed: none.
- Production/testnet requests: 0.
- Reports submitted/contact made/fees paid: none.

## Next validation priorities
1. Establish authoritative deployed source/build mapping for NEAR AI before asserting any production impact.
2. Review NEAR AI API key revocation/cache invalidation and attestation/receipt binding using source only.
3. Run Beldex pinned CI locally when the exact checkout is available.
4. Prepare BNB Geth/Reth local Hooke differential tests before Chapel activation.
5. Verify current Cantina Paxos and Mezzanine primary policies before further work.
