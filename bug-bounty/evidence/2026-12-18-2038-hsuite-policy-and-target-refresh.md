# Multi-platform bug bounty iteration — 2026-12-18 20:38 UTC

## Outcome
No confirmed, reproduced, submission-ready vulnerability. No tests or builds were executed. No production or public-testnet interactions, submissions, contacts, or payments occurred. Immunefi excluded.

## 1. HSuite Web DualDefense — active, source correspondence unresolved
- Programme: https://hackenproof.com/audit-programs/hsuite-web-dualdefense-audit
- Exact in-scope assets: `https://0940eeec00acc77486639ed917fbe786.testnet.smart-app.hsuite.network/`; `https://docs.hsuite.network/`; `*.testnet.hsuite.network`.
- Explicitly excluded: `wallet.hsuite.app`.
- Status checked 2026-12-18: active; contest ends 2026-12-30; KYC, 50 reputation points, PoC, $3 non-refundable fee. Only critical severity pays (up to $10,000). Focus is direct unauthorized fund transfers, transaction tampering/financial fraud, essential secret exposure/unauthorized wallet access, or RCE leading to takeover.
- Programme says last audit November 2026.
- Public architecture documentation describes Smart Gateway, Smart Host and Smart Validator; claims distributed key generation / threshold signing for Hedera and XRPL. This is architecture context, not proof that any particular public repo corresponds to the deployed contest build.
- Connected GitHub repository search for `HSuiteNetwork boilerplate-smart-app` returned no installed repositories. No exact deployed source, commit, API contract or deployment mapping retrieved. Do not infer wildcard permission to probe all endpoints. Official documentation's testnet-access statements appear inconsistent; obtain an unambiguous authorized environment before any application interaction.
- Attack preconditions / source locations / reproduction: not established.
- Known-issue / duplicate check: programme says last audit November 2026; audit report and findings not retrieved.
- Confidence: target is valid; vulnerability hypothesis not yet formed.
- Next: establish exact source/build correspondence and read the November audit and smart-app developer docs; only then construct a local test harness.

## 2. Beldex Privacy Token Standard — active contest, CI workflow retrieved
- Programme: https://hackenproof.com/audit-programs/beldex-audit-contest
- Asset: `Beldex-Coin/beldex`, exact pinned commit `51bdf7030e724e7e6defac0c103024432be80188`.
- Status checked 2026-12-18: active through 2026-12-30 14:00 UTC; KYC; PoC; $5 non-refundable submission fee; private-testnet-only research; accepted impacts include fund loss/theft, unauthorized transactions, transaction/price/fee/balance manipulation and consensus flaws. Current listing reports 565 submissions and $0 rewards.
- Retrieved the actual pinned CI workflow: https://github.com/Beldex-Coin/beldex/blob/51bdf7030e724e7e6defac0c103024432be80188/.github/workflows/token-security.yml
- Workflow specifies:
  - `cmake -S . -B build/security -DBUILD_TESTS=ON -DBUILD_DOCUMENTATION=OFF -DCMAKE_BUILD_TYPE=Release -DUSE_LTO=OFF`
  - `cmake --build build/security --target unit_tests --parallel 2`
  - `ctest --test-dir build/security -R '^token_security$' --output-on-failure`
  - `python3 tests/data/check_token_bge_vector.py tests/data/token_bge_v1.txt`
  - `python3 tests/data/check_token_bge_vector.py tests/data/token_bge_legacy.txt --legacy`
- These commands were retrieved from CI but NOT executed in this run. No green build or test is claimed.
- Prior known/fixed classes remain excluded from rediscovery absent a distinct regression: cross-typed ops/duplicate descriptors; scalar canonicality/malformed points; proof transcript domain separation/legacy-proof rejection; duplicate mint; output migration/index consistency.
- Next: acquire an authorized local checkout of the exact commit, run the workflow, then inspect full transaction-admission integration and any failing or uncovered invariant. No exploit hypothesis currently meets reporting threshold.

## 3. RedStone Settle — active, policy/exclusions refreshed
- Programme: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp
- In-scope contracts include deployed SNAP implementations such as SnapMidas and SnapOpenEden and their shared settlement implementation; verify the exact asset table before each test.
- Policy explicitly excludes: malicious/compromised owner Safe, pauser, redeemer or filler; faulty upgrades; oracle/issuer NAV manipulation; Midas, OpenEden, Morpho, USDC, Safe and sanctions-list contract flaws; `sellReceived` (no mainnet filler); `STAR` and SnapSolver phase 2; testnet deployments; known issues in `packages/redstone-oev/audits`; effects caused only by researcher-sent tokens; mere blocking/delay without fund loss; owner correction functions as PoC steps.
- PoC must use a mainnet fork at a stated block and only simulate normal privileged/issuer/feed operations at realistic values. Owner correction functions cannot establish a valid attack.
- Prior static lead involving unsolicited token balances was rejected: no attacker profit or unauthorized withdrawal demonstrated, and donation-only effects are excluded.
- Next: retrieve audit directory and exact pinned source/deployed addresses, then local-fork test only normal redemption lifecycle transitions.

## 4. Mezzanine — active Sherlock bounty, scope change rechecked
- Programme overview: https://bugbounty.fyi/programs/mezzanine (live Sherlock policy should be treated as authoritative).
- In-scope repository: https://github.com/mezzanine-finance/smart-contracts; Ethereum mainnet Hastra Optimizer. Removed scope: `woof-software/mezzanine-sc` (15 Dec 2026).
- Current policy excerpt states deployed implementations behind listed proxies and protocol-created strategy/vault/tranche contracts are covered; third-party integration itself is in scope, external oracle data failure is not; no live deployment exploitation; do not move TVL; only report through Sherlock; public disclosure prohibited until verified, fixed and explicitly permitted.
- Prior static checks of NAV tuple handling and permissionless tranche claims did not show an exploit: returned claim is paid to its named user; ignored oracle tuple elements were not needed in inspected path.
- Next: verify current proxy implementation addresses and commit correspondence, then local fork tests for loss allocation, NAV veto timing and tranche accounting against only in-scope code.

## 5. Fresh platform sweep
Searches run 2026-12-18 across HackerOne, Intigriti, Bugcrowd, YesWeHack, Cantina, Sherlock, Code4rena, Hats Finance, HackenProof and BNB Chain. Immunefi excluded.
- HackerOne: December changelog confirms public-launch/new-campaign freeze 3 Dec 2026 through 11 Jan 2027; campaigns booked before freeze may continue.
- YesWeHack: Hacktivity displayed new entries dated 18 Dec (Open Redirect, XXE, improper authentication) and 17 Dec (business logic, IDOR, request smuggling). These are platform activity, not findings against a target we tested.
- Cantina: Paxos public bounty advertised up to $1M USDG; access and exact current rules must be checked before selecting assets.
- Sherlock: Mezzanine remains a new public bounty; removed repository must not be tested.
- HackenProof: HSuite and Beldex contests active through 30 Dec; Ticko Testnet Web and RedStone Settle listed active. Ticko only permits its specified testnet web target and synthetic account/mock asset workflow; no access obtained.
- BNB Chain: official Hooke release states Chapel testnet activation 21 Dec 2026 06:30 UTC; clients BSC-Geth v1.8.3 / BSC-Reth v1.0.1. Mainnet target mid-to-late Jan 2027, exact time TBD. BEP-736 precompiles: ML-DSA-65 at 0x71 and SLH-DSA-SHA2-128s at 0x72. MEV Builder Key Registry configuration takes effect on upgrade separately; node startup requirements are operational, not a vulnerability.

## Execution ledger
- Web searches: completed this run.
- Connected GitHub: confirmed access to Eduard018/Nerd; retrieved pinned Beldex CI workflow; attempted installed-repository search for HSuite, no installed repo returned.
- Local builds: 0.
- PoC/exploit tests: 0.
- Live/testnet interactions: 0.
- Reports submitted / programmes contacted: 0.
- Fees paid: $0.
- Confirmed vulnerabilities: 0.

## Next iteration priorities
1. Beldex: obtain exact pinned checkout locally and run documented CI suite; only then pursue uncovered transaction-admission integration.
2. HSuite: resolve deployed source correspondence and November audit before forming a testable hypothesis.
3. RedStone: retrieve audit directory and build fork-only redemption lifecycle tests.
4. Mezzanine: map proxies to implementations and test accounting invariants locally.
5. BNB Hooke: prepare local cross-client signature vectors; do not interact with public testnet unless programme authorization explicitly permits it.
