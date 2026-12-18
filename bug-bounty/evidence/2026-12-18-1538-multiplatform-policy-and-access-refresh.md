# Multi-platform bug bounty iteration — 2026-12-18 15:38 UTC

## Outcome
No qualifying vulnerability reproduced. No report submitted, no programme contacted, no fees paid, and no live/testnet interactions.

## Beldex Privacy Token Standard — HackenProof
- Programme: https://hackenproof.com/audit-programs/beldex-audit-contest
- Status checked 2026-12-18: active; contest ends 2026-12-30 14:00 UTC.
- Exact scope: https://github.com/Beldex-Coin/beldex/tree/feature-privacy-token
- Pinned commit: 51bdf7030e724e7e6defac0c103024432be80188.
- Accepted impact: funds theft/loss, unauthorized transaction, transaction manipulation, price manipulation, fee bypass, balance manipulation, contract execution flows, consensus, P2P and cryptographic flaws.
- Restrictions: private testnets only; mainnet and public testnets prohibited; no DoS/social engineering; localize tests to own accounts; KYC required; $5 non-refundable submission fee; AI-generated reports must include human validation; confidential disclosure.
- Current programme page reports 600 submissions, 135 hackers, $0 total rewards. Submission count is not a finding count.
- Exact scope and policy were opened and reviewed at 15:38 UTC. The contest runs 9–30 December 2026.
- Source retrieval limitation: connected GitHub installation search returned no installed repository for Beldex-Coin/beldex. GitHub web open for pinned source files failed. A local shallow clone attempt failed because github.com DNS could not resolve. Therefore the earlier iteration's claims about inspecting eight source files and a security regression document were not independently revalidated this run. No source-level conclusion is advanced here.
- No build, unit test, private testnet, or PoC executed.
- Next step: make the public Beldex repository available through the connected GitHub installation or a local checkout of the exact pinned commit; then inspect token proof transcript construction, consensus admission and supply accounting against the actual source. Do not pay contest fee or enter until eligibility and cost are approved.

## Ticko Testnet Web — HackenProof
- Programme: https://hackenproof.com/programs/ticko-testnet-web
- Status checked 2026-12-18: active; last updated 2026-12-16.
- Sole in-scope asset: https://testnet.ticko.xyz
- Out of scope: mainnet beta/API/WS, all other Ticko environments, mobile apps, nodes, smart contracts and third-party services.
- Permitted workflows include deposits, withdrawals, transfers, orders, margin, liquidation, settlement and trading permissions.
- Rules require Discord access code, researcher-controlled wallets/accounts and mock USDT; cross-account testing must use two accounts controlled by the researcher. No other-user data, disruption, spam or load testing.
- Page reports 75 submissions, 33 hackers, $0 total rewards; bounty range $0–$200,000, 100 reputation points required, PoC required, $1 fee.
- No access code requested, account created, or application request sent. No testing performed.

## BNB Chain Hooke — policy and release refresh
- Official scope/policy: https://bugbounty.bnbchain.org/scope-policy
- Hooke documentation: https://docs.bnbchain.org/announce/hooke-bsc/
- Chapel testnet activation scheduled 2026-12-21 06:30 UTC; mainnet activation not scheduled.
- Clients: BSC-Geth v1.8.3 and Reth-BSC v1.0.1.
- New ML-DSA-65 and SLH-DSA-SHA2-128s verification precompiles at 0x71 and 0x72.
- Separate MEV Builder Key Registry configuration takes effect on upgrade; release notes say MEV-enabled nodes must configure an admission mode or startup fails. This is an operator configuration requirement, not an established attacker-controlled vulnerability.
- BNB rules exclude known audit issues and issues without security impact. PoCs generally require mainnet fork; live/public testnet contract testing prohibited. Automated/scripted/AI-generated reports are prohibited; report must reflect independent researcher analysis.
- No client build, fork test or signature test vectors executed this run.

## Platform scan
- HackerOne: December changelog confirms holiday freeze on new public launches/private-to-public campaigns through 2027-01-11; existing programmes can continue.
- Intigriti: public listings checked; no specific newly verified target selected.
- Bugcrowd: public programme directory checked; no new source-verified candidate selected.
- YesWeHack: public programme directory and Hacktivity checked; new entries dated 2026-12-18 include open redirect, XXE, improper authentication and business-logic categories. These are activity summaries, not permission to test any target.
- Cantina: current listings checked through public index; no new programme selected with verified scope and source in this iteration.
- Sherlock: current active-audit index shows zero active audit contests at its latest check.
- Code4rena: official site states it is closed.
- Hats Finance: no new exact source-level candidate verified.
- HackenProof: Beldex and Ticko policy pages reviewed.
- BNB Chain: official scope/policy and Hooke release reviewed.
- Immunefi explicitly excluded.

## Commands and outputs
1. `git clone --filter=blob:none --no-checkout https://github.com/Beldex-Coin/beldex.git /tmp/beldex`
   Output: `fatal: unable to access 'https://github.com/Beldex-Coin/beldex.git/': Could not resolve host: github.com`
2. GitHub connected-app installed-repository search for `Beldex-Coin/beldex`
   Output: zero installed repositories.
3. GitHub connected-app search for `Eduard018/Nerd`
   Output: repository found, public, default branch `main`.

## Evidence classification
- Confirmed vulnerability: none.
- Reproduced behaviour: none.
- Static hypotheses: none advanced this run because exact pinned source could not be retrieved.
- Main limitation: Beldex source access unavailable in this runtime; Ticko access code absent; no private testnet or local build environment exercised.

## Next validation priorities
1. Obtain exact Beldex pinned source through an installed GitHub repository or local checkout; then run only local tests.
2. If Ticko access is independently obtained, test only testnet with two researcher-owned accounts and mock funds.
3. Prepare Hooke cross-client test vectors after fetching exact client release sources; use isolated local harness, not public testnet.
4. Continue fresh scope/policy checks before any target interaction.
