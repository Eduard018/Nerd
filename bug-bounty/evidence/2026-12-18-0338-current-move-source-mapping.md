# Multi-platform bug bounty iteration — 2026-12-18 03:38 UTC

## Outcome
No confirmed reportable vulnerability. A source-to-deployment mismatch was established for Current Finance's public Move repository. No PoC or exploit test was run.

## Current Finance — HackenProof

- Programme: https://hackenproof.com/programs/current-smart-contracts
- Status: Live; page last updated 2026-12-16.
- Reward range: $100–$15,000.
- In-scope deployed Sui objects (as listed by programme):
  - Protocol: 0x45bae0425e9098ce5cba3d3fa2836220ad24c9f88aa0dffffb5a52b49319fc70
  - Governance: 0x7e75229b461c3179e1841deedf313338d9b0380ae7b6725cd7e0823eddb0b41c
  - Leverage: 0xaab00c7753c4843716981350f869af1d0e57de360d3f5f5a3da5a52cd2aade47
  - Oracle: 0xec244262968307f6b502f28bbf03aed94140e7467d1638b01a29ec5cc43fd769
- Eligible: theft/loss of funds, unauthorized transactions, transaction manipulation, logic errors, reordering, reentrancy, arithmetic errors.
- Excluded: theoretical findings without proof, imported-contract vulnerabilities, front-run-only attacks, public/partial disclosure. Platform-only reporting; no direct contact.

### Public repository inspected

Repository: https://github.com/current-finance/contract-interface
Default branch: main
Tree commit: ef8851cb35ef8cb2ee813a8933d29cd971944de3
Last repository push shown by GitHub: 2026-06-10.

The repository contains protocol, leverage, math and x_oracle Move packages. It does not contain a governance package in the inspected tree.

### Published.toml comparison

The public repository's package IDs do not match the programme's four in-scope package/object IDs:

| Package | Public Published.toml original-id | Programme in-scope ID |
|---|---|---|
| protocol | 0xfe1d8929d13b00aaecd7642dec1c6d41cab82882a1b139efa46bf61dfd6380bf | 0x45bae0425e9098ce5cba3d3fa2836220ad24c9f88aa0dffffb5a52b49319fc70 |
| leverage | 0x042a1a418bf977d5306aa783288eebbc2e3ca9200b533fba7feda521e60d199e | 0xaab00c7753c4843716981350f869af1d0e57de360d3f5f5a3da5a52cd2aade47 |
| x_oracle | 0x144c57d6014488bc71c0902bddff482af090d13e2c61333ed903fe088220a92c | 0xec244262968307f6b502f28bbf03aed94140e7467d1638b01a29ec5cc43fd769 |
| governance | No governance package found in tree | 0x7e75229b461c3179e1841deedf313338d9b0380ae7b6725cd7e0823eddb0b41c |

### Source implementation limitation

The inspected public Move files are interface/skeleton definitions, not usable deployed implementations. Examples:

- `protocol/sources/user/lending/withdraw.move`: both public withdraw functions terminate in `abort 0`.
- `protocol/sources/user/lending/borrow.move`: public borrow function terminates in `abort 0`.
- `protocol/sources/user/lending/repay.move`: public repay functions terminate in `abort 0`.
- `leverage/sources/borrow_swap.move`: request_leverage terminates in `abort 0`.
- `leverage/sources/swap_borrow.move`: request_leverage and complete_leverage terminate in `abort 0`.
- `leverage/sources/reduce_to_collateral_coin.move`: withdrawal functions terminate in `abort 0`.
- `leverage/sources/reduce_to_borrow_coin.move`: request/complete functions terminate in `abort 0`.
- `x_oracle/sources/x_oracle.move` exposes only the XOracle handle; its comment points to user_oracle refresh, but that does not provide the deployed oracle logic.

Therefore this repository cannot support a PoC against the actual in-scope implementation. The prior assumption that the contract-interface repository was the actual implementation is rejected.

### Next validation required
Obtain verified deployed source or package bytecode/source mapping for each of the four in-scope IDs, including governance. Do not infer vulnerabilities from these stubs. No on-chain interaction was performed.

## Current Finance SDK observations retained as non-findings

Repository: https://github.com/current-finance/current-sdk
Commit: 2cbaf093e54b5bf97a1dea2ab5ddca20abce73f1 (2026-09-02).

- `sdk/src/market-types/obligation.ts`: `surplus(market, _targetLTV)` does not use targetLTV. This is an SDK estimation/design observation, not proof of an on-chain bypass.
- Same file's `applyOperation(Withdraw)` clamps simulated deposit to zero if requested amount exceeds deposit, with a comment that the contract refunds the excess. This is simulation logic and not evidence of unsafe contract accounting.
- Neither observation meets a security-impact threshold or is tied to deployed contract execution.

## Other programme checks (fresh web lookup 2026-12-18)

- Intigriti Hostinger Sprint: active 2026-11-23 through 2027-01-17; seven assets: hpanel.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, payments.hostinger.com, reach.hostinger.com, ai-builder.hostinger.com, mail.hostinger.com. Published focus includes tenant isolation/virtualization, AI agent tool authorization, server compromise and account/billing logic. Required researcher account and programme coupon process; no account created or testing performed. https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- HackerOne: December holiday freeze blocks new public campaign launches through 2027-01-11; previously booked campaigns continue. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- YesWeHack public directory: Louis Vuitton, Telenor Sweden, FDJ United, Ezviz, Infomaniak, Kiteworks and others remain listed; observed update dates 2026-12-15 to 2026-12-17. https://yeswehack.com/programs
- Bugcrowd: Web.com public programme showed an accepted P3 submission on 2026-12-17; programme prohibits disclosure. This is listing intelligence only, not authorization to test unlisted assets. https://bugcrowd.com/engagements/webdotcom
- Cantina: public Cantina Bounty lists two assets and up to $5,000; exact current rules must be checked before any test. https://cantina.xyz
- Sherlock: external contest tracker checked 2026-12-17 and showed zero active audit contests. https://smartcontractshacking.com/tools/web3-auditing-competitions-and-bug-bounties/sherlock?status=active&type=audit_contest
- Code4rena: official site says closed; historical reports remain available. https://code4rena.com/
- BNB Chain: official policy scope includes bsc, reth, reth-bsc, tss-lib, specified Greenfield/opBNB repos and BNBagent SDK. Live production/public testnet testing prohibited; fork PoC required; AI-generated/automated reports prohibited. https://bugbounty.bnbchain.org/scope-policy
- Immunefi excluded as instructed.

## Execution ledger

- Web lookups: completed for current programme/scope and platform listings.
- GitHub connected repository: accessible; Eduard018/Nerd branches retrieved.
- Current Finance public repo: tree and source files retrieved.
- Source-to-deployment mapping: failed (IDs differ; stubs abort).
- Local Move build: not run; no runnable implementation was available in this inspection.
- Exploit/PoC tests: 0.
- Production interactions: 0.
- Reports/contact/fees: none.
- Confirmed vulnerabilities: 0.

## Confidence and disposition
Current Finance is a useful lead only if exact deployed source becomes available. The public interface repository is not a valid test target for the in-scope packages. No issue should be reported on the evidence in this ledger.
