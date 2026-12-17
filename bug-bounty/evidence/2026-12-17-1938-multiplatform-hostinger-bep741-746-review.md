# Multi-platform bug bounty iteration — 2026-12-17 19:38 UTC

## Outcome
No vulnerability was reproduced and no submission-ready finding exists. This run completed fresh public programme/policy searches and connected GitHub review. No live target was accessed, no test accounts/invitations were requested, and no local exploit test or build was run.

## Highest-priority programme: Hostinger Sprint (Intigriti)

- Official programme: https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- Programme window: 2026-11-23 through 2027-01-17; active on 2026-12-17.
- Scope: hpanel.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, payments.hostinger.com, reach.hostinger.com, ai-builder.hostinger.com, mail.hostinger.com.
- Tier 1 advertised range $100–$25,000; Tier 2 $100–$10,000.
- Current rules retrieved in full during this run. Required researcher identity is an @intigriti.me email. Researchers self-register; a one-month Premium Shared Hosting coupon can be requested from the programme security team with Intigriti username and registered account email. No contact or account creation was performed.
- Automated tooling limit: max 5 requests/sec, but automated/active exploit tools and scanner-generated reports are explicitly excluded. Therefore do not use scanners or exploit automation; use manual, low-impact validation only.
- In-scope focus: cross-tenant isolation/virtualization escapes; AI chatbot/agentic assistant prompt injection that results in cross-tenant data disclosure or unauthorized internal tool/admin actions; RCE and high-impact SSRF; account takeover, collaborator privilege escalation, billing/subscription logic.
- Key exclusions: own-account/own-sandbox files, source, environment variables or VPS access; only cross-tenant impact qualifies for those classes. Own-object IDOR is excluded. CSRF, self-XSS, clickjacking, DoS, brute force, user enumeration, weak headers, public client keys, ordinary coupon issues and low-impact business logic are excluded. SSRF must reach internal resources or retrieve sensitive data; mere HTTP/DNS callbacks are insufficient. CORS requires demonstrated cross-origin theft. Races limited to one feature/credit/quota are excluded.
- Required evidence: working PoC, clear impact, reproducible requests/responses or logs. Confidentiality applies; no public disclosure without written permission. Submissions license materials broadly to Hostinger.
- Research status: policy-verified opportunity only. No accounts, target interactions, source-to-asset mapping or PoC. Do not test until using researcher-controlled accounts and permitted assets; any cross-tenant proof must use two accounts owned by researcher, with synthetic data.

## Ticko Testnet Web (HackenProof)

- Official policy: https://hackenproof.com/programs/ticko-testnet-web
- Exact in-scope target: https://testnet.ticko.xyz
- Active; published 2026-12-09, latest listing says updated 2026-12-16; $0–$200,000 advertised, $1 submission fee, PoC required.
- Focus: deposits, withdrawals, transfers, order placement/cancellation, margin, liquidation, settlement, account/trading session permissions, and mismatch between approved and executed financial actions.
- Access requires invitation code from official Discord. Only researcher-controlled wallet/accounts/test funds; cross-account issues must use two accounts controlled by researcher. Mainnet Beta, other environments, mobile, nodes, smart contracts and third-party services are out of scope.
- No DoS, load testing, automated/active exploit tools, accessing or modifying other users' accounts/funds/private data. Public balances/positions by wallet address are intentionally visible.
- Evidence should include owned wallet addresses, order IDs, tx hashes, exact steps, expected vs actual behavior and impact. Testnet-only issues may receive lower rewards.
- Status: no invite, no app interaction, no reproduction. The repeated authorization-binding idea remains only a test plan, not a lead.

## BNB Chain — new proposal-level review

- Official policy: https://bugbounty.bnbchain.org/scope-policy
- Connected GitHub confirmed Eduard018/Nerd remains accessible and writable.
- Searched connected GitHub PRs for recent BNB changes. Found BEP-741 (per-account EIP-7702 delegation opt-out) and BEP-746 (opt-in daily BNB transfer limits) proposals updated 2026-12-17.
- BEP-741 describes a permanent marker code `0xef0100 || 0x000000000000000000000000000000000000dEaD`; authorization processing skips entries when the authority's current code exactly equals this marker. It also warns that sending BNB directly to precompile 0x73 can be unrecoverable.
- BEP-746 proposes a UTC daily outgoing-BNB limit for opted-out accounts; increases/removals delayed 72 hours, and successful transfers/payable calls/contract endowments count. It specifies parent-block policy plus earlier successful transfers in the same block.
- Searches found no implementation PRs in `bnb-chain/bsc` for either BEP yet. These are proposals, not proof of deployed/in-scope implementation. Do not claim vulnerability or test a live chain. A future local source review should wait for implementation and compare execution-client parity, same-block accounting, reorg handling and activation gates. The intended design already explains some edge cases.
- BNB policy requires reproducible PoC and production impact; reports must be independently authored, not automated/scripted/AI-generated. Do not use AI-generated submission text.

## Other platforms checked on 2026-12-17

- HackerOne: holiday freeze on new public launches/campaigns runs 2026-12-03 through 2027-01-11 UTC; pre-booked campaigns may continue. Fresh change feed shows extensive Fiserv scope additions and Marriott changes. A third-party scope tracker lists Marriott open, $11,000 maximum, 59 targets; primary asset policy must be checked before selecting a host.
- Intigriti: Hostinger primary rules retrieved; programme active through 2027-01-17.
- Bugcrowd: Capable for Confluence and Atlassian/Trello/LastPass listings searched; no new exact asset selected for testing.
- YesWeHack: public directory currently shows Louis Vuitton (updated 2026-12-17, 6 scopes, €50–€3,000), Telenor Sweden (20 scopes), FDJ United, Ezviz, Infomaniak and Kiteworks. Louis Vuitton is not re-tested this run; its scope/policy already recorded in the previous ledger.
- Cantina: public directory and Cantina's own bounty checked. Cantina's own public bounty has only cantina.xyz and spearbit.com in scope, up to $5,000; no security testing selected against these platform domains.
- Sherlock: third-party current contest listings searched; no primary-policy-verified new contest selected.
- Code4rena: official homepage says Code4rena is closed; completed reports remain accessible.
- Hats Finance: searched for active public vault/bounty listings; no new primary-source-verified candidate selected.
- HackenProof: Ticko remains active; RedStone Settle known issues from prior ledger remain excluded; no new source-backed candidate selected.
- Immunefi explicitly excluded and not used for target selection.

## Current public change intelligence
- Bug Bounty Tips change feed updated 2026-12-17; Fiserv has many HackerOne scope additions; Rivian's new offlease asset is explicitly out of scope.
- BugBounty.fyi change summary updated 2026-12-17 18:05 UTC: 648 scope additions, 238 cuts/removals, 12 new programmes in its recent change dataset; these are aggregate tracker counts, not authorization.
- YesWeHack directory confirms Louis Vuitton last updated 2026-12-17.
- Code4rena official site confirms closure.

## Exact execution record
- Web searches: current Hostinger policy/scope, Ticko policy, BNB policy, HackerOne change feed, YesWeHack directory, Cantina directory, Code4rena status, general platform change feed, Sherlock/Hats listings.
- Connected GitHub: searched installed repository list; confirmed `Eduard018/Nerd` is accessible with push permission. Searched BNB-chain open PRs for BEP-741/BEP-746 implementation; no matching BSC PRs returned. Fetched prior ledger to compare run state.
- New branch created: `research/2026-12-17-1938-hostinger-bep741-746-refresh`.
- Local builds: 0.
- Exploit tests: 0.
- Live application interactions: 0.
- Accounts/invitations/fees: none.
- Programme contacts/reports: none.

## Decisions / next validation
1. Hostinger: this is now the strongest fully policy-documented target. Once the researcher independently registers with the required @intigriti.me address, focus on manual, owned-account AI tool authorization and tenant isolation. No own-sandbox file/secret read counts; prove cross-tenant impact using two owned tenants and synthetic content only. Do not use automated exploit tools.
2. Ticko: wait for an invitation voluntarily obtained by the researcher; use only owned accounts and synthetic test funds.
3. BNB: monitor BEP-741/746 implementation PRs; when code lands, compare Go/Reth behavior in isolated unit tests and check same-block transfer accounting and reorg behavior. Avoid proposal-only findings.
4. Marriott/Fiserv: inspect primary HackerOne scope/policy before selecting any asset. Tracker scope additions are not authorization by themselves.
5. Keep Louis Vuitton and prior BNB/RedStone false leads closed unless materially new evidence appears.

## Classification
No new static vulnerability lead reached plausible exploitability. No behavior was reproduced. No confirmed or submission-ready finding. No report submitted.
