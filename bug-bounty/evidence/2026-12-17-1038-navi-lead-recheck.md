# 2026-12-17 10:38 UTC — NAVI feeder hypothesis re-check

## Outcome
The previously recorded NAVI legacy feeder bypass is **rejected as a reportable lead on current public evidence**. No exploit was reproduced.

## Programme and scope
- HackenProof NAVI Protocol, active at time checked: https://hackenproof.com/programs/navi-protocol/
- In-scope: `naviprotocol/navi-smart-contracts/tree/main/oracle` and `lending_core`.
- Out of scope: legacy `incentive.move` and `incentive_v2.move`.
- Programme requires a PoC, excludes known/documented issues and requires confidential platform-only disclosure.

## Prior hypothesis
A previous ledger alleged `oracle/sources/oracle.move::update_token_price` and `update_token_price_batch` might allow an OracleFeederCap holder to write arbitrary prices outside the new `oracle_pro::update_single_price_v3` checks.

## Disconfirming evidence found 2026-12-17
The authoritative revised upgrade notice dated 2026-11-26 says:
- Legacy feeder and Switchboard oracle paths retire.
- The feeder functions abort on the upgraded package.
- Integrators must use the new oracle package and regular update path.
- Regular updates retain range and deviation checks.
Source: https://docs.naviprotocol.io/docs/developer/smart-contract-overview/release-history/navi-lending-protocol-upgrade-announcement-2026-11-26

The 2026-11-17 notice is explicitly marked superseded. Release history identifies the 2026-11-26 scheduled security upgrade.
Sources:
- https://docs.naviprotocol.io/docs/developer/smart-contract-overview/release-history/navi-lending-protocol-upgrade-announcement-2026-11-17
- https://docs.naviprotocol.io/docs/developer/smart-contract-overview/release-history

## Source/access limitation
The connected GitHub integration has Eduard018/Nerd installed, but the target repository `naviprotocol/navi-smart-contracts` is not installed/accessible through the connected GitHub account. Fetch attempts returned 404. Public raw GitHub file opens were unavailable in web retrieval. Therefore current source, exact commit, line numbers, package bytecode correspondence, and tests were not independently re-verified in this run.

## Reproduction
No command executed; no Move tests run. Sui CLI not verified in this run. No PoC, no transaction, no testnet or production interaction.

## Assessment
- Status: rejected hypothesis / documentation-level disconfirmation.
- Confidence: high that the previously proposed path is not eligible on the post-upgrade package, because official revised release documentation explicitly states the legacy functions abort.
- Remaining theoretical question: only a source/package inspection could verify that deployed package behavior matches the announcement. Do not report unless new evidence contradicts the official upgrade statement and a local PoC demonstrates it.

## Other fresh checks
- Ticko Testnet Web remains active. Exact in-scope target: https://testnet.ticko.xyz. Only this testnet is authorized; Mainnet Beta, other environments, mobile, nodes and smart contracts are excluded. Requires invite code from Ticko Discord, researcher-owned wallet/accounts and test funds; two researcher-controlled accounts for cross-account testing. No access request or test was made. https://hackenproof.com/programs/ticko-testnet-web
- 17 Dec 2026 scope changes: Monash University Bugcrowd added 25 assets; KAYAK's iCal path is explicitly out of scope; Intigriti listings changed (including Kinepolis/Fing/Altera no longer listed); Hostinger Sprint had seven assets added on 16 Dec. https://bugbountytips.org/changes
- HackerOne holiday freeze runs 3 Dec 2026 through 11 Jan 2027 UTC for new public launches/new campaigns; pre-booked campaigns may continue. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- Immunefi excluded.

## Run totals
- New qualifying vulnerabilities: 0
- Exploit tests executed: 0
- Local builds executed: 0
- Production interactions: 0
- Reports submitted: 0
