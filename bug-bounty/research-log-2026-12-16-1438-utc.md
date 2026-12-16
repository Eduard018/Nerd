# Bug bounty research log — 2026-12-16 14:38 UTC

## Outcome
No confirmed new reportable vulnerability. No tests were executed; this is a source-level investigation only. No production systems or live chain transactions were touched.

## Programme and asset
- Programme: BNB Chain Bug Bounty
- Exact in-scope asset: https://github.com/bnb-chain/tss-lib (BNB Smart Chain cryptography)
- Policy: https://bugbounty.bnbchain.org/scope-policy
- Current policy search retrieved 2026-12-16; explicitly lists bnb-chain/tss-lib only if present in participating asset list? The top-level policy lists tss-lib under BNB Smart Chain cryptography in the programme's asset list; verify current platform entry before submission.
- Policy excludes known issues/audit findings, third-party dependencies, DoS, and issues without BNB security impact. Reports require detailed attack scenario, impact, affected components, reproduction PoC and suggested fix. AI-generated reports are prohibited; researcher must provide independent analysis.

## Source snapshot and paths
GitHub default branch files fetched through connected GitHub:
- go.mod blob: 107770af662606ae2f283cccc5d94d3111533218
- ecdsa/keygen/round_1.go blob: 874ebadd0d0779a842519718ff1c9cfae9b391a6
- ecdsa/keygen/round_2.go blob: 0d69d5843d01d48cf3c4a7539a09bb0040fab18d
- ecdsa/keygen/round_3.go blob: bf61ad9a0b27311a77ce37f79f62af9f9b10f721
- ecdsa/keygen/round_4.go blob: 2a8ee6be5c64c71ac03f08c0a64b560ff706f477
- ecdsa/signing/round_5.go blob: 54279de77390f456434b82fb2818f7215ca85f09
- crypto/modproof/proof.go blob: cbc62e1898a7c52f9626a5f348e2bc41271eceb5
- crypto/facproof/proof.go blob: 7b493d6872212310a6a1d6baea3d321d890a27af
- crypto/dlnproof/proof.go blob: f8b3a81bd49bb70bc3a827b21bec49c68c93f726
- SECURITY.md blob: e8641a654de15578487ae7818388d283f1e75d29

Module is github.com/bnb-chain/tss-lib/v4, Go 1.23.

## Lead 1 — auxiliary modulus proof / safe-prime assumptions
Observation: source comments in ecdsa/keygen/round_2.go and round_3.go carefully delimit what ModProof.Verify(Session,N) attests: only properties of the modulus passed to it, not primality of factors or generator properties. The same code separately verifies a two-directional DLN proof for h1/h2. FacProof has its own documented scope and is mandatory. The comments explicitly warn against treating any one proof as establishing properties outside its statement.

Attack preconditions: malicious TSS participant supplies adversarial Paillier/NTilde values and proof messages during keygen. Other honest participants process them.

Invariant under review: accepted peer parameters must satisfy all assumptions required by GG18/GG20 keygen and subsequent signing, not merely pass one component proof.

Competing explanation / rejection: proof checks are intentionally composed: ModProof, DLN proof pair, FacProof and Paillier proof are distinct. Current source comments explicitly state this composition. No concrete invalid modulus accepted by all checks, forged signature, key leakage, or fund impact demonstrated.

Status: static lead only; not a vulnerability.

## Lead 2 — session nonce replay
Source: ecdsa/keygen/round_1.go. Keygen rejects missing or non-positive SessionNonce; comments explain that nonce is caller-provided and must be agreed out-of-band and fresh for each run. The TSS library cannot independently guarantee uniqueness across sessions.

Competing explanation / rejection: documented caller integration requirement; no in-scope BNB application integration showing nonce reuse was found. A consumer misconfiguration alone is not a demonstrated library vulnerability.

Status: rejected as unproven integration risk.

## Lead 3 — signing scalar arithmetic
Source: ecdsa/signing/round_5.go. A constant-time branch exists for secret multiplication when common.IsConstantTimeEnabled() is true; fallback uses math/big modular arithmetic when false.

Competing explanation / rejection: repository configuration and threat model must establish whether constant-time mode is required in BNB deployments. No evidence from the fetched files alone proves the relevant deployment runs with it disabled or that remote timing leakage is practical. Known historical timing issue CVE-2023-26556 relates to older versions and is not treated as a new finding.

Status: static review only; no exploit or timing test.

## Reproduction and execution
- Commands/tests: none executed.
- Local clone/build: not attempted in this run.
- PoC: none.
- Exact test output: not applicable.
- Production interaction: none.
- Report/submission: none.

## Other programme intelligence
- HackerOne public launch freeze remains 3 Dec 2026 through 11 Jan 2027 UTC; existing campaigns may continue.
- Intigriti DataCamp listing tracker showed frequent pause/reopen changes and current paused status in one source; not selected.
- Cantina Plasma One listing shows smart-contract scope added 13 Dec 2026, but rules require private/local testing; no repository obtained this run.
- HackenProof Current Smart Contracts is active, but its rules exclude theoretical issues and imported-contract vulnerabilities. Scope objects showed recent add/remove churn on 16 Dec; avoid testing until the live target list stabilizes. It requires a PoC, 100 reputation points and a $5 submission fee.
- HackenProof Corda Smart Contracts is active but repository access requires requesting access through Discord; no access request was made. It requires KYC and a $5 submission fee.
- Sherlock Mezzanine is live with two source repositories, but requires a 250 USDC deposit per report; no deposit or test performed.
- Bugcrowd, YesWeHack, Code4rena and Hats Finance public directories were included in the platform search; no fresh target was promoted to source testing this iteration.
- Immunefi excluded.

## Next validation
If continuing this asset, obtain local source checkout and run the existing Go test suite, then build a focused multi-party synthetic keygen harness. Any candidate must show an adversarial participant value that passes all current checks and causes a cryptographic safety failure, not merely a proof component's deliberately limited statement. Inspect actual BNB consumer integration before investigating nonce freshness or constant-time configuration.

No vulnerability claim is made in this log.
