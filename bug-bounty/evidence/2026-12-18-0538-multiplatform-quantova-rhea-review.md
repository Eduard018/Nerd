# Multi-platform bug bounty iteration — 2026-12-18 05:38 UTC

## Outcome
No confirmed reportable vulnerability. No local builds or exploit tests were executed. Rust toolchain is absent in the execution environment (`rustc: command not found`). No production systems, live testnets, or third-party accounts were touched.

## 1. Quantova — active HackenProof programme; code baseline compared to independent audit

Programme: https://hackenproof.com/programs/quantova
Status: active; page last updated 7 Dec 2026; submission fee $5; PoC mandatory; 24-hour reporting window; local/designated test networks only.
In-scope repositories: Quantova/Q-Crypto, Quantova/Quantova-Chain, Quantova/QRC-CONSENSUS, Quantova/QVM, Quantova/Quanta-Smart-Contract-language, Quantova/q-prover.
Qualifying impact is narrowly defined: unauthorized loss/mint/move/irrecoverable lock of value, or sustained whole-honest-set consensus/finality halt. DoS based on resource pressure, a single-node crash, transient liveness loss, or >1/3 stake/operator privileges is excluded. Exact current policy was reviewed at the programme page.

### Independent audit baseline
NioLabs public report NL/QTV/2026/12, issued 8 Dec 2026:
https://niolabs.io/report/quantova-chain-security-assessment-report.pdf

Audit covered 12 repositories, 70 crates, 218,471 Rust lines, assessment period 12 Oct–8 Dec. It found zero Critical/High/Medium/Low; seven Informational findings. It states no fund-draining or chain-halt vulnerability was exploitable against a running node at audited commits.

Audited commit prefixes (Appendix A):
- Quantova-Chain `5334f14`
- Q-Oracle `670ba49`
- Quanta-Smart-Contract-language `34149c5`
- QCore.rs `708f1e8`
- QRC-CONSENSUS `d758462`
- q-prover `0371726`
- Q-Crypto `42909e3`
- QVM `194c255`
- Q-Lightclient `30a59b3`
- quantova-cli `1de237d`
- QVRF `3cf0484`
- QONCORD `e1dfaca`

### Post-audit diff check
GitHub compare API checked current main against the NioLabs audited commit for four in-scope repositories:
- Quantova/Quantova-Chain: current `4c67080c6e2ebed3a14a6e303f73094d666137ad`; 1 commit; README.md only (6 changed lines).
- Quantova/Q-Crypto: current `ea4346bff13e13b30f48cff09aacffd1e761cad2`; 1 commit; Cargo.toml metadata only (2 changed lines).
- Quantova/QRC-CONSENSUS: current `daa40018230ed01248a1e50422013ba53c60137e`; 1 commit; README.md only (4 changed lines).
- Quantova/QVM: current `0bba825624eab96d3af5cf16c70e1a48ffd439ed`; 1 commit; README.md only (2 changed lines).

No implementation-code delta was present in these four repos since the audit. This makes them low-priority until code changes or additional in-scope repos not covered by the audit are selected.

### Static source review
Retrieved:
- QVM `crates/qtv-vm/src/interp.rs`
- QVM `crates/qtv-vm/src/meter.rs`
- QVM `crates/qtv-vm/src/state.rs`
- Quantova-Chain `crates/qtv-node/src/ledger.rs`
- Quantova-Chain `crates/qtv-state/src/lib.rs`
- Quantova-Chain `crates/qtv-node/src/consensus.rs`
- QVM `crates/qtv-vm/src/container.rs`

Reviewed interpreter manifest checks, checked arithmetic, metering, bounded memory/stack, durable effect caps, keyed-storage authorization, consensus quorum construction, account balance delta and supply helpers. No attacker-controlled path to unauthorized value movement or qualifying whole-network halt was established.

A potential balance-saturation concern was considered and rejected: sender debit/recipient credit call path and global supply constraints were not fully testable here, and no reachable exploit or conservation break was established. Do not promote it without a concrete transaction path and proof.

Known audit items explicitly not retested as new findings:
- QTV 01 unverified unused light-client admission function; no production consumer at audited commit.
- QTV 02 shared-budget starvation in test/simulation-only aggregator; resolved/gated out.
- QTV 03 Ethereum pinning bypass under test utility Cargo feature; build-hygiene only, production feature not enabled.
- QTV 04 maintenance outside unwind guard; no reachable panic established.
- QTV 05 one-time VRF proof input-binding dependence; safe only under single-use-per-position rule.
- QTV 06 HTTP release-handler unwind wrapper; resolved.
- QTV 07 trusted-configuration multiplication; resolved.

Status: static review only; no tests run, no exploit demonstrated. Confidence in rejecting the reviewed leads: medium-high; not a claim that all post-audit protocol changes are secure.

## 2. Rhea Finance — active programme, source-access eligibility gate

Programme: https://hackenproof.com/programs/rhea-finance-smart-contracts
Exact in-scope repos listed:
- hackenproof-public/rhea-contracts
- hackenproof-public/rnear-contract
- hackenproof-public/boost-farm
- hackenproof-public/burrowland

Current public policy requires KYC and at least one already-paid Medium-or-higher report to obtain code access. This researcher does not currently have evidence of meeting that gate. GitHub connector returned 404 for the hackenproof-public repository lookup, consistent with restricted code access. No bypass or alternate access attempt was made.

Public audits reviewed:
- BlockSec rNEAR: https://blocksec.com/audit-report/rhea-finance-rnear-contract — three High issues reported fixed; other lower findings.
- BlockSec agg-oracle: https://blocksec.tech/audit-report/security-audit-report-rhea-finances-agg-oracle — three Medium and one Low reported fixed.
- Rhea LSD: https://blocksec.tech/audit-report/rhea-finance-lsd — nonce derivation collision High and other cross-contract issues reported fixed.
- Historical audits index: https://guide.rhea.finance/developers/audits/previous-audits

Known exploit history: April 2026 Rhea/Ref incident involved a token-reuse flaw in slippage aggregation logic. Treat as known/duplicate unless a distinct post-fix root cause is evidenced. Public analysis: https://www.quillaudits.com/blog/hack-analysis/rhea-finance-hack

Status: no source obtained, no source-level hypothesis, no tests. Hard eligibility blocker; no request for KYC or prior bounty qualification initiated.

## 3. Fresh platform and programme checks

- Intigriti Axel Springer NMT: https://app.intigriti.com/programs/axelspringerse/nmt/detail — public programme newly surfaced 18 Dec; listed assets include politico.eu, bild.de, welt.de, signin.auth.welt.de and many others. Production intrusive commands prohibited; PoC required. Cooldown applies to newly discovered high/critical/medium findings (14/7/30 days per policy text); no testing performed.
- Intigriti Aikido: https://app.intigriti.com/programs/aikido/aikido/detail — active, app.aikido.dev only; *.aikido.dev explicitly out of scope; researcher-created trial with @intigriti.me required; max 5 req/s; no testing performed.
- Intigriti Hostinger Sprint: https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail — still active 23 Nov 2026–17 Jan 2027; seven assets; AI agent and tenant isolation focus.
- YesWeHack directory: https://yeswehack.com/programs — Louis Vuitton, Telenor, FDJ United, Ezviz, Infomaniak and Kiteworks remain publicly listed; updated 15–17 Dec.
- HackerOne: December holiday freeze on new public launches through 11 Jan 2027; existing programmes remain available.
- Bugcrowd: current public programme directory checked; no new source-backed candidate selected.
- Cantina: Paxos $1M announcement verified, but no new asset-level source investigation performed.
- Sherlock: no active contest verified in this run.
- Code4rena: official site says closed.
- Hats Finance: no fresh verified source-level target selected.
- BNB Chain: official programme remains active; current policy/scope reviewed; no new code path or test in this iteration.
- Immunefi excluded.

## 4. Execution ledger
- Web searches: completed.
- GitHub connected-app source retrieval: completed.
- GitHub compare-to-audit commits: completed for four Quantova repos.
- Rhea restricted repository access: blocked by programme eligibility; no bypass.
- Local Rust build/tests: not run; rustc/cargo unavailable.
- Exploit tests: 0.
- Production interactions: 0.
- Reports submitted: 0.
- Fees paid: $0.

## Next validation priorities
1. Stop spending cycles on the four Quantova repos until a code delta after the NioLabs audit appears; if continuing, select a different in-scope repo not in Appendix A and verify its pinned commit.
2. Rhea requires legitimate programme eligibility (KYC plus a paid Medium+ prior report) before code access; do not attempt alternate access.
3. Prioritize Axel Springer/Aikido only after obtaining researcher accounts and staying within the explicit non-intrusive rules; avoid production testing where not authorized.
4. Continue searching for programmes with publicly available implementation source and a local PoC path.

No reportable vulnerability was established. No claims of successful tests are made.
