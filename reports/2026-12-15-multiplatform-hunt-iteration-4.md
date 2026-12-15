# Multi-platform bug-hunt iteration — 2026-12-15

## Outcome
No qualifying vulnerability confirmed. No report submitted. No live service requests, account access, state changes, or production testing performed.

## Programme discovery and scope checks

### Omise — HackerOne
- Status: public bounty listing reported open again on 2026-12-08.
- Scope capture: six web properties and a GitHub source-code asset. The exact organization repository mapping for the generic `github.com` source-code row is not explicit in the accessible snapshot; `omise/omise-node` is an Omise-owned public repository and was reviewed as a candidate, but confirm the precise source-code asset mapping on the live HackerOne page before any report.
- Programme: https://hackerone.com/omise
- Scope/policy evidence: https://bugbountytips.org/programs/hackerone/omise and https://bugbounty.fyi/programs/omise
- Asset reviewed: https://github.com/omise/omise-node
- Default branch: master; package version in package.json: 1.2.0.
- Reviewed files: README.md, package.json, index.js, lib/api.js, lib/apiResources.js, lib/logger.js, resource directory listing.
- Potential concern examined: request transport allows `OMISE_SCHEME=http`. This is a caller-controlled environment override, apparently intended for development/testing. No attacker-controlled route to set the victim server's environment was identified; therefore not a vulnerability.
- Potential concern examined: request options include Authorization header in a log call. The logger only emits when `DEBUG_OMISE=true` and explicitly redacts the Basic credential with a regex before console output. No credential leak established.
- Potential concern examined: GET request bodies are serialized into query strings. This is standard API client behaviour; no sensitive data leak or authorization bypass demonstrated.
- Tests: none executed. No local checkout/build was performed in this iteration.
- Verdict: static review only; no exploit or meaningful impact demonstrated.
- Known issue/duplicate check: public listing shows historical payouts and old program history; no exact duplicate for these rejected hypotheses was established. No report warranted.

### Sqills — Intigriti
- Listing reports the program reopened 2026-12-11; wildcard scope `*.sqills.com` and `*.sqills.team`.
- Exclusions include careers.sqills.com, welcome.sqills.com, booking.*.cloud.sqills.com, booking.*.sqills.com and *.red.sqills.team.
- Programme: https://app.intigriti.com/programs/sqills/sqillscorporatewebsite/detail
- Scope and policy snapshot: https://bugbounty.fyi/programs/sqills
- Decision: not tested. The policy explicitly prohibits automatic scanners and identifies known ticket leakage on ticket.*.cloud.sqills.com as already known. No manual authenticated test account or narrowly defined application workflow was available in this run.

### Corda Smart Contracts — HackenProof
- Programme listed active; last updated 2026-12-02.
- Exact in-scope asset: private repository https://github.com/hackenproof-public/corda-protocol-mvp
- Policy: https://hackenproof.com/programs/corda-smart-contracts/
- Critical constraint: repository access requires a request through Discord and programme participation is confidential; no access request or external contact was made.
- Decision: no source-level review possible without authorized repository access. Public `corda/corda` is a different repository and was not substituted for the in-scope asset.

### Current Finance — HackenProof
- Programme listed active; in-scope assets are four specific Sui mainnet package/governance object IDs.
- Programme: https://hackenproof.com/programs/current-smart-contracts
- Official VDP: https://www.current.finance/security-policy.html
- Public `current-finance/current-sdk` is a sample TypeScript SDK, not the production Move implementation. A third-party technical review also states that the production Move code was not available in the public repositories reviewed.
- Decision: no SDK-only issue promoted to a smart-contract vulnerability; deployed object package implementation was not available for full source trace.

## Cross-platform discovery
Checked current public programme discovery listings for HackerOne, Intigriti, Cantina, Bugcrowd, YesWeHack, HackenProof and Sherlock. No programme or target from Immunefi was selected. Code4rena, Hats Finance and BNB Chain were not source-tested in this iteration.

Discovery sources:
- https://bugbounty.fyi/research/new-bug-bounty-programs
- https://bugbounty.fyi/lists/bug-bounty-program-list
- https://bugbountytips.org/programs/new
- https://bbradar.io/

## Evidence classification
- Confirmed exploitable/reportable findings: 0
- Reproduced vulnerabilities: 0
- Plausible hypotheses retained: 0
- Static-only rejected concerns: Omise SDK transport override and log-redaction review.
- Test commands and outputs: none; no tests were run.
- Production systems: not accessed or tested.
- Submissions/communications: none.

## Next validation
1. If the Omise source-code row explicitly covers `omise/omise-node`, prioritize a local clone and run the existing offline test suite, then inspect request construction and response handling with synthetic credentials and a local mock server only.
2. For Corda, proceed only if repository access is granted through the authorized programme process; preserve confidentiality.
3. For Current, do not infer production contract behavior from the SDK; require verified source corresponding to the exact in-scope package IDs.
