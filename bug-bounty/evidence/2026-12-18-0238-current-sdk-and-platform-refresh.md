# Multi-platform bug bounty iteration — 2026-12-18 02:38 UTC

## Outcome
No confirmed reportable vulnerability. No local exploit/build tests executed. No production interaction, report submission, fee, or external contact.

## Lead A — Current Finance Smart Contracts (HackenProof)
- Status: active; page says last updated 2026-12-16; $100–$15,000; PoC required; $5 submission fee; reports within 24h; platform-only/private disclosure.
- Policy/scope: https://hackenproof.com/programs/current-smart-contracts
- Exact in-scope Sui objects/packages shown on current page:
  - governance: 0x7e75229b461c3179e1841deedf313338d9b0380ae7b6725cd7e0823eddb0b41c
  - protocolPackageId: 0x45bae0425e9098ce5cba3d3fa2836220ad24c9f88aa0dffffb5a52b49319fc70
  - leveragePackageId: 0xaab00c7753c4843716981350f869af1d0e57de360d3f5f5a3da5a52cd2aade47
  - xOraclePackageId: 0xec244262968307f6b502f28bbf03aed94140e7467d1638b01a29ec5cc43fd769
- Current policy excludes theoretical findings, imported-contract issues, and front-run-only issues. Avoid high-volume scanners, user-data access, service degradation, and disclosure outside HackenProof.
- Public source access: current-finance/current-sdk commit 2cbaf093e54b5bf97a1dea2ab5ddca20abce73f1. SDK only; installed-repository search found no Current Finance Move contract repo. Earlier public contract-interface repository is interfaces, not implementation. No deployed bytecode/source correspondence established.
- Files inspected: sdk/src/market-types/obligation.ts; sdk/src/config/contractErrors.ts.
- Static observation (NOT a bounty finding): Obligation.surplus(market, _targetLTV) ignores its target-LTV argument and returns weighted collateral minus weighted debt. maxWithdraw/maxBorrow use surplus. This can make SDK estimates differ from a target LTV assumption; it is client-side estimation code, and on-chain safety checks may reject unsafe transactions. No contract impact demonstrated. Reject as reportable for now.
- Second SDK observation (NOT a bounty finding): applyOperation(Withdraw) sets simulated deposit to zero when requested amount exceeds current deposit, with comment that the contract refunds excess. This is local simulation behavior, not proof of contract behavior or an on-chain exploit.
- Exact reproduction: none; no command/test run.
- Next gate: obtain the actual Move source corresponding to the four listed package IDs and compare SDK assumptions to deployed module logic. Do not submit or test live contracts.

## Lead B — Hostinger Sprint (Intigriti)
- Status: active 2026-11-23 through 2027-01-17; seven assets: hpanel.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, payments.hostinger.com, reach.hostinger.com, ai-builder.hostinger.com, mail.hostinger.com.
- Policy/scope: https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- Focus: cross-tenant isolation, virtualization escape, AI assistant unauthorized tool execution, server compromise, account/billing logic. Own account registration required; programme describes coupon process through security team. No account created or contact made. No testing performed.
- Next: follow policy and obtain approved researcher account/coupon before any in-scope manual test.

## Lead C — Corda Smart Contracts (HackenProof)
- Status: active; live since 2026-10-16; last updated 2026-12-02; $0–$20,000; $5 fee; KYC and runnable PoC required.
- Exact scope: https://github.com/hackenproof-public/corda-protocol-mvp (access requires request via Discord).
- Policy: https://hackenproof.com/programs/corda-smart-contracts/
- Focus includes unauthorized transactions, KYC/whitelist bypass, sanctions/freeze bypass, transaction manipulation and CI/CD compromise. Excludes DoS, third-party dependency issues, documentation, and front-run-only issues. Private programme confidentiality applies; do not contact outside HackenProof.
- Source unavailable without programme access; no testing performed. No access request sent.

## Platform sweep (public listings/policies checked)
- HackerOne: December changelog says new public launches/private-to-public campaigns frozen 2026-12-03 through 2027-01-11 UTC; pre-booked campaigns continue.
- Intigriti: Hostinger Sprint active; exact seven assets and focus areas checked.
- Bugcrowd: Capable for Confluence appears on current new-program listing; own Confluence instance only per previously checked engagement rules.
- YesWeHack: public listing directory searched; no new candidate sufficiently verified in this run.
- Cantina: public Cantina bounty listing checked; no fresh source-backed target selected.
- Sherlock: current public listing search; no fresh verified contest selected.
- Code4rena: current listings searched; no new active audit selected.
- Hats Finance: current listing search; no fresh verified target selected.
- HackenProof: Current Finance and Corda checked.
- BNB Chain: current scope/policy checked; includes bsc, reth, reth-bsc, tss-lib and specified contracts; DoS, known issues, no-impact findings excluded. Hooke/BEP-736 blog dated 2026-12-17 describes opt-in ML-DSA-65 and SLH-DSA-SHA2-128s verifiers; no implementation exploit investigated this run.
- Immunefi excluded.

## Exact execution evidence
- GitHub connected account confirmed as Eduard018.
- GitHub source fetch succeeded for Current SDK files at commit above.
- GitHub search for installed Current Finance Move source returned no repositories.
- Local builds/tests: 0.
- Exploit PoCs: 0.
- Production requests/testing: 0.
- Reports submitted: 0.
- Money spent: $0.

## Confidence / disposition
No candidate reached reproduced behavior, attacker-controlled exploit path, or meaningful on-chain impact. Keep Current Finance pending source-to-package mapping; do not treat SDK estimation discrepancies as contract vulnerabilities.
