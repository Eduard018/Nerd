# Multi-platform bug hunt — 2026-12-18 14:38 UTC
## Beldex Privacy Token Standard review (HackenProof)

### Programme / authorization
- Programme: Beldex Audit Contest (HackenProof), active at time checked.
- Scope: `https://github.com/Beldex-Coin/beldex/tree/feature-privacy-token`, exact pinned commit `51bdf7030e724e7e6defac0c103024432be80188`.
- Policy: https://hackenproof.com/audit-programs/beldex-audit-contest
- Official contest description: https://www.beldex.io/blog/beldex-privacy-token-standard-audit-contest-hackenproof-upto-40000-usd-in-rewards
- Contest dates: 2026-12-09 14:00 UTC to 2026-12-30 14:00 UTC.
- Allowed testing: private testnets only. Mainnet and public testnet testing prohibited. No DoS, social engineering, real-user data or service disruption.
- Reward pool advertised up to $40,000; KYC required; PoC required; $5 submission fee (non-refundable). No fee paid and no submission made.

### Exact source retrieved
- Repository tree resolves pinned short commit to `51bdf7030e724e7e6defac0c103024432be80188` (1,339 tree entries).
- `docs/token-privacy.md`
- `tests/TOKEN_SECURITY.md`
- `src/cryptonote_basic/token_descriptor.cpp`
- `src/cryptonote_basic/token_descriptor_operation_utils.cpp`
- `src/crypto/token_proofs.cpp`
- `src/cryptonote_core/token_history_utils.cpp`
- `src/cryptonote_core/blockchain.cpp`
- `src/cryptonote_core/cryptonote_core.cpp`

### Static review observations
1. Token descriptor parsing enforces ticker/name formats, reserves BDX/BELDEX case-insensitively, caps decimals and supply, validates UTF-8, and parses owner as a checksummed wallet address. Consensus state application rejects a null/invalid owner.
2. Token ID derivation uses domain-separated hash-to-point (`"Beldex token id v1"`) rather than publicly known scalar-times-G construction. The source comment explains this is required by the privacy-token balance-proof soundness argument.
3. `verify_token_amount_commitment()` validates a composition proof binding declared amount to token ID and requires the sum of minted zyphora output commitments to equal the TDO amount commitment. Burn is separately routed to the balance proof.
4. Attacker-supplied point decoding is enclosed in exception handling and returns validation failure rather than unwinding consensus processing.
5. Token operation validation restricts allowed fields by operation type, checks subgroup membership and derives a non-null token ID.
6. Privacy model explicitly discloses metadata leakage: token-transaction presence/count and single-input type anonymity limitations. These are design properties, not vulnerabilities.

### Known fixes / duplicate controls
`tests/TOKEN_SECURITY.md` documents regression coverage for:
- `1b99cce`: cross-typed operation pairs, duplicate descriptors, burn input requirement, emission/output commitment matching.
- `f9fad1f`: scalar-order checks across proof families, malformed point handling.
- `d3c9773`: BGE transcript domain separation, legacy-proof rejection, retargeted proof rejection, mixed native/token commitment handling.
- `9b1250b`: duplicate mint detection by token ID and same-token operation-pair exclusion in block templates, including restored pool entries after detach.
- `fca06e0`: packed v7 output migration/reopen/detach/index-reuse regression coverage.

The document explicitly says some fixtures isolate state validation from full spend validation; the pool fixture seeds an input-validation cache through a friend accessor and does not replace end-to-end network admission. It also says the original F0 report is needed to confirm exact historical preconditions. Do not report these documented fixes as new issues.

### Lead assessment
- Candidate: token descriptor / proof / consensus validation.
- Status: static review only; no vulnerability established.
- Attacker prerequisites: attacker can construct and submit a privacy-token transaction with chosen descriptor fields, commitments or proofs. Consensus validation must reject malformed or inconsistent operations without crash, accept only properly bound mint/burn amounts, and preserve cumulative supply.
- Invariant: no token issuance above authorized supply; no cross-typed operation confusion; invalid cryptographic encodings must reject safely; token ID must not expose a known discrete-log relation enabling balance-proof inflation.
- Competing explanation: inspected implementation contains explicit guards and dedicated regression tests for the most obvious failure classes. Several issues are already fixed and documented.
- Confidence: no reportable issue identified from this static pass.
- Next validation: only if proceeding without paying contest fees, build exact commit in an isolated local environment, run the documented `token_security` CTest and independent BGE vectors, then add adversarial integration tests that traverse full transaction validation. Private testnet only if any network-level test is necessary and permitted.

### Reproduction / test record
Documented commands from `tests/TOKEN_SECURITY.md`:
```sh
cmake -S . -B build -DBUILD_TESTS=ON
cmake --build build --target unit_tests -j2
ctest --test-dir build -R '^token_security$' --output-on-failure
python3 tests/data/check_token_bge_vector.py tests/data/token_bge_v1.txt
python3 tests/data/check_token_bge_vector.py tests/data/token_bge_legacy.txt --legacy
```
These commands were NOT executed in this run. No build, test pass, exploit reproduction or runtime result is claimed.

### Other current programme checks
- Ticko Testnet Web: active; only `https://testnet.ticko.xyz`; testnet-only, researcher-owned accounts/wallets and mock USDT. No access or testing performed. https://hackenproof.com/programs/ticko-testnet-web
- Hostinger Sprint (Intigriti): active PoV 2026-11-23 to 2027-01-17; seven listed assets including ai-builder.hostinger.com. No app testing performed. https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- BNB Hooke: Chapel activation 2026-12-21 06:30 UTC; mainnet not scheduled in current release. https://docs.bnbchain.org/announce/hooke-bsc/
- HackerOne: holiday freeze on new public launches through 2027-01-11. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- YesWeHack directory refreshed; listed public programmes include Louis Vuitton, Telenor Sweden, FDJ United, Ezviz, Infomaniak and Kiteworks. https://yeswehack.com/programs
- Bugcrowd: current activity visible on Trello, Web.com, Atlassian and ClickHouse; no new source-level finding established.
- Cantina, Sherlock, Code4rena and Hats Finance checked at directory/search level; no fresh source-qualified lead in this pass.
- Immunefi explicitly excluded.

### Run outcome
- Confirmed reportable vulnerabilities: 0.
- Exact pinned Beldex source tree retrieved and reviewed: yes.
- Source files inspected: 8.
- Local builds/tests executed: 0.
- Live production/public-testnet interactions: 0.
- Fees paid / reports submitted: $0 / 0.
