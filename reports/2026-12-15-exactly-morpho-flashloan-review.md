# Bug-bounty research iteration — 2026-12-15
## Target: Exactly Protocol (Cantina)

### Authorization and scope
- Programme: Exactly Bug Bounty on Cantina; public snapshots list submissions open.
- Official entry: https://cantina.xyz/bounties/276fd65d. Verify the live login-gated outline before any submission.
- Public scope snapshot: 54 contract assets across Base and Optimism; the directory snapshot marks 54 bounty-eligible. The official outline is authoritative.
- Public policy snapshot: runnable code PoC required for High/Critical; known issues excluded; report discussion only on Cantina; KYC required for payout; $50 fee per report. Verify current terms directly before filing.
- Immunefi excluded.

### Source and change review
Repository: https://github.com/exactly/protocol (main).
- PR #815 non-collateral markets: https://github.com/exactly/protocol/pull/815
- PR #817 Morpho flash-loan adapter: https://github.com/exactly/protocol/pull/817
- PR #803 max-supply double-count fix: https://github.com/exactly/protocol/pull/803
- PR #830 wARS feed update: https://github.com/exactly/protocol/pull/830

### Lead A — Morpho flash-loan adapter callback / balance subsidy
Status: rejected as reportable; static hypothesis only.
Relevant source: contracts/periphery/FlashLoanAdapter.sol (PR #817) and contracts/periphery/DebtRoller.sol.
Observed flow: flashLoan requests one token/amount from immutable Morpho; onMorphoFlashLoan authenticates Morpho, decodes recipient/token/data, transfers borrowed assets to recipient, calls the recipient callback, then approves Morpho for the borrowed amount. DebtRoller authenticates the adapter and a stored call hash, performs the roll, then transfers maxRepayAssets plus fees back to the adapter.
Rejected hypothesis: a custom recipient might return less than principal and rely on pre-existing adapter token balances to subsidize Morpho repayment, retaining the shortfall.
Why rejected: no evidence the adapter holds protocol-owned balances during normal operation; scenario depends on unsolicited/stranded balances whose ownership and material value are unestablished; the public test suite includes callback-authentication, over-available, non-recipient-caller and repayment assertions. No runtime PoC executed. No exploit or fund loss claimed.

### Lead B — non-collateral market accounting
Status: no vulnerability established.
PR #815 adds Auditor.setNonCollateral and changes liquidity, liquidation, shortfall and withdrawal handling. The diff adds regression tests covering liquidity simulation, liquidation exclusion, shortfall, bad debt and admin-only configuration. No bypass demonstrated from reviewed diff; runtime tests not run.

### Lead C — max supply accounting
Status: known issue already fixed; excluded. PR #803 explicitly fixes a double-count in max-supply check.

### Lead D — inverse oracle feed
Status: no vulnerability established. PR #821 / #817 tests cover rounding-up, negative/zero values, round-data parity and high decimal bounds. PR #830 switches wARS on Base to a direct ARS/USD feed; deployment is timelock-controlled and PR describes fork validation. No independent exploitable price path established.

### Execution record
- GitHub PR search executed for merged PRs in exactly/protocol.
- PR diffs fetched for #815, #817, #803 and #830.
- Current contracts/periphery/DebtRoller.sol fetched and inspected.
- Exact actions: GitHub connector PR search, get PR diff, fetch file.
- Local Foundry/Hardhat commands: NOT run.
- Local fork/PoC: NOT created or executed.
- Live chain interaction: none.
- Report submission/contact/payment: none.

### Platform discovery snapshot
- HackerOne: Omise and CoinMate scope changes; confirm exact asset scope in HackerOne before testing.
- Intigriti: Sqills newly listed; verify wildcard rules.
- Cantina: Exactly and Plasma One among recent programmes.
- Bugcrowd, YesWeHack, HackenProof, Sherlock and Code4rena: public change feeds reviewed for rotation.
- BNB Chain: current policy excludes known issues, DoS, and AI-generated reports; not used as submission target this round.
- Immunefi excluded.

### Outcome
No confirmed vulnerability, no reproduced exploit, no local tests executed, no report submitted. This file records public-source analysis and rejected hypotheses only; it is not a vulnerability disclosure.