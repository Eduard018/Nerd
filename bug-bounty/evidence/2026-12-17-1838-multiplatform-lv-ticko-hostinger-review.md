# Multi-platform bug bounty iteration — 2026-12-17 18:38 UTC

## Outcome
No new vulnerability was reproduced. No local exploit test or build was run in this iteration. This is a policy/scope and source-access review, not a claim of technical validation.

## Fresh public programme evidence

### Ticko Testnet Web — HackenProof
- Status: active; page last updated 2026-12-16.
- Exact in-scope target: https://testnet.ticko.xyz
- Policy: https://hackenproof.com/programs/ticko-testnet-web
- Rules: obtain access code from official Discord; use only own wallet/accounts/test funds; cross-account demonstration must use two accounts controlled by researcher; do not touch another user's account/data; mainnet beta and other environments excluded; no DoS, load testing, automation/active exploit tools.
- Scope includes deposits, withdrawals, transfers, orders, margin, liquidation, settlement and account/trading session permissions.
- Status of lead: research direction only (authorization binding across wallet/account/subaccount/session); no access code, no application access, no reproduction.
- Programme metadata on current page: active; $1 submission fee; PoC required; 75 submissions shown, 0 reports shown, $0 total rewards shown. These counters do not establish a vulnerability or its uniqueness.

### Louis Vuitton Malletier — YesWeHack
- Public programme; last updated 2026-12-17.
- Exact web scope: country-local ecommerce sites under `*.louisvuitton.com` as described by programme, plus `api.louisvuitton.com` and its subdomains. Other LV subdomains are out of scope.
- Policy: https://yeswehack.com/programs/louis-vuitton-malletier-public-bug-bounty-program
- Six listed scopes include ecommerce, API and mobile assets. Current advertised reward grid: €50 low, €300 medium, €1,000 high, €3,000 critical; programme history/change feed says maximum reduced from €5,000 to €3,000 on 17 Dec.
- Qualifying examples include IDOR, privilege escalation, auth bypass, business logic with real impact, SQLi/RCE, impactful SSRF/CSRF/CORS, stored XSS. Reflected XSS temporarily excluded.
- Shared country-local framework issues are treated as systemic/duplicate after one fix; common framework bug should not be split into regional reports.
- Testing policy prohibits DoS, high-volume scanners, service degradation, data manipulation/destruction and public disclosure. PII must be redacted; do not extract bulk exposed data.
- Status: policy-verified opportunity, no account, test or exploit performed. Prioritize API authorization/business-logic analysis only after using permitted researcher-controlled accounts and exact scope.

### Hostinger Sprint — Intigriti
- Current public listing shows 7 assets added 2026-12-16, advertised $100–$25,000.
- Programme page: https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- Scope names include hpanel, builder, ecommerce, ai-builder and mail subdomains.
- Search results describe focus on cross-tenant isolation and AI assistant security, but this iteration did not retrieve the full primary policy text or an in-scope source implementation.
- GitHub organization search found public Hostinger SDK repositories (api-cli, terraform-provider-hostinger, api-php-sdk, api-python-sdk, api-typescript-sdk). These are not assumed to be the listed bounty assets; no code audit was conducted against them.
- Status: do not test until complete official rules/AI restrictions and exact asset authorization are checked.

### Other platform changes
- YesWeHack public directory currently shows Louis Vuitton (updated 17 Dec), Telenor Sweden, FDJ United, Ezviz, Infomaniak and Kiteworks.
- Programme-change feed on 17 Dec: Fiserv/HackerOne underwent multiple large scope additions/removals; Rivian's newly added offlease host is explicitly marked out of scope; Hostinger's seven assets were added; Aurory's two added references are explicitly out of scope.
- HackerOne holiday freeze runs through 2027-01-11 UTC; pre-booked campaigns may continue.
- Sherlock active audit-contest tracker returned zero active audit contests in its 2026-12-17 check. Mezzanine is a recent listing but was not treated as presently authorized without current primary contest rules.
- Code4rena remains closed according to its official homepage in prior checks; no new contest selected.
- Immunefi explicitly excluded and not searched for target selection.

## BNB Chain
- Official policy: https://bugbounty.bnbchain.org/scope-policy
- Listed repositories include bnb-chain/bsc, bnb-chain/reth, bnb-chain/reth-bsc and other explicitly named ecosystem repos.
- Current policy says DoS and previously identified/audited issues are excluded. Use only code review, unit tests or forked testnet for protocol-level analysis; no production traffic flooding. Previous note about AI-generated report prohibition remains relevant; final submission must be independently authored/verified by researcher.
- No new BNB source path was reproduced this iteration.

## Evidence and test record
- Web searches executed on 2026-12-17 for current programme listings, Hostinger, Ticko, BNB, Sherlock/Cantina/Hats, YesWeHack.
- Opened primary YesWeHack directory, Louis Vuitton programme policy, BNB scope policy, Ticko programme rules; reviewed programme-change feed.
- Connected GitHub: confirmed Eduard018/Nerd repository is available and writable; searched public Hostinger organization repositories. These were discovery operations only.
- Local builds: 0.
- Exploit tests: 0.
- Live application interactions: 0.
- Accounts/invitations/fees: none.
- Reports submitted/contact with programmes: none.

## Decisions / next validation
1. Ticko: only proceed after researcher obtains its official access code; test only two owned accounts and test funds. Validate action binding without touching third-party data.
2. Louis Vuitton: promising exact policy and API scope; research only within the enumerated API/ecommerce scopes, avoid reflected XSS and shared-framework duplicate patterns; do not use compromised accounts or extract PII.
3. Hostinger: retrieve full official rules and AI-use policy before testing. Do not assume public SDKs are in scope.
4. Fiserv: inspect primary HackerOne scope after the 17 Dec large change before selecting any host; do not infer scope from directory diff alone.
5. BNB: continue only on distinct non-DoS invariant, with source-level proof and fork/unit tests.

## Classification
No static lead has advanced to a plausible, reproduced or confirmed exploitable vulnerability in this run. No report-ready finding.
