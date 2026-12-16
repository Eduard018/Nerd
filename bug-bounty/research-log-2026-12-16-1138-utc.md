# Bug bounty research log — 2026-12-16 11:38 UTC

## Outcome
No new reportable vulnerability confirmed. No bounty submission, vendor contact, live probing, or funds spent.

## Fresh programme intelligence
- **YesWeHack — EZVIZ Bug Bounty Program**: public listing updated 2026-12-16; 21 scopes; advertised rewards $1–$1,000. Official programme: https://yeswehack.com/programs/ezviz-bug-bounty
- Scope includes named product categories and web properties including api.ezvizlife.com, open.ys7.com, www.ezviz.com, and listed wildcards. Policy says test only own accounts, do not use automated scanners/high traffic, do not access/manipulate/destroy user data, no partial disclosure. Test/pre-release/demo environments are excluded unless production impact is shown. No EZVIZ testing performed.
- **Cantina — Plasma One**: programme listing indicates active, launched 2026-11-27, up to $25,000. Local/private test environments only; no mainnet/public testnet deployment testing without prior authorization. Scope includes web/mobile and a smart-contract asset. Policy/source details should be rechecked on Cantina before any test.
- **Sherlock — Osero SDK and Swap API**: public listing says live; scope is public TypeScript SDK `@osero/client` 1.1.0 (white-box) and only five enumerated API paths on api.osero.org (black-box). Excludes smart contracts, all other API paths, privileged-only issues, blockchain issues, and theoretical findings without a working PoC. Programme reference: https://bugbounty.fyi/programs/osero-sdk-and-swap-api (mirror; verify official Sherlock page before submission).

## Osero source review
- Public repository: https://github.com/osero-io/kit
- Public package metadata: `@osero/client` version 1.1.0.
- Source revision observed in GitHub search results: `4b3e010bcb71e5acc7e50c38d9690784dbe46b69` (verify current default-branch HEAD before any report).
- Files retrieved: `packages/client/src/lib/api.ts`, `plan.ts`, `adapters.ts`, `allowance.ts`, `actions/prepareSwap.ts`, package metadata, README, CHANGELOG, and `docs/osero-sdk/v1-release-findings.md`.
- Security paths reviewed: hosted quote transaction decoding, approval calldata validation, account/chain binding, allowance preparation, plan deserialization/resumption, executor preflight, replacement transaction confirmation.
- Historical audit document identifies earlier issues: arbitrary approval calldata, quote sender/amount binding, plan account mismatch, and execution recovery. These are release-planning/history entries, not evidence of current defects.
- Current CHANGELOG documents fixes: canonical byte-for-byte ERC-20 approve calldata; replacement/cancellation transaction verification; Privy malformed-plan validation; EIP-5792 partial failure handling; execution resume safety; allowance recheck at fresh block after approval.
- These findings were not re-reported: current source and changelog indicate remediation. No fresh exploit path established.

## Execution record
- GitHub connector retrieval/search: completed.
- Public web programme search: completed.
- Attempted local clone: failed before checkout due environment DNS/network failure (`Could not resolve host: github.com`).
- No package install, build, unit test, fork test, or PoC executed.
- No live API requests or device testing performed.
- No PoC claimed.

## Evidence ledger
| Lead | Asset / scope | Preconditions | Reproduction | Impact | Decision |
|---|---|---|---|---|---|
| Osero quote/approval integrity | `osero-io/kit`, `@osero/client` 1.1.0; Sherlock programme | Attacker-controlled hosted quote response would need to bypass SDK checks and influence user-signed transactions | Not reproduced; current source and changelog show canonical approval and quote integrity hardening | Potential malicious approval/transaction if bypass existed | Historical audit issues appear fixed; reject absent regression |
| Osero plan/account binding | Same SDK scope | Plan prepared for account A executed by account B | Not reproduced; current release docs/source describe account binding and full-plan preflight | Potential misdirected funds | No current bypass established |
| EZVIZ product/account security | YesWeHack listed assets | Researcher-owned account/device only; production impact required for excluded test environments | No tests performed | Potential camera/account privacy impact | New scope update; requires owned test device/account; do not probe without them |
| Plasma One smart contracts | Cantina listed smart-contract asset | Local/private fork; prior authorization required for public testnet/mainnet | No source/harness obtained this run | Potential user-fund impact | Hold pending source and official scope verification |

## Next validation
Prioritize obtaining an exact source archive for the Osero 1.1.0 release and running its existing tests plus targeted regression tests for quote/plan invariants. Network access in this execution environment prevented a local checkout, so no execution claim is made.
