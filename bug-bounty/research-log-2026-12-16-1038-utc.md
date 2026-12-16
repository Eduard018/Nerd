# Bug bounty research log — 2026-12-16 10:38 UTC

## Outcome
No confirmed vulnerability. No PoC or test execution claimed. No report submitted.

## Programme/status intelligence
- Excluded Immunefi from target selection.
- New-programme tracker (figures last changed 2026-12-15): 9 December launches; lists Mezzanine (Sherlock, 2026-12-14), Ticko Testnet Web (HackenProof, 2026-12-09), RedStone Settle (HackenProof, 2026-11-27), Plasma One (Cantina, 2026-11-27), Osero SDK and Swap API (Sherlock, 2026-11-25), BoursoBank (YesWeHack, 2026-11-16), 1Password (Intigriti, 2026-11-13), NoirWallet (HackenProof, 2026-11-13), among others. Aggregator only; confirm rules on official pages before testing.
- HackerOne holiday freeze: 2026-12-03 through 2027-01-11 UTC for new public launches/campaigns; existing campaigns can continue.
- Hinkal official security page says HackenProof bounty ongoing; six audit firms listed (zkSecurity, Zokyo, Quantstamp, Secure3, Hexens, Neodyme). Its official security page directs researchers to report privately, not publicly.
- HackenProof directory listed Hinkal as live, last updated 2026-12-11, up to $10,000; confirm full programme terms in portal before any submission.

## Hinkal source review
Repository: https://github.com/Hinkal-Protocol/Hinkal-Contracts-Circuits
Main HEAD observed: 61b6839aa80fc0c33bfdcde0323753c83cb2ce67
Retrieved source files and blob SHAs:
- contracts/Hinkal.sol — 6f009b99ac8d5180c680263e93deec0a2a760c45
- contracts/HinkalBase.sol — b4b1d0a207abc8674b2b8dd1354833e741c78193
- contracts/HinkalHelper.sol — 6b060b454988b951e52abb2e343f5ddfae3ac0e9
- contracts/Merkle.sol — d4b643cc330bbeb22d44b40c4aaa29bbe985b792
- contracts/Transferer.sol — 148cda63ae865bb8756c7342edd74e08ba6f5e86
- contracts/TransfererBase.sol — 3bd74c6867a7b1ff35d639a987b409d7d5c3ff09
- contracts/MerkleBase.sol — 09c1f678426395beadb5f36915b978feccc0193e
- contracts/VerifierFacade.sol — 119ad8357a70e111aa7519f3749bd7446e34a8c5
- contracts/CircomDataBuilder.sol — 781f5677ea6bf6e57a23daffc6125f19415a1e63
- circuits/MainEVMCircuit.circom — 97cea0904207ab505f8135b2b0e1c5710382fcf7

### Reviewed paths and rejected hypotheses
1. ETH balance delta in Hinkal.transact:
   - Snapshots occur after EVM credits msg.value on entry.
   - Balance delta therefore excludes incoming msg.value; implementation adds msg.value back when computing net ETH movement.
   - Transferer.getERC20OrETHBalance returns address(this).balance.
   - Conclusion: apparent double-counting concern is not a bug; accounting adjustment is necessary.
2. prooflessDeposit:
   - performProoflessDepositChecks enforces matching array lengths, <= MAX_LEAVES_PD, positive amounts, non-empty encrypted outputs.
   - _calcTokenChangesForProoflessDeposit aggregates duplicate token addresses before transfer.
   - _handleTransfersFromProoflessDeposit checks exact received amount; ETH branch subtracts msg.value from pre-balance because value is credited before execution.
   - _createProoflessDepositCommitments creates a commitment per requested entry.
   - No exploit established; fee-on-transfer/rebasing token behavior was not assumed as supported.
3. Nullifier skipping for onChainCreation:
   - HinkalHelper.checkOnchainCreation requires external transaction, amountChanges == 0 and all corresponding input nullifiers == 0.
   - Conclusion: apparent nullifier bypass is constrained by explicit validation; no double-spend demonstrated.
4. Merkle root:
   - rootHashExists requires index in [MINIMUM_INDEX, m_index), nonzero root and exact stored-root match (except empty-tree root == 0).
   - No root substitution demonstrated.
5. VerifierFacade:
   - verifier ID hashes dimensions and externalActionId; missing verifier reverts; owner controls verifier registration.
   - No attacker-controlled verifier selection established.

## Execution record
- GitHub source fetch and static tracing: performed.
- Local fork/build/Foundry/Hardhat/Circom tests: not performed.
- Production interactions: none.
- Testnet interactions: none.
- Reports submitted / fees spent: none.

## Next validation
Construct a local harness from the exact deployed implementation and dependencies; verify deployed bytecode/version and programme scope first. Prioritise cross-checking Solidity/Circom public-input encoding, external-action return UTXO accounting, and hook boundaries. Require a concrete attacker-controlled route and loss/unauthorised spend or privacy impact before promoting any lead.
