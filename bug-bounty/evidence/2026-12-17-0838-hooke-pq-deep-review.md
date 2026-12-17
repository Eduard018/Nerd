# Multi-platform bug bounty iteration — 2026-12-17 08:38 UTC

## Outcome
No confirmed, reproducible, submission-ready vulnerability. No production systems touched, no programme contacted, no fee paid, no report submitted.

## Lead A — BNB Chain / reth-bsc Hooke post-quantum precompiles

- Programme: BNB Chain Bug Bounty
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Exact in-scope asset: https://github.com/bnb-chain/reth-bsc
- Commit: `287abd0dab34405869de8159277fe3038e5013d5` (PR #687)
- Relevant files:
  - `src/evm/precompiles/pq.rs`
  - `src/evm/precompiles/mod.rs`
  - `src/chainspec/parser.rs`
  - `src/hardforks/bsc.rs`
  - `src/node/evm/config.rs`
- Specification: https://github.com/bnb-chain/BEPs/blob/master/BEPs/BEP-736.md (BEP-736, Draft; created 2026-11-13)

### Implementation facts
- ML-DSA-65 verifier at 0x71, fixed gas 9,000.
- SLH-DSA-SHA2-128s verifier at 0x72, fixed gas 30,000.
- Both require exact fixed-length concatenation publicKey || 32-byte message || signature.
- Both use Pure signature verification with empty context, matching BEP-736.
- Invalid encodings, wrong length, trailing bytes and failed signatures return 32-byte zero; valid signatures return 32-byte one.
- Insufficient gas halts OutOfGas.
- Hooke precompile set extends Jenner with the two PQ precompiles.
- Genesis parser accepts hookeTime only when Parlia config exists and requires hookeTime > jennerTime.
- The named testnet chain schedules Hooke at 2026-12-21 06:30 UTC. Named mainnet schedule has no fixed Hooke timestamp yet; parser allows genesis-configured activation. This is not treated as a bug absent an announced mainnet activation.

### Attacker prerequisites / invariant
A caller can invoke the public precompile addresses after Hooke activation. The invariant is deterministic, FIPS-compatible verification and consistent fork activation across clients.

### Hypotheses assessed
1. Fixed gas may underprice attacker-controlled verification: no evidence. Inputs are fixed-size and work per call is bounded; no timing/benchmark or block-gas exploit demonstrated.
2. Missing mainnet Hooke in built-in chain schedule: not a reportable defect absent a required mainnet activation; genesis parser supports configured Hooke and the commit schedules testnet.
3. Signature context/replay: empty context is explicitly specified by BEP-736; application must bind chain/account/nonce in signed message. This is documented design, not a precompile bug.
4. Malformed input panic/consensus divergence: static code uses fallible key/signature parsing and library verification; no panic or cross-client differential reproduced.

### Tests
- Reviewed embedded unit test `hooke_verifies_signatures_at_fixed_gas`, which creates keys/signatures, verifies valid messages, and checks empty/truncated/trailing/wrong-message inputs and OOG.
- No tests were executed in this run. The connected GitHub file API retrieves source but does not execute Rust tests. No local checkout/build was performed.
- Exact test command/output: not run / none.
- No PoC created because no failing behavior was established.

### Duplicate/known issue check
- Searched public issues in `bnb-chain/reth-bsc` for Hooke, MLDSA, SLHDSA and precompile terms. Returned #630 (weekly FAQ) and #625 (Pasteur legacy bridge behavior), neither describes this PQ verification path.
- BNB policy excludes known issues, prior audit findings, DoS-only and issues without security impact.

### Status
Static source/spec review only. No vulnerability. Confidence in rejecting the examined hypotheses: moderate; independent FIPS test vectors and cross-client tests remain outstanding.

## Programme and scope rotation

- Ticko Testnet Web — active HackenProof programme; exact target https://testnet.ticko.xyz. Only this testnet is in scope; mainnet/beta, smart contracts, mobile and third-party services excluded. Access code required through Ticko Discord; use only researcher-owned wallets/accounts/test funds. $1 submission fee noted; not paid. Policy: https://hackenproof.com/programs/ticko-testnet-web
- Hex VDP — Intigriti. Production app https://app.hex.tech expressly prohibited for testing; researcher environment https://bugbounty.hex.tech requires emailing the programme with Intigriti handle and supplies two separate test orgs. No contact/access request made. Policy: https://app.intigriti.com/programs/hex/hex/detail
- Corda Smart Contracts — active HackenProof; exact repo https://github.com/hackenproof-public/corda-protocol-mvp, access request via Discord required; $5 submission fee; private platform-only disclosure. No access request or payment. Policy: https://hackenproof.com/programs/corda-smart-contracts/
- Hostinger Sprint — newly listed Intigriti; seven web assets, $100–$25,000 advertised; full testing rules not independently retrieved this run, so no testing.
- Capable for Confluence — newly listed Bugcrowd; 15 web assets, up to $1,500; no testing without full engagement-specific rules.

## Platform change checks (17 Dec 2026)
- Bug Bounty Tips change feed: Kinepolis Group removed from Intigriti 17 Dec; Monash University scope expanded by 25 assets on Bugcrowd 17 Dec; KAYAK iCal path marked out of scope; Fing no longer listed; Lightspark Spark repository removed 16 Dec; Hostinger Sprint added 16 Dec; FDJ United relisted on YesWeHack 16 Dec.
  https://bugbountytips.org/changes
- New listings feed: Hostinger Sprint (Intigriti, first seen 16 Dec) and Capable for Confluence (Bugcrowd, first seen 15 Dec).
  https://bugbountytips.org/programs/new
- HackerOne holiday freeze: new public launches/new campaigns blocked 3 Dec 2026 through 11 Jan 2027 UTC; pre-booked campaigns may run.
  https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- Excluded Immunefi throughout.

## Run totals
- New confirmed vulnerabilities: 0
- BNB source files fetched and reviewed: 5
- Programme policies checked in detail: Ticko, Hex, Corda, BNB
- Rust tests executed: 0
- Local/fork tests executed: 0
- Production interactions: 0
- Reports submitted: 0

## Next validation priorities
1. Obtain an authorized Ticko testnet invite and use two synthetic researcher-controlled accounts to test cross-account permissions and transaction intent; never touch other users' accounts.
2. If Hex is pursued, use the explicitly provided two-org environment only after the programme grants access; compare API, CLI, MCP and agent authorization boundaries.
3. Obtain authorized Corda source access before code review.
4. For Hooke, run upstream FIPS 204/205 known-answer vectors against exact crate versions and differential-test against the Go BSC implementation before alleging any consensus issue.
