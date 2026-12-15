package eth

import (
    "testing"

    "github.com/ethereum/go-ethereum/common"
    ethproto "github.com/ethereum/go-ethereum/eth/protocols/eth"
    "github.com/ethereum/go-ethereum/p2p"
    "github.com/ethereum/go-ethereum/p2p/enode"
)

// TestOnChainRegisteredThirdPartyNodeIDExcludedFromTransactionGossip reproduces
// the client-side effect of a validator registering a peer ID it does not own.
//
// EVN identification is based only on matching the connected peer's NodeID
// against the flattened on-chain validator registry. BroadcastTransactions
// obtains its recipient set exclusively from allNonEVNPeers().
func TestOnChainRegisteredThirdPartyNodeIDExcludedFromTransactionGossip(t *testing.T) {
    var victimID, ordinaryID enode.ID
    victimID[0] = 0xA1
    ordinaryID[0] = 0xB2

    makePeer := func(id enode.ID, name string) *ethproto.Peer {
        p2pPeer := p2p.NewPeer(id, name, nil)
        return ethproto.NewPeer(ethproto.ProtocolVersions[0], p2pPeer, nil, nil, nil)
    }

    victim := makePeer(victimID, "unrelated-third-party-peer")
    defer victim.Close()
    ordinary := makePeer(ordinaryID, "ordinary-peer")
    defer ordinary.Close()

    ps := newPeerSet()
    ps.peers[victim.ID()] = &ethPeer{Peer: victim}
    ps.peers[ordinary.ID()] = &ethPeer{Peer: ordinary}

    // This simulates what the client receives after any validator places
    // victimID in StakeHub.getNodeIDs(...). No ownership proof is represented
    // or checked in the on-chain data consumed by enableEVNFeatures.
    ps.enableEVNFeatures(map[common.Address][]enode.ID{
        common.HexToAddress("0x000000000000000000000000000000000000beef"): {victimID},
    }, nil)

    if !victim.EVNPeerFlag.Load() {
        t.Fatal("registered third-party peer was not classified as EVN")
    }
    if ordinary.EVNPeerFlag.Load() {
        t.Fatal("unregistered control peer was unexpectedly classified as EVN")
    }

    recipients := ps.allNonEVNPeers()
    if len(recipients) != 1 {
        t.Fatalf("transaction gossip recipients = %d, want 1 (ordinary peer only)", len(recipients))
    }
    if recipients[0].NodeID() != ordinaryID {
        t.Fatalf("transaction gossip recipient = %s, want ordinary peer %s", recipients[0].NodeID(), ordinaryID)
    }

    victimIncluded := false
    for _, recipient := range recipients {
        if recipient.NodeID() == victimID {
            victimIncluded = true
        }
    }
    t.Logf("on-chain NodeID match classified unrelated peer as EVN: %t", victim.EVNPeerFlag.Load())
    t.Logf("transaction gossip recipient count: %d; unrelated peer included: %t", len(recipients), victimIncluded)
}
