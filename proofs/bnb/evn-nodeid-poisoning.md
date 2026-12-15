This PoC tests two linked effects: StakeHub accepts an arbitrary NodeID under validator authorization without a NodeID proof-of-possession, and the BSC client classifies any connected peer with a matching on-chain NodeID as EVN, excluding EVN peers from transaction gossip recipients.
The client test now imports the common address package used by the on-chain validator map.

Added a third fork test: the victim validator cannot remove a NodeID registered under the attacker's validator record.

Client test now logs the peer's EVN classification and whether it remains in the actual transaction gossip recipient set.
