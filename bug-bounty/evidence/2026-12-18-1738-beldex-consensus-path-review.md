# Multi-platform bug hunt — 2026-12-18 17:38 UTC

## Outcome
No confirmed reportable vulnerability. Beldex pinned source was successfully retrieved through the connected GitHub integration this run; the earlier access blocker is resolved. Static review only; no build or exploit test was run.

## Lead A — Beldex Privacy Token Standard
- Programme: HackenProof Beldex Audit Contest, active 9–30 Dec 2026; max advertised pool $40,000.
- Scope: `Beldex-Coin/beldex/tree/feature-privacy-token`, pinned commit `51bdf7030e724e7e6defac0c103024432be80188`.
- Policy: https://hackenproof.com/audit-programs/beldex-audit-contest
- Scope/policy evidence: https://hackenproof.com/audit-programs/beldex-audit-contest.md
- Rules: private testnets only; no mainnet or public testnet; no DoS/social engineering; PoC required; KYC and $5 non-refundable submission fee.
- Source retrieved at exact commit:
  - `src/cryptonote_core/token_history_utils.cpp` (blob `56400026c03e0323a67f4c5ced7e7179746f384c`)
  - `src/crypto/token_proofs.cpp` (blob `d588b94d5854959b4e1d5dfb87dd715644e1901a`)
  - `src/cryptonote_basic/token_descriptor_operation_utils.cpp` (blob `17633d33fe4c927f15bd5943ff601983525a5692`)
  - `src/ringct/rctSigs.cpp`
  - `src/ringct/rctSigs.h`
  - `tests/TOKEN_SECURITY.md`
  - `src/cryptonote_core/blockchain.cpp`
- Paths reviewed: token amount-commitment proof; descriptor operation validation; state transitions for register/mint/burn/update; ownership proof binding; HF22 proof message construction.
- Invariants checked: cumulative minted amount never exceeds max supply; burns do not reopen mint headroom; owner signature binds transaction prefix and all non-ownership token proofs; amount commitment binds declared amount to sum of ZY output commitments; burn is checked against balance proof; malformed point arithmetic in amount commitment verifier is caught and rejected.
- Potential lead considered and rejected: ownership-message helper deliberately excludes all ownership-proof variants, while validation accepts any valid owner proof among them. This permits adding extra ownership-proof variants without changing the signed message, but no unauthorized signature, changed prefix/output, theft, or meaningful attacker impact was demonstrated. At most this suggests proof/transaction-hash malleability and is not reportable on current evidence.
- Known issues: `tests/TOKEN_SECURITY.md` documents fixes for cross-typed operations/duplicate descriptors, scalar canonicality and malformed points, proof transcript domain separation/legacy proof rejection, duplicate mint prevention, and output migration/index consistency. Do not resubmit these.
- Reproduction: none. Commands not run. Exact project regression commands documented by project:
  ```sh
  cmake -S . -B build -DBUILD_TESTS=ON
  cmake --build build --target unit_tests -j2
  ctest --test-dir build -R '^token_security$' --output-on-failure
  python3 tests/data/check_token_bge_vector.py tests/data/token_bge_v1.txt
  python3 tests/data/check_token_bge_vector.py tests/data/token_bge_legacy.txt --legacy
  ```
- Confidence: static review of retrieved source only; no reproduced bug.
- Next step: run the exact pinned commit's tests in an isolated local checkout, then trace full transaction-admission and block-application call order. Private testnet only if any network testing is later needed and expressly permitted.

## Lead B — RedStone Settle
- Programme: HackenProof RedStone Settle Smart Contracts, API, Webapp; active.
- Scope/policy: https://hackenproof.com/programs/redstone-settle-smart-contracts-api-webapp
- Advertised maximum: $50,000; PoC and 100 reputation points required; $5 submission fee.
- Programme asks whether correctly configured SNAP contracts can lose funds with privileged roles behaving honestly. Controls include feed freshness, price ceiling, exposure cap, USDC depeg, sanctions and pause.
- No source retrieval or PoC in this run; retained as a fresh financial-integrity candidate, not a finding.

## Lead C — BNB Chain Hooke
- Official announcement: https://docs.bnbchain.org/announce/hooke-bsc/
- Chapel testnet activation: 21 Dec 2026 06:30 UTC; BSC-Geth v1.8.3 and BSC-Reth v1.0.1.
- Mainnet target mid-to-late Jan 2027, exact time not announced. Post-quantum verification is opt-in.
- No testnet interaction or exploit test performed.

## Platform sweep
Fresh web searches checked HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Code4rena, Sherlock, Hats Finance and BNB Chain. Immunefi excluded. Useful changes: HackenProof lists Beldex contest through 30 Dec; RedStone Settle remains active; Ticko Testnet Web remains listed, last updated 16 Dec; YesWeHack Hacktivity shows new reports dated 18 Dec. Code4rena closure unchanged. No new verified finding identified.

## Execution ledger
- Confirmed reportable vulnerabilities: 0
- Exact Beldex pinned source retrieved: yes
- Source files examined: 6 principal files plus regression documentation
- Local build/tests executed: 0
- Exploit tests executed: 0
- Production/public-testnet interactions: 0
- Reports submitted / programmes contacted / fees paid: 0 / 0 / $0

No report submitted. No live or public testnet testing performed.