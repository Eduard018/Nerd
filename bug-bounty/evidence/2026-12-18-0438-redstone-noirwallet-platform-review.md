# Multi-platform bug bounty evidence ledger — 2026-12-18 04:38 UTC

## Run outcome
- Confirmed reportable vulnerabilities: **0**
- New strongest candidate reviewed: RedStone Settle (HackenProof)
- Secondary candidate source-triaged: NoirWallet (HackenProof)
- New PoC/build/test executions: **0**
- Production interactions, reports, fees: **0**
- No Immunefi programme considered.

## Lead A — RedStone Settle SNAP contracts

### Programme and authorization
- Programme: RedStone Settle Smart Contracts, API, Webapp — HackenProof.
- Live status checked 2026-12-18; programme page says live since 2026-11-27, last updated 2026-12-11.
- Reward range: $50–$50,000; PoC required; $5 submission fee; report within 24 hours; all communications exclusively through HackenProof.
- Policy/scope: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp/
- Exact scoped source revision named by programme: `f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24`.
- In-scope source files: `packages/redstone-oev/snap/SnapMidas.sol`, `SnapOpenEden.sol`, `RedeemingSnap.sol`, `SettleNativeAtomicProvider.sol`, `SettleNativeAtomicProviderStorageV1.sol`.
- In-scope web/API assets: `https://settle.redstone.finance`, `https://api.settle.redstone.finance`.
- Mainnet exploit/testing prohibited. PoCs must run on a mainnet fork at a stated block. Only normal/realistic privileged operations may be simulated; owner correction functions and owner emergency functions do not count as exploit prerequisites. No live mainnet testing, heavy scanners, DoS, third-party dependency attacks, price-feed/oracle/issuer-NAV flaws, malicious privileged roles, or `sellReceived` filler issues (no filler set on mainnet). Known issues listed in the repository at submission time are excluded.

### Source and review
- Repository: https://github.com/redstone-finance/redstone-public-contracts
- Scoped revision: `f06cfcc33bc2b8ff023d31c8e7e6f93aaa046e24`.
- Also reviewed latest public tree revision: `dac46d981a52504762b33b117750f0debe91e831`, including `packages/redstone-oev/audits/SNAP_KNOWN_ISSUES.md`.
- Traced:
  - `RedeemingSnap.sell()` -> `SettleNativeAtomicProvider._sell()` -> `_quote()` -> `_exchangeRate()` -> `_value()` -> feed/decimal reads; vault pays seller.
  - `SnapMidas.redeemAtMidas()` -> issuer redemption request and `accounted` decrement; `bookMidasRedemption()` checks processed status, reduces exposure and deposits held stable; `accountReturned()` restores returned RWA accounting after cancellation.
  - `SnapOpenEden.redeemAtOpenEden()` records queued shares and reduces accounted RWA; `bookOpenEdenRedemption()` reconciles receiver-level queued shares, returned RWA and redeemed exposure.
  - `SnapSolver.fill()` is operator-gated; `onSettle()` is settlement-only, verifies stable token, calls `sellReceived()`, checks actual stable received against owed amount and approves settlement.
- Programme explicitly scopes SNAP Midas and SNAP OpenEden plus the three shared base contracts. STAR and SnapSolver phase 2 are explicitly out of scope.

### Known-issue/duplicate check
The latest public repository contains `packages/redstone-oev/audits/SNAP_KNOWN_ISSUES.md`, explicitly naming seven accepted issues:
1. REDS-1 sanctions screening checks caller/origin, not token previous owner.
2. REDS-2 decimals change can loosen maxPrice.
3. REDS-3 `sellReceived` does not screen filler.
4. REDS-4 redemption booking deposits all stable held, not per-request proceeds.
5. REDS-5 unrelated OpenEden request naming SNAP as receiver delays booking.
6. REDS-6 two SNAPs count shared Morpho vault liquidity independently.
7. REDS-7 maxPrice comparison rounds down to stable base unit.

All seven are expressly accepted and cannot be reported as new. Several are independently excluded by current programme scope (notably sanctions-forwarding and `sellReceived` filler behavior). The known-issues document explains the accepted design/impact rationale for each.

### Competing hypotheses rejected
- `_readPrice()` does not compare Chainlink `answeredInRound` with `roundId`; it checks positive answer, updatedAt not in the future and maxAge. This is not elevated: the programme excludes oracle/feed flaws, and no attacker-controlled route to supply or alter the configured feed was demonstrated. A realistic deployed-feed reproduction and material impact are absent.
- Morpho liquidity arithmetic was inspected at a static level. No attacker-controlled mismatch demonstrated; adapter factory and configuration are owner-controlled and malicious/wrong owner configuration is excluded.
- Solver callback and stable payment flow were traced. The settlement callback is restricted to configured settlement, `fill` is operator-only, and `sellReceived` has no mainnet filler according to programme scope. No public attacker path established.
- Redemption accounting paths align with the published known-issue explanations; no novel loss/freeze scenario demonstrated.

### Preconditions / reproduction / result
- No exploit preconditions established.
- No local fork or PoC executed.
- Exact source-review commands: connected GitHub source fetches for the files and commits above; static inspection only.
- Local tool check: `command -v forge` and `command -v solc` returned no paths; `node`, `npm`, and `git` are present.
- Result: static review only; no reproduced behavior, no affected-state proof, no reportable bug.
- Confidence: high that the seven listed issues are duplicates/known; low that the untested oracle-round observation is a vulnerability.
- Next step: only pursue a distinct unprivileged flaw on the exact scoped revision, with mainnet-fork tests and normal protocol/issuer actions; re-check current known-issues file immediately before any report.

## Lead B — NoirWallet

### Programme and scope
- Programme: NoirWallet — HackenProof; page reported active when searched 2026-12-18; live since 2026-11-13, last updated 2026-11-18.
- Policy: https://hackenproof.com/programs/noirwallet
- Maximum advertised reward: $5,000; PoC required; $5 fee; KYC required.
- In-scope repositories: `NoirWallet/noir-wallet`, `NoirWallet/zcash-wallet-wasm`, `NoirWallet/zcash-wallet-adapter`, and `noir-wallet/packages/sdk`.
- Scope is limited to supported production/Beta releases and published supported SDK/adapter versions; experimental/unpublished versions are excluded. Findings must affect an eligible official build/version. Controlled testing with researcher-owned wallets and local testing are permitted; production-user exploitation is not required.

### Source reviewed
- `NoirWallet/noir-wallet` revision `20977d8ffde171fbe134cbda44ffcec526f50d01`.
- `NoirWallet/zcash-wallet-adapter` revision `785fd3f4eb8e22212a227674e4cc9c666f01a36b`.
- Files: `packages/extension/src/content-script/index.ts`, `packages/extension/src/lib/runtime-message-security.ts`, `packages/extension/src/background/near-dapp-handler.ts`, `packages/extension/src/background/evm-dapp.ts`, `packages/extension/src/background/evm-dapp-origin-runtime.ts`, `packages/extension/src/core/wallet/secure-storage.ts`, provider API docs, and existing NEAR handler tests.

### Source-path review and disposition
- Page -> injected provider -> window message bridge -> content-script parser -> `chrome.runtime.sendMessage` -> background chain handler -> origin-scoped authorization -> approval/signing path.
- Content script checks `event.source === window`, target/type, provider method allowlist, chain/method pairing, bounded params, rate limits, and parses the runtime request.
- `getContentScriptSenderOrigin()` requires the extension sender ID, top-level frame, and agreement among sender URL/document URL/tab URL/origin.
- NEAR transaction handler re-loads authorized account before signing and before broadcasting, checks account identity equality, requires full-access access key, checks chain, uses consecutive nonces, requires explicit approval, and cancels unconfirmed signer commands.
- EVM origin runtime invalidates per-origin handlers on chain changes and cancels in-flight work.
- Secure storage uses PBKDF2-HMAC-SHA256 (100,000 iterations) and AES-256-GCM with fresh 16-byte salt and 12-byte IV; this is not itself evidence of a bypass.
- No vulnerability established. The page bridge's same-window message interface is expected for injected wallet providers; sensitive operations are re-authorized in the background and require approval. Existing tests explicitly cover revocation before broadcast and no broadcast after failed/rejected signing.
- A full supported-release/version match was not established, so source observations remain static leads only.

### Reproduction and result
- No exploit PoC executed.
- Existing repository tests were read but not run.
- No test account or browser extension was created or used.
- Next step: match source commit to an officially supported release, then test origin/account/network binding using two researcher-controlled local dApps and a local wallet profile.

## Platform sweep (current public search 2026-12-18)
- YesWeHack: public listing showed Louis Vuitton (last updated Dec 17; €3,000 max), Telenor Sweden (Dec 16; €6,000), FDJ United (Dec 16; €15,000), Ezviz (Dec 16; $1,000), Infomaniak (Dec 15; €7,000), Kiteworks (Dec 15; $50,000).
- HackenProof: live listings included Ticko Testnet Web (up to $200,000), RedStone Settle (up to $50,000), NoirWallet (up to $5,000), Rhea Finance (up to $250,000), Current Smart Contracts (up to $15,000), Corda Smart Contracts (up to $20,000), plus other listings.
- Intigriti: Hostinger Sprint active through 2027-01-17; seven in-scope assets; AI Builder and cross-tenant isolation are explicit focus areas. Program rules require @intigriti.me and restrict automated tooling to max 5 req/s.
- Bugcrowd: Capable for Confluence engagement is ongoing; only its listed Atlassian Marketplace app targets are in scope; customer cloud instances/data are excluded.
- Cantina: Paxos public listing tracked since Nov 30, 2026; public launch source states up to $1m USDG, but join/KYC/access requirements apply.
- Code4rena: official site states closed.
- Sherlock/Hats Finance: searches yielded no new independently verified active contest/programme suitable for this run.
- BNB Chain: official scope page currently lists bsc, reth, reth-bsc, tss-lib, genesis contracts, Greenfield and opBNB repositories; DoS, known issues and issues without security impact are excluded.
- HackerOne: public launch-freeze status was not independently re-verified from primary policy this run; no new target chosen.
- Immunefi excluded.

## Execution truth
- New local builds: 0
- New local tests: 0
- Exploit PoCs: 0
- Live/production requests: 0
- External reports/contact: 0
- Fees/spend: $0
- Confirmed vulnerabilities: 0

This ledger records source review and exclusions only. It does not claim a successful exploit, test, or submission.
