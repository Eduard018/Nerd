# Multi-platform bug bounty iteration — 2026-12-17 09:38 UTC

## Outcome
No confirmed or reproduced reportable vulnerability. One new high-value static lead was identified in NAVI's in-scope Sui oracle package: legacy feeder entrypoints remain executable in the published-source tree despite the 2026-11-26 upgrade notice saying feeder paths retire and legacy feeder functions abort. This is a hypothesis requiring a local Move reproduction and confirmation of the capability-holder threat model; do not submit yet.

## Lead A — NAVI oracle legacy feeder path / pause and validation bypass

- Programme: NAVI Protocol Smart Contracts, HackenProof, active at time checked.
- Scope URL: https://hackenproof.com/programs/navi-protocol/
- Exact in-scope assets: `naviprotocol/navi-smart-contracts/tree/main/lending_core` and `.../oracle`; the programme explicitly excludes `lending_core/sources/incentive.move` and `incentive_v2.move`.
- Source repository: https://github.com/naviprotocol/navi-smart-contracts
- Source branch commit: `db60087a454c84279c285bbd29c8e0e2543e1c07`.
- Published oracle package: v5, package ID `0x4837ae94425107554c8847721cf9954c1ad8e10520433b9e37dc11c507148bea`, original ID `0xca441b44943c16be0e6e23c5a955bb971537ea3289ae8016fbf33fffe1fd210f`, from `oracle/Published.toml`.
- Published lending package: v26, package ID `0x512f28261c1a293f49416d8885b8d5d32bde6dd68a99a0be36fe42b248e6833a`, original ID `0xd899cf7d2b5db716bd2cf55599fb0d5ee38a3061e7b6bb6eebf73fa5bc4c81ca`, from `lending_core/Published.toml`.
- Source correspondence: repository README states oracle source verification succeeds; lending_core has documented use-table ordering differences for 10 modules from the publish-with-unpublished-dependencies layout. README reports remaining modules byte-for-byte verified. The oracle package correspondence is therefore stronger than the lending_core correspondence.
- Exact locations in `oracle/sources/oracle.move`:
  - lines 22–24: `OracleFeederCap has key, store`.
  - lines 49–58: `init` transfers an `OracleFeederCap` to publisher.
  - lines 61–63: `create_feeder(&OracleAdminCap,...)` mints additional feeder caps.
  - lines 137–151: public entry `update_token_price` accepts `&OracleFeederCap`, checks only oracle version and oracle-id existence, then directly sets `price.value = token_price` and timestamp.
  - lines 153–176: public entry `update_token_price_batch` loops through the same direct update.
- Relevant current path: `oracle_pro::update_single_price_v3` checks OracleConfig version and pause state, obtains provider data, validates freshness, checks primary/secondary divergence, validates configured min/max and historical span, then calls `oracle::update_price`. The legacy `oracle::update_token_price` path takes no OracleConfig and therefore does not perform those checks or observe the OracleConfig pause flag.
- Upgrade statement: NAVI's 2026-11-26 upgrade notice says legacy feeder and Switchboard oracle paths retire; 2026-11-17 notice says legacy feeder functions now abort. Public source still contains executable feeder update entrypoints in oracle v5.
- Potential impact if a non-admin legacy feeder-cap holder remains: arbitrary price writes to the shared PriceOracle could bypass pause, provider identity, freshness, cross-source deviation, min/max and historical-span checks; lending uses the shared PriceOracle for borrow/withdraw/liquidation health calculations. This could permit incorrect borrowing or liquidation outcomes.
- Attacker precondition: possession of a valid `OracleFeederCap`. The cap is a transferable key/store object; init creates one and admin-only `create_feeder` creates more. It is not established whether a non-admin third party currently holds a legacy cap. If only an admin retains it, this may be a privileged-only / intended-authority issue and not reportable.
- Existing tests: `oracle/tests/oracle_test.move` explicitly exercises `oracle::update_token_price` with an `OracleFeederCap`, confirming that this path is part of the published test surface. No test was added or run.
- Known-issue/duplicate check: an older audit recorded ORC-16, noting that oracle price writes did not reject zero. This is related and must be treated as a duplicate/known-issue risk. The current hypothesis is broader (the supposedly retired feeder path bypasses the new v3 guardrails and pause), but the November 2026 upgrade audit reports from Asymptotic, MoveBit and Veridise must be inspected to rule out prior disclosure.
- Confidence: medium static lead; not reproduced; not submission-ready.
- Required next validation:
  1. Inspect the complete November 2026 audit reports and confirm whether legacy feeder entrypoints were reviewed.
  2. Establish from public docs/source (without querying user data or probing mainnet) whether any feeder cap is intended to be held by a non-admin oracle operator after the upgrade.
  3. Build an isolated `sui move test` in a local copy of the exact repo commit using synthetic objects: create a feeder cap, pause OracleConfig, attempt legacy `update_token_price`, then compare with `update_single_price_v3` rejection. Also demonstrate an out-of-range value is accepted by the legacy path but rejected by v3. Use test-only fixtures and no mainnet transactions.
  4. Confirm the resulting PriceOracle value is consumed by an in-scope lending operation using a synthetic local scenario.
  5. Do not report unless a non-admin attacker precondition and material impact are demonstrated and audit/known-issue overlap is cleared.
- Execution: environment check `sui move test -p /tmp/naviprotocol/oracle` returned exit 127: `sui: command not found`. No Move tests, build, fork, mainnet query or production interaction was performed.

## Lead B — BNB Hooke PQ precompiles, status update

- Programme: BNB Chain Bug Bounty, https://bugbounty.bnbchain.org/scope-policy
- In-scope client repositories include `bnb-chain/bsc` and `bnb-chain/reth-bsc`.
- Go-BSC PR #3927 merged 2026-12-17 07:11 UTC as `51bc0a1158d93e30c02113d188dab676c4dd1c7f`.
- Reth-BSC commit `287abd0dab34405869de8159277fe3038e5013d5` was merged at 07:12 UTC.
- Hooke activation in the current release notes is Chapel testnet only, 2026-12-21 06:30 UTC; no mainnet activation scheduled in that release.
- BEP-736 current text now matches ML-DSA-65 at 0x71 / 9,000 gas and SLH-DSA-SHA2-128s at 0x72 / 30,000 gas. The prior documentation mismatch is resolved.
- Go and Rust implementations both enforce exact input lengths, decode keys/signatures and return a 32-byte boolean result. Their in-tree tests use generated signatures and malformed/wrong-message cases, not independent FIPS known-answer vectors.
- No exploit found. No build/test executed. BNB policy prohibits testing against public testnet contracts and requires mainnet-fork PoCs; Hooke research must remain local/offline until a compliant fork setup is established.

## Platform and programme checks (fresh 2026-12-17 search)

- HackenProof Ticko Testnet Web: active; exact scope `https://testnet.ticko.xyz`; mainnet beta, mobile, nodes and smart contracts out of scope. Testing requires invite code from Ticko Discord, controlled wallets/accounts/test funds, and cross-account tests must use two accounts controlled by the researcher. Submission fee $1; not paid. No application access or tests performed.
- HackenProof Current Smart Contracts: active; four Sui package/object targets, Move, $5 submission fee; no fee paid. No source-to-deployed-code proof was obtained in this run.
- HackenProof NAVI Protocol Smart Contracts: active; $300–$300,000 listed; $5 submission fee shown in the current programme listing. No fee paid. Reports must remain private and go through HackenProof only; no direct contact or disclosure.
- NAVI Protocol Web programme lists `https://naviprotocol.io`; the new asset tracker lists `https://app.naviprotocol.io`, but exact subdomain scope was not established. No testing.
- Intigriti: Hostinger Sprint first seen 2026-12-16 with seven assets; full programme policy was not established, so no testing.
- Bugcrowd: Capable for Confluence first seen 2026-12-15; 15 web assets, no fresh policy verification in this run.
- YesWeHack: fresh Hacktivity shows new and closed reports on 2026-12-17; no target selected solely from report activity.
- HackerOne: December holiday freeze remains through 2027-01-11 UTC; previously booked campaigns may continue.
- Cantina, Sherlock, Code4rena and Hats Finance public listings checked; no additional fresh candidate cleared exact scope plus source-access requirements in this iteration.
- Immunefi remains excluded.

## Execution ledger
- Public web searches completed for current listings, programme scope, NAVI upgrade notes/audits and BNB Hooke changes.
- GitHub connected integration used to retrieve BNB PR #3927, merge commit, Reth commit, NAVI source tree, source files, published package metadata and existing NAVI tests.
- Source files inspected: NAVI oracle.move, oracle_pro.move, config.move, oracle_provider.move, oracle_manage.move, oracle_utils.move, strategy.move, adaptor_pyth.move, adaptor_supra.move, adaptor_switchboard.move; selected lending logic, pool, flash-loan and manage code; BNB contracts_pq.go, tests, Reth pq.rs and BEP-736.
- Exploit tests executed: 0.
- Local Move tests/builds: 0 (Sui CLI unavailable).
- Local EVM tests/builds: 0.
- Production/testnet interactions: 0.
- Reports submitted or programmes contacted: 0.
