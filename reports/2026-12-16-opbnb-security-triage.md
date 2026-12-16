# opBNB public-bounty triage — 2026-12-16

## Authorization
- Programme: BNB Chain Bug Bounty
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Exact in-scope asset: https://github.com/bnb-chain/opbnb
- Policy explicitly lists `bnb-chain/opbnb`? **No.** The policy currently lists `bnb-chain/opbnb` only if present in the live ecosystem-partner asset listing; the general BNB asset table lists `bnb-chain/opbnb`? It does not list it in the BNB Chain component table. Therefore no bounty eligibility is asserted for this repository from the policy page alone.
- Research performed was limited to public source and public pull-request metadata. No live services were contacted.

## Targets and source reviewed
- Repository: https://github.com/bnb-chain/opbnb
- Current repository metadata: pushed 2026-12-15.
- PR #343: https://github.com/bnb-chain/opbnb/pull/343 — merged 2026-08-11; buffers `rangeRequests` to address a documented p2p alt-sync livelock. Public PR discussion explains the 16-slot cap and replay/dedup rationale. Not a new lead; operational livelock/availability issue and publicly fixed.
- PR #351: https://github.com/bnb-chain/opbnb/pull/351 — open branch `develop-bug-bounty`; explicitly says it fixes reported SRC-2225 peer-rate-limit lock leak. Duplicate/known.
- PR #355: https://github.com/bnb-chain/opbnb/pull/355 — open branch `develop-bug-bounty`; explicitly fixes SRC-1943 EIP-7623 calldata gas double-count. Duplicate/known.
- PR #356: https://github.com/bnb-chain/opbnb/pull/356 — open branch `develop-bug-bounty`; explicitly fixes SRC-1897 data race in L1 finalized snapshot. Duplicate/known.
- PR #357: https://github.com/bnb-chain/opbnb/pull/357 — open branch `develop-bug-bounty`; explicitly fixes SRC-1816 resource metering at actual gas price. Duplicate/known.
- PR #358: https://github.com/bnb-chain/opbnb/pull/358 — open branch `develop-bug-bounty`; explicitly fixes SRC-1813 unsigned sync-gap underflow on backward payloads. Duplicate/known.
- PR #359: https://github.com/bnb-chain/opbnb/pull/359 — merged 2026-12-15; removes an unused Nx Cloud access token and disables the nx-cloud runner.
- PR #360: https://github.com/bnb-chain/opbnb/pull/360 — merged 2026-12-15; removes default Grafana admin password `optimism`, requiring `GRAFANA_ADMIN_PASSWORD`; Grafana port 3000 is mapped. This is already publicly fixed, concerns the self-hosted indexer compose stack, and no protocol-level impact or current exploitable deployment was demonstrated. Not a bounty candidate.
- PR #336: https://github.com/bnb-chain/opbnb/pull/336 — closed/unmerged; a hotfix branch changes gas-limit mismatch checks and hardcodes 50,000,000 gas. It is not part of the merged current implementation; excluded.

## Evidence ledger
| Lead | Status | Reason |
|---|---|---|
| P2P range-request livelock (PR #343) | Rejected | Publicly fixed; primarily availability; no new exploit. |
| Peer limiter lock leak (PR #351) | Rejected | Explicit SRC-2225 known report. |
| Calldata gas floor double count (PR #355) | Rejected | Explicit SRC-1943 known report. |
| Finalized snapshot race (PR #356) | Rejected | Explicit SRC-1897 known report. |
| Resource gas-price metering (PR #357) | Rejected | Explicit SRC-1816 known report. |
| Backward-payload sync-gap underflow (PR #358) | Rejected | Explicit SRC-1813 known report. |
| Default Grafana credentials (PR #360) | Rejected | Publicly fixed; self-hosted indexer configuration; no demonstrated qualifying impact. |
| Nx Cloud token removal (PR #359) | Rejected | Token described as unused; no evidence of valid credential or access. |

## Tests and reproduction
- GitHub source, PR metadata, diffs and discussions retrieved.
- No local Go, Foundry, Docker Compose or race-detector tests were run.
- No PoC was created. No test output is claimed.

## Conclusion
No new, independently reportable vulnerability established. Do not submit any of the above as original findings. The BNB policy page must be checked against the separate current ecosystem-partner asset listing before treating opBNB as bounty-eligible; repository visibility alone is not authorization.
