# Multi-platform bug bounty iteration — 2026-12-17 16:38 UTC

## Outcome
No qualifying vulnerability reproduced. No PoC/build/test was executed in this run. No production service was accessed, no programme contacted, no fee paid, and no report submitted.

## Lead A — Ticko Testnet Web (HackenProof)
- Programme: https://hackenproof.com/programs/ticko-testnet-web
- Status: active; live since 2026-12-09; last updated 2026-12-16.
- Exact in-scope asset: https://testnet.ticko.xyz
- Explicit exclusions: Mainnet Beta (app.ticko.xyz, api.ticko.xyz, ws.ticko.xyz, unit-api.ticko.xyz), other Ticko environments, mobile apps, nodes, smart contracts, third-party wallet/login/RPC/analytics.
- Rules: invite code from Ticko Discord; researcher-owned wallets/accounts/test funds; cross-account issues only with two accounts controlled by researcher; no disruption; public on-chain balances/positions are intentionally visible; testnet-only impact may be lower reward; mandatory PoC; $1 submission fee.
- Focus: deposits, withdrawals, transfers, order placement/cancellation, margin, liquidation, settlement, account/trading-session permissions, transaction integrity.
- Hypothesis to test only after authorized access: whether signed financial actions are bound to wallet + account + subaccount + session and whether a cross-account or stale-session context can change the effective action.
- Preconditions: official invite, two researcher-controlled test accounts, synthetic funds.
- Source/commit: no public source repository established in this run; web application target only.
- Reproduction: none; no invitation/access available.
- Exact test command/output: none.
- Impact: not demonstrated.
- Competing explanation: application may intentionally bind all actions server-side and testnet may differ from mainnet.
- Known issues/duplicates: current programme says only first valid report qualifies; public balances are explicitly not a bug.
- Confidence: opportunity confirmed; vulnerability confidence none.
- Next step: obtain legitimate invite through the documented channel; manually test only within the listed testnet, with two owned accounts, and retain order IDs/tx hashes.

## Lead B — Hostinger Sprint (Intigriti)
- Programme: https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- Timebox: 2026-11-23 through 2027-01-17.
- In-scope assets: hpanel.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, payments.hostinger.com (Tier 1); reach.hostinger.com, ai-builder.hostinger.com, mail.hostinger.com (Tier 2).
- Rewards advertised: Tier 1 $100–$25,000; Tier 2 $100–$10,000.
- Rules: Intigriti username email header required; automated tooling rate cap shown as 5 req/s, but this task's stricter instruction forbids live production scanning/testing; no testing performed.
- Focus: multi-tenant isolation/virtualization escape; AI chatbot/agentic assistant prompt injection causing cross-tenant exposure or unauthorized internal tools/actions; RCE/critical SSRF; account takeover, collaborator privilege escalation, billing/subscription logic.
- Exclusions include self-sandbox file/source/env access; own-account VPS command execution; own-object IDOR; HTTP/DNS-only SSRF; CSRF; XSS self-only; rate limit bypass via IP rotation; scanner output and automated/active exploit-tool reports.
- Preconditions: none used; no account created, coupon requested, or live asset accessed.
- Source/commit: no source available/identified.
- Reproduction/tests: none.
- Impact: not demonstrated.
- Confidence: scope and rules verified; no vulnerability hypothesis validated.
- Next step: only consider an isolated, explicitly authorized test environment or programme-provided test assets. Do not test production under this task's restriction.

## Lead C — Capable for Confluence (Bugcrowd)
- Programme: https://bugcrowd.com/engagements/capableforconfluence-market
- Status: ongoing, started 2025-01-23; part of Atlassian Marketplace Bug Bounty.
- Scope: Capable for Confluence app on researcher-created Bugcrowd-namespaced Atlassian instance. Only explicitly listed target(s); customer cloud instances/data are explicitly out of scope.
- Rules: create own test instance using bugbounty-test-<Bugcrowd username>; install app; non-destructive testing only; no customer data; automated scanners prohibited; no pivot/post-exploitation; cross-instance data access, RCE, SSRF, XSS, CSRF, SQLi, XXE, access control and path traversal are focus areas.
- Exclusions: P5, clickjacking-only, anonymous-form CSRF, enumeration, cache-control, source disclosure, public metadata, outdated library reports absent exploit, third-party/Atlassian bugs, best-practice-only, own-tenant-only privileged abuse.
- Rewards: P1 $1,500; P2 $900; P3 $300; P4 $100.
- Preconditions: researcher-controlled Atlassian instance and app installation.
- Source/commit: app source not retrieved; installed marketplace app is target.
- Reproduction/tests: none; no account/instance created.
- Impact: not demonstrated.
- Confidence: a well-bounded isolated test opportunity, not a vulnerability.
- Next step: if a controlled instance is available, review app-specific workflows manually and keep all data synthetic; cross-tenant tests only across researcher-owned instances.

## Lead D — Current Finance (HackenProof)
- Programme: https://hackenproof.com/programs/current-smart-contracts
- Status: active; last updated 2026-12-16; launched 2026-10-22.
- Exact in-scope Sui objects/packages:
  - governance: 0x7e75229b461c3179e1841deedf313338d9b0380ae7b6725cd7e0823eddb0b41c
  - protocolPackageId: 0x45bae0425e9098ce5cba3d3fa2836220ad24c9f88aa0dffffb5a52b49319fc70
  - leveragePackageId: 0xaab00c7753c4843716981350f869af1d0e57de360d3f5f5a3da5a52cd2aade47
  - xOraclePackageId: 0xec244262968307f6b502f28bbf03aed94140e7467d1638b01a29ec5cc43fd769
- Rewards: $100–$15,000; $5 submission fee; runnable PoC required; findings must be reported within 24 hours of discovery via HackenProof only; AI-generated reports without runnable PoC are not accepted.
- Exclusions: imported-contract bugs, theoretical claims, front-run-only, DoS, best-practice/style, no-impact.
- Source correspondence: no connected public source repository found in this run; no deployed package/source match established.
- Reproduction/tests: none.
- Next step: establish verified source-to-package correspondence before auditing. Do not pay fee.

## Platform and programme checks
- HackerOne: December changelog says new public launches/campaigns frozen 2026-12-03 through 2027-01-11 UTC; existing booked campaigns may run.
- Intigriti: Hostinger Sprint listed 2026-12-16; current official programme rules retrieved.
- Bugcrowd: Capable for Confluence current official engagement retrieved; researcher-owned instance required, customer data out of scope.
- YesWeHack: Telenor Sweden public programme has 20 scopes, €50–€6,000, last update 2026-12-16; 2,421 reports shown. Telenor policy excludes customer-owned/third-party domains and several named service subdomains; no testing performed.
- Cantina: current public listings searched; no new candidate with fully verified rules/source selected this iteration.
- Sherlock: Mezzanine listed as launched 2026-12-14 with advertised $250,000; full current rules/scope not established, so no testing.
- Code4rena: official homepage says platform is closed; no new contests.
- Hats Finance: no fresh, fully verified in-scope target selected.
- HackenProof: Ticko and Current Finance examined; no source-level reproduction.
- BNB Chain: official scope policy retrieved. In-scope repos include bnb-chain/bsc, bnb-chain/reth, bnb-chain/reth-bsc, bsc-genesis-contract, greenfield-contracts, tss-lib. Explicit exclusions include DoS, known issues, third-party systems, and no-security-impact. Reports must contain PoC and be independently authored; automated/scripted/AI-generated reports are prohibited. No new exploitable BNB candidate identified in this run.
- Immunefi excluded as instructed.

## Exact commands/results
- Web searches executed for current Ticko rules, new programme changes, BNB policy, Hostinger rules, Capable rules, YesWeHack/Telenor, Cantina/Sherlock/Code4rena/Hats, HackerOne freeze.
- GitHub connected repository lookup: Eduard018/Nerd found, default branch main, write permissions available.
- GitHub search within Nerd for prior Ticko authorization/subaccount notes returned no matching indexed code snippets.
- GitHub BNB source search returned builder-registry implementation at commit 51bc0a1158d93e30c02113d188dab676c4dd1c7f; no fresh exploit inferred from it.
- No shell/build/test command executed.

## Next validation priorities
1. Ticko: get legitimate invite; test only the exact testnet with two researcher-owned accounts.
2. Capable: use a researcher-owned isolated Confluence instance; avoid all customer tenants.
3. Hostinger: no live production interaction under current task constraint; wait for explicit isolated test assets or test credentials.
4. Current Finance: obtain actual public/authorized Move source and match exact deployed package IDs before source audit.
5. Continue monitoring current scope changes; do not revisit rejected BNB DoS/RPC issues, RedStone SNAP known issues, or the closed NAVI legacy-feeder hypothesis without new evidence.

## Final status
- Confirmed vulnerabilities: 0
- Reproduced exploitable behaviour: 0
- Builds/tests executed: 0
- Production interactions: 0
- Reports submitted: 0
- Durable evidence ledger saved in this branch.
