# Bug bounty research ledger — RedStone Settle
Date: 2026-12-15
Status: no qualifying finding; static review only; no PoC/test executed.

## Programme and authorization
- Programme: RedStone Settle Smart Contracts, API, Webapp (HackenProof), listed active during this review.
- Official programme: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp
- Policy/technical pointer: https://docs.redstone.finance/docs/technical-reference/security/bug-bounty/
- Exact in-scope contract targets at the time of review:
  - https://github.com/redstone-finance/redstone-public-contracts/blob/f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24/packages/redstone-oev/snap/SnapMidas.sol
  - https://github.com/redstone-finance/redstone-public-contracts/blob/f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24/packages/redstone-oev/snap/SnapOpenEden.sol
  - Shared base: RedeemingSnap.sol, SettleNativeAtomicProvider.sol, SettleNativeAtomicProviderStorageV1.sol
- Program requires PoC; the published programme page states $5 submission fee and 100 reputation points. No report was submitted and no fee paid.
- Research confined to public source and public programme metadata. No deployed contract was called or tested.

## Source version and files
Pinned source commit: f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24
Repository: https://github.com/redstone-finance/redstone-public-contracts
Files inspected:
- packages/redstone-oev/snap/SnapMidas.sol
- packages/redstone-oev/snap/SnapOpenEden.sol
- packages/redstone-oev/snap/RedeemingSnap.sol
- packages/redstone-oev/snap/SettleNativeAtomicProvider.sol
- packages/redstone-oev/snap/SettleNativeAtomicProviderStorageV1.sol

## Review path
- Public sell(): RedeemingSnap.sell checks sanctions for msg.sender (and tx.origin when caller is a contract), checks configured asset, measures balance before/after safeTransferFrom, then calls _sell.
- _sell requires received balance >= accounted + amountIn; obtains oracle-derived quote; enforces minOut, nonzero output and maxExposure; increments exposure and accounted before vault.withdraw. Reverts atomically if vault withdrawal fails.
- sellReceived(): restricted to configured fillers.
- Price reads require positive answer, non-future updatedAt, maxAge freshness; feed and token decimals are bounded to <=18.
- Owner-only paths include asset configuration, withdrawals, upgrade authorization and exposure management.
- Midas redemption calls require onlyRedeemer; request is checked against returned request sender/tokenOut and duplicate filing; processed/canceled status gates booking/return accounting.
- OpenEden redemption is constrained by accounted balance, minimum redeem and observed queued balance; booking reconciles queue, pending shares and unaccounted RWA balance.

## Candidate ledger

### Candidate A — OpenEden unaccounted balance / queued reconciliation
Status: rejected hypothesis; static only.
Code: SnapOpenEden.redeemAtOpenEden(), bookOpenEdenRedemption().
Hypothesis: unaccounted RWA balance is treated as returned amount up to queued amount, which could misattribute unrelated token transfers to a withdrawal return.
Competing explanation: the tokens are actually held by SNAP and therefore remain real RWA assets; the accounting moves them into accounted inventory while lowering queued redemption liability. No extraction or excess stable payout path established. Direct donations are not attacker-controlled value creation.
Attacker prerequisites: ability to transfer the accepted RWA to SNAP; no privileged role needed for donation itself.
Impact: none demonstrated. No theft, bypass or unauthorized payout path identified.
PoC: none; no command executed.
Confidence: low / rejected. Revisit only if an end-to-end balance-sheet invariant failure is shown.

### Candidate B — Midas return accounting
Status: no issue found.
Code: SnapMidas.accountReturned(), bookMidasRedemption(), writeOff().
Return accounting requires a filed request, canceled status, positive amount <= filed amount and a token balance >= accounted + amount. Booking requires processed status. writeOff is owner-only and rejects processed requests.
Competing explanation: redeemer and owner are trusted/privileged roles; no unprivileged path found.
Impact: none demonstrated.

### Candidate C — withdrawal and administrative accounting
Status: excluded / privileged.
Code: SettleNativeAtomicProvider.withdrawERC20(), reduceExposure(), bookRedemption(), _authorizeUpgrade().
These functions are owner-only. Programme asks for paths assuming privileged roles act in good faith. No unauthorized caller path found.

### Candidate D — maxPrice rounding
Status: known issue; do not report.
Evidence: merged PR #37 (2026-12-01) and known-issues PR #35 document REDS-7 and explain why it is accepted.
- https://github.com/redstone-finance/redstone-public-contracts/pull/37
- https://github.com/redstone-finance/redstone-public-contracts/pull/35

### Candidate E — other SNAP known issues
Status: explicitly known; do not report.
PR #35 documents REDS-1 through REDS-6 (sanctions screening semantics, live token decimals, filler sanctions assumptions, aggregate stable booking event, OpenEden receiver-queue accounting, shared Morpho liquidity accounting).
PR #36 adds that findings marked Acknowledged or Mitigated in audit reports are known too.
- https://github.com/redstone-finance/redstone-public-contracts/pull/35
- https://github.com/redstone-finance/redstone-public-contracts/pull/36

## Repository history / duplicate review
Inspected all 37 public PRs in the repository at the pinned source revision. Relevant SNAP history includes:
- #33 fixes after NM-1163 audit (2026-11-17)
- #34 adds Nethermind audit reports NM-1102 and NM-1163 (2026-11-24)
- #35 SNAP known issues (2026-11-27)
- #36 clarifies Acknowledged and Mitigated audit findings are known (2026-11-27)
- #37 maxPrice rounding known issue (2026-12-01)
The source tree at the pinned revision contains no SNAP-specific unit-test files; the visible tree showed the SNAP production sources but no dedicated test directory.

## Execution record
- Static GitHub source reads and repository history review only.
- No local fork, compiler, Foundry/Hardhat test, fuzzing or PoC executed in this iteration.
- No live network calls, production testing, user data access, funds movement, programme contact or submission.

## Conclusion and next step
No confirmed vulnerability and no submission-ready PoC. Do not submit any candidate above.
Next useful work: obtain the exact project build configuration and create a local fork test harness with synthetic ERC20, IERC4626 vault, price-feed and redemption mocks. Assert balance-sheet invariants across adversarial sequences of sell, redeem, cancel, return, book, and direct token donation. A reportable lead requires demonstrating an unprivileged, realistic path to unauthorized stable payout, token theft, or a qualifying safeguard bypass, excluding the known issues above.
