# Multi-platform bug bounty evidence ledger — 2026-12-18 08:38 UTC

## Run outcome
No confirmed reportable vulnerability. Fresh web searches completed; connected GitHub repository access verified; BNB Chain Hooke post-quantum precompile changes inspected directly through the GitHub connector.

## Lead A — BNB Chain Hooke PQ precompiles

- Programme: BNB Chain Bug Bounty.
- In-scope asset: `bnb-chain/bsc` and `bnb-chain/reth-bsc` client implementations, subject to current scope policy.
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Geth PR: https://github.com/bnb-chain/bsc/pull/3927 (merged 17 Dec 2026).
- Reth PR: https://github.com/bnb-chain/reth-bsc/pull/687 (merged 17 Dec 2026).
- Current Geth source: `core/vm/contracts_pq.go`, `core/vm/contracts_pq_test.go`, `core/vm/contracts.go`, `params/protocol_params.go`.
- Current Reth source: `src/evm/precompiles/pq.rs`, `src/evm/precompiles/mod.rs`, `src/evm/api/mod.rs`, `src/chainspec/parser.rs`.
- Geth and Reth implementations agree on addresses 0x71 (ML-DSA-65, 9,000 gas) and 0x72 (SLH-DSA-SHA2-128s, 30,000 gas), fixed input lengths, 32-byte message, empty context, boolean 32-byte return convention, and fork-gated registration.
- Geth tests cover activation boundary, valid signatures, malformed/truncated/trailing input, modified message and out-of-gas boundary. Reth tests cover valid signatures, malformed/truncated/trailing input, modified message, gas boundary and activation routing.
- A Hashdit bot's earlier PR comment alleged a spec mismatch, but later review states no serious issue; the PR description, merged BEP-736 update and current source align on ML-DSA-65/9,000 and SLH-DSA-SHA2-128s/30,000. Do not repeat that false positive.
- A human PR review on Reth #687 noted that custom genesis parsing accepts `hookeTime` but not Go-BSC's `HookeTime` spelling. This can leave Hooke inactive on a custom Parlia chain when Geth activates it. The reviewer called it non-blocking and suggested a separate follow-up; earlier fork fields share the same parser convention. This is publicly disclosed in the PR review, concerns operator-provided custom genesis configuration rather than canonical BSC, and no independent local reproduction was run. Treat as known/public and do not submit as a new finding without a distinct new premise.
- Confidence: high that the examined precompile interfaces are aligned; no demonstrated vulnerability.
- Next validation: if pursuing the parser observation, first establish that custom-chain genesis compatibility is explicitly bounty-eligible and not already tracked; otherwise deprioritize.

## Lead B — current programme landscape
- HackenProof currently lists Ticko Testnet Web (up to $200,000), RedStone Settle (up to $50,000), Current Smart Contracts (up to $15,000), Rhea Finance (up to $250,000), and Corda Smart Contracts (up to $20,000). Fresh listing: https://hackenproof.com/programs/
- RedStone Settle policy prohibits DoS, requires own accounts, a runnable PoC, reporting within 24 hours, and communication exclusively through HackenProof: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp.md
- YesWeHack current public listing: Louis Vuitton, Telenor Sweden, FDJ United, Ezviz, Infomaniak, Kiteworks and Tencent. https://yeswehack.com/programs
- Aikido Intigriti programme is active; only `app.aikido.dev` is in scope, `*.aikido.dev` is explicitly out of scope; trial account must use an @intigriti.me address and automation is capped at 5 req/s. No account or testing performed: https://app.intigriti.com/programs/aikido/aikido/detail
- Bugcrowd activity: ClickHouse had accepted reports on 11, 13 and 14 Dec; Web.com had an accepted report on 17 Dec. No testing performed.
- HackerOne holiday freeze continues through 11 Jan 2027: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- BNB Chain release v1.8.3 schedules Hooke for Chapel testnet 21 Dec 2026 06:30 UTC; no mainnet activation in this release: https://www.bnbchain.org/en/releases
- BNB Chain policy prohibits automated/AI-generated reports; any eventual report must be independently authored and comply with the policy.
- Immunefi excluded as instructed. Code4rena closure and no fresh verified Sherlock/Hats target recorded.

## Execution record
- GitHub connector: connected repository `Eduard018/Nerd` verified.
- Geth source files fetched: 4.
- Reth source files fetched: 4.
- Cross-client source review: completed statically.
- Local builds: 0.
- Local exploit tests: 0.
- Production interactions: 0.
- Reports submitted: 0.
- Fees/spend: $0.

## Conclusion
No reportable vulnerability confirmed. The Hooke parameter mismatch alert is a stale/incorrect automated review claim; the live merged code and release descriptions align. The custom-genesis key-case discrepancy is already publicly noted in the PR review and is limited to custom chain configuration, so it is not advanced as a new bounty finding.
