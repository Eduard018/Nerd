# Multi-platform bug bounty research — 2026-12-16 13:38 UTC

## Outcome
No new reportable vulnerability confirmed. No report submitted and no live system touched.

## Programme and authorization
- Programme: BNB Chain Bug Bounty
- Official scope/policy: https://bugbounty.bnbchain.org/scope-policy
- Official VRC: https://bugbounty.bnbchain.org/vrc
- Asset: `bnb-chain/bsc-genesis-contract` (explicitly listed under BNB Smart Chain smart contracts).
- Policy requirements: source-level attack scenario, impact, affected components, reproduction and PoC; known issues and issues without security impact excluded. AI-generated/bulk reports prohibited.
- Immunefi excluded.

## Source baseline
- Repository: https://github.com/bnb-chain/bsc-genesis-contract
- Default-branch HEAD retrieved: `84641812a013eda1593e058aeed4dc116c7746eb`
- HEAD commit date: 2026-09-11T10:55:53Z; message reverts PaymentLane addition.
- Important: this repository snapshot is not recent (September 2026); do not represent it as a December source update.
- Current BSC client history separately showed December commits, but this iteration did not trace a new BSC-client vulnerability.

## Review performed
- `contracts/StakeHub.sol`: validator creation, agent mapping, key rotation, delegate, undelegate, redelegate, claim/claimBatch, slash paths, NodeID registration and removal, `_claim`, `_bep563MsgSender`.
- `contracts/StakeCredit.sol`: delegate, undelegate, unbond, claim queue, reward distribution, slash, share/pooled-BNB conversions.
- `contracts/SlashIndicator.sol`: finality violation evidence, BLS signature verification, double-sign evidence, reward and slash sequencing.
- `contracts/TokenHub.sol`: deprecated cross-chain functions, token recovery lock/cancel/withdraw.
- Existing tests: `test/StakeHub.t.sol`, `test/SlashIndicator.t.sol`, `test/ValidatorSet.t.sol`.
- README and Foundry config reviewed. Project test command is `forge test --fork-url ${archive_node_rpc}`; tests require Foundry dependencies and archive RPC.

## Lead ledger

### A. StakeCredit unbond request lifecycle
- Source: `contracts/StakeCredit.sol`, `undelegate`, `unbond`, `claim`, `_unbondRequests`, `_unbondRequestsQueue`, `_unbondSequence`.
- Observation: claimed requests are popped from the per-delegator queue but the mapping record is not deleted. Sequence-derived hashes make later requests distinct; no reuse/collision path demonstrated.
- Attacker preconditions: none established.
- Impact: none established.
- Classification: static review / rejected false positive.

### B. Consensus and vote-key rotation / slashing
- Source: `contracts/StakeHub.sol` functions `editConsensusAddress`, `editVoteAddress`, `maliciousVoteSlash`, `doubleSignSlash`, `_bep563MsgSender`; `contracts/SlashIndicator.sol` evidence submission.
- Existing test `testRotatedConsensusAddressCannotManageNodeIDs` explicitly asserts old consensus mapping remains for slash/reward resolution but cannot authorize validator-admin actions.
- Existing test `testDoubleSignSlashEvictsAfterConsensusKeyRotation` documents the post-rotation eviction case.
- The stale-key path is therefore an intentional compatibility/security design with regression coverage, not a new bypass.
- Classification: rejected / already covered by repository tests.

### C. Finality violation evidence and reward
- Source: `contracts/SlashIndicator.sol`, `submitFinalityViolationEvidence`, `_verifyBLSSignature`, then `StakeHub.maliciousVoteSlash`.
- BLS signatures are checked against monitored vote address; slash requires a currently mapped validator and per-period felony cap. No forged-evidence or unauthorized slash route established.
- Classification: static review only.

### D. Token recovery timelock
- Source: `contracts/TokenHub.sol`, `recoverBCAsset`, `_lockRecoverToken`, `cancelTokenRecoverLock`, `withdrawUnlockedToken`.
- Public issue #701 (created 2026-11-10) describes a phishing-induced compromised-wallet recovery scenario and asks about dispute/cancellation process. It does not demonstrate a contract exploit; recovery is privileged through TokenRecoverPortal and the seven-day lock is an intended mechanism.
- URL: https://github.com/bnb-chain/bsc-genesis-contract/issues/701
- Classification: policy/design concern, not a bounty vulnerability; do not submit as exploit.

## Reproduction and execution record
- GitHub connector fetched repository metadata, contract files, tests, README and config.
- Source inspection was performed on retrieved files.
- Attempted local clone:
  `git clone --depth 1 https://github.com/bnb-chain/bsc-genesis-contract.git /tmp/bsc-genesis-contract`
  Output: `fatal: unable to access 'https://github.com/bnb-chain/bsc-genesis-contract.git/': Could not resolve host: github.com`
- Consequently no Foundry build, unit test, fork test or PoC was run.
- No exact test output exists; do not claim execution.

## Platform scan (16 Dec 2026)
- HackerOne: holiday freeze for new public launches runs 3 Dec 2026–11 Jan 2027; already-live programmes can continue.
- Intigriti: public directory changes/re-listings reviewed; scope and eligibility need individual confirmation.
- Cantina: current public listing snapshot reviewed; no new contract asset source validated in this run.
- Bugcrowd: Capable for Confluence listing newly seen 15 Dec; exact scope not investigated.
- YesWeHack: EZVIZ public listing updated 16 Dec; 21 scopes, $1–$1,000 advertised range; no device/account testing performed.
- HackenProof: December listings reviewed; no new contract target selected.
- Sherlock: Mezzanine remains a recent listing but not retested.
- Code4rena: no fresh qualifying target/source validated.
- Hats Finance: no fresh qualifying target/source validated.
- BNB Chain: selected target above; official policy and VRC retrieved.
- Immunefi: explicitly excluded.

## Next validation step
If continuing BNB research, obtain a locally cloneable exact source baseline and dependencies, run the repository's Foundry suite on a local-only harness, then focus on differential invariants across stake-credit share conversion, redelegation fee accounting, and validator key rotation. No candidate should be submitted without a new attacker-controlled path, reproducible impact and current in-scope source confirmation.
