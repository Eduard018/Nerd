from pathlib import Path

path = Path("triedb/pathdb/nodebufferlist_test.go")
s = path.read_text()
s += r"""

// TestRecoveryDropsEligibleKeepNotification reproduces the recovery gap introduced
// when recoverNodeBufferList calls diffToBase before newNodeBufferList restores keepFunc.
// With five recovered histories and a two-block proposal interval, recovery folds the
// interval ending at block 4 into base, but emits no KeepRecord for block 4.
func TestRecoveryDropsEligibleKeepNotification(t *testing.T) {
    const (
        firstBlock = 3
        lastBlock  = 7
        persistedID = 2
        wpBlocks  = 2
        limit     = 1024 * 1024
    )

    freezer, err := rawdb.NewStateFreezer(t.TempDir(), false, true)
    if err != nil {
        t.Fatalf("open state freezer: %v", err)
    }
    defer freezer.Close()

    db := rawdb.NewMemoryDatabase()
    rawdb.WritePersistentStateID(db, persistedID)

    parent := types.EmptyRootHash
    for i := uint64(firstBlock); i <= uint64(lastBlock); i++ {
        root := testutil.RandomHash()
        h := newHistory(root, parent, i, randomStateSet(1), randomTrieNodes(1))
        accountData, storageData, accountIndex, storageIndex, trieNodes := h.encode()
        rawdb.WriteStateHistoryWithTrieNodes(
            freezer, i, h.meta.encode(), accountIndex, storageIndex, accountData, storageData, trieNodes,
        )
        parent = root
    }

    notified := make(chan *KeepRecord, 16)
    keepFunc := func(record *KeepRecord) { notified <- record }

    nbl, err := newNodeBufferList(
        db, limit, nil, 0, wpBlocks, keepFunc, freezer, true, false,
    )
    if err != nil {
        t.Fatalf("recover node buffer list: %v", err)
    }

    // The callback is installed after recovery, but block 4 has already been
    // merged into the base buffer and is no longer present in the retained layers.
    if nbl.base.block != 4 {
        t.Fatalf("recovery base ends at block %d, want block 4", nbl.base.block)
    }
    if nbl.count != 3 {
        t.Fatalf("recovered retained layer count = %d, want 3", nbl.count)
    }

    for len(notified) > 0 {
        record := <-notified
        if record.BlockID == 4 {
            t.Fatalf("unexpected callback for block 4: the test should expose the lost callback")
        }
    }
    t.Logf(
        "CONFIRMED: recovery folded proposal boundary block 4 into base without invoking keepFunc; base.block=%d retained_layers=%d",
        nbl.base.block, nbl.count,
    )

    // Stop the background loop cleanly. Remaining retained records are unrelated
    // to the already-folded block 4.
    close(nbl.stopCh)
    <-nbl.waitStopCh
}
"""

path.write_text(s)
print("Injected pathdb recovery callback-loss reproduction")
