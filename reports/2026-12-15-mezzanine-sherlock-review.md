# Mezzanine / Sherlock — iteration 6 evidence ledger
Date: 2026-12-15
Status: no reportable vulnerability established

## Programme and authorization
- Programme: Mezzanine, Sherlock bug bounty (public listing says Live / accepting reports; launched 2026-12-14).
- Public scope listing: https://bugbounty.fyi/programs/mezzanine
- In-scope source assets listed: https://github.com/mezzanine-finance/smart-contracts and https://github.com/woof-software/mezzanine-sc
- This iteration reviewed only the first repository. The second asset has not been reviewed.
- Public listing advertises a $250,000 Critical maximum and a 250 USDC submission deposit; the listing states Critical/High/Medium accepted, but its reward table only specifies Critical. Recheck the live Sherlock programme page and its full rules before any eventual submission. No deposit was paid and no report was submitted.
- No Immunefi programmes were considered.

## Exact source snapshot
- Repository: https://github.com/mezzanine-finance/smart-contracts
- Default-branch tree commit: 6d557663c1f3a226646d56fa9c4b7eefafbadb81
- README describes the core USDC -> MZUSD issuance flow, ERC4626 tranche flows, epoch yield/loss, and umbrella withdrawals.
- Latest listed source commits included 2026-11-05 Hastra deployment/handoff and CRE epoch timing changes.

## Areas traced
1. `contracts/Tranche.sol`
   - `requestWithdrawal` lines 181-212: user share balance checked; umbrella request snapshots a weighted average share price, records per-user/per-epoch shares, then transfers shares into the tranche.
   - `claim` lines 222-253: uses per-user recorded shares and finalized epoch totals; clears claim state before transferring assets; recipient is always the supplied `user`, not `msg.sender`.
   - `finalizeEpoch` lines 260-285: only restricted finalizer; requires epoch passed and nonzero queued shares; computes assets from virtual NAV, records finalized totals, reserves assets and burns escrowed shares.
   - `notifyYield` lines 293-314: only vault; rejects overriding an active stream.
2. `contracts/LossManager.sol`
   - `applyLoss` lines 88-108: only configured NAV oracle, nonzero loss, optional per-tx cap, total-supply bound, advances epoch, burns through configured tranche order.
   - `_applyLossAcrossOrder` lines 139-180 and `_applyLossToPair` lines 188-211: sequential/pair allocation, paused-side treatment, records uncovered remainder.
   - `_splitPair` lines 225-231: proportional integer split with a documented invariant that caller ensures loss <= pair TVL.
3. `contracts/automation/UmbrellaEpochFinalizer.sol`
   - `performUpkeep` advances cursor then finalizes only if queued shares exist. Function is restricted; revert semantics roll back cursor increment. Constructor comments explicitly warn that initial cursor selection can skip older epochs if configured incorrectly.
4. `contracts/IssuanceVault.sol`
   - `withdraw` only MZUSD; yield distribution only NAV oracle; one-time manager wiring validates cross-references.

## Hypotheses and competing explanations
### A. Third-party claim grief / redirection
- Hypothesis: public `claim(user, epochId)` could permit caller to redirect another user's withdrawal.
- Rejected by source: transfer destination is `user`, and claim state is keyed to that same address. A third party can pay gas to trigger a claim but cannot choose a different recipient.
- Confidence: high rejection.

### B. Finalizer cursor skip / replay
- Hypothesis: cursor increment before validation could skip epochs or be manipulated by caller-supplied performData.
- Rejected for unprivileged attacker: `performUpkeep` is `restricted`; performData is explicitly ignored; state increment reverts atomically on failing conditions. A bad initial cursor is deployment/operator configuration, not an unprivileged exploit.
- Confidence: high rejection for public attacker path.

### C. Pair-loss rounding / overflow
- Hypothesis: `lossForPair * tvl0` can overflow or rounding can over-burn one side.
- Source comment states the precondition `lossForPair <= pairTVL` and derives `burn1 <= tvl1`; checked Solidity arithmetic reverts on overflow rather than wrapping. No reachable attacker-controlled way to violate this invariant was established.
- No arithmetic fuzz or runtime test was executed.
- Confidence: static lead rejected pending proof of reachable bounds violation.

### D. Repeated withdrawal snapshot arithmetic
- Hypothesis: weighted average multiplication might overflow or let user bias snapshot.
- The function uses a weighted average over shares already owned by the caller and new shares being escrowed. No practical supply-bound exploit or value extraction was established.
- No runtime test was executed.

## Existing test coverage / duplicate review
- Repository contains dedicated `test/TrancheClaimSolvency.ts`, `test/TrancheFinalizationSolvency.ts`, and `test/TrancheUnstakeSlashing.ts`.
- Claim solvency tests explicitly cover a later user's withdrawal request after an earlier epoch was finalized, and multiple claims from the same finalized epoch.
- Finalization tests cover deposits before finalization and finalization timing relative to streamed yield.
- Unstake slashing tests cover weighted snapshot price for repeated requests.
- Public GitHub issue search for security/vulnerability/audit in this repository returned no issues. Recent PR search surfaced dependency automation; no security PR was identified in the returned set.
- No audit report was conclusively located in this iteration; absence of a search result is not evidence no audit exists.

## Reproduction
- No PoC was authored or executed.
- No command was run; the repository README says its Hardhat tests require a fork and environment configuration. Running tests without the required fork would not be a valid reproduction.
- No live contract, public testnet, or user account was touched.

## Impact / disposition
- No unauthorized withdrawal, accounting inflation, loss bypass, or access-control bypass was demonstrated.
- No finding qualifies for submission.
- Do not submit any of the hypotheses above.

## Next validation
1. Recheck the live Sherlock programme page and exact rules (especially severity eligibility, local-fork requirement, deposit and AI/report policy) before further work.
2. Review the second in-scope repository `woof-software/mezzanine-sc` separately.
3. Obtain the repository's documented local test setup and run focused Foundry/Hardhat tests with deterministic mocks rather than an unconfigured fork.
4. Focus on externally reachable invariants across tranche loss application, NAV snapshot/epoch transitions and MZUSD redemption; require an attacker-controlled path and measurable third-party loss before retaining a lead.
