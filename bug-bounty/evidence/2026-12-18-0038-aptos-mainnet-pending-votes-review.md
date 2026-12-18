# Multi-platform bug bounty iteration — 2026-12-18 00:38 UTC

## Outcome
No new confirmed, reproducible, reportable vulnerability. No reports submitted, no programme contacted, no live systems tested, no fees spent.

## Aptos Network — primary investigation
- Programme: Aptos Network, HackenProof; active, last updated 2026-12-11.
- Policy/scope: https://hackenproof.com/programs/aptos-network
- Exact in-scope asset: https://github.com/aptos-labs/aptos-core/tree/mainnet
- Explicit exclusions: consensus/src/dag, experimental, keyless/pepper, AIP-103 Permissioned Signer, AIP-104 Account Abstraction.
- Testing rule: local only; no mainnet/testnet/devnet live-system testing. Report within 24 hours. DoS exclusions include network DoS, observer-node DoS requiring a validator, API/indexer DoS. Eligible impacts include loss of funds, consensus/safety violations, hardfork-required permanent freezing/partition, validator RCE, proven cryptographic vulnerabilities.
- Mainnet branch commit retrieved: c7f8af62af80bedbf5b4824095fab0be29f9587c (Aptos release v1.49.1, 2026-09-22).
- Source repository: aptos-labs/aptos-core.

### Source paths inspected
- consensus/src/pending_votes.rs — vote and timeout accumulation; author-to-vote tracking and quorum formation.
- consensus/src/round_manager.rs — UnverifiedEvent verification dispatch; network messages are verified before downstream handling.
- consensus/src/pending_order_votes.rs — order-vote aggregation, quorum checks, garbage collection.
- types/src/ledger_info.rs — SignatureAggregator implementation.

### Hypothesis checked and rejected
Static lead: PendingOrderVotes itself stores votes by LedgerInfo digest and does not maintain a separate author-to-vote map. Initially this raised a duplicate-voter concern.

Resolution: SignatureAggregator stores signatures in BTreeMap<AccountAddress, SignatureWithStatus>; add_signature uses insert(validator, signature), so repeated messages from the same validator cannot count as multiple distinct signers. A Byzantine validator can replace its own prior signature with an invalid one and thereby lose its own contribution, but cannot increase its voting power or erase another validator's contribution. This is self-withholding only, not a reportable exploit. Do not retest absent new evidence.

Evidence:
- pending_order_votes.rs blob: https://github.com/aptos-labs/aptos-core/blob/mainnet/consensus/src/pending_order_votes.rs
- ledger_info.rs blob: https://github.com/aptos-labs/aptos-core/blob/mainnet/types/src/ledger_info.rs
- SignatureAggregator source: BTreeMap keyed by AccountAddress; add_signature inserts by validator key.
- Relevant source blob SHA for ledger_info.rs: d54c029f762b6323c475689441b960ee874e72fe.
- pending_order_votes.rs blob SHA: 296541ce21d47be7919f110b0777f0cc65dd1be4.
- No PoC built or test run: hypothesis was resolved statically as self-withholding only. No claim of execution.

## Other programme/policy checks
- Aptos Network (HackenProof): active, $100,000 maximum; KYC and PoC required; mainnet branch only; local-only tests. Function Values special programme is finished and excluded from current target selection.
- Hostinger Sprint (Intigriti): 7 assets; 23 Nov 2026–17 Jan 2027; policy page lists hpanel, builder, ecommerce, payments, reach, ai-builder, mail. No live testing performed.
- Capable for Confluence (Bugcrowd): public engagement; own researcher-namespaced Confluence instance only; customer instances/data prohibited; explicit exclusions include marketing sites, Atlassian built apps, AWS API, duplicate app findings.
- YesWeHack public listing: Louis Vuitton (6 scopes, max €3,000, last update 17 Dec), Telenor Sweden (20 scopes, max €6,000, last update 16 Dec), FDJ United (33 scopes, max €15,000, last update 16 Dec), Ezviz (21 scopes, max $1,000, last update 16 Dec).
- HackenProof current listings: Aptos Network, Unitus V2, DeXe, Ticko, Current Finance, NAVI Web, Bitunix Web. Immunefi excluded.
- Cantina: public Cantina bounty listing checked; third-party Uniswap/other sponsor scopes not treated as Cantina-owned targets without their own programme rules.
- Code4rena: official site says platform is winding down; not selected as a new active target.
- Sherlock and Hats Finance: no fresh, fully verified target selected in this run.
- BNB Chain: official scope includes bnb-chain/bsc, reth, reth-bsc, tss-lib, bsc-genesis-contract and greenfield-contracts. DoS, known audit findings and issues without security impact excluded. Policy: https://bugbounty.bnbchain.org/scope-policy. No new BNB source hypothesis tested in this iteration.

## Execution ledger
- Web search: completed across current listings, Aptos policy, Intigriti, Bugcrowd, YesWeHack, Cantina, Code4rena and BNB policy.
- Connected GitHub: successfully searched aptos-labs organization, retrieved mainnet branch metadata and four Aptos source files plus SignatureAggregator source.
- Local builds/tests: 0.
- Exploit PoCs executed: 0.
- Production interactions: 0.
- Reports submitted: 0.
- Money spent: $0.

## Next validation
Aptos's source is accessible and the current bounty has precise local-only rules. Future work should inspect a different, non-excluded safety invariant on the mainnet branch and compare it with recent audits/known issues before constructing a local harness. Do not revisit the PendingOrderVotes duplicate-voter hypothesis unless new evidence changes the analysis.
