# RedStone EVM Connector — public-scope triage (2026-12-15)

## Status
No new, reportable vulnerability confirmed in this iteration. No report submitted and no production system contacted.

## Programme and exact asset
- Programme: RedStone Smart Contracts (HackenProof), shown as Live when checked 2026-12-15.
- Policy/scope: https://hackenproof.com/programs/redstone-smart-contracts
- Exact asset reviewed: https://github.com/redstone-finance/redstone-oracles-monorepo/tree/main/packages/evm-connector/contracts
- Programme scope lists EVM pull-model contracts as Critical-eligible.
- Rules prohibit high-volume scanners, production disruption, out-of-scope testing and external disclosure of vulnerability details. AI-generated reports without a runnable PoC are not accepted. Submission fee is listed as $10; no fee was paid.

## Source snapshot
- Repository: redstone-finance/redstone-oracles-monorepo
- Main-branch head observed: 37fec3e90d01c209373b9344a3a8422ecd54d87a (2026-12-15 18:40 UTC)
- Relevant source blobs:
  - contracts/core/RedstoneConsumerBase.sol — 93bf441d0c7c3dd585a29effe32a88b166437fd5
  - contracts/core/CalldataExtractor.sol — 3c95863c09fd0dac86b2c8dafbcbd20558f569c4
  - contracts/core/RedstoneConsumerNumericBase.sol — 14eb83d3d73209807ee4479c0408db7b216edfcf
  - contracts/core/RedstoneConsumerBytesBase.sol — bdba665ed4a4b4fdd821ab5eba3fa03f56a2a613
  - contracts/libs/SignatureLib.sol — b36e92c137e7c52cc5b73a04a328525ad2b3c98c
  - contracts/core/ProxyConnector.sol — bbac81888333626af9832775052847a78b982abf
  - contracts/mldsa/MLDSASignatureLib.sol — 4d60e514141e9d5eb8f002e722526ac450f01536
  - contracts/mldsa/RedstoneConsumerMLDSANumericBase.sol — a7b0c5d85878ce220fe99d71b80cc88f5e12ee11

## Review performed
- Read the EVM connector security audit guide, README, core parsing/verification contracts, proxy forwarding path, numeric and bytes consumer bases, and ML-DSA consumer path.
- Reviewed package tests and ML-DSA end-to-end test source.
- Checked recent main-branch history. The latest observed commits primarily updated feed manifests and a public monorepo build fix; no contract-specific security fix was established from those commits.
- Audit guide identifies signature reuse, corrupted-package blocking, and stale-data/arbitrage selection as known design considerations. These were not reported as new findings.

## Hypothesis disposition
- Investigated signature and signer-uniqueness invariants, timestamp handling, calldata framing, proxy payload forwarding, and the additive ML-DSA integration.
- One integration caveat is explicitly documented by the project itself; it depends on correct trusted-key provisioning and is not an independent attacker-controlled path in the generic connector. It was therefore not promoted to a finding.
- Other reviewed conditions either have explicit validation, are consumer-integration responsibilities, or lack a demonstrated attacker-controlled path and meaningful impact.

## Reproduction and test record
- Commands executed: none.
- Local checkout/build: not performed.
- Foundry/Hardhat tests: not executed.
- Live RPC, production contracts, testnets and state-changing transactions: not used.
- No PoC created because no novel hypothesis met the threshold for implementation.

## Conclusion
This is a source-level triage record, not a vulnerability report. No qualifying bug was reproduced. Next useful step is a local, isolated harness for any new, independently justified hypothesis, after matching the exact deployed consumer implementation and its signer configuration. Do not publish vulnerability details or contact the programme outside HackenProof.
