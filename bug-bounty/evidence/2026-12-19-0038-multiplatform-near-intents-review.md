# Multi-platform bug bounty evidence ledger — 2026-12-19 00:38 UTC

## Outcome
No confirmed reportable vulnerability this iteration. No PoC test or build was executed. No live system was contacted or tested, no report submitted, and no fee paid.

## Target A — NEAR Intents SDK (fresh underexplored target)
- Programme: NEAR Intents: SDK, HackenProof; current page says active.
- Scope: `defuse-protocol/sdk-monorepo`.
- Policy: https://hackenproof.com/programs/near-intents-sdk
- Current reviewed commit: `983d2ac35f67d2def9e3740f75add05e0c5d00d9` (17 Dec 2026 08:41 UTC).
- Relevant scope: intent signing/verification, withdrawal validation, fee calculations, address validation, nonce invalidation, serialization, replay.
- Rules: no DoS, no external-RPC trust assumptions, use researcher-owned accounts, prefer private testnet, no public disclosure; $5 submission fee; reward cap also limited to 10% of practically affected TVL for High/Critical.
- Source reviewed:
  - `packages/intents-sdk/src/bridges/omni-bridge/omni-withdraw-params.ts`
  - `packages/intents-sdk/src/bridges/omni-bridge/omni-bridge-utils.ts`
  - `packages/intents-sdk/src/bridges/poa-bridge/poa-bridge.ts`
  - `packages/intents-sdk/src/lib/validateAddress.ts`
  - `packages/intents-sdk/src/lib/validateAddress.spec.ts`
  - `packages/intents-sdk/src/intents/salt-manager.ts`
  - `packages/intents-sdk/src/intents/intent-payload-builder.ts`
  - `packages/intents-sdk/src/sdk.ts`
  - `packages/intents-sdk/CHANGELOG.md`
- Static lead investigated: `validateBchAddress()` accepts legacy-looking Base58 strings using a regex without locally checking Base58Check checksum. It is called by `validateAddress(..., Chains.BitcoinCash)`, which is used by PoA withdrawal validation.
- Attack prerequisites: a caller supplies a malformed Bitcoin Cash destination string; the SDK may accept it at its format-validation layer.
- Competing explanation / rejection: this is client-side format validation, not authorization. It appears to enable a user to submit their own malformed destination, potentially causing their own withdrawal failure; no attacker-controlled victim path, unauthorized transfer, or meaningful security impact was demonstrated. Treat as non-reportable input-validation weakness unless a separate server/contract path shows a third-party-controlled destination or irreversible protocol-level loss. Do not retest absent such evidence.
- Known tests: existing `validateAddress.spec.ts` covers BTC checksums and BCH cases; the fetched excerpt did not establish whether malformed legacy BCH checksums are tested. No test executed.
- Confidence: low; rejected for bounty reporting.
- Next step: only revisit if a supported in-scope PoA withdrawal integration can be shown to accept a victim-bound destination from attacker-controlled data and the bridge's actual on-chain path yields non-recoverable third-party loss.

### Other reviewed SDK logic
- `deriveOmniWithdrawIntentParams()` binds token, recipient, amount, fee and external ID into storage-account derivation; UTXO max gas and protocol fees are added to the asset amount and max gas is included in the message.
- `createWithdrawIntentsPrimitive()` consumes the derived object rather than recalculating fields.
- `SaltManager` caches the contract salt for five minutes and deduplicates concurrent fetches. A possible stale in-flight fetch during `refresh()` would at most need further analysis for stale nonce construction; no replay or loss path demonstrated.
- Changelog explicitly records prior fixes for negative Omni native fee and non-ASCII ERC-191 length calculation. These are known fixes and are not reported as new issues.
- No commands/tests run; no exact runtime output exists.

## Target B — NEAR AI Cloud API
- Programme: NEAR AI, HackenProof, live since 18 Dec 2026.
- Scope: `cloud-api.near.ai`, `cloud.near.ai`, `agent.near.ai` while online, `cloud-platform.near.ai`, `cloud-admin.near.ai`; wildcard only for subdomain takeover.
- Policy: https://hackenproof.com/programs/near-ai
- Public source: https://github.com/nearai/cloud-api
- Reviewed commit: `9b16f5ffc82e481a6e1480be8920cf486f9fad0d` (18 Dec 2026 19:19 UTC).
- Companion source: `nearai/inference-proxy`, previously reviewed commit `90369069c17ed643dabe7091c280746721551343`; exact current deployment mapping not established.
- Relevant recent commits:
  - `0cee9f1f951951d475c2d10ca39500e349fe2641`: PQ inference routing, attested keys, ML-DSA receipts, receipt digest validation, request/usage-attempt linkage.
  - `9b16f5ffc82e481a6e1480be8920cf486f9fad0d`: System One provider scoping, nullable scopes, canonical JSON cache keys.
- Files inspected:
  - `crates/api/src/routes/internal_usage.rs`
  - `crates/api/src/routes/completions/models.rs`
  - `crates/config/src/types.rs` via code-search excerpts
  - `crates/inference_providers/src/non_attested/external/typesafe.rs` and System One request types via commit diff
  - attestation verifier canonical cache-key implementation via commit diff.
- Apparent internal usage IDOR rejected: endpoint requires shared `CLOUD_API_USAGE_TOKEN`; code verifies Bearer token in constant time, rejects unconfigured endpoint with 503, limits body to 2 MiB, validates UUID identity fields and model catalog, then publishes through trusted usage sink. Threat model explicitly trusts holders of the service token. Proxy source injects identity after API-key auth; no customer-controlled secret disclosure or spoofing route demonstrated.
- System One / attestation recent changes are interesting but commit diff includes canonical JSON sorting and tests; no flaw established.
- Historical SGLang incident is documented and must not be re-reported.
- No builds/tests executed. Production-to-source mapping remains unverified.

## Platform checks this run
- HackerOne: December 2026 changelog says new public launches/private-to-public campaigns frozen 3 Dec 2026 through 11 Jan 2027 UTC; existing campaigns continue.
- Intigriti: Hostinger Sprint indexed; no new verified vulnerability.
- Bugcrowd: current listings searched; no source-verified new candidate in this run.
- YesWeHack: public listing refreshed; Louis Vuitton (updated 17 Dec), Telenor and FDJ (updated 16 Dec).
- Cantina: Paxos $1M USDG bounty announcement located; current live policy not independently revalidated in this run.
- Sherlock: Mezzanine policy snapshot found, but live scope not revalidated.
- Code4rena: no new active candidate verified.
- Hats Finance: no new source-verified candidate.
- HackenProof: NEAR AI active; NEAR Intents SDK active; Beldex and HSuite contests active to 30 Dec; Bitcoin Hyper L2 contest active to 22 Dec.
- BNB Chain: Hooke Chapel testnet upgrade scheduled 21 Dec 2026 06:30 UTC; Geth v1.8.3 and Reth v1.0.1; ML-DSA-65 at 0x71 and SLH-DSA-SHA2-128s at 0x72; mainnet not scheduled in this release.
- Immunefi excluded.

## Execution accounting
- Confirmed vulnerabilities: 0
- Static hypotheses rejected: 2 (NEAR internal usage IDOR; BCH legacy address checksum omission as user-side invalid destination only)
- Local builds: 0
- Exploit tests: 0
- Live interactions: 0
- Reports submitted: 0
- Fees paid: $0

## Next validation priorities
1. NEAR Intents SDK: obtain a local checkout and run existing address/withdrawal tests; add a regression-only test for malformed BCH Base58 if appropriate, without treating the expected validation result as a security finding.
2. NEAR AI: inspect the full `0cee9f1` attestation/receipt changes and establish whether the exact public commit corresponds to any authorized deployment artifact before claiming deployed impact.
3. BNB Hooke: prepare offline Geth/Reth differential test vectors; do not use public testnet unless official bounty rules expressly authorize it.
4. Continue platform rotation; no Immunefi.
