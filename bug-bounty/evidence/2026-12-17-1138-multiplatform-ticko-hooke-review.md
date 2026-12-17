# Multi-platform bug bounty iteration — 2026-12-17 11:38 UTC

## Outcome
No confirmed, reproduced, submission-ready vulnerability in this iteration. No production interaction, active scanning, account access, exploit test, local build, or report submission occurred.

## Lead A — Ticko Testnet Web (HackenProof)
- Programme: https://hackenproof.com/programs/ticko-testnet-web
- Status: page says active now; last updated 2026-12-16.
- Exact in-scope asset: https://testnet.ticko.xyz (web only).
- Out of scope: Ticko Mainnet Beta hosts, other environments, mobile apps, nodes, smart contracts, and third-party services.
- Relevant allowed workflows: deposits, withdrawals, transfers, order placement/cancellation, margin, liquidation, settlement, account/trading-session permissions.
- Rules: join Ticko Discord and obtain an access code; use only accounts/wallets/test funds controlled by researcher; cross-account tests require two researcher-controlled accounts; no other users' accounts/data; no disruption, social engineering, spam, or load testing. Public balances/positions by wallet address are explicitly intended. PoC required. $1 submission fee; not paid.
- Preconditions still missing: invitation code and researcher-controlled testnet accounts. No test performed.
- Candidate test design after access: two owned accounts/subaccounts; validate server-side authorization on order amend/cancel, withdrawals, transfers, session delegation, margin settings, and settlement request binding. Use only synthetic test balances and stop at first state discrepancy. Record wallet addresses, order IDs and tx hashes as programme requires.
- Competing explanation: balances/positions are public by design; a frontend-only mismatch without backend state change is not reportable.
- Confidence: opportunity verified; no vulnerability hypothesis established.
- Source: https://hackenproof.com/programs/ticko-testnet-web

## Lead B — Hostinger Sprint Program (Intigriti)
- Programme listing: https://app.intigriti.com/ (directory entry: Hostinger Sprint Program (POV)).
- First seen: 2026-12-16. Reward range shown by public tracker: $100–$25,000.
- Seven listed in-scope web assets: ai-builder.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, hpanel.hostinger.com, mail.hostinger.com, payments.hostinger.com, reach.hostinger.com.
- Public tracker states this is the whole listed scope. Full official programme rules, safe-harbor conditions, rate limits and account requirements were not retrieved from the primary Intigriti page in this run.
- Decision: do not test until primary programme policy and exact current scope are verified.
- Source: https://bugbountytips.org/programs/intigriti/hostingersprintprogrampov

## Lead C — BNB Chain / BSC Hooke release
- Official release notes: https://www.bnbchain.org/en/releases
- BSC PR #3927: https://github.com/bnb-chain/bsc/pull/3927
- PR is merged into bnb-chain/bsc master on 2026-12-17.
- Release v1.8.3 dated 2026-12-17 says mandatory update for BSC Chapel testnet nodes; Hooke scheduled for Chapel testnet 2026-12-21 06:30 UTC; mainnet activation is not scheduled in this release.
- New precompiles: ML-DSA-65 at 0x71 (9,000 gas) and SLH-DSA-SHA2-128s at 0x72 (30,000 gas).
- Earlier address/spec inconsistency appears resolved in the current release notes. No FIPS known-answer-vector differential tests were executed here.
- BSC PR #3931: https://github.com/bnb-chain/bsc/pull/3931 remains Draft and proposes BAL-based speculative early mining. It is not a merged release and is not treated as an affected deployed version or reportable lead.
- PR #3931's visible Hashdit bot review says no serious security issues detected, but explicitly says it cannot replace manual audit.
- Decision: no vulnerability established. Future work should be local-only and tied to a released in-scope revision; compare Go-BSC/Reth behavior with official FIPS vectors before forming a security claim.
- BNB policy: https://bugbounty.bnbchain.org/scope-policy

## Previous lead disposition — NAVI oracle feeder
- Official revised upgrade notice: https://docs.naviprotocol.io/docs/developer/smart-contract-overview/release-history/navi-lending-protocol-upgrade-announcement-2026-11-26
- It states legacy feeder and Switchboard paths retire and legacy feeder functions abort. The earlier hypothesis that an old feeder entrypoint remains usable after upgrade is not supported by the official upgrade notice.
- Do not revive without new source/deployment evidence that contradicts the notice.

## Platform and listing checks (2026-12-17)
- Bug Bounty Tips change feed: https://bugbountytips.org/changes
  - Monash University Bugcrowd scope: 25 assets added on 2026-12-17.
  - KAYAK HackerOne added kayak.com/trips/ical/* explicitly out of scope.
  - Fing and Kinepolis no longer listed on Intigriti feed; Lightspark removed buildonspark/spark on 2026-12-16.
- New listings: https://bugbountytips.org/programs/new
  - Capable for Confluence (Bugcrowd), first seen 2026-12-15, 15 web assets, max $1,500.
  - Hostinger Sprint (Intigriti), first seen 2026-12-16, seven web assets, $100–$25,000.
- YesWeHack changes: https://bugbountytips.org/changes?platform=yeswehack
  - Tencent bounty range changed 2026-12-15 from $8–$5,000 to $4–$5,000.
  - Infomaniak scope change 2026-12-11.
- HackerOne December changelog: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
  - Public launches/new campaigns frozen 2026-12-03 through 2027-01-11 UTC; existing previously booked campaigns may continue.
- Code4rena/Cantina/Sherlock listing aggregator checked; no sufficiently verified new contest target selected. Immunefi excluded.

## Execution ledger
- Exploit tests: 0
- Local builds: 0
- Fork tests: 0
- Production interactions: 0
- Programme contact/access requests: 0
- Fees paid: 0
- Reports submitted: 0

## Next validation steps
1. Obtain Ticko invitation through the user's own programme participation; then perform only low-impact two-account tests on testnet with synthetic funds.
2. Retrieve the primary Intigriti Hostinger programme rules before considering any testing.
3. For Hooke, pin the merged BSC and corresponding Reth revisions; independently run official FIPS 204/205 known-answer vectors in a local harness and compare cross-client results. Do not test public testnet contracts absent explicit authorization.
4. Keep NAVI feeder hypothesis closed unless new evidence disproves the documented retirement.
