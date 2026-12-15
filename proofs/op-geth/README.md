# op-geth pathdb recovery / withdrawal proof gap

Pinned in-scope repository: `bnb-chain/op-geth`
Source commit: `9ee47798d0a675a4ecf1740a38eed9b235ad1123`

Hypothesis:
- `triedb/pathdb/journal.go:loadLayers` falls back to reconstructing NodeBufferList from freezer state history when a journal cannot be loaded.
- `recoverNodeBufferList` reconstructs all recovered layers and calls `nbl.diffToBase()`.
- In the current implementation, the recovery-created `nodebufferlist` has no `keepFunc`; `newNodeBufferList` installs the callback only after `recoverNodeBufferList` returns.
- `diffToBase` invokes `keepFunc` before folding eligible proposal-boundary layers into the base buffer. Therefore an eligible boundary layer that gets folded during recovery can be removed without generating a `KeepRecord`.
- `core/ProofKeeper` uses those callbacks to write account proofs for the L2-to-L1 Message Passer. Its index is contiguous by proposal interval; a missing middle proof shifts the next saved proof into the missing proof ID, and QueryProposeProof detects a block-ID mismatch.

Tests:
1. A pathdb production-code fixture reconstructs five state histories with a 2-block proposal interval. It checks that recovered base reaches block 4, retained layers are reduced to 3, and no callback was emitted for eligible proposal block 4.
2. A ProofKeeper test exercises the production proof index and query path with a missing block-4 proof followed by block 6. It should show block 4 resolving to block 6's proof (mismatch) and block 6 resolving to a missing proof.

These are local unit/regression reproductions only. They do not contact a live network. A full mainnet-fork reproduction and verification that a real op-proposer/withdrawal flow is blocked are still required before any bounty submission.

PoC branch updated with a second test covering ProofKeeper's block-ID/index mismatch behavior.

Recovery test fixture now starts at persisted state ID 2 so the missing callback is a middle proposal boundary (block 4), matching the ProofKeeper index-gap test.

Fixed uint64 typing in the recovery fixture; rerunning upstream tests.

Fixture now prepopulates the full freezer range and sets persisted state ID 2, matching recovery's startStateID=3.
