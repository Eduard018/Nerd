# Multi-platform bug bounty evidence ledger — 2026-12-18 09:38 UTC

## Outcome
No confirmed reportable vulnerability. Fresh web searches completed; GitHub connector used to retrieve exact BSC-Geth v1.8.3 and Reth-BSC v1.0.1 Hooke sources and the previous research ledger. No local build or exploit test was run.

## Lead A — BNB Chain Hooke BEP-736 cross-client review

- Programme: BNB Chain Bug Bounty.
- Scope/policy: https://bugbounty.bnbchain.org/scope-policy
- Official Hooke timeline: https://docs.bnbchain.org/announce/hooke-bsc/
- Official 17 Dec announcement: https://www.bnbchain.org/en/blog/introducing-hooke-hardfork-testnet-changes-post-quantum-security
- Geth release: https://github.com/bnb-chain/bsc/releases/tag/v1.8.3 (17 Dec 2026; Chapel testnet activation 21 Dec 2026 06:30 UTC; no mainnet activation scheduled in this release).
- Reth companion release: v1.0.1.

### Exact source retrieved through connected GitHub
- bnb-chain/bsc v1.8.3:
  - core/vm/contracts_pq.go (blob 17680205b788a2d543bc7f0ff752496f7c5730ec)
  - core/vm/contracts_pq_test.go (blob 94851ce96b7e1b8eb6bb37909f12f6843c4be877)
  - core/vm/contracts.go
  - params/protocol_params.go
- bnb-chain/reth-bsc v1.0.1:
  - src/evm/precompiles/pq.rs (blob fe61e9fa8253b4e1842eef3b3ad49e8c1ab525e5)
  - src/evm/precompiles/mod.rs
  - src/chainspec/parser.rs

### Source-level comparison
Both implementations expose:
- 0x71 ML-DSA-65, fixed gas 9,000.
- 0x72 SLH-DSA-SHA2-128s, fixed gas 30,000.
- ML-DSA public key 1,952 bytes; message 32 bytes; signature 3,309 bytes.
- SLH public key 32 bytes; message 32 bytes; signature 7,856 bytes.
- Exact total inputs: 5,293 and 7,920 bytes.
- Empty context for both algorithms.
- Boolean result as a 32-byte word (1 for valid, zero for invalid).
- Fixed gas charged even for malformed or invalid signatures; out-of-gas below the fixed cost.

Geth tests cover fork activation boundary, valid signatures, malformed/truncated/trailing input, modified message, and out-of-gas. Reth tests cover valid signatures, malformed/truncated/trailing input, modified message, gas boundary, and fork activation routing in associated precompile modules.

No mismatch was identified in the retrieved verification routines.

### Configuration discrepancy (not advanced)
Reth src/chainspec/parser.rs reads only JSON key hookeTime and requires parlia object and a preceding jennerTime. A previously surfaced reviewer comment says Geth accepts HookeTime as well. This discrepancy is already publicly noted in the Reth PR review, is limited to custom operator-supplied genesis configuration, and has no demonstrated attacker-controlled path or bounty-eligible impact. Do not report as a new finding.

### Threat model / impact
No unauthenticated attacker-controlled route was established to influence node genesis configuration. No signature forgery, cross-client consensus divergence under canonical chain configuration, funds loss, or unauthorized authorization was demonstrated.

### Reproduction
No local reproduction performed. No build or tests run. Exact source files retrieved via GitHub connector only. Existing tests were read but not executed.

### Known issue / competing explanations
The custom-genesis key spelling observation is already public in PR review and is a node-operator configuration compatibility issue. The previous alleged algorithm/parameter mismatch was stale; current source and official release documentation align.

### Confidence
High confidence that the retrieved routines align on lengths, context, gas and return convention. No vulnerability established.

## Current programme refresh (18 Dec 2026)
- Ticko Testnet Web — active HackenProof programme; exact in-scope target https://testnet.ticko.xyz; max advertised $200,000; PoC required; $1 submission fee; test only own accounts/wallets/mock USDT; mainnet beta and other environments expressly out of scope. Rules: https://hackenproof.com/programs/ticko-testnet-web
- Hostinger Sprint — Intigriti active 23 Nov 2026–17 Jan 2027; seven assets, including ai-builder.hostinger.com; account registration and coupon process described in policy; automation max 5 req/sec; no testing performed. https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- HackerOne December holiday freeze on new public launches/private-to-public transitions runs 3 Dec 2026–11 Jan 2027; pre-booked campaigns can continue. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- New programme landscape refreshed across HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Sherlock, Code4rena, Hats Finance and BNB Chain.
- Immunefi remains excluded.
- Code4rena closure remains confirmed; no newly verified active Sherlock or Hats Finance candidate selected in this pass.

## Execution record
- Connected GitHub repository Eduard018/Nerd: branch created and ledger committed in this run.
- BSC source files fetched: 4.
- Reth-BSC source files fetched: 4.
- Cross-client static review: completed.
- Local builds: 0.
- Local exploit tests: 0.
- Production/testnet interactions: 0.
- Reports submitted: 0.
- Fees/spend: $0.

## Conclusion
No reportable vulnerability confirmed. Hooke's current Go and Rust implementations agree on the inspected precompile interface and verification behavior. The custom-genesis parser discrepancy is public, operator-controlled and unsupported as an attacker-driven security impact. Next meaningful work is an authorized local cross-client harness that feeds the same valid and invalid vectors through both implementations and compares results; no claims of test execution should be made until that is actually run.
