package core

import (
    "testing"

    "github.com/ethereum/go-ethereum/common"
    "github.com/ethereum/go-ethereum/core/rawdb"
    "github.com/ethereum/go-ethereum/triedb/pathdb"
    "github.com/stretchr/testify/require"
)

// TestMissingRecoveryCallbackBreaksProposeProofLookup models the persisted
// ProofKeeper sequence when recovery skipped the proposal proof for block 4,
// and the next callback stored block 6 in the next contiguous proof slot.
func TestMissingRecoveryCallbackBreaksProposeProofLookup(t *testing.T) {
    setupTestEnv()
    opts := &proofKeeperOptions{
        enable: true,
        keepProofBlockSpan: 100,
        gcInterval: 3600,
        watchStartKeepCh: make(chan *pathdb.KeepRecord),
        notifyFinishKeepCh: make(chan error),
    }
    keeper := newProofKeeper(opts)
    require.NoError(t, keeper.Start(nil, mockKeeperMetaDB))
    defer func() {
        require.NoError(t, keeper.Stop())
        cleanupTestEnv()
    }()

    // The first valid proposal proof anchors the sequence at block 2 / proof ID 0.
    keeper.putKeeperMetaRecord(&keeperMetaRecord{BlockID: 2, ProofID: 0, KeepInterval: 2})
    require.NoError(t, keeper.putProofDataRecord(&proofDataRecord{
        ProofID: 0, BlockID: 2, StateRoot: common.Hash{},
        Address: common.Address{}, AccountProof: []string{},
    }))

    // Recovery silently omitted block 4. The next generated proof is stored at
    // proof ID 1, although the sequence index expects that slot to represent 4.
    require.NoError(t, keeper.putProofDataRecord(&proofDataRecord{
        ProofID: 1, BlockID: 6, StateRoot: common.Hash{},
        Address: common.Address{}, AccountProof: []string{},
    }))
    keeper.latestBlockID = 6

    _, err := keeper.QueryProposeProof(4, common.Hash{})
    require.ErrorContains(t, err, "actual_block_id=6")
    t.Logf("CONFIRMED: expected proof for L2 proposal block 4 resolves to block 6 and is rejected: %v", err)

    _, err = keeper.QueryProposeProof(6, common.Hash{})
    require.ErrorContains(t, err, "proof is not found")
    t.Logf("CONFIRMED: subsequent proposal block 6 is also unqueryable after the proof-index gap: %v", err)
}
