# Aptos Network — consensus LedgerInfo signature-binding review
Date: 2026-12-15
Status: **Known/disclosed issue; do not submit. No local PoC executed.**

## Programme and exact asset
- Programme: Aptos Network, HackenProof, listed active when checked 2026-12-15.
- Policy/scope: https://hackenproof.com/programs/aptos-network
- Exact in-scope target: https://github.com/aptos-labs/aptos-core/tree/mainnet
- Relevant policy: local-only testing; in-scope impact includes consensus/safety violations; DoS without hardfork may be Medium, but network DoS and downstream observer DoS have exclusions. Reports must reproduce against current in-scope mainnet code/configuration.
- Explicitly excluded source subtrees include consensus/src/dag, experimental, keyless/pepper and listed AIPs.

## Branch/version inspected
- Git branch: `mainnet`
- Branch HEAD: `c7f8af62af80bedbf5b4824095fab0be29f9587c`
- HEAD commit date: 2026-09-22, Aptos release v1.49.1 bump.
- File: `consensus/src/pipeline/buffer_item.rs`
- File: `types/src/validator_verifier.rs`
- File: `types/src/ledger_info.rs`

## Observation
At the inspected `mainnet` branch, `BufferItem::add_signature_if_matched` in the `Executed` and `Signed` cases matches only `commit_info` before adding a vote signature to a partial aggregator. `LedgerInfo` contains both `commit_info` and `consensus_data_hash`. The signature status is a cached boolean; the older recovery filter also preserves a signature when `is_verified()` is already true.

This is a message-binding flaw: a BLS signature verified over a LedgerInfo containing a different consensus_data_hash could be admitted into an aggregator whose target LedgerInfo has the same commit_info but a different hash.

## Public known-issue / duplicate check — decisive rejection
Aptos PR #20335 publicly describes this exact vulnerability and its fix:
https://github.com/aptos-labs/aptos-core/pull/20335

The PR description explicitly documents:
- the partial commit_info comparison in Executed/Signed paths;
- the differing consensus_data_hash;
- cached verified status not binding verification to a message;
- recovery-path handling and full-LedgerInfo equality fix;
- regression tests `test_reject_commit_vote_with_mismatched_consensus_data_hash` and `cross_message_signature_does_not_poison_aggregation`.

PR #20335 was closed/merged on 2026-08-20 (per GitHub PR metadata). Therefore this is not a novel or reportable discovery. The source branch inspected appears to retain the old implementation, but the defect and remediation are already publicly disclosed. Do not submit as a new finding.

## Attack preconditions / impact
The known defect requires a validator-authored commit vote with a valid signature over a different LedgerInfo that shares commit_info but differs in consensus_data_hash. The security concern is cross-message signature contamination of commit-certificate aggregation, potentially affecting consensus safety/liveness. This is a source-level impact description from the public fix PR, not a newly reproduced exploit in this run.

## Reproduction
- No local checkout/build/test was performed.
- No command or runtime output exists.
- Source inspection only; do not represent this as a reproduced exploit.

## Competing explanations / limitations
- The inspected mainnet branch HEAD is dated 2026-09-22 and is a release branch. It may not represent the exact currently deployed binary on every validator.
- The public fix PR establishes that maintainers identified and fixed the issue on the main development line; release/backport status for the inspected mainnet branch requires separate confirmation.
- Regardless of apparent branch lag, the exact issue is publicly documented and fails the bounty novelty gate.

## Confidence and disposition
- Confidence that the inspected branch source has the partial-match pattern: high.
- Confidence that this is a new eligible bounty: none; rejected as publicly known.
- Next validation: compare the exact deployed mainnet release/tag and branch backports only to understand patch status, not to repackage the known issue. Move to an unrelated in-scope code path for new research.
