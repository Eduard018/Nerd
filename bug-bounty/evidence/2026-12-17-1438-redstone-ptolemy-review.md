# Multi-platform bug bounty iteration — 2026-12-17 14:38 UTC

## Outcome
- Qualifying new vulnerabilities: **0**
- New exploit/PoC tests run by this research session: **0**
- Local builds run by this research session: **0**
- Production interactions: **0**
- Reports submitted or programme contacts made: **0**
- No fees paid.

This iteration refreshed public programme intelligence, reviewed the exact in-scope RedStone SNAP source revision and current known-issues register, inspected the BNB PtolemyII draft feature and current Reth-BSC fixes, and compared these against prior research already present in this repository.

## Lead A — RedStone Settle SNAP contracts

### Programme and scope
- Programme: RedStone Settle Smart Contracts, API, Webapp — HackenProof.
- Programme: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp/
- Status: listed active on 2026-12-17.
- Exact in-scope source assets:
  - https://github.com/redstone-finance/redstone-public-contracts/blob/f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24/packages/redstone-oev/snap/SnapMidas.sol
  - https://github.com/redstone-finance/redstone-public-contracts/blob/f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24/packages/redstone-oev/snap/SnapOpenEden.sol
- Scoped source revision: `f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24`, commit message `snap: fixes after the NM-1163 audit (#33)`, dated 2026-11-17 16:45:40 UTC.
- Mainnet fork PoC required at a stated block, against deployed addresses. Mainnet exploitation/testing prohibited.
- Privileged operations may only be simulated as normal good-faith operation at realistic values. Owner correction functions `bookRedemption`, `reduceExposure`, `writeOff`, `lowerQueued`, `withdrawERC20`, `removeAsset`, and `setDepegCheckDisabled` cannot establish a finding.
- Programme prohibits heavy automated scanning, DoS, social engineering, and access/modification of other users' data. All communications must remain on HackenProof. AI-generated reports require a runnable PoC.
- Programme policy search result: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp/

### Actual source retrieved at scoped revision
- `SnapMidas.sol` blob: `681829dd1b0296e6cd10172f583c28ba9a61f7d7`
- `SnapOpenEden.sol` blob: `585fa647f0f0b48a0edd72165e1b984f98b47bdf`
- `RedeemingSnap.sol` blob: `1cf6f96d7f7227ae65cef7d428b732e767e215ef`
- `SettleNativeAtomicProvider.sol` blob: `98c43b3767e7fda02dc02f8e7f87b99a3a0b592d`
- `SettleNativeAtomicProviderStorageV1.sol` blob: `5f63cd2cc1334c1bdee98d9161fdf1d5a3369329`

### Paths and invariants reviewed
1. Midas request lifecycle:
   - `redeemAtMidas`: onlyRedeemer; configured redemption vault required; amount positive and bounded by accounted; approval/request; request sender and stable output token checked; filed amount recorded; accounted reduced.
   - `bookMidasRedemption`: onlyRedeemer; request must be Processed; filed amount deleted; exposure lowered; held stable deposited.
   - `accountReturned`: onlyRedeemer; request must be Canceled; amount bounded by filed amount; actual RWA balance must cover accounted plus amount; filed/accounted updated.
   - `writeOff`: owner-only correction, explicitly excluded by programme rules.
2. OpenEden request lifecycle:
   - `redeemAtOpenEden`: onlyRedeemer; nonzero minimum; amount bounded by accounted; external queue increase checked; queued/accounted updated.
   - `bookOpenEdenRedemption`: computes pending queue, unaccounted RWA balance, returned and redeemed amounts; updates queued/accounted/exposure; deposits held stable.
   - `lowerQueued`: owner-only correction and excluded by programme rules.
3. Shared sale and vault accounting:
   - `sell` checks sanctions, accepted asset, transfer balance delta, quote, minOut, maxExposure, accounted and vault withdrawal.
   - `sellReceived` is filler-restricted.
   - Price feed positivity/freshness, decimal bounds, maxPrice, stable depeg, pause and Morpho liquidity checks reviewed.
   - `_depositHeld` catches vault deposit failure; held stable remains on SNAP and can be deposited later through `depositHeld`. This is not by itself loss of funds.

### Fresh known-issue comparison
Fetched current-main `packages/redstone-oev/audits/SNAP_KNOWN_ISSUES.md` at blob `ff7b7cf114f2a7fa84ac38153b5f4b3aa89251df` (file is present in later repository history, not the scoped f06 tree). It explicitly documents seven accepted behaviors:
- REDS-1: caller-only sanctions screening, with issuer/KYC assumptions.
- REDS-2: decimals change can loosen maxPrice; requires issuer changing live token decimals.
- REDS-3: filler path lacks sanctions check; fillers are operator-controlled and none enabled on mainnet.
- REDS-4: booking deposits all held stable; funds reach the vault and exposure is reduced per request.
- REDS-5: third-party KYC'd OpenEden holder can temporarily delay booking by naming SNAP as receiver; no loss, and owner has correction path.
- REDS-6: two SNAPs can double-count Morpho liquidity for maxAmountIn; actual withdrawal reverts and seller retains tokens.
- REDS-7: maxPrice rounding tolerance below one stable base unit; payout still follows feed less discount.
All seven are excluded from new-finding consideration. REDS-5/6 overlap earlier queue/liquidity hypotheses in the existing branch `research/2026-12-17-redstone-settle-review`; those hypotheses remain closed.

### Decision
No new static lead survived the programme's explicit exclusions and the known-issues register. No reproduction was warranted. The source/audit gap recorded in the earlier branch remains: the complete NM-1163 audit documents and a fresh deployed proxy/implementation-to-source verification at a stated fork block still need independent resolution before any future report could be submission-ready.

## Lead B — BNB Chain PtolemyII / EIP-8141 frame transactions

### Programme and status
- Programme: BNB Chain Bug Bounty, https://bugbounty.bnbchain.org/scope-policy
- Repository: https://github.com/bnb-chain/bsc
- Feature branch: `PtolemyII`
- PR: https://github.com/bnb-chain/bsc/pull/3932
- PR status on 2026-12-17: **Draft**, 54 commits, 208 files changed. Public network activation dates remain unset in PR description.
- The branch's own acceptance document says release acceptance remains open; external builder/sentry integration is incomplete and full repository suite clean run is outstanding.
- Therefore this is an under-review draft, not a confirmed deployed vulnerability or production-activated target.

### Source inspected
- `core/txpool/framepool/paymaster.go`
- `core/txpool/framepool/admission.go`
- `core/txpool/framepool/prefix.go`
- `core/txpool/framepool/simulate.go`
- `core/frame_execution.go`
- `core/frame_settlement.go`
- `core/txpool/framepool/paymaster_accounting_test.go`
- `tests/frame8141/SOURCES.md`
- `tests/frame8141/ACCEPTANCE.md`

### Security paths reviewed
- Prefix classification and bounded validation gas.
- Protocol proof validation and canonical payment recognition.
- Canonical paymaster bytecode/template and immutable checks.
- Pending withdrawal encumbrance in payerBudget.
- Aggregate payer exposure, replacement accounting and pool reset/reorg behavior.
- Prefix simulation with disposable state and snapshot rollback.
- Frame transaction atomic rollback and frame receipts.
- Fee escrow, refunds, execution/state gas accounting and block gas-pool charge.

### Relevant existing evidence / competing explanations
- The branch's own acceptance matrix describes 42 scenarios and targeted/local/network tests; these are maintainer-recorded results, not tests run by this session.
- `tests/frame8141/SOURCES.md` pins EIP-8141, Geth baseline and canonical paymaster source/compiler settings.
- `tests/frame8141/ACCEPTANCE.md` explicitly leaves external builder integration (D28) and end-to-end integration checks (D40) open. It documents that external builder cannot decode type 0x06 and an older sentry does not preserve the later BAL encoding; the external components are not established as in-scope BNB assets, and the BSC branch is still draft.
- No concrete attacker-controlled state inconsistency, consensus divergence or fund theft was established in the reviewed paths.

### Decision
No reportable issue established. Keep as a future source-review target only after the feature is merged, release scope and activation rules are clear, and exact attacker-controlled failure path is identified. Do not report external builder/sentry compatibility limitations as a BSC vulnerability without in-scope ownership and demonstrated security impact.

## Lead C — current Reth-BSC PRs
- PR #695: https://github.com/bnb-chain/reth-bsc/pull/695 — draft; adds blob versioned-hash and blob-fee-cap validation at BidBlock admission. Description says 9 focused tests passed locally; this session did not run them. It is a defensive fix, not a fresh vulnerability.
- PR #696: https://github.com/bnb-chain/reth-bsc/pull/696 — draft; sends BSC capability early in ETH handshake to prevent legacy-peer timeout. Description says encrypted loopback reproduced pre-fix timeout and 248 network tests passed; this session did not run them. It is a compatibility fix, not a fresh vulnerability.
- PR #696 explicitly notes live bloXroute interoperability remains unverified; no production peer tests were conducted.

## Fresh public programme intelligence — 2026-12-17
- HackenProof lists Ticko Testnet Web as live, started 9 Dec, up to $200,000; RedStone Settle live, started 27 Nov, up to $50,000; Current Smart Contracts live, updated 16 Dec; Corda Smart Contracts live, updated 2 Dec. https://hackenproof.com/programs
- RedStone Settle's current programme policy names the two exact source assets and requires a mainnet-fork PoC at a stated block; it explicitly disallows mainnet testing and excludes theoretical findings, imported-contract issues and front-run-only vulnerabilities. https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp/
- Public scope-change tracker on 17 Dec records WP Engine re-listed on Intigriti, Nemetschek renamed on Bugcrowd, Altera and Kinepolis removed, and Monash University added 25 scope assets. https://bugbountytips.org/changes
- HackerOne December changelog confirms public campaign freeze from 3 Dec 2026 through 11 Jan 2027 UTC; previously booked campaigns can still run. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- New listing tracker shows Capable for Confluence on Bugcrowd (first seen 15 Dec; 15 web assets) and Hostinger Sprint on Intigriti (first seen 16 Dec; seven web assets). https://bugbountytips.org/programs/new
- HackenProof updated list shows Bitunix Web and NAVI Protocol Web updated 17 Dec; Ticko updated 16 Dec. https://hackenproof.com/programs?sort=updated_at-desc
- Immunefi was excluded.

## Tool / execution limitations
- GitHub connected-app access to `redstone-finance/redstone-public-contracts` succeeded; both scoped Snap source files and shared base contracts were fetched.
- GitHub connected-app access to `Eduard018/Nerd` succeeded.
- Local environment check: Node/npm and Go 1.23.2 available; `forge`, `solc`, and `sui` not installed.
- No full repository clone was attempted, avoiding unnecessary disk use and large checkout overhead.
- No EVM fork or Go BSC tests were executed. No command output is claimed for a test.
- No programme access request, Discord contact, report, fee payment, production interaction or external disclosure occurred.

## Next validation priorities
1. Do not revisit the seven documented SNAP behaviors. Only reopen RedStone if a distinct, in-scope invariant violation is found in the exact pinned implementation and independently verified on a mainnet fork at a stated block.
2. For BNB PtolemyII, wait for merge/release and activation clarity; if pursued, prioritize stateful verification, payer budget/reorg invariants, atomic rollback and receipt consensus, while respecting BNB policy.
3. Ticko remains a high-reward candidate but requires its authorized testnet invitation and two researcher-controlled accounts. Do not test until access is granted.
4. Continue checking fresh listings and policy changes before selecting any web asset. Hostinger and Capable still require complete official rules before any testing.

## Run totals
- Confirmed new vulnerabilities: 0
- New exploit tests run: 0
- New local builds run: 0
- Production interactions: 0
- Reports submitted: 0


## Additional platform and policy verification (completed 2026-12-17 14:38 UTC)
- BNB official Scope & Policy freshly retrieved: `bnb-chain/bsc`, `bnb-chain/reth`, and `bnb-chain/reth-bsc` are explicitly in scope. DoS, known issues/audit findings, third-party assets and issues without security impact are excluded. Reports require independent human analysis and PoC; automated/scripted/AI-generated reports are prohibited. https://bugbounty.bnbchain.org/scope-policy
- BNB official VRC page confirms protocol/code-level DoS may be considered if demonstrated via code review, unit tests or forked testnet, but live production flooding is prohibited. https://bugbounty.bnbchain.org/vrc
- YesWeHack public program directory currently shows Telenor Sweden (20 scopes; updated 16 Dec), FDJ United (33 scopes; updated 16 Dec), Ezviz (21 scopes; updated 16 Dec), Infomaniak (58 scopes; updated 15 Dec), Kiteworks (12 scopes; updated 15 Dec), and Tencent (2 scopes; updated 15 Dec). https://yeswehack.com/programs
- YesWeHack Hacktivity lists new reports dated 17 Dec across hard-coded credentials, business logic errors and information disclosure; public report titles do not establish exploitable targets or permission to test other assets. https://yeswehack.com/hacktivity
- Bugcrowd Capable for Confluence official engagement is active/ongoing. Scope is only the declared Capable for Confluence targets; customer cloud instances and data are out of scope; automated scanners, DoS, and third-party Atlassian bugs are excluded. https://bugcrowd.com/engagements/capableforconfluence-market
- Code4rena official homepage states the platform is closed; reports and competitor statistics remain available. No current C4 contest can be selected. https://code4rena.com/
- Cantina current public listing includes a public Cantina Bounty covering only `cantina.xyz` and `spearbit.com`, up to $5,000. Other Cantina-hosted program listings remain separately active; a tracker lists Rain, Concrete, Reserve, Midas and others, but their exact policies must be read individually before testing. https://bugbounty.fyi/companies/cantina.xyz
- Sherlock: public new-program tracker lists Mezzanine, launched 14 Dec 2026, up to $250,000. This was not treated as authorization because official current scope/policy and Audit Engine/contest status were not independently resolved in this run. https://bugbounty.fyi/research/new-bug-bounty-programs
- Hats Finance: official documentation describes bug-bounty vaults and encrypted reporting to each vault committee, but no currently active, specific vault target and current scope were established. https://docs.hats.finance/welcome-to-hats-finance/bug-bounties
- Intigriti: public listing confirms Hostinger Sprint as a new 7-asset programme; complete primary policy was not retrieved, so no testing was performed. https://bugbounty.fyi/programs/new
- HackerOne: public new-campaign freeze remains through 11 Jan 2027 UTC; previously booked campaigns continue. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- Fresh public scope tracker: WP Engine re-listed on Intigriti on 17 Dec; Nemetschek renamed on Bugcrowd; Altera and Kinepolis removed from Intigriti; Monash University added 25 assets. https://bugbountytips.org/changes
- Immunefi remained excluded.
