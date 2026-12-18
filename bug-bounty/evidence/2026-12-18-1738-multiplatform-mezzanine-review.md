# Multi-platform bug hunt — 2026-12-18 17:38 UTC

## Run outcome
No confirmed reportable vulnerability. Fresh platform searches completed. New primary target selected: Mezzanine on Sherlock. Actual public source retrieved and static paths reviewed. No local build or exploit test executed.

## Lead A — Mezzanine / Hastra Optimizer (new)
- Programme: Sherlock Mezzanine Bug Bounty, launched 14 Dec 2026; accepting reports; advertised critical maximum $250,000.
- Exact in-scope asset: https://github.com/mezzanine-finance/smart-contracts
- Policy/scope: https://app.sherlock.xyz/bug-bounties (program policy mirrored at https://bugbounty.fyi/programs/mezzanine; live Sherlock page is authoritative).
- Scope changes: program launched 14 Dec; removed https://github.com/woof-software/mezzanine-sc from scope on 15 Dec. Do not test that removed repo.
- Scope chain: Ethereum mainnet, chain ID 1. Hastra Optimizer contracts and implementation behind listed proxies; strategy/vault/tranche contracts deployed by protocol/Foundation and used by in-scope contracts are covered from deployment. Solana positions and third-party custodians/venues are out of scope except where an in-scope contract lets an unprivileged party move them.
- Policy constraints: no live-deployment exploitation, even for rescue; no moving funds to affect TVL/severity; report only through Sherlock; no public disclosure until verified/fixed and explicit permission. External oracle failures/incorrect external data excluded; the protocol's handling of oracle data is in scope. Trusted-role malicious actions excluded; gaining a role or exploiting a role action as a third party is in scope. Local-fork coded PoC required.
- Severity uses funds directly affected, exploit window, pause/upgrade/NAV-veto delay. Critical requires qualifying direct theft, permanent freeze, accounting insolvency or unauthorized mzUSD mint above the lower of 15% TVL and $1m; exact rules in current policy.
- Source commit retrieved: `6d557663c1f3a226646d56fa9c4b7eefafbadb81` (merge PR #32, 5 Nov 2026; main default branch).
- Source files retrieved:
  - `contracts/automation/NavOracleAutomation.sol`
  - `contracts/IssuanceVault.sol`
  - `contracts/Tranche.sol`
  - `contracts/LossManager.sol`
  - `contracts/MZUSD.sol`
  - `contracts/ReservoirUSDC.sol`
  - `reports/SLITHER_REPORT.md`
  - `reports/aderyn-report.md`
  - `package.json`
- Main paths traced:
  - NAV submit: restricted `submitNav` -> paired feed reads -> freshness/sync checks -> pending NAV/veto timer -> restricted `performUpkeep` -> `_applyPending` -> `IssuanceVault.distributeYield` or `LossManager.applyLoss`.
  - Withdrawal: allowed MZUSD holder -> `MZUSD.requestWithdrawal` -> burn MZUSD -> `IssuanceVault.withdraw` -> optional `ReservoirUSDC.withdraw` -> USDC transfer.
  - Umbrella tranche claim: `Tranche.claim(user,epochId)` is permissionless but sends assets only to the named user and clears that user's claim.
- Static false positives / rejected leads:
  1. Slither ID-25/26 says return values from both `latestRoundData` calls are unused. Direct source shows `navAnswer`, `navUpdatedAt`, `supplyAnswer`, and `supplyUpdatedAt` are all checked and used; the ignored tuple fields are roundId, startedAt and answeredInRound. No finding from this detector item.
  2. `Tranche.claim` is callable by anyone, but recipient is fixed to `user`; caller cannot redirect payout. No theft path.
  3. Several unchecked ERC20 transfer findings in Slither are not promoted: intended assets are the protocol's standard MZUSD and USDC, and non-standard token behavior is excluded. No evidence that an in-scope supported asset can return false while transferring no value.
  4. ChainSecurity April 2026 system considerations include direct-withdraw users evading later loss application, losses applying to disabled tranches, and low-TVL tranche yield weighting. The bounty explicitly excludes issues in listed audits/known issues unless a fix fails to prevent the new path; do not report those as new findings.
- Source-to-deployment limitation: repository commit is identified and deployment-related mainnet config exists, but proxy implementation bytecode/address correspondence was not independently verified onchain in this run.
- Attack prerequisites: no viable unprivileged attacker path established.
- Reproduction: none. No Hardhat/Foundry commands executed; no output to claim.
- Confidence: static review only; no vulnerability.
- Next validation: inspect full ChainSecurity/Sherlock audit findings and deployed implementation mapping; then build local fork tests for tranche accounting and NAV veto/epoch interactions without touching live deployments.

## Lead B — Beldex Privacy Token Standard
- Programme: HackenProof Beldex Audit Contest, 9–30 Dec 2026; advertised maximum $40,000.
- Scope: https://github.com/Beldex-Coin/beldex/tree/feature-privacy-token
- Pinned commit: `51bdf7030e724e7e6defac0c103024432be80188`.
- Policy: https://hackenproof.com/audit-programs/beldex-audit-contest
- Rules: private testnets only; no public testnet or mainnet; no DoS/social engineering; KYC; $5 non-refundable submission fee; PoC required.
- Retrieved exact files: `token_history_utils.cpp`, `token_proofs.cpp`, `token_descriptor_operation_utils.cpp`, `rctSigs.cpp`, `rctSigs.h`, `blockchain.cpp`, `tests/TOKEN_SECURITY.md`.
- Checked: supply cap/cumulative mint, burn semantics, amount commitment to ZY output commitments, owner signature binding, validation integration, token proof message.
- Duplicate check: regression doc records fixes for cross-typed operations/duplicate descriptors; scalar canonicality and malformed points; proof transcript domain separation/legacy proof; duplicate mint; output migration/index consistency.
- Potential extra ownership-proof variants are excluded from the ownership message by design; no forged owner authorization or meaningful impact demonstrated. Rejected as non-reportable absent further impact.
- No build or exploit tests executed.

## Lead C — RedStone Settle
- Programme: HackenProof RedStone Settle Smart Contracts/API/Webapp, active.
- Policy: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp
- Advertised maximum $50,000; 100 reputation points; coded PoC required; $5 fee.
- Program specifically asks whether correctly configured SNAP contracts can lose funds while privileged roles behave honestly. Controls include feed freshness, price ceiling, exposure cap, USDC depeg, sanctions and pause.
- No source review or PoC in this run. Candidate only.

## Lead D — BNB Chain Hooke
- Official docs: https://docs.bnbchain.org/announce/hooke-bsc/
- Chapel testnet activation: 21 Dec 2026 06:30 UTC; BSC-Geth v1.8.3 / BSC-Reth v1.0.1. Mainnet targeted mid-to-late Jan 2027, exact time not announced.
- No network interaction or exploit test.

## Platform sweep
Fresh searches checked HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Code4rena, Sherlock, Hats Finance and BNB Chain. Immunefi excluded.
- HackerOne holiday freeze: new public campaigns/private-to-public launches blocked 3 Dec 2026–11 Jan 2027; resume 12 Jan.
- YesWeHack current public listing: Louis Vuitton updated 17 Dec; Telenor and FDJ United updated 16 Dec. Hacktivity has new entries dated 18 Dec.
- Bugcrowd published Signal/accuracy controls 2 Dec 2026 for MBB submissions.
- Sherlock: Mezzanine new public bug bounty 14 Dec; scope removed woof-software/mezzanine-sc on 15 Dec. No active Sherlock audit contests listed by tracker.
- Code4rena homepage confirms closed.
- HackenProof: Beldex active to 30 Dec; RedStone Settle active; Ticko Testnet Web listed, last update 16 Dec.
- BNB Hooke release current as above.

## Execution summary
- Confirmed reportable vulnerabilities: 0
- Mezzanine source retrieved: yes
- Beldex pinned source retrieved: yes
- Local builds/tests: 0
- Exploit tests: 0
- Live/public testnet interactions: 0
- Reports submitted / programmes contacted / fees spent: 0 / 0 / $0

No report submitted and no live system tested.