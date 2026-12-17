# Multi-platform bug bounty iteration — 2026-12-17 15:38 UTC

## Outcome
No new confirmed, reproducible, submission-ready vulnerability. No tests were executed in this iteration. No production systems were accessed, no programme contacted, no fee paid, and no report submitted.

## Ticko Testnet Web — active, authorized target
- Programme: https://hackenproof.com/programs/ticko-testnet-web
- Exact in-scope asset: https://testnet.ticko.xyz
- Status: active; published 9 Dec 2026, last updated 16 Dec 2026.
- Scope: web application workflows for deposits, withdrawals, transfers, order placement/cancellation, margin, liquidation, settlement, account and trading-session permissions.
- Rules: obtain invite code via Ticko Discord; use only researcher-controlled wallets/accounts/test funds; cross-account tests require two accounts controlled by researcher; do not test Mainnet Beta, other environments, mobile, nodes, smart contracts or third-party services. Public balances/positions by wallet address are intentional. Do not disrupt service. Disclosure requires prior written approval after a fix.
- Submission fee shown: $1; not paid.
- No access code obtained; no application testing performed.
- Candidate hypothesis for a future authorized session: check that a signed financial action is bound to the correct wallet, account, subaccount and session. This is a test plan, not a finding.
- Policy/source: https://hackenproof.com/programs/ticko-testnet-web

## BNB Chain — latest public engineering changes
- Official policy: https://bugbounty.bnbchain.org/scope-policy
- In-scope repositories include bnb-chain/bsc, bnb-chain/reth and bnb-chain/reth-bsc.
- Policy excludes DoS, known issues and issues without security impact. It expressly disallows automated, scripted or AI-generated reports; any eventual report must be the researcher's own independent analysis.
- Current BSC open PRs reviewed via connected GitHub:
  - #3938 Parlia extra out-of-turn system-transaction gas reserve. Explicitly classified P4 and fixes known SRC-2253; reject as known and no demonstrated attacker path.
  - #3937 BLOCKHASH behavior under RPC block override. Consistency fix; no demonstrated state-changing security impact.
  - #3936 oversized transaction rejected before sender recovery; known SRC-3395 resource-exhaustion/DoS; reject (DoS excluded).
  - #3933 double-sign evidence hashing gated on Amsterdam; known fork/consensus regression fix; not a new finding.
  - #3932 PtolemyII frame transaction support is draft; external builder/sentry integration is explicitly outside current acceptance. Do not infer vulnerability from draft status.
- Current Reth-BSC open PRs reviewed:
  - #698 forwards configured transaction-size limit to P2P; fixes mismatch between network recovery and pool validator. DoS/resource-consumption class; reject under BNB exclusion.
  - #697 extra Parlia gas reservation, already disclosed engineering work.
  - #696 early BSC capability handshake; interoperability issue, no demonstrated security impact.
  - #695 winning BidBlock blob hash/fee validation; builder admission correctness fix, publicly disclosed.
  - #693 Docker/Engine RPC credential hardening; public code-scan PR and benchmark scope; not a fresh finding.
  - #689 EVN peer membership refresh; existing public fix, no independent bypass demonstrated.
  - #683 complete blob sidecars and persistence; existing public fix, not a fresh finding.
  - #680 snap/2 remains disabled while a documented fork/pivot acceptance case is open; not an eligible finding to repackage.
- BNB release notes: https://www.bnbchain.org/en/releases
- BNB policy: https://bugbounty.bnbchain.org/scope-policy

## Corda Smart Contracts — active but source gated
- Programme: https://hackenproof.com/programs/corda-smart-contracts
- Exact listed asset: https://github.com/hackenproof-public/corda-protocol-mvp
- Programme active; last updated 2 Dec 2026; Solana/Rust/Anchor; PoC required; $5 submission fee.
- Access requires requesting repository access through the programme's Discord. Connected GitHub installation search returned no repository. No access request/contact made; no source audit or test possible.
- Exclusions include DoS/data-integrity damage, third-party dependency issues, documentation errors, and front-run-only attacks. Disclosure must remain private via HackenProof.
- Do not attempt to bypass private repository access.

## Fresh programme and platform intelligence
- Programme-change tracker: https://bugbountytips.org/changes — University of Basel VDP added grants.unibas.ch on 17 Dec; Monash added 25 assets on 17 Dec; KAYAK iCal path explicitly out of scope; Lightspark removed the Spark repository from scope on 16 Dec.
- New listings: https://bugbountytips.org/programs/new — Hostinger Sprint (Intigriti, first seen 16 Dec; seven web assets; advertised up to $25,000) and Capable for Confluence (Bugcrowd, first seen 15 Dec; 15 web assets; advertised up to $1,500).
- YesWeHack Hacktivity: https://yeswehack.com/hacktivity — public report activity dated 17 Dec; no target-level programme authorization inferred from generic vulnerability categories.
- Sherlock/Code4rena/Hats Finance: no additional target was selected without verified current scope and a defensible source path. Code4rena public contest/platform state should be rechecked before future selection; no contest test performed.
- Immunefi excluded.

## Evidence classification
- Confirmed vulnerabilities: 0.
- Reproduced exploit paths: 0.
- Tests/builds executed by this run: 0.
- Static programme/source review: completed for listed public materials.
- No PoC is claimed because no candidate passed source-path and reproduction gates.

## Next validation steps
1. Ticko: only after legitimate invitation, test with two controlled accounts and synthetic test funds; capture order IDs/transaction hashes; do not touch any other environment.
2. Corda: wait for programme-authorized source access.
3. Hostinger/Capable: obtain complete official programme rules, safe-harbor and AI/testing restrictions before selecting any asset.
4. BNB: do not recycle the public PR issues above; select a distinct source path only if a concrete non-DoS security invariant and independent attacker path emerge.
