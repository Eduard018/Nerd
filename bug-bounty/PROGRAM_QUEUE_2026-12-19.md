# Bug bounty sweep queue — 19 December 2026

Discovery queue only. Re-open each official programme page before testing; confirm active status, eligibility, exact scope/commit, exclusions, duplicate rules, PoC requirements, reporting deadline and disclosure channel.

## Platform coverage

| Platform | Public discovery | Handling |
|---|---|---|
| HackerOne | https://hackerone.com/opportunities | Public opportunities; private programmes only after access is granted. |
| Intigriti | https://www.intigriti.com/researchers/bug-bounty-programs | Verify exact programme rules; some details require login. |
| Cantina | https://cantina.xyz/competitions | Check active competitions/bounties. |
| Bugcrowd | https://www.bugcrowd.com/bug-bounty-list/ | Use each programme's own scope. |
| YesWeHack | https://yeswehack.com/programs | Verify eligibility and scope. |
| HackenProof | https://hackenproof.com/programs | Verify PoC, fee, KYC and reporting deadline. |
| BNB Chain | https://www.bnbchain.org/en/bounty | Confirm current repository scope and exclusions. |
| Sherlock | https://audits.sherlock.xyz/ | Distinguish active contests from continuous bounties. |
| Hats Finance | https://hats.finance/ | Verify live status, scope and submission channel. |
| Code4rena | https://code4rena.com/ | Platform announced wind-down in 2026; only finish explicitly active engagements. |

## Candidate queue from public discovery (re-verify before use)

| Priority | Programme | Platform | Advertised ceiling | Why inspect | Status |
|---:|---|---|---:|---|---|
| 1 | Layer3 Smart Contracts | HackenProof | $500,000 | Active listing; staking proxy and Factory scope. Publicly disclosed ERC-1155 parameter-swap issue and prior CUBE/escrow audits require duplicate review. | ACTIVE REVIEW |
| 2 | Nado Smart Contracts | HackenProof | $500,000 | Public Solidity repo; latest commit 18 Dec 2026; orderbook/perp/spot/withdrawal accounting. Public issue disclosures include a liquidation-DoS allegation, which must not be duplicated and may be excluded. | DISCOVERY |
| 3 | Current Smart Contracts | HackenProof | $15,000 | Four Sui Move package IDs; programme last updated 16 Dec 2026; fresh scope, but $5 submission fee and 100 reputation points. | DISCOVERY |
| 4 | Hinkal Bug Bounty | HackenProof | VERIFY | Public contracts + Circom ZK circuits; proof verification, nullifiers, commitments and shielded withdrawals. KYC, PoC and $5 submission fee. | DISCOVERY |
| 5 | Aurora Smart Contract | HackenProof | $300,000 | Bridge / L1-L2, Solidity + Rust; page marks programme private and restricts testing to private testnets. | ACCESS CHECK |
| 6 | Snowbridge On-Chain Code | HackenProof | $75,000 | Cross-chain bridge; verify active scope and repo. | DISCOVERY |
| 7 | Layer3? | — | — | Do not duplicate; row 1 is the only Layer3 entry. | — |
| 8 | Ample Smart Contracts | HackenProof | $20,000 | Multi-chain Monad/Base; two Pashov audits and third-party known issues must be reviewed first. | DISCOVERY |
| 9 | RedStone Smart Contracts | HackenProof | $250,000 | Rust oracle infrastructure; distinct from RedStone Settle programme already reviewed. | DISCOVERY |
| 10 | Corda Smart Contracts | HackenProof | $20,000 | Solana/Rust repo is access-controlled; 150 reputation, KYC and $5 fee. | BLOCKED: ACCESS |
| 11 | Electroneum Smart Chain | Bugcrowd | $12,000 P1 | Public EVM L1 repo; scope includes core chain, RPC, validator and governance surfaces. Repo is large, so use selective shallow checkout. | DISCOVERY |
| 12 | OpenSea Managed Bug Bounty | Bugcrowd | $50,000 P1 | In-scope Fee Collector and Seadrop contracts plus Solana marketplace program; verify current rules and known issues. | DISCOVERY |
| 13 | Stellar | HackerOne | VERIFY | Public consolidated programme includes Stellar protocol/core and Soroban; inspect current asset/reward matrix. | DISCOVERY |
| 14 | NEAR Intents Smart Contracts | HackenProof | $300,000 | Settlement, cross-chain execution and authorization; distinct from SDK programme reviewed. | DISCOVERY |
| 15 | Treehouse Smart Contracts | HackenProof | $50,000 | Solidity protocol; obtain known-issue and audit context. | DISCOVERY |
| 16 | RedStone Settle | HackenProof | $50,000 | Previously reviewed; revisit only with fork evidence or changed code. | HOLD: NEED FORK |
| 17 | NEAR Intents SDK | HackenProof | $20,000 | Previously reviewed; no reportable issue found. | HOLD: NO LEAD |

## Mandatory per-program record

- Official URL and date checked:
- Active/public/eligible status:
- Exact assets, repository, branch and commit:
- Out-of-scope classes and operational constraints:
- Reward, fee, KYC, PoC and report deadline:
- Audits, known issues and duplicate checks:
- Attack surface, trust boundaries and hypotheses:
- Test command, environment and result:
- Attacker capability and concrete impact:
- Reproduction artifact and regression test:
- Decision: REJECTED / NEEDS_EVIDENCE / READY_FOR_REVIEW / SUBMITTED

## Evidence standard

A regex match is not a bug. A submission candidate needs verified scope, a reachable attacker-controlled path, a violated invariant, meaningful in-scope impact, reproducible evidence against the actual implementation (fork where required), and duplicate/known-issue review. No live exploitation, real-user data access, service degradation or out-of-scope testing.
