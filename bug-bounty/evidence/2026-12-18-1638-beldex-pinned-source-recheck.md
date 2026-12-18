# Multi-platform bug bounty evidence ledger — 2026-12-18 16:38 UTC

## Outcome
No confirmed exploitable/reportable vulnerability this iteration. Beldex exact pinned source was retrieved successfully through the connected GitHub integration, contrary to the prior run's access failure. Static review identified robust controls and documented regression coverage; no local build or PoC was executed.

## Beldex Privacy Token Standard — HackenProof
- Programme: https://hackenproof.com/audit-programs/beldex-audit-contest
- Exact in-scope asset: https://github.com/Beldex-Coin/beldex/tree/feature-privacy-token
- Pinned commit: 51bdf7030e724e7e6defac0c103024432be80188
- Active; 9–30 Dec 2026; up to $40,000; KYC and PoC required; $5 non-refundable fee; private testnets only.
- Page reports 565 submissions and $0 total rewards at lookup; advertised maximum is not evidence of payout.
- Exact pinned tree and source retrieved via connected GitHub integration.

### Source reviewed
- src/cryptonote_core/token_history_utils.cpp
- src/crypto/token_proofs.cpp
- src/cryptonote_basic/token_descriptor_operation_utils.cpp
- tests/TOKEN_SECURITY.md
- .github/workflows/token-security.yml

### Validation and state invariants
validate_tx_token_operations_against_db() enforces tx/operation type correspondence, exactly one token descriptor operation, a ZY input for burns, field-mask and subgroup validation, token-ID derivation, registration fan-out, state loading, amount-commitment binding for register/mint/burn, owner signatures for register/mint/update, and state transitions.

verify_token_amount_commitment() uses a C++ function-try-block and catches attacker-controlled point-decoding/arithmetic exceptions, returning false with a reason. For register/mint it requires the sum of ZY output commitments to equal the TDO amount commitment. Burn is handled through the balance-proof equation.

apply_token_operation_to_state() checks uint64 overflow and cumulative total_minted against total_max_supply. Burn does not reduce total_minted. Update cannot alter total max supply, ticker, full name, decimals or descriptor version; chain-owned current supply is preserved.

apply_tokens_from_block() keeps an in-memory per-token working set, records one pre-block undo entry per token, applies operations sequentially, then persists final states and undo data.

### Known fixes and regression coverage
tests/TOKEN_SECURITY.md documents:
- 1b99cce: cross-typed operations, duplicate descriptors, burn input and emission commitments.
- f9fad1f: scalar canonicality and malformed point handling.
- d3c9773: proof transcript domain separation and legacy-proof rejection.
- 9b1250b: duplicate mint prevention by token ID, including block-template pool handling.
- fca06e0: packed v7 output migration and index consistency.

The document states that some fixtures isolate state validation from full spend validation; the pool fixture does not test network admission end-to-end; migration fixtures do not simulate power loss or LMDB I/O failure. CI configures CMake, builds unit_tests with parallelism 2, runs token_security and two independent BGE vector checks.

### Hypotheses disposition
- Malformed point causing uncaught consensus exception: not supported in inspected path; amount-commitment verification catches exceptions and descriptor validation checks subgroup membership. No crash reproduced.
- Supply inflation via declared amount/output mismatch: composition proof and output commitment sum equality enforced. No exploit established.
- Unauthorized registration/mint/update: owner proof signs prefix hash and all other token proofs. No bypass established.
- Burn resetting supply cap: explicitly prevented; total_minted is not reduced.
- Multiple token operations: exactly one operation per transaction is enforced.

Confidence: no reportable finding; static review only.

### Reproduction status
No local clone/build/test was run. Repository-documented commands (not executed):
```sh
cmake -S . -B build/security -DBUILD_TESTS=ON -DBUILD_DOCUMENTATION=OFF -DCMAKE_BUILD_TYPE=Release -DUSE_LTO=OFF
cmake --build build/security --target unit_tests --parallel 2
ctest --test-dir build/security -R '^token_security$' --output-on-failure
python3 tests/data/check_token_bge_vector.py tests/data/token_bge_v1.txt
python3 tests/data/check_token_bge_vector.py tests/data/token_bge_legacy.txt --legacy
```

## Ticko Testnet Web
- Programme: https://hackenproof.com/programs/ticko-testnet-web
- Exact in-scope target: https://testnet.ticko.xyz
- Researcher-owned wallets/accounts and mock USDT only; cross-account tests must use two researcher-controlled accounts.
- Mainnet beta, other environments, mobile, nodes, smart contracts and third-party services excluded.
- 75 submissions and $0 recorded rewards at lookup; advertised maximum $200,000.
- No invite requested; no app requests sent.

## BNB Chain Hooke
- Official notice: https://docs.bnbchain.org/announce/hooke-bsc/
- Chapel testnet activation scheduled 21 Dec 2026 06:30 UTC.
- BSC-Geth v1.8.3 and Reth-BSC v1.0.1; mainnet activation unscheduled.
- ML-DSA-65 precompile 0x71; SLH-DSA-SHA2-128s precompile 0x72.
- MEV Builder Key Registry configuration takes effect on upgrade independently of hardfork; MEV-enabled nodes need an admission mode configured before restart. Operator configuration, not a demonstrated vulnerability.
- No live/testnet interactions.

## Platform scan
Fresh web search on 18 Dec 2026 covered HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Sherlock, Code4rena, Hats Finance and BNB Chain. Immunefi excluded. Public scope-change tracker reported no new scope additions in its 18 Dec run (last change 17 Dec); examples included NAVI Protocol Web, University of Basel VDP and Monash University assets. No additional candidate was elevated without independent current-scope and source verification.

## Safety and status
- No live production/public-testnet testing.
- No accounts, credentials or real user data accessed.
- No funds moved.
- No report submitted, programme contacted or fee paid.
- Confirmed reportable findings: 0.
- Next step: run the exact pinned Beldex C++ regression suite in a local/private environment if resources permit, then investigate full transaction-admission interactions not covered by existing regression fixtures. Do not repeat documented fixed cases.