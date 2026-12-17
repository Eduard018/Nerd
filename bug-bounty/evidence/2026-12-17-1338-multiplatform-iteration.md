# Multi-platform bug bounty research — 2026-12-17 13:38 UTC

## Outcome
No new vulnerability met the reportability gate. This iteration used fresh public web searches and the connected GitHub installation. No live target was contacted, scanned, fuzzed, or tested. No local exploit/build tests were executed.

## BNB Chain — current source and open PR triage
Programme: BNB Chain Bug Bounty
Policy/scope: https://bugbounty.bnbchain.org/scope-policy
Repository: https://github.com/bnb-chain/bsc
Latest relevant merged revision observed: `51bc0a1158d93e30c02113d188dab676c4dd1c7f` (Hooke post-quantum precompiles, 2026-12-17 07:11 UTC).
Other relevant merged revision: `23c2aad58dc0bfef4510848d4ebac91cdd4d1916` (builder registry admission, 2026-12-14).

### Lead A — oversized transaction sender recovery
- Asset: `bnb-chain/bsc`, `core/txpool/legacypool/legacypool.go`.
- Public source evidence: current master search excerpt for `LegacyPool.ValidateTxBasics` begins with `types.Sender(pool.signer, tx)`; transaction size limit is 128 KiB (`txMaxSize = 4 * txSlotSize`).
- Public fix PR: https://github.com/bnb-chain/bsc/pull/3936 (opened 2026-12-17); title says reject oversized transactions before sender recovery; references SRC-3395.
- CI evidence: https://github.com/bnb-chain/bsc/actions/workflows/build-test.yml showed Build Test #7682 for PR #3936 completed successfully on 2026-12-17.
- Preconditions: remote peer submits oversized signed transaction to a node running the pre-fix implementation.
- Intended invariant: reject over-limit payloads before expensive sender recovery.
- Potential impact: avoidable signature-recovery CPU per oversized input.
- Rejection: this is a public, already identified/fixed-in-PR issue; DoS/resource exhaustion is excluded by the programme's stated constraints. Do not report or retest as a fresh finding.
- Reproduction: none run. No exact command/output exists.
- Status: known public lead / rejected; confidence high that it is not a fresh eligible report.

### Lead B — Parlia out-of-turn system transaction gas reserve
- Asset: `bnb-chain/bsc`, Parlia consensus.
- Public PR: https://github.com/bnb-chain/bsc/pull/3938, opened 2026-12-17; references SRC-2253, classifies as P4. PR description reports measured worst-case felony slash system transaction gas about 3.69M against a 1M non-breathe reserve; proposes 6M out-of-turn reserve.
- CI: Go Nancy #4976 failed for the PR; no independent test performed in this run.
- Preconditions: out-of-turn block and high validator-count felony-slash system transaction.
- Impact hypothesis: insufficient reserved gas could prevent system transaction execution under specified conditions.
- Rejection: issue is already publicly tracked and patched in an open PR; severity marked P4 and no attacker-controlled path or qualifying impact independently demonstrated. Could be a liveness/DoS-type issue.
- Reproduction: none run.
- Status: known public engineering issue; not a fresh report.

### Lead C — BLOCKHASH under block-number override
- Asset: `bnb-chain/bsc`, `internal/ethapi/api.go`.
- Public PR: https://github.com/bnb-chain/bsc/pull/3937, opened 2026-12-17; says `eth_call` and `eth_estimateGas` can return inconsistent BLOCKHASH values when override number is n+1, compared with `eth_simulateV1` and `debug_traceCall`.
- Proposed fix links overridden header ParentHash to base block hash for exact n+1 override.
- Rejection: simulation/RPC consistency issue; no state-changing execution or security boundary impact demonstrated. Publicly identified fix is already open.
- Reproduction: none run.
- Status: not a demonstrated security vulnerability.

### Lead D — double-sign evidence hashing across Amsterdam activation
- Public PR #3933: https://github.com/bnb-chain/bsc/pull/3933.
- Description says optional Amsterdam header fields could affect shared Parlia seal hash before activation; regression test covers activation boundaries, gas, cache and reorg behavior.
- Rejection: publicly identified and patched in open PR; no independent exploit; likely fork-transition correctness issue.
- Status: do not duplicate.

### Builder registry current code
- Search located `miner/miner_mev.go`, `miner/minerconfig/config.go`, and `eth/api_backend.go` at merged commit `51bc0a1...`.
- The changelog states stronger validation/revocation and registry admission. Earlier last-known-good synchronization behavior was already reviewed and rejected as intended.
- No new unauthorized builder path found from the excerpts in this run.
- No test run.

## Fresh programme/policy checks
### Ticko Testnet Web — HackenProof
- Official programme: https://hackenproof.com/programs/ticko-testnet-web
- Exact in-scope asset: https://testnet.ticko.xyz
- Current programme page states active; updated 2026-12-16; PoC required; $1 submission fee; reward range up to $200,000.
- Rules: obtain access code from Ticko Discord; only researcher-owned accounts/wallets/test funds; two researcher-controlled accounts for cross-account tests; only listed testnet; mainnet beta, other environments, mobile, nodes, smart contracts and third parties excluded.
- In-scope workflows: deposits, withdrawals, transfers, orders, margin, liquidation, settlement, trading/account permissions and transaction integrity.
- Explicit exclusions include DoS, scanner output, theoretical/config-only issues, public on-chain balances/positions, testnet faucet limits, and response manipulation without state change.
- No access code obtained; no account or application testing performed; no fee paid.
- Status: viable controlled candidate, blocked on invitation code and researcher-controlled accounts. Next validation after authorized access: verify account/subaccount/session binding using only two owned accounts and mock test funds.

### Corda Smart Contracts — HackenProof
- Official programme: https://hackenproof.com/programs/corda-smart-contracts
- In-scope asset: https://github.com/hackenproof-public/corda-protocol-mvp (latest main branch).
- Active, last updated 2026-12-02; $5 submission fee; Critical/High only payable; runnable PoC required; reports due within 24 hours; private platform-only disclosure.
- Programme requires requesting source access through Discord. Repository did not appear in connected GitHub installed repositories (search returned zero). Do not request access/contact team automatically.
- No source retrieved and no tests run.
- Status: source-access blocked; no lead.

### Current Finance — HackenProof
- Official programme: https://hackenproof.com/programs/current-smart-contracts
- Four in-scope Sui package/object targets are listed in the current programme; accepted impacts include fund loss, unauthorized transactions and transaction manipulation. DoS and theoretical-only issues excluded.
- Connected GitHub installed-repository searches for Current Finance Sui source returned zero.
- Exact deployed package-to-source correspondence not established. No tests run.
- Status: source-access/deployment mapping blocked.

### Hostinger Sprint — Intigriti
- Programme directory: https://www.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail
- Publicly indexed scope lists seven web assets: ai-builder.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, hpanel.hostinger.com, mail.hostinger.com, payments.hostinger.com, reach.hostinger.com.
- Listed 2026-12-16; advertised $100–$25,000.
- Full official rules could not be verified from accessible public search result; no testing performed.
- Status: scope candidate only; defer until official rules/AI policy are accessible.

## Platform-wide current checks (2026-12-17)
- HackerOne: holiday freeze on new public campaigns through 2027-01-11 UTC; existing booked campaigns may continue. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- Intigriti: Hostinger Sprint newly listed; changes feed reports Altera added 2026-12-17 and Kinepolis/Fing no longer listed. https://bugbountytips.org/changes
- Bugcrowd: Capable for Confluence listed 2026-12-15; Monash University scope change added 25 assets on 2026-12-17. https://bugbountytips.org/programs/new
- HackenProof: Ticko active, RedStone Settle active, Current Finance active; directory checked. https://hackenproof.com/programs
- Cantina: public listings checked; Plasma One and Exactly surfaced in November launch index, no new source-ready lead this run.
- Sherlock: Mezzanine launched 2026-12-14, advertised maximum $250,000; no source/scope audit performed this run.
- YesWeHack: public change feeds checked; no newly verified source-ready lead selected.
- Code4rena and Hats Finance: current public listing searches performed; no new target cleared source/scope verification.
- Immunefi explicitly excluded.

## Execution ledger
- Live production interactions: 0.
- Testnet interactions: 0.
- Local builds/tests/PoCs executed: 0.
- Exact test command/output: none; no tests were run.
- Reports submitted or programmes contacted: 0.
- Fees paid: 0.

## Next iteration
1. Continue source-only review of new BSC changes, but exclude PRs #3936, #3938, #3937 and #3933 as already publicly identified.
2. Ticko only after an authorized invite code and two researcher-owned accounts are available.
3. Do not proceed with Corda until source is legitimately accessible through the programme's process.
4. Current Finance remains blocked until source and deployed package mapping can be verified.
5. Hostinger remains deferred pending official rules.
