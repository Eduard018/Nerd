# Multi-platform bug bounty research — 2026-12-17 04:38 UTC

## Outcome
No qualifying vulnerability was confirmed in this iteration. No exploit tests, local forks, production interactions, submissions, programme contacts, or payments occurred.

## Fresh public programme checks

### Corda Smart Contracts — HackenProof
- Programme: https://hackenproof.com/programs/corda-smart-contracts
- Status: page says active.
- Scope asset: https://github.com/hackenproof-public/corda-protocol-mvp
- Rules: latest main branch is priority; Rust/Anchor; PoC required; no DoS/data-integrity damage; only owned/authorized accounts; $5 submission fee; access to repository requested through Discord; confidentiality and platform-only communication apply.
- Current source revision: not obtained. Repository access is gated. No access request or contact made.
- Decision: cannot audit without authorized source access; do not infer code flaws.

### Current Smart Contracts — HackenProof
- Programme: https://hackenproof.com/programs/current-smart-contracts/
- Status: active; Sui smart-contract programme, live since 22 Oct 2026, last updated 23 Oct 2026.
- Reward range: $100–$15,000. Disclosure is platform-only and private unless mutually approved.
- Programme listing indicates four Sui package targets, but this run did not establish matching source revision/bytecode.
- Decision: scope discovery only; no source-level finding.

### Hostinger Sprint Program (POV) — Intigriti
- New listing observed 16 Dec 2026.
- Seven web assets added, including ai-builder.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, hpanel.hostinger.com and mail.hostinger.com.
- Advertised range: $100–$25,000.
- Full programme testing rules were not retrieved in this iteration. No live testing performed.
- Decision: not selected for probing until complete policy is reviewed.

### Capable for Confluence — Bugcrowd
- Newly listed 15 Dec 2026; 15 web assets; advertised up to $1,500.
- Detailed scope/policy not independently retrieved in this iteration.
- Decision: listing only, no testing.

### HackerOne
- December changelog states public launches/new campaigns frozen 3 Dec 2026 through 11 Jan 2027 UTC; previously booked campaigns may continue.
- Existing campaigns require individual scope verification.

### BNB Chain
- Official policy: https://bugbounty.bnbchain.org/scope-policy
- In-scope repositories include bnb-chain/bsc, reth, reth-bsc, opbnb, op-geth, Greenfield components, tss-lib, bsc-genesis-contract and bnbagent-sdk.
- Excludes known issues, prior audit findings, DoS and findings without security impact.
- Reports must contain target, attack scenario, impact, source locations, reproduction PoC and suggested fix.
- AI-generated/automated reports are expressly prohibited. Any eventual report must be independently authored by the researcher.
- No new BNB source hypothesis was tested in this iteration; previously rejected Reth delegated-admission and CAS20 static hypotheses were not repeated without new evidence.

## Platform rotation
Checked public listings/changes for HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Sherlock, Code4rena, Hats Finance and BNB Chain. Immunefi excluded.
- Recent listings feed: https://bugbountytips.org/programs/new
- Recent changes feed: https://bugbountytips.org/changes
- Smart-contract programme overview: https://bugbounty.fyi/lists/smart-contracts
- New programme overview: https://bugbounty.fyi/research/new-bug-bounty-programs

## Tests and evidence
- Source files retrieved this iteration: 0.
- Exploit tests executed: 0.
- Fork tests executed: 0.
- Exact test commands/output: not applicable; no test was run.
- Confirmed vulnerabilities: 0.
- Reports submitted: 0.

## Next validation priorities
1. Obtain Corda repository access only through the programme's stated authorization route; do not inspect or disclose gated programme material without accepting its terms.
2. Retrieve Current Finance source corresponding to the four in-scope Sui package identifiers and establish source-to-deployment correspondence before review.
3. Retrieve the full Hostinger Sprint policy and exclusions before deciding whether any controlled research is allowed.
4. Continue rotating to a public, source-accessible target with clear rules rather than accumulating unverified listings.
