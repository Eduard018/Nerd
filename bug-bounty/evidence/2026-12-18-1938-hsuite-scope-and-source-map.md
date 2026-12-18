# Multi-platform bug bounty evidence ledger — 2026-12-18 19:38 UTC

## Lead: HSuite Web DualDefense — scope/source mapping only

**Status:** Active contest verified; no vulnerability hypothesis validated; not submission-ready.

### Programme and authorization
- Programme: Hsuite Web DualDefense Audit (HackenProof).
- Programme page: https://hackenproof.com/audit-programs/hsuite-web-dualdefense-audit
- Status: listed active; contest window 2026-12-09 through 2026-12-30.
- Reward: $0–$10,000, but only critical issues are eligible for guaranteed pool distribution; current page shows 16 submissions, $0 paid.
- Requirements: 50 reputation points, KYC, runnable PoC, $3 non-refundable fee.
- Exact in-scope assets:
  - https://0940eeec00acc77486639ed917fbe786.testnet.smart-app.hsuite.network/
  - https://docs.hsuite.network/
  - *.testnet.hsuite.network
- Out of scope: wallet.hsuite.app.
- Accepted impact is tightly limited to critical vulnerabilities leading to user-fund loss/permanent fund lock, unauthorized fund transfers, transaction tampering/financial fraud, usable cryptographic-secret exposure, critical RCE, or listed equivalent paths.
- Only in-scope testing permitted; all communications must remain on HackenProof. No direct contact. No disclosure during contest. AI-generated report without runnable PoC is not accepted.
- No endpoints were probed, no accounts created, and no active testing performed.

### Public architecture/source intelligence
- Official GitHub organization: https://github.com/HSuiteNetwork
- Public repositories returned by connected GitHub search:
  - HSuiteNetwork/boilerplate-smart-app (main)
  - HSuiteNetwork/v1-dex-provider (master)
  - HSuiteNetwork/DefiLlama-Adapters (main)
  - HSuiteNetwork/dimension-adapters (master)
  - HSuiteNetwork/.github (master)
- The organization search does not establish that these repositories are the deployed implementation of the three contest assets. No code has been attributed to the in-scope deployed app/API.
- Official docs: https://docs.hsuite.network/
- Docs describe Smart Engines V3 as gateway -> host -> validator, with validators performing rule evaluation and threshold signing. Hedera and XRPL are described as live; other adapters as coming next or postponed.
- Docs state the V3 testnet is not open to developers until the security audit is complete. This is a relevant authorization/availability caveat; do not infer permission to exercise APIs merely because a wildcard is listed. Obtain only the documented public test harness/access allowed by programme rules.
- HSUITE token docs describe XRPL as canonical issuance ledger and assert burn-first migration, with per-transaction, daily and total caps. These are architectural assertions, not demonstrated defects.

### Attack hypotheses considered
1. Cross-chain mint/release ordering around Hedera burn and XRPL mint. No source-level implementation was retrieved, so no bug is asserted.
2. Smart-app rule/signing boundary between gateway, host and validator. No in-scope deployed source or runnable reproduction was obtained.
3. Testnet API authorization and proof verification. No probing or account activity performed; the contest permits only in-scope activity and requires a clear critical impact.

### Reproduction
- No local source build, test, fork or PoC executed.
- No commands/output claimed.
- Next validation: obtain the exact source/build mapping for the in-scope Smart App and testnet API from public repository history or the published audit bundle; map the app/API to a pinned commit; read all contest-specific exclusions and deployment correspondence; only then construct local tests. If the V3 testnet is not open to developers, do not attempt access or infer authorization from the wildcard.

### Impact, alternatives, duplicate check, confidence
- Impact demonstrated: none.
- Competing explanation: public GitHub examples and docs may be illustrative or legacy V1/V3 documentation, not the contest's deployed implementation.
- No known-issue/audit bundle was obtained; HackenProof page states last audit November 2026.
- Confidence in programme scope facts: high.
- Confidence in any vulnerability: none / not established.
- No submission, programme contact, payment or live testing.

## Fresh platform intelligence checked this run
- HSuite Web DualDefense: active 2026-12-09 to 2026-12-30; scope and restrictions rechecked.
- RedStone Settle: active; exact scope includes SnapMidas, SnapOpenEden, shared base contracts, settle webapp and API. Out-of-scope includes imported contracts, price feed/oracle/issuer NAV, privileged-role misconduct, owner correction functions, sellReceived (no mainnet filler), known audit issues, and reporter-donation-only effects. Mainnet-fork PoC required at a stated block.
- Beldex contest: active through 2026-12-30; exact pinned commit 51bdf70; KYC, PoC, $5 fee; contest page currently shows 565 submissions and $0 paid.
- BNB Hooke: Chapel testnet activation 2026-12-21 06:30 UTC; BSC-Geth v1.8.3 and Reth-BSC v1.0.1; mainnet activation not scheduled. MEV Builder Key Registry change takes effect on upgrade independently of hardfork; nodes with MEV enabled must configure admission mode or fail to start.
- YesWeHack Hacktivity: new public entries dated 2026-12-18 include Open Redirect, XXE and Improper Authentication categories.
- Intigriti scope-change tracker: Uphold and Axel Springer listings changed/removed 2026-12-18; do not assume old scope.
- Urban Company HackerOne: policy published 2026-12-07, effective 2026-12-08; public assets include www.urbancompany.com, www.urbanclap.com, partner.urbancompany.com and apps; employee/customer/partner personal accounts are out of scope; policy says authenticate then log out immediately without using functionality. No testing performed.
- Platform families refreshed: HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Sherlock, Code4rena, Hats Finance and BNB Chain. Immunefi excluded.

## Execution summary
- Web searches performed: current programme/scope and platform changes.
- Connected GitHub app used: repository search and branch/file operations.
- HSuite source files fetched: 0 (public org repositories identified, but no deployment mapping).
- Local builds/tests: 0.
- Exploit PoCs executed: 0.
- Live production/testnet interactions: 0.
- Reports submitted: 0.
- Fees paid: $0.
