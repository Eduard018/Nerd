# Bug bounty iteration — 2026-12-19 01:31 UTC

## Outcome

No vulnerability met the reportability gates. Nothing was submitted. No programme was contacted, no fee was paid, and no production system was tested.

This ledger records two source-level reviews and the validation blockers. It is research evidence, not a vulnerability report.

---

## Lead A — NEAR Intents SDK: rejected BCH address-validation hypothesis

- Programme: NEAR Intents: SDK (HackenProof), currently active.
- Scope: `https://github.com/defuse-protocol/sdk-monorepo` (SDK, Critical).
- Policy: https://hackenproof.com/programs/near-intents-sdk
- Reward range: $100–$20,000; PoC required; $5 submission fee; 100 reputation points; KYC; report within 24h of discovery; platform-only reporting; no public disclosure.
- Source commit: `983d2ac35f67d2def9e3740f75add05e0c5d00d9` (main, 2026-12-17T08:41:30Z; verified commit).
- Files inspected:
  - `packages/intents-sdk/src/lib/validateAddress.ts`
  - `packages/intents-sdk/src/lib/validateAddress.spec.ts`
  - `packages/intents-sdk/src/bridges/poa-bridge/poa-bridge.ts`
  - `packages/intents-sdk/src/bridges/omni-bridge/omni-bridge.ts`
  - `packages/intents-sdk/src/bridges/omni-bridge/omni-withdraw-params.ts`
  - `packages/intents-sdk/src/bridges/direct-bridge/direct-bridge.ts`
  - `packages/intents-sdk/src/sdk.ts`
  - `packages/intents-sdk/src/lib/estimate-fee.ts`
  - `packages/intents-sdk/src/lib/zcash-unified-address.ts`
- Hypothesis: `validateBchAddress()` accepts legacy Base58 strings using a prefix/character/length regex without verifying Base58Check checksum.
- Call path: bridge `validateWithdrawal()` → `validateAddress()` → bridge-specific withdrawal intent creation.
- Why rejected: validation is a client-side format precheck; no attacker-controlled victim withdrawal, protocol-side address confusion, unauthorized transfer, or meaningful loss was demonstrated. An invalid destination supplied by the withdrawing user is not, by itself, a reportable security impact.
- Tests: source tests were inspected but not executed.
- Confidence: high that the observed regex omission exists; low/no evidence of exploitable security impact.
- Next step: only revisit if a distinct bridge path can be shown to transform a victim-approved destination or bypass a protocol-side invariant.

### NEAR SDK additional checks

- `IntentsSDK.createWithdrawalIntents()` subtracts `feeEstimation.amount` for fee-inclusive withdrawals.
- Omni fee estimation includes quoted native fee/storage deposit plus UTXO gas/protocol fees; `deriveOmniWithdrawIntentParams()` adds the UTXO fees back to the bridge withdrawal amount. The accounting path is internally consistent on the inspected source.
- The historical issue https://github.com/defuse-protocol/sdk-monorepo/issues/163 described a negative native fee from storage-deposit state changes. It is closed (2025-11-03); current code passes the already-estimated storage deposit into intent derivation rather than independently re-fetching it. Treat as known/fixed, not a new finding.
- Nonce invalidation docs explicitly say invalidation is in-memory at the relayer as of 2025-11-15. This is disclosed design behavior; no bypass of relayer/contract authorization was reproduced.
- Current SDK commit is the latest main commit observed in GitHub API during this run.

## Lead B — RedStone Settle SNAP: source review, no qualifying bug

- Programme: RedStone Settle Smart Contracts, API, Webapp (HackenProof), currently active.
- Policy: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp
- Scope commit: `f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24`.
- In-scope source:
  - `packages/redstone-oev/snap/SnapMidas.sol`
  - `packages/redstone-oev/snap/SnapOpenEden.sol`
  - `packages/redstone-oev/snap/RedeemingSnap.sol`
  - `packages/redstone-oev/snap/SettleNativeAtomicProvider.sol`
  - `packages/redstone-oev/snap/SettleNativeAtomicProviderStorageV1.sol`
- Policy requires a runnable PoC on a mainnet fork at a stated block against deployed addresses. It permits simulation of normal privileged-role actions only; owner correction functions `bookRedemption`, `reduceExposure`, `writeOff`, `lowerQueued`, `withdrawERC20`, `removeAsset`, and `setDepegCheckDisabled` do not count. No testing on mainnet. Reports only through HackenProof; report within 24h; no external contact; PoC required.
- Source review:
  - `RedeemingSnap.sell()` checks sanctions for caller and tx.origin, transfers the supported RWA token, checks actual balance delta, then invokes `_sell()`.
  - `_sell()` checks accounted balance, quote/minOut, exposure cap, updates accounting, then withdraws stable from vault to caller under transient reentrancy guard.
  - `_exchangeRate()` enforces feed freshness and configured maxPrice before applying configured discount.
  - `SnapMidas` redemption requests are tracked by request ID and filed amount; only redeemer can book/cancel-account.
  - `SnapOpenEden` tracks queued shares, balances, and exposure; booking accounts for returned/redeemed amounts.
- Known issues file inspected: `packages/redstone-oev/audits/SNAP_KNOWN_ISSUES.md` (main).
  - REDS-1 sanctions check only checks seller, not prior token owner — known/accepted.
  - REDS-2 token decimal changes can loosen maxPrice — known/accepted.
  - REDS-3 `sellReceived` omits sanctions check; no filler enabled on mainnet — known and explicitly out of scope.
  - REDS-4 booking deposits all stable held — known/accepted.
  - REDS-5 another OpenEden request naming SNAP as receiver can delay booking — known/accepted; no loss.
  - REDS-6 two SNAPs count same Morpho liquidity — known/accepted; withdrawal reverts if insufficient.
  - REDS-7 maxPrice rounds down to stable base unit — known/accepted.
- Rejected hypotheses: sanctions bypass via forwarding/relayer, `sellReceived` filler issue, decimal-change price cap, booking accounting/delay, liquidity double count, maxPrice rounding. Each is either explicitly known/out of scope or lacks a qualifying loss path under programme rules.
- No local fork/PoC executed.
- Confidence: moderate on source-level review; insufficient for exploitability conclusion.
- Next step: obtain a reproducible local Foundry environment and mainnet-fork RPC locally, then test only a new hypothesis against pinned deployed addresses and policy constraints.

## Execution limitations

- Attempted `git clone --depth 1 https://github.com/defuse-protocol/sdk-monorepo.git`; failed:
  `fatal: unable to access 'https://github.com/defuse-protocol/sdk-monorepo.git/': Could not resolve host: github.com`
- Container toolchain check: Node and npm present; `forge`, `anvil`, `solc`, and `pnpm` absent.
- No source test suite or fork test was executed in this iteration.
- GitHub connector was used to inspect the authoritative public source and policy pages. No external service was probed.

## Submission decision

No report submitted: there is no demonstrated vulnerability, no runnable PoC, and no evidence package meeting the programme requirements. Do not submit the BCH validation observation or the listed known issues.
