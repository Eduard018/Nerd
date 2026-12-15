# 2026-12-15 — Tools for Humanity / ProveKit soundness triage

## Outcome
No novel, submission-ready vulnerability established. A serious-looking public-input / constant-wire binding issue is already described in public PR #524 and therefore is not a new report. No tests were executed in this run; no exploit is claimed.

## Programme and exact asset
- Programme: Tools for Humanity, HackerOne
- Programme page: https://hackerone.com/toolsforhumanity
- Newly added in-scope asset (scope-change feed, 2026-12-14): https://github.com/worldfnd/provekit
- Independent scope-change corroboration: https://bugbountytips.org/changes?platform=hackerone
- Current policy snapshot: https://huntdeck.io/programs/hackerone/toolsforhumanity?tab=policy
- Policy restrictions relevant here: source-code findings in TFH-owned open-source repositories require a working PoC/video demonstrating reproducibility against a running production instance; non-production surfaces including offline/CLI tools are excluded. No production testing was attempted.

## Repository revision and source
- Repository: https://github.com/worldfnd/provekit
- Inspected commit: 5ecf4c7987b35b33e9abd0f807b8e31804bbbc8f
- Files:
  - provekit/verifier/src/whir_r1cs.rs
  - provekit/common/src/whir_r1cs.rs
  - provekit/backend/bn254/src/prove.rs
  - tooling/provekit-fixtures/tests/shared/mod.rs
  - CLAUDE.md

## Lead A — public-input count / constant-one binding
### Observation
The repository's own open draft PR #524 is titled “Bind the R1CS constant and validate public input counts.” Its description states that proofs without public inputs skipped the claim binding witness coordinate zero to one, and verification accepted supplied input counts that differed from R1CS metadata. It says the proposed change always includes the constant/public-input claim for single and joint openings, validates input counts before reading the transcript, and adds regressions for zero constants, missing inputs, and extra inputs.

PR: https://github.com/worldfnd/provekit/pull/524
Related WHIR PR cited by the author: https://github.com/worldfnd/whir/pull/283

### Security invariant
A valid R1CS witness must have constant coordinate w[0] = 1, and the public input vector length must match the circuit's declared public input count. If either condition is not bound by verification, a malicious proof may not be constrained to the intended instance semantics.

### Attacker prerequisites / impact
A malicious prover would need a verifier integration that accepts proofs under the affected configuration and relies on this library's verification result. Potential impact is unsound acceptance / invalid circuit statement acceptance. This is a source-level risk statement, not a demonstrated exploit.

### Known-issue / duplicate check
Rejected as a new bounty finding: the exact issue is already explicitly disclosed in public PR #524 (opened 2026-11-09). PR is marked draft/open in the retrieved GitHub metadata. Do not submit as novel. Whether all affected releases or production integrations still contain the issue is not established here.

### Reproduction
Not executed. No command or test output is claimed. PR #524's description reports regression tests, but those are the PR author's claims, not tests run in this investigation.

### Confidence
High that the issue is already publicly disclosed; low confidence about affected deployed versions and practical production exploitability.

## Lead B — verifier transcript / public-input binding review
The inspected verifier checks the R1CS hash, checks public input count against R1CS metadata, hashes public inputs into the transcript instance, reads a public-input hash from the transcript, and invokes public-input binding verification in both single- and joint-opening paths. The code and project invariants are explicit about transcript consistency and the constant-one witness coordinate.

No distinct bypass beyond the already-public PR #524 issue was established.

## Commands and tests
- GitHub connector code search and file fetches were used to inspect the listed files.
- No local checkout/build/test was run.
- No live or production system was contacted.
- No accounts, user data, credentials, or funds were accessed.
- No report was submitted; no programme contact or fee incurred.

## Wider platform discovery
- HackerOne December changelog: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog (holiday freeze for new public launches through 2027-01-11; existing campaigns may continue).
- New programme / change discovery: https://bugbounty.fyi/research/new-bug-bounty-programs and https://bugbounty.fyi/research/bug-bounty-scope-changes
- Scope changes feed: https://bugbountytips.org/changes
- Immunefi was excluded from candidate selection.

## Next validation step
Do not pursue PR #524 as a new finding. For future ProveKit work, inspect the separate “hiding findings remain separate follow-up work” mentioned in PR #524, but only if an independently attacker-controlled soundness or privacy impact can be shown and the programme's production-reproduction requirement can be met without violating its restrictions. Otherwise rotate to a different programme with a locally testable in-scope asset and a policy that accepts offline PoCs.
