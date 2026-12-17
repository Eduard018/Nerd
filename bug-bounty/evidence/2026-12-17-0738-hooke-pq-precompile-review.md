# Multi-platform bug bounty research — 2026-12-17 07:38 UTC

## Run outcome

No confirmed, submission-ready vulnerability. A fresh consensus-critical code change was reviewed in the official BNB Chain in-scope client. Static review found no defect; runtime conformance tests were not executed.

## Lead A — BNB Chain Reth-BSC Hooke post-quantum precompiles

- Programme: BNB Chain Bug Bounty.
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Exact in-scope asset: https://github.com/bnb-chain/reth-bsc
- New commit: `287abd0dab34405869de8159277fe3038e5013d5`
- Commit: https://github.com/bnb-chain/reth-bsc/commit/287abd0dab34405869de8159277fe3038e5013d5
- Related standard: https://github.com/bnb-chain/BEPs/blob/master/BEPs/BEP-736.md
- BEP-736 blob SHA retrieved through GitHub: `8af7c397e494dde354101df490dd54c419750983`.
- Activation configured in the commit: Hooke timestamp 1797834600 (2026-12-21 06:30:00 UTC); BSC testnet config uses a separate timestamp.
- Affected implementation paths visible in commit diff:
  - `crates/evm/src/precompiles/pq.rs` (new PQ verification precompiles; confirm exact path at checkout before line-level citation).
  - EVM precompile registry: `build_hooke_precompiles()`, `hooke_traced()`, `traced_precompiles_for_spec()`.
  - Hardfork activation: `BscHardfork::Hooke`, `is_hooke_active_at_timestamp()`, `revm_spec_by_timestamp_and_block_number()`.
  - Genesis configuration: `add_hardforks_to_chainspec()`.
- Implemented addresses: 0x71 MLDSA65VERIFY; 0x72 SLHDSASHA2128SVERIFY.
- Input: public key || exactly 32-byte message || signature. ML-DSA-65 sizes: 1952 + 32 + 3309 = 5293 bytes. SLH-DSA-SHA2-128s: 32 + 32 + 7856 = 7920 bytes.
- Output: 32-byte word 1 on successful verification, 0 for invalid/malformed input. Out-of-gas when supplied gas is below the fixed cost.
- Gas: 9000 and 30000 respectively.
- Static lead considered: underpriced or malformed-input verification could create consensus or resource problems.
- Competing explanation / rejection: BEP-736 current draft matches the implementation's algorithms, addresses, fixed input format, empty context, output semantics and gas values. The 32-byte message makes fixed gas consistent with the stated interface. The code rejects non-exact input lengths and the commit adds tests for valid signatures, malformed/truncated/trailing-byte input, altered message and insufficient gas. No concrete consensus divergence or exploitable path was demonstrated.
- Attacker prerequisites: any transaction caller can invoke precompiles after Hooke activation; no privileged role required. This alone is intended functionality.
- Known-issue/duplicate check: compared directly against current BEP-736; no known issue found in sources checked.
- Reproduction: not run. No command or test output exists for this run. GitHub commit diff and BEP source were retrieved through connected GitHub; combined commit status returned an empty status list.
- Confidence: low for vulnerability; high that the inspected implementation matches the current BEP-736 text.
- Next validation: obtain a local checkout and run the exact crate tests; compare against official FIPS 204/205 test vectors and an independent implementation; test all malformed encoding edge cases and cross-client byte-for-byte behavior before raising any issue.

## Programme and platform checks

- BNB Chain: current official policy and repository scope checked. Policy prohibits DoS-only findings, known issues and AI-generated reports. Any eventual report must be the researcher's own independent analysis.
- HackerOne: December 2026 changelog says new public launches/campaigns are frozen through 2027-01-11 UTC; pre-booked campaigns may continue.
- Current Finance / HackenProof: programme remains live; updated 2026-12-16, $100–$15,000 advertised range. No source checkout or deployed-bytecode correspondence obtained; no test.
- Ticko Testnet Web / HackenProof: remains listed live, maximum advertised $200,000; no access code or researcher environment used.
- New listings: Capable for Confluence (Bugcrowd; first seen 2026-12-15, 15 web assets, up to $1,500); Hostinger Sprint (Intigriti; first seen 2026-12-16, seven web assets, $100–$25,000). Full rules were not retrieved for a safe test plan, so no probing.
- Hex VDP / Intigriti: exact safe environment rules retrieved. Testing environment access requires emailing the programme and receiving two enterprise org accounts; no contact or access request was made. Production app explicitly prohibited.
- Broad platform review: HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof, Code4rena, Sherlock, Hats Finance and BNB Chain public listings/changes checked. Immunefi excluded.

## Execution ledger

- Source/metadata retrieval: BNB Reth-BSC commit diff and BEP-736 source retrieved via connected GitHub.
- Local builds: 0.
- Exploit tests: 0.
- Fork tests: 0.
- Production interactions: 0.
- Reports submitted: 0.
- Deposits/fees paid: 0.

No PoC is claimed. No vulnerability is being recommended for submission.
