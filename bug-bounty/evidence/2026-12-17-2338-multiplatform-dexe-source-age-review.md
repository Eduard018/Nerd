# Multi-platform bug bounty iteration — 2026-12-17 23:38 UTC

## Outcome
No confirmed reportable vulnerability. No exploit tests or local builds were executed. No programme was contacted and no report submitted.

## DeXe Protocol Smart Contracts — HackenProof
- Programme: https://hackenproof.com/programs/dexe-protocol-smart-contracts
- Current page status: active; updated 2026-12-11.
- Exact in-scope asset: https://github.com/dexe-network/DeXe-Protocol/tree/master/contracts
- Policy: PoC required; $5 fee; KYC; report within 24 hours exclusively via HackenProof; no public disclosure; privileged-address attacks, imported-contract issues, DoS and theoretical issues excluded. SphereX-revertable malicious transactions are discounted one severity level; critical impact must overcome protection.
- Public source repository: https://github.com/dexe-network/DeXe-Protocol
- Observed latest commit in repository API: f09a3ba98c2e44c5c026667bb1a1495db74f6ee3, dated 2024-12-13. This is a major source/deployment freshness gap relative to the programme's 2026-12-11 update.
- Production deployment addresses are listed in README.md (BNB Chain), but current deployed bytecode/source correspondence was NOT verified.
- Audits listed: Certik 2023-05-04; Hacken 2023-05-22; Ambisafe 2023-07-18 and 2023-11-10; Cyfrin 2023-11-10.
- Source files retrieved: contracts/gov/GovPool.sol; contracts/libs/gov/gov-pool/GovPoolVote.sol; contracts/libs/gov/gov-pool/GovPoolExecute.sol; contracts/libs/gov/gov-validators/GovValidatorsVote.sol; contracts/libs/gov/gov-validators/GovValidatorsExecute.sol; audits/README.md; README.md.
- Governance path reviewed: GovPool.vote -> GovPoolVote.vote -> _voteDelegated/_updateGlobalState -> _globalVote; execution: GovPool.execute -> GovPoolExecute.execute -> proposal action calls; validator path: GovValidatorsVote.vote and GovValidatorsExecute.executeInternalProposal.
- Competing/known issue: repository's 2024-12-13 commit message explicitly says "Fixed quorum fishing attack (#210)" and includes a regression test. Do not report that old issue without a distinct new premise.
- Static observations only: vote accounting replaces each voter's prior contribution in global totals; validator voting caps aggregate vote at snapshot balance; execution marks proposal executed before external action loop, with transaction revert restoring state on failed action. No violation demonstrated.
- Attack prerequisites: none established.
- Reproduction command/output: none; no local checkout, compiler, fork, or test run in this iteration.
- Confidence: no finding. The source age mismatch means a source-level lead cannot yet be tied to the active deployment.
- Next validation: obtain current deployed implementation addresses/bytecode and confirm whether master corresponds to the scoped live contracts before deeper testing. Do not test live deployments; use an authorized local fork.

## Other current programme checks
- HackenProof listing search: Unitus V2 (live, updated 2026-12-17; Base deployment wiki now says off-boarded and permits only withdraw/repay/liquidate); NonKyc (live, updated 2026-12-17); Bitunix Web (live, updated 2026-12-17); NAVI Protocol Web (live, updated 2026-12-17); Ticko Testnet Web (live); Current Finance Smart Contracts (live, updated 2026-12-16); Corda Smart Contracts (live, updated 2026-12-02); Aptos Network (live, updated 2026-12-11); DeXe (live, updated 2026-12-11).
- YesWeHack public listing: Louis Vuitton (updated 2026-12-17), Telenor Sweden (2026-12-16), FDJ United (2026-12-16), Ezviz (2026-12-16). No application testing performed.
- Sherlock tracker: zero active audit contests reported in latest available check.
- BNB Chain official scope confirms bnb-chain/bsc, reth, reth-bsc, tss-lib and named smart-contract repositories. Explicit exclusions include DoS, known issues and no-impact issues.
- Immunefi excluded as instructed.
- HackerOne, Intigriti, Bugcrowd, Cantina, YesWeHack, HackenProof, Code4rena, Sherlock, Hats Finance and BNB Chain were included in this run's platform sweep. No new independently verified qualifying target or vulnerability was established outside the candidates noted above.

## Evidence discipline
- Web searches were performed during this run.
- GitHub connector was used to inspect the public DeXe repository and the user's research repository.
- Exact test commands/output: none; no tests claimed.
- No production interaction, no accounts created, no fees paid, no programme contact, no report submitted.
