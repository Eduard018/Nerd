# Multi-platform bug bounty iteration — 2026-12-17 20:38 UTC

## Outcome
No vulnerability was reproduced and no submission-ready finding exists. Fresh public searches and connected GitHub review were completed. No live target was accessed, no accounts/invitations were requested, no local exploit test or build was run, and no report was submitted.

## New scope change worth tracking: NAVI Protocol Web (HackenProof)

- Programme page: https://hackenproof.com/programs/navi-protocol-web
- Current status shown: active.
- Last updated: 2026-12-17.
- Newly listed exact in-scope web target: https://app.naviprotocol.io (alongside https://naviprotocol.io).
- Advertised range: $100–$10,000; PoC required; first valid reporter only; no public/partial disclosure.
- Web focus includes business logic, payment manipulation, RCE, SQL/XXE injection, local/remote file inclusion, access control/IDOR/privilege escalation, sensitive information leakage.
- This is a distinct WEB programme/asset. Do not confuse it with the NAVI smart-contract programme: official protocol docs say the smart-contract scope is lending_core and oracle, and web app/APIs are not part of that smart-contract programme. The separate NAVI Protocol Web listing now explicitly includes app.naviprotocol.io.
- Source: https://hackenproof.com/programs/navi-protocol-web (listing snapshot retrieved 2026-12-17); official protocol bounty scope: https://docs.naviprotocol.io/docs/protocol/security/bug-bounty-program
- Scope verification: exact asset is in the current HackenProof web programme listing, not inferred from the separate contract bounty.
- Source availability: connected GitHub search found public repository naviprotocol/naviprotocol-monorepo, default branch main. README describes a TypeScript SDK monorepo (aggregator, bridge, lending, wallet-client), not the web application's frontend. No repository identified as the implementation of app.naviprotocol.io.
- Related public PR review: naviprotocol/naviprotocol-monorepo #139 (idle-reserve vault behavior), #140 (route-contract lineage checks), #141 (SDK dependency upgrades). These concern SDK packages and do not establish an app web vulnerability. No candidate was extracted from them.
- Attack prerequisites: not established; no test account or authorized app interaction was performed.
- Reproduction: none. Exact command/output: none; no tests run.
- Impact: none demonstrated.
- Known issue/duplicate check: distinct web scope avoids conflating it with previously rejected legacy oracle-feeder contract hypothesis. No web vulnerability or duplicate was established.
- Confidence: programme/scope status high; source-to-asset mapping and any vulnerability unknown.
- Next step: obtain a public/authorized frontend source mapping or inspect only the in-scope application under published policy using researcher-owned test accounts. Do not access other users' data. Do not test API endpoints unless explicitly included in the web programme's exact scope.

## Telenor Sweden — current policy change and constraints

- YesWeHack programme: https://yeswehack.com/programs/telenor-sweden-public-bug-bounty-program
- Current public listing: 20 scopes, rewards €50–€6,000; last update 2026-12-16.
- A 2026-12-16 policy edit states Telenor supplies no sandbox/test accounts; researchers may create multiple accounts they own. Never use other people's accounts or access/modify their data.
- Reports must be submitted within 24 hours of discovery and exclusively through YesWeHack. No public/partial disclosure. Volumetric DoS prohibited; availability-related high/critical claims need demonstrated disruption to critical service.
- Scope tracker lists nine web/wildcard entries and two Vimla mobile apps, with 28 excluded items including customer domains. Exact primary scope must be consulted before choosing a host.
- No testing performed. This is a possible alternative if exact asset policy is verified before any activity.

## Ticko Testnet Web — reverified

- Official page: https://hackenproof.com/programs/ticko-testnet-web
- Active; exact in-scope target https://testnet.ticko.xyz only; programme published 2026-12-09 and updated 2026-12-16.
- Only researcher-controlled accounts, wallets and test funds. Cross-account issues must be demonstrated with two accounts controlled by researcher. Do not access/modify other users' accounts, funds or private data. Public balances/positions by wallet address are intended behavior.
- Mainnet Beta, other Ticko environments, mobile apps, nodes, smart contracts and third-party services are excluded. Access code comes from official Discord; no code was requested.
- Focus: deposits, withdrawals, transfers, order placement/cancellation, margin, liquidation, settlement and account/trading-session permissions.
- $1 submission fee; no fee paid. Testnet-only impact may be rated lower.
- No app interaction or tests.

## BNB Chain and current platform checks

- Official BNB scope/policy: https://bugbounty.bnbchain.org/scope-policy
- In-scope client repos include bnb-chain/bsc, bnb-chain/reth and bnb-chain/reth-bsc. DoS, known issues, third-party systems and issues without security impact excluded. AI-generated reports prohibited.
- Connected GitHub PR search on 2026-12-17 returned existing PRs #3936 (oversized tx rejection before sender recovery; DoS/resource-exhaustion), #3937 (BLOCKHASH consistency for RPC overrides), #3938 (Parlia out-of-turn system transaction gas reservation). These are not new independently demonstrated vulnerabilities; #3936 is a DoS/resource-exhaustion issue and excluded.
- BNB proposal BEP-741 and BEP-746 remain proposal-level ideas in prior ledger; no new implementation evidence in this run.
- HackerOne: holiday freeze for new public launches/campaigns continues through 2027-01-11 UTC; previously booked campaigns can continue.
- YesWeHack current directory: Louis Vuitton (updated 2026-12-17), Telenor Sweden (2026-12-16), FDJ United, Ezviz, Infomaniak, Kiteworks, Tencent.
- Intigriti: Hostinger Sprint active through 2027-01-17; seven exact assets listed. Its rules from prior ledger require @intigriti.me account and manual, low-impact research; no account created and no target interaction.
- HackenProof: Bitunix Web listing updated 2026-12-17; NAVI Protocol Web updated 2026-12-17; Ticko active; Current Smart Contracts updated 2026-12-16 and platform-only disclosure/no public disclosure.
- Bugcrowd: Capable for Confluence candidate remains, but no new source-backed finding selected.
- Cantina, Sherlock, Hats Finance, Code4rena checked; no fresh fully policy-verified source-backed target selected. Code4rena remains closed.
- Immunefi explicitly excluded and not used.

## Exact execution record

- Web searches performed 2026-12-17 for current listings/policies on HackerOne, Intigriti, Bugcrowd, YesWeHack, Cantina, Sherlock, Hats Finance, Code4rena, HackenProof, BNB Chain.
- Search result: YesWeHack current directory and Telenor policy edit; HackenProof Bitunix/NAVI/Ticko/Current listings; BNB official scope; HackerOne December changelog.
- Connected GitHub: confirmed Eduard018/Nerd is accessible and writable; fetched previous evidence ledger; searched installed repositories and found naviprotocol/naviprotocol-monorepo; fetched README; searched its PRs and reviewed #139–#141; searched BNB BSC PRs and reviewed #3936–#3938.
- Local builds: 0.
- Exploit tests: 0.
- Live application interactions: 0.
- Accounts/invitations/fees: none.
- Programme contacts/reports: none.

## Next validation priorities

1. NAVI Protocol Web: this is a genuinely new scope item, app.naviprotocol.io, separate from the closed oracle-feeder hypothesis. First identify frontend source and policy-approved test-account workflow; no web source mapping yet.
2. Telenor: primary policy permits researcher-owned multiple accounts but requires reporting within 24 hours; only use exact in-scope assets and avoid customer domains.
3. Hostinger: retain as highest documented AI/tenant-isolation research opportunity, but research account prerequisites have not been completed.
4. Ticko: wait for researcher-obtained invitation; use only owned testnet accounts.
5. BNB: avoid disclosed DoS and already public PR issues; wait for actual implementation of proposal-level changes before assessing them.
