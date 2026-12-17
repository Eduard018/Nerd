# Multi-platform bug bounty iteration — 2026-12-17 12:38 UTC

## Outcome
No newly confirmed, submission-ready vulnerability. Fresh review focused on BNB Smart Chain's MEV Builder Key Registry rollout and current programme changes. No exploit, local build, or test was executed in this iteration.

## Lead A — BSC MEV Builder Key Registry stale-policy behavior
- Programme: BNB Chain Bug Bounty.
- Exact in-scope asset: https://github.com/bnb-chain/bsc (client implementation).
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Relevant release: BSC v1.8.3, published 2026-12-17; registry admission takes effect on upgrade, independently of Hooke.
- Relevant commit: 23c2aad58dc0bfef4510848d4ebac91cdd4d1916 (PR #3861).
- Current code locations inspected:
  - eth/builder_registry.go: refresh(), sync(), registryNextDelay().
  - miner/miner_mev.go: ReplaceRegistryBuilders(), SendBidBlock(), SendBid().
  - miner/minerconfig/config.go: BuilderRegistryConfig, ValidateAdmission().
  - eth/builder_registry_test.go: TestBuilderRegistryTransitions.
  - miner/builder_registry_test.go: TestBuilderAdmissionPolicy.
- Observed behavior: registry reads are pinned to a finalized block hash, require a fresh finalized header, canonical ABI output, and reject zero/duplicate builder addresses. A failed refresh retains the last successful allowlist; retry backoff begins at 2 seconds and caps at 1 minute or the configured interval. A successful empty list replaces admission with an empty set.
- Admission path: SendBidBlock and SendBid both recover the signer, then call builderAllowed before reserving bid quota. SendBidBlock additionally checks the BidBlock permission manager. Registry updates replace the map under buildersMu.
- Candidate concern considered: a builder revoked on-chain may remain admitted while a validator cannot refresh the registry. This is not presently reportable: last-good-policy behavior is explicitly documented in code; polling necessarily introduces bounded normal propagation delay; during RPC failures the code preserves availability and the official release guide directs operators to trust a sentry only with explicit delegated admission and restricted ingress.
- Attacker prerequisites: none for remote attack identified; an external registry read failure or prolonged validator sync outage is required to prolong stale state. No attacker-controlled mechanism to cause that condition was demonstrated.
- Impact: potential delayed revocation, but no demonstrated attacker path or meaningful policy bypass beyond documented stale snapshot semantics.
- Known issue/duplicate check: reviewed v1.8.3 release notes and PR #3861 implementation. No distinct known exploit found; this hypothesis rejected as insufficient.
- Status: static review only; not a vulnerability.
- Next validation only if new evidence appears: inspect deployed BuilderKeyRegistry admin/upgrade controls and confirm expected revocation propagation semantics; do not test public production endpoints.

## Lead B — Ticko Testnet Web
- Programme: HackenProof Ticko Testnet Web, active; launched 2026-12-09, updated 2026-12-16.
- Exact in-scope asset: https://testnet.ticko.xyz (web only).
- Policy: https://hackenproof.com/programs/ticko-testnet-web
- In-scope workflows include withdrawals, transfers, trading, margin, liquidation, settlement, account/trading permissions and transaction integrity.
- Testing requires invite code via Ticko Discord and only researcher-controlled wallets/accounts/test funds. Cross-account tests must use two accounts controlled by researcher. Mainnet Beta, other environments, mobile, nodes, smart contracts and third parties are excluded. DoS, automated active exploit tools, theoretical issues and UI-only findings are excluded. Submission fee is $1; not paid.
- Source/version: not established; no source access.
- Hypothesis: authorization binding between account/subaccount/session and trading/withdrawal action.
- Reproduction: not performed; no access code or accounts.
- Status: candidate only, not a vulnerability.
- Next step: only proceed after authorized access; use two researcher-owned accounts and synthetic testnet funds.

## Lead C — NAVI legacy oracle path (closed)
- Programme remains listed active; in-scope paths are lending_core and oracle.
- Official upgrade documents dated 2026-11-17 and 2026-11-26 state feeder and Switchboard legacy paths retire and legacy feeder calls abort; use oracle_pro::update_single_price_v3.
- References: https://docs.naviprotocol.io/docs/developer/smart-contract-overview/release-history/navi-lending-protocol-upgrade-announcement-2026-11-26
- Previous hypothesis that a feeder cap can bypass new validation was rejected. Do not reopen without evidence contradicting the upgrade docs and exact deployed package/source correspondence.
- Repository access limitation from prior run remains; no new access request or contact made.

## Platform watch — 2026-12-17
- HackerOne: holiday freeze on new public launches/campaigns through 2027-01-11 UTC; existing booked campaigns may run.
- Intigriti: Hostinger Sprint newly listed 2026-12-16, seven web targets; exact policy not independently retrieved this run, so no testing.
- Bugcrowd: Capable for Confluence newly listed 2026-12-15, 15 web assets; policy not independently retrieved this run, so no testing.
- YesWeHack: BoursoBank page reviewed; self-register account testing allowed, but no personal account was used. Scope is limited to listed domains/apps; nonlisted subdomains out of scope.
- Cantina, Sherlock, Code4rena, Hats Finance and HackenProof listings checked via public directories; no additional source-accessible target cleared scope and source verification this run.
- Immunefi excluded.

## Evidence / execution
- Web searches performed on 2026-12-17 for current programmes, Ticko policy, BNB v1.8.3, BSC PR #3861, NAVI upgrade, platform changes and YesWeHack listings.
- Connected GitHub integration retrieved the BSC files listed above and verified repository Eduard018/Nerd is writable.
- No commands, unit tests, fork tests, fuzzers, builds, or live service interactions were executed.
- No programme contacted, no submission made, no fee paid, no funds moved, no user data accessed.

## Decision
No report to submit. Prioritize Ticko only after access is independently authorized. Continue BSC research only on new code paths or new evidence; do not retest the stale-policy hypothesis absent a changed premise.
