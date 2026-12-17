# Bug bounty research ledger — RedStone Settle — 2026-12-17

## Status
Static source review completed. No vulnerability confirmed. No exploit test, build, fork, production interaction, report, or programme contact performed.

## Programme and exact scope
- Programme: RedStone Settle Smart Contracts, API, Webapp (HackenProof)
- Programme URL: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp/
- Active at time checked: yes (17 Dec 2026 search).
- In-scope source targets:
  - `packages/redstone-oev/snap/SnapMidas.sol`
  - `packages/redstone-oev/snap/SnapOpenEden.sol`
  - Shared code: `RedeemingSnap.sol`, `SettleNativeAtomicProvider.sol`, `SettleNativeAtomicProviderStorageV1.sol`
- Scope pins repository revision: `f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24`.
- Repository: https://github.com/redstone-finance/redstone-public-contracts
- Rules: PoC must run on a mainnet fork at a stated block against deployed addresses. Do not test/exploit on mainnet. Only simulate privileged operations that are normal good-faith operations at realistic values. Owner correction functions `bookRedemption`, `reduceExposure`, `writeOff`, `lowerQueued`, `withdrawERC20`, `removeAsset`, and `setDepegCheckDisabled` cannot be used to establish a valid finding. Known audit issues in the listed audit directory are excluded.

## Revision and source evidence
- Commit: `f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24`
- Commit message: `snap: fixes after the NM-1163 audit (#33)`
- Commit date: 2026-11-17 16:45:40 UTC
- Commit is verified by GitHub.
- `SnapMidas.sol` blob: `681829dd1b0296e6cd10172f583c28ba9a61f7d7`
- `SnapOpenEden.sol` blob: `585fa647f0f0b48a0edd72165e1b984f98b47bdf`
- `RedeemingSnap.sol` blob: `1cf6f96d7f7227ae65cef7d428b732e767e215ef`
- `SettleNativeAtomicProvider.sol` blob: `98c43b3767e7fda02dc02f8e7f87b99a3a0b592d`
- `SettleNativeAtomicProviderStorageV1.sol` blob: `5f63cd2cc1334c1bdee98d9161fdf1d5a3369329`

## Paths examined and hypotheses
### 1. Midas redemption accounting
- `redeemAtMidas`: checks configured redemption vault, positive amount, amount <= accounted, approves and requests redemption, verifies request sender and output token, records filed amount, reduces accounted.
- `bookMidasRedemption`: requires processed request, deletes filed amount, lowers exposure.
- `accountReturned`: requires canceled request, amount <= filed, and contract RWA balance >= accounted + amount; decreases filed and increases accounted.
- `writeOff`: owner-only correction, requires request not processed; excluded by programme rules.
- Hypothesis considered: could an old unaccounted surplus satisfy `accountReturned` without fresh tokens? The aggregate balance check prevents total accounted value from exceeding the actual balance; no demonstrated unauthorized value creation or attacker-controlled call path. Also `accountReturned` is redeemer/owner restricted.
- Decision: rejected as a reportable lead on current evidence.

### 2. OpenEden queued redemption accounting
- `redeemAtOpenEden`: onlyRedeemer, requires positive amount and nonzero minimum, checks amount <= accounted, calls the RWA vault, verifies the withdrawal queue increased exactly by amount, then increases queued and decreases accounted.
- `bookOpenEdenRedemption`: calculates pending withdrawal amount, compares RWA balance against accounted balance, allocates returned tokens to queued amount, calculates redeemed amount, updates queued/accounted/exposure, and deposits held stable.
- Hypothesis considered: unsolicited/direct token balances can influence the `unaccounted` calculation. Programme excludes effects caused only by tokens the reporter sent to a contract. No independent attacker-controlled source of surplus or loss was established.
- `lowerQueued` is owner-only correction and explicitly excluded by the programme.
- Decision: no qualifying lead.

### 3. Shared sale and vault accounting
- `sell` checks sanctions, listed asset, transfers RWA from seller, verifies received balance delta, then calls `_sell`.
- `_sell` checks actual RWA balance against accounted + amount, quotes from feed, checks minOut and maxExposure, increments exposure/accounted, and withdraws stable from the vault to seller.
- `sellReceived` is restricted to configured fillers.
- Oracle freshness, positivity, decimal bounds, max price, exposure, stable depeg and vault liquidity checks were reviewed at source level.
- No concrete attacker-controlled violation established.

## Exact reproduction
Not applicable. No PoC was written or run. No command output is claimed.

## Known-issue / duplicate assessment
- The scoped commit itself is explicitly titled as fixes after audit NM-1163.
- The programme excludes issues listed in `packages/redstone-oev/audits` at submission time.
- The recursive tree for the scoped commit did not include that audit directory, so a complete audit-issue comparison could not be made from this revision alone.
- This is a material eligibility gap, not evidence of a vulnerability.

## Deployment and impact gaps
- No mainnet-fork PoC run.
- No deployed proxy/implementation addresses or block were independently resolved in this pass.
- No bytecode-to-source verification performed.
- No realistic loss amount established.
- No tests/build executed.

## Next validation
1. Obtain the current audit issue list, including NM-1163, and compare all findings before further hypothesis work.
2. Resolve the official deployed SNAP proxy and implementation addresses and pin a fork block.
3. Verify source/bytecode correspondence.
4. Build fork tests only for a concrete novel invariant violation; do not use owner correction functions to manufacture impact.

## Programme policy references
- https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp/
- https://github.com/redstone-finance/redstone-public-contracts/tree/main/packages/redstone-oev/audits

## Run outcome
- Qualifying vulnerabilities: 0
- Source files retrieved: 5
- Source paths traced: 3
- Exploit tests executed: 0
- Fork tests executed: 0
- Production interactions: 0
- Reports submitted: 0


## Follow-up known-issues comparison (17 Dec 2026)
Fetched current `main` version of `packages/redstone-oev/audits/SNAP_KNOWN_ISSUES.md` (blob `ff7b7cf114f2a7fa84ac38153b5f4b3aa89251df`). It lists seven accepted behaviors:
- REDS-1: caller-only sanctions screening; documented token issuer/KYC assumptions.
- REDS-2: live decimals change can loosen maxPrice; requires issuer changing decimals.
- REDS-3: `sellReceived` does not screen filler; no filler is enabled on mainnet and owner can disable.
- REDS-4: booking deposits all held stable; funds all reach vault and exposure is reduced per request.
- REDS-5: another KYC'd holder can name SNAP as OpenEden receiver and temporarily delay booking; funds return to the holder or SNAP depending on completion/cancellation, no loss.
- REDS-6: two SNAPs can double-count Morpho liquidity for `maxAmountIn`; actual withdrawal reverts and seller keeps tokens.
- REDS-7: maxPrice rounding tolerance below one stable base unit; cap is a sanity limit, sale price still follows feed less discount.
All seven were excluded from new-finding consideration. REDS-5 overlaps the earlier queued-redemption hypothesis and is now explicitly rejected as known. REDS-6 explains why the liquidity-cap hypothesis is not a fund-loss path.
