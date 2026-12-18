# Multi-platform bug bounty evidence ledger — 2026-12-18 18:38 UTC

## Lead: RedStone Settle SNAP redemption accounting

**Status:** Static review only; no vulnerability established. Not submission-ready.

### Programme and authorization
- Programme: RedStone Settle Smart Contracts, API, Webapp (HackenProof).
- Status checked: active on 2026-12-18.
- Scope: `redstone-finance/redstone-public-contracts`, commit `f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24`.
- Exact in-scope contracts: `packages/redstone-oev/snap/SnapMidas.sol`, `SnapOpenEden.sol`, shared `RedeemingSnap.sol`, `SettleNativeAtomicProvider.sol`, `SettleNativeAtomicProviderStorageV1.sol`.
- Policy: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp
- The programme requires a mainnet-fork PoC at a stated block against deployed addresses. No testing on mainnet. Only normal privileged-role/issuer/feed operations at realistic values may be simulated. Owner correction functions do not count as attack steps. No automated heavy scanners. Findings must be reported privately through HackenProof within 24 hours. AI-generated reports without runnable PoC are rejected.
- Explicit exclusions include imported contracts, oracle/issuer NAV data, Midas/OpenEden/Morpho/USDC/Safe/sanctions-list contracts, malicious privileged roles, owner correction functions, reporter-donation-only effects, and known issues in the repository audit directory.

### Source and files retrieved
- Repository metadata: public repository; connected GitHub account has read-only access.
- Pinned commit: `f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24`.
- `SnapMidas.sol` blob: `681829dd1b0296e6cd10172f583c28ba9a61f7d7`.
- `SnapOpenEden.sol` blob: `585fa647f0f0b48a0edd72165e1b984f98b47bdf`.
- `RedeemingSnap.sol` blob: `1cf6f96d7f7227ae65cef7d428b732e767e215ef`.
- `SettleNativeAtomicProvider.sol` blob: `98c43b3767e7fda02dc02f8e7f87b99a3a0b592d`.
- `SettleNativeAtomicProviderStorageV1.sol` blob: `5f63cd2cc1334c1bdee98d9161fdf1d5a3369329`.

### Paths traced
1. User sale: `RedeemingSnap.sell()` -> sanctions checks -> token transfer-in and balance delta -> `SettleNativeAtomicProvider._sell()` -> quote -> max exposure -> accounted balance -> ERC-4626 vault withdrawal.
2. OpenEden redemption: `redeemAtOpenEden()` -> accounted amount decrement and queued amount increment; `bookOpenEdenRedemption()` compares current pending shares and unaccounted RWA balance, then restores returned amount to accounted or lowers exposure for processed amount.
3. Midas redemption: `redeemAtMidas()` -> request recorded and accounted amount decremented; `bookMidasRedemption()` requires processed status and lowers exposure; `accountReturned()` requires canceled status and a sufficient returned RWA balance before restoring accounting.

### Hypotheses examined / disposition
- OpenEden's use of `balanceOf(this) - accounted[rwa]` as a returned-asset signal can include unsolicited transfers. However, programme rules explicitly exclude effects caused only by tokens sent by the reporter. The transfer benefits the contract and did not demonstrate attacker extraction. Rejected.
- OpenEden's `returned + redeemed` bookkeeping was traced: queued amount is reduced by returned balance and by the amount no longer pending at the issuer. No exploitable mismatch was established from static analysis.
- Midas booking lowers exposure only after issuer request status is processed; issuer contracts are explicitly excluded and must behave normally. No independent path to steal SNAP assets was established.
- `sellReceived` is excluded because no filler is configured on mainnet.
- Price feed/issuer NAV manipulation and non-standard token assumptions are explicitly excluded.

### Reproduction
- No local build, fork, or test was executed.
- No command/output is claimed.
- Next required step: obtain deployed proxy addresses and a fixed Ethereum mainnet block from public deployment records; set up a local mainnet fork; implement focused tests for OpenEden partial-return/partial-processing accounting and Midas cancel/process state transitions using faithful issuer mocks only for deterministic local unit tests. For bounty-grade PoC, use actual deployed in-scope SNAP proxies on a fork and simulate only permitted normal issuer/redeemer operations.

### Impact and confidence
- Impact demonstrated: none.
- Confidence in static path tracing: moderate.
- Confidence in vulnerability: low / not established.
- Known-issue check: programme excludes all findings listed in `packages/redstone-oev/audits`; those audit files still need retrieval and comparison before any future candidate can be promoted.
- No submission, disclosure, programme contact, transaction on live services, or payment occurred.

## Other programme intelligence checked this run
- RedStone Settle remains active; advertised range $50–$50,000; $5 submission fee; 100 reputation points; runnable PoC required.
- Beldex privacy-token contest remains listed through 2026-12-30; $5 fee, KYC and private-testnet-only rule; no test run this iteration.
- BNB Hooke testnet activation remains scheduled for 2026-12-21 06:30 UTC; mainnet activation unscheduled.
- YesWeHack Hacktivity displayed new entries dated 2026-12-18.
- HackerOne December changelog confirms public campaign launch freeze through 2027-01-11.
- Other platform families refreshed: Intigriti, Bugcrowd, Cantina, Sherlock, Code4rena, Hats Finance, HackenProof, BNB Chain. Immunefi excluded.

## Execution summary
- GitHub source files fetched: 5.
- Local builds/tests: 0.
- Exploit PoCs executed: 0.
- Live production interactions: 0.
- Reports submitted: 0.
- Fees paid: $0.
