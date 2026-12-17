# Multi-platform bug bounty iteration — 2026-12-17 17:38 UTC

## Outcome
No confirmed reportable vulnerability. No exploit test or local build was executed. No production target was accessed, no external programme was contacted, and no fee was paid.

## Fresh programme and policy checks

### Ticko Testnet Web — HackenProof
- Status: active; live since 2026-12-09; last updated 2026-12-16.
- Exact authorized target: https://testnet.ticko.xyz
- Rules: invitation code from official Discord; only researcher-controlled accounts/wallets/test funds; cross-account validation requires two accounts controlled by researcher. Mainnet Beta and all other environments prohibited.
- In scope: deposits, withdrawals, transfers, orders, margin, liquidation, settlement, account/trading-session permissions and financial transaction integrity.
- Exclusions include public on-chain balances, DoS, scanners/automated exploit tools, theoretical issues and third-party systems.
- Scope/policy: https://hackenproof.com/programs/ticko-testnet-web
- No access code or application testing in this run.

### Hostinger Sprint — Intigriti
- Current official programme page retrieved; 7 listed web assets, including hpanel.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, ai-builder.hostinger.com and mail.hostinger.com.
- Advertised reward range: $100–$25,000 (tiered).
- Engagement rules: @intigriti.me required; automated tooling capped at 5 requests/sec, but scanner-generated/active exploit reports are excluded.
- Focus: cross-tenant isolation, AI assistant prompt/context boundary failures leading to unauthorized internal tools/actions, RCE/SSRF with demonstrated internal impact, collaborator privilege escalation, account takeover and billing logic.
- Exclusions include own sandbox files/source/env vars, own VPS command execution, own-object IDOR, SSRF without internal reachability/data, scanner output, DoS, social engineering and low-impact business bugs.
- Official policy/scope: https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- Testing not performed; no account/coupon or security-team contact requested.

### Capable for Confluence — Bugcrowd
- Current engagement page retrieved.
- Research must use the researcher's own Bugcrowd-namespaced Atlassian instance; customer instances/data are explicitly prohibited.
- Focus includes cross-instance data access, RCE, SSRF, XSS, CSRF, SQLi, XXE, access control and path traversal.
- Automated scanners, customer data, third-party Atlassian vulnerabilities and DoS excluded.
- Official policy: https://bugcrowd.com/engagements/capableforconfluence-market
- No instance created and no testing performed.

### Current Finance Smart Contracts — HackenProof
- Active programme, last updated 2026-12-16.
- In-scope Sui objects/packages:
  - governance: 0x7e75229b461c3179e1841deedf313338d9b0380ae7b6725cd7e0823eddb0b41c
  - protocolPackageId: 0x45bae0425e9098ce5cba3d3fa2836220ad24c9f88aa0dffffb5a52b49319fc70
  - leveragePackageId: 0xaab00c7753c4843716981350f869af1d0e57de360d3f5f5a3da5a52cd2aade47
  - xOraclePackageId: 0xec244262968307f6b502f28bbf03aed94140e7467d1638b01a29ec5cc43fd769
- Scope: https://hackenproof.com/programs/current-smart-contracts
- Restrictions: no scanners/high-volume traffic, no other-user data, no DoS; first report only; report within 24 hours of discovery; platform-only communication; AI-generated reports without runnable PoC rejected.
- Connected GitHub installation search for “Current Finance Sui smart contracts” returned no repositories. Source/package correspondence not established; no Move CLI/tests available; no package tests executed.

## BNB Chain current-source check
- Official scope confirms bnb-chain/bsc, bnb-chain/reth, bnb-chain/reth-bsc and listed contract repos in scope. DoS and known issues are excluded. Reports must be independently authored; automated/scripted/AI-generated reports prohibited.
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Current v1.8.3 release notes dated 2026-12-17: https://www.bnbchain.org/en/releases
- Reviewed open PR #3929: https://github.com/bnb-chain/bsc/pull/3929
  - Draft, opened 2026-12-14, one commit, 12 files, 272 additions/104 deletions.
  - Proposes bounding block-range broadcast rounds, retaining default write timeout for other P2P messages, validating broadcast headers/body commitments before decoding transaction objects, and releasing bodies with missing parents for chain-sync recovery.
  - Author reports focused regression/package tests and make/lint/generated-code/dependency checks passed; full suite stopped after secp256k1 test process received SIGKILL.
  - The stated issue is resource-exhaustion/DoS hardening, excluded by BNB policy. No fresh eligible vulnerability identified. The author's test claims were not independently run.
- Current BSC open-PR list: https://github.com/bnb-chain/bsc/pulls

## Platform change sweep
- Bug bounty change feed: https://bugbountytips.org/changes
  - 2026-12-17: University of Basel VDP added grants.unibas.ch; Monash scope added 25 assets; Kinepolis listed again; WP Engine listing churn.
  - 2026-12-16: Hostinger Sprint added 7 assets; Lightspark removed https://github.com/buildonspark/spark from scope.
- New-programme feed: https://bugbountytips.org/programs/new
  - Hostinger Sprint first seen 2026-12-16; Capable for Confluence first seen 2026-12-15.
- HackerOne December changelog: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
  - Holiday freeze for new public launches/campaigns runs 2026-12-03 through 2027-01-11 UTC; previously booked campaigns can continue.
- Code4rena official homepage says the platform is closed: https://code4rena.com/
- Immunefi intentionally excluded.

## Evidence ledger / confidence
| Lead | Status | Why not reportable now | Next safe validation |
|---|---|---|---|
| Ticko account/subaccount/session authorization | Opportunity only; no hypothesis tested | Invite required; no authorized account access; no implementation/source evidence | Obtain official invitation; create two controlled accounts; test only listed testnet and preserve exact order/transaction evidence |
| Hostinger cross-tenant/AI tool boundary | Programme opportunity; no vulnerability hypothesis tested | No authorized accounts/environment created; no test evidence | Use own Intigriti-registered Hostinger account and programme coupon process; test only listed assets and require cross-tenant impact |
| Capable Confluence cross-instance isolation | Programme opportunity; no vulnerability hypothesis tested | No researcher-namespaced instance created; no app/source inspected | Create only documented Bugcrowd-namespaced instance and install app; never access customer instances |
| Current Finance Move contracts | Scope verified; source lead not established | Connected repository search returned no source repositories; exact package/source mapping and local toolchain unavailable | Obtain public source/package mapping and a Move toolchain; inspect only listed package objects |
| BNB BSC PR #3929 | Public draft change reviewed; rejected | Resource-use/DoS issue is excluded; no distinct state-integrity or authorization bug found | Revisit only if later merged code or new evidence exposes a separate in-scope invariant violation |

## Execution record
- Web searches: completed for current programme policies, platform changes, BNB release/PR, Code4rena status.
- Connected GitHub: repository metadata for Eduard018/Nerd verified; BNB PR #3929 fetched; Current Finance repository search returned no matches.
- Tests/builds: 0.
- Production interactions: 0.
- Reports submitted: 0.
- Fees spent: $0.
- No claim of exploit reproduction or submission readiness.
