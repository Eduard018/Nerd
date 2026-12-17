# Multi-platform bug bounty iteration — 2026-12-17 08:38 UTC

## Outcome
No confirmed, reproducible, submission-ready vulnerability. No production systems touched, no programme contacted, no fee paid, no report submitted.

## Lead A — BNB Chain / reth-bsc Hooke post-quantum precompiles

- Programme: BNB Chain Bug Bounty
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Exact in-scope asset: https://github.com/bnb-chain/reth-bsc
- Commit: `287abd0dab34405869de8159277fe3038e5013d5` (reth-bsc PR #687)
- Relevant files:
  - `src/evm/precompiles/pq.rs`
  - `src/evm/precompiles/mod.rs`
  - `src/chainspec/parser.rs`
  - `src/hardforks/bsc.rs`
  - `src/node/evm/config.rs`
- Specification: https://github.com/bnb-chain/BEPs/blob/master/BEPs/BEP-736.md (Status Draft, created 2026-11-13)

### Implementation facts
- ML-DSA-65 verifier at 0x71, fixed gas 9,000.
- SLH-DSA-SHA2-128s verifier at 0x72, fixed gas 30,000.
- Both require exact fixed-length concatenation publicKey || 32-byte message || signature.
- Both use Pure signature verification with empty context.
- Invalid encodings, wrong length, trailing bytes and failed signatures return 32-byte zero; valid signatures return 32-byte one.
- Insufficient gas halts OutOfGas.
- Hooke precompile set extends Jenner with the two PQ precompiles.
- Genesis parser accepts hookeTime only when Parlia config exists and requires hookeTime > jennerTime.
- Named testnet chain schedules Hooke at 2026-12-21 06:30 UTC. Named mainnet schedule has no fixed Hooke timestamp; parser allows genesis-configured activation.

### Cross-client / specification check (new this run)
- Go-BSC PR #3927 is open (not merged), targets master, and describes ML-DSA-65 at 0x71 / 9,000 gas and SLH-DSA-SHA2-128s at 0x72 / 30,000 gas: https://github.com/bnb-chain/bsc/pull/3927
- The Go PR references the reth-bsc #687 implementation. This is an intended cross-client implementation pair, not a demonstrated divergence.
- Current rendered BEP-736 page still displays older ML-DSA-44 at 0x101 / 0x102 and 10,000 / 60,000 gas: https://github.com/bnb-chain/BEPs/blob/master/BEPs/BEP-736.md
- PR #3927 discussion says a BEP update was made through BEPs PR #743, but the currently rendered master document still shows the old text. This is a draft-document synchronization inconsistency; it is not an exploitable client flaw and the BEP remains Draft.
- Go PR #3927 discussion identified a real RPC metadata regression: adding an unscheduled Hooke fork caused `eth_config` to report null for next/last fork on a custom Parlia chain with BPO1 scheduled. It was addressed by commit `9fbfef9` ("skip unscheduled forks in eth_config"). Treat as a fixed review issue, not a new finding.
- The Go PR's Hashdit bot review said no serious security issues detected; this is automated review only and not treated as proof of safety.

### Attacker prerequisites / invariant
A caller can invoke public precompile addresses after Hooke activation. The invariant is deterministic, FIPS-compatible verification and consistent fork activation across clients.

### Hypotheses assessed
1. Fixed gas may underprice attacker-controlled verification: no evidence. Inputs are fixed-size and work per call is bounded; no timing/benchmark or block-gas exploit demonstrated.
2. Missing mainnet Hooke in built-in chain schedule: not a reportable defect absent an announced mainnet activation; genesis parser supports configured Hooke and named testnet schedule exists.
3. Signature context/replay: empty context is used by design; BEP security notes place chain/account/nonce binding on the calling account contract. Not a precompile bug.
4. Malformed input panic/consensus divergence: static code uses fallible key/signature parsing and library verification; no panic or cross-client differential reproduced.
5. BEP text vs implementation discrepancy: draft docs currently stale relative to implementation PRs; no deployed protocol impact demonstrated.

### Tests
- Reviewed embedded unit test `hooke_verifies_signatures_at_fixed_gas`, which creates keys/signatures, verifies valid messages, and checks empty/truncated/trailing/wrong-message inputs and OOG.
- No tests were executed in this run. Connected GitHub file retrieval does not execute Rust tests; no local checkout/build was performed.
- Exact test command/output: not run / none.
- No PoC created because no failing behavior was established.

### Duplicate/known issue check
- Searched public issues in `bnb-chain/reth-bsc` for Hooke, MLDSA, SLHDSA and precompile terms. Returned #630 (weekly FAQ) and #625 (Pasteur legacy bridge behavior), neither describes a PQ verifier exploit.
- Reviewed Go-BSC PR #3927 and its review discussion, including the already-fixed `eth_config` issue. Do not report that fixed issue as new.
- BNB policy excludes known issues, prior audit findings, DoS-only and issues without security impact.

### Status
Static source/spec/PR review only. No vulnerability. Confidence in rejecting examined hypotheses: moderate; independent FIPS known-answer vectors and an actual Go-vs-Reth differential test remain outstanding.

## Programme and scope rotation

- Ticko Testnet Web — active HackenProof programme; exact target https://testnet.ticko.xyz. Only this testnet is in scope; mainnet/beta, smart contracts, mobile and third-party services excluded. Access code required through Ticko Discord; use only researcher-owned wallets/accounts/test funds. $1 submission fee noted; not paid. Policy: https://hackenproof.com/programs/ticko-testnet-web
- Hex VDP — Intigriti. Production app https://app.hex.tech expressly prohibited for testing; researcher environment https://bugbounty.hex.tech requires contacting the programme with Intigriti handle and supplies two separate test orgs. No contact/access request made. Policy: https://app.intigriti.com/programs/hex/hex/detail
- Corda Smart Contracts — active HackenProof; exact repo https://github.com/hackenproof-public/corda-protocol-mvp, access request via Discord required; $5 submission fee; private platform-only disclosure. No access request or payment. Policy: https://hackenproof.com/programs/corda-smart-contracts/
- Current Finance — active HackenProof, four exact Sui package identifiers listed; $5 fee; requires PoC and report within 24h; no matching source repository located in connected GitHub search. No fee paid. Policy: https://hackenproof.com/programs/current-smart-contracts
- NAVI Protocol Web — active HackenProof, but only `https://naviprotocol.io` is in scope; smart contracts are not included in this web programme. No web testing performed. Policy: https://hackenproof.com/programs/navi-protocol-web
- Hostinger Sprint — newly listed Intigriti; seven web assets, $100–$25,000 advertised; full testing rules not independently retrieved this run, so no testing.
- Capable for Confluence — newly listed Bugcrowd; 15 web assets, up to $1,500; no testing without full engagement-specific rules.

## Platform change checks (17 Dec 2026)
- Bug Bounty Tips change feed: Kinepolis Group removed from Intigriti 17 Dec; Monash University scope expanded by 25 assets on Bugcrowd 17 Dec; KAYAK iCal path marked out of scope; Fing no longer listed; Lightspark Spark repository removed 16 Dec; Hostinger Sprint added 16 Dec; FDJ United relisted on YesWeHack 16 Dec.
  https://bugbountytips.org/changes
- New listings feed: Hostinger Sprint (Intigriti, first seen 16 Dec) and Capable for Confluence (Bugcrowd, first seen 15 Dec).
  https://bugbountytips.org/programs/new
- YesWeHack public listings: Telenor Sweden, FDJ United and Ezviz updated 16 Dec; current public programme directory checked.
  https://yeswehack.com/programs
- HackenProof directory: Ticko, RedStone Settle, Current, Corda, Rhea and others listed live; no new source-accessible target cleared the research gate.
  https://hackenproof.com/programs
- HackerOne holiday freeze: new public launches/new campaigns blocked 3 Dec 2026 through 11 Jan 2027 UTC; pre-booked campaigns may run.
  https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- Excluded Immunefi throughout.

## Run totals
- New confirmed vulnerabilities: 0
- BNB source files fetched and reviewed: 5
- Public BNB issues / PRs checked: #630, #625, Go-BSC #3917 and #3927
- Programme policies checked in detail: Ticko, Hex, Corda, Current, NAVI Web, BNB
- Rust tests executed: 0
- Local/fork tests executed: 0
- Production interactions: 0
- Reports submitted: 0

## Next validation priorities
1. Obtain an authorized Ticko testnet invite and use two synthetic researcher-controlled accounts to test cross-account permissions and transaction intent; never touch other users' accounts.
2. If Hex is pursued, use the explicitly provided two-org environment only after the programme grants access; compare API, CLI, MCP and agent authorization boundaries.
3. Obtain authorized Corda source access before code review.
4. For Hooke, run official FIPS 204/205 known-answer vectors against exact crate versions and differential-test against the Go BSC implementation before alleging any consensus issue.
