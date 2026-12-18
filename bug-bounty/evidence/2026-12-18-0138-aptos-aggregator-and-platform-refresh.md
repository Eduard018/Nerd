# Multi-platform bug bounty iteration — 2026-12-18 01:38 UTC

## Outcome
No submission-ready vulnerability found. No PoC/build/test was run. This ledger distinguishes source review from execution.

## Aptos Network — HackenProof
- Programme: https://hackenproof.com/programs/aptos-network.39ef
- Status: active; current programme page says last updated 11 Dec 2026, max $100,000.
- Exact in-scope asset: https://github.com/aptos-labs/aptos-core/tree/mainnet
- Relevant exclusions: consensus/src/dag, experimental, keyless/pepper, AIP-103 Permissioned Signer, AIP-104 Account Abstraction; network/API/indexer DoS excluded.
- Testing: local only; no mainnet/testnet/devnet interactions. PoC required; report within 24 hours.
- Mainnet branch commit fetched via GitHub API: c7f8af62af80bedbf5b4824095fab0be29f9587c (release 1.49.1, 2026-09-22).
- Files retrieved at that ref: consensus/src/pending_order_votes.rs (blob 296541ce21d47be7919f110b0777f0cc65dd1be4) and types/src/ledger_info.rs (blob d54c029f762b6323c475689441b960ee874e72fe).

### Lead examined: duplicate/invalid order-vote accounting
- Source path: PendingOrderVotes::insert_order_vote -> SignatureAggregator::add_signature -> check_voting_power -> aggregate_and_verify -> filter_invalid_signatures.
- Invariant: a validator contributes at most its own configured voting power, and a certificate is accepted only after aggregate signatures verify against the validator set.
- Initial concern: PendingOrderVotes has no separate author map.
- Competing explanation / disproof: SignatureAggregator keys signatures by AccountAddress in a BTreeMap; repeat insertions replace the same validator entry, not increase distinct voting power. Invalid signature aggregation falls back to filtering invalid signatures and re-aggregating valid ones. The in-source tests explicitly cover an undecompressible signature not poisoning a quorum.
- Attacker prerequisites: validator identity/signing key required to submit a vote as that validator; no non-validator route shown to forge another validator identity.
- Impact: no consensus safety violation, theft, or eligible meaningful impact demonstrated. A Byzantine validator can withhold or replace only its own contribution.
- Known-issue check: the code contains regression tests for duplicate order votes and malformed-signature poisoning. Do not resubmit this hypothesis.
- Confidence: rejected as a reportable bug.
- Reproduction: source inspection only; no commands or tests executed. The tests in source are not claimed as run.

## Fresh programme checks
- Aptos Network HackenProof: active, updated 2026-12-11, $100k maximum. The separate Aptos Function Values programme is finished; do not confuse it with Aptos Network.
- Current Smart Contracts (HackenProof): live, updated 2026-12-16, Sui Move; $100-$15k. Platform-only disclosure, no partial/public disclosure; no source-to-deployment match or PoC established.
- YesWeHack public directory: Louis Vuitton (6 scopes, €50-€3k, updated 2026-12-17), Telenor Sweden (20 scopes, €50-€6k, updated 2026-12-16), FDJ United (33 scopes, €50-€15k, updated 2026-12-16), Ezviz (21 scopes, $1-$1k, updated 2026-12-16), Infomaniak (58 scopes, €100-€7k, updated 2026-12-15), Kiteworks (12 scopes, $0-$50k, updated 2026-12-15).
- HackerOne: December changelog says public launches/new campaigns frozen 2026-12-03 through 2027-01-11 UTC; resume 2027-01-12.
- BNB Chain: official scope continues to list bsc, reth, reth-bsc, tss-lib and listed contracts. DoS, known issues, issues without security impact and AI-generated/automated reports are excluded.
- Broad platform sweep also checked current listings for Intigriti, Bugcrowd, Cantina, Sherlock, Code4rena, Hats Finance, HackenProof and BNB Chain. Immunefi excluded throughout.

## Execution ledger
- Public web searches: performed on 2026-12-18.
- Connected GitHub: confirmed Eduard018/Nerd remains accessible; source fetched via GitHub connector.
- Source files newly retrieved: 2.
- Exploit PoCs created: 0.
- Local tests/builds: 0.
- Live production interactions: 0.
- Reports submitted: 0.
- Money spent: $0.
- No external programme contacted.

## Next validation priorities
1. Find a fresh Aptos mainnet-branch change that touches consensus safety but is not in excluded DAG code; compare exact commits and audit/issue history before forming another hypothesis.
2. Verify source-to-deployment mapping for Current Finance Sui packages before investigating its Move implementation; respect platform-only disclosure.
3. For web targets, choose only exact in-scope assets after opening primary programme rules and checking account/testing constraints.
