# Bug bounty research ledger — 2026-12-17

## Run outcome
No confirmed vulnerability. No PoC or exploit test executed. No programme contacted and no report submitted.

## Lead A — Rhea Finance (HackenProof)
- Programme: https://hackenproof.com/programs/rhea-finance-smart-contracts/
- Status: active at lookup; latest policy requires local/fork testing, reproducible PoC, excludes privileged-role actions, known issues and previously disclosed findings.
- In-scope repositories listed by programme: hackenproof-public/rhea-contracts, hackenproof-public/rnear-contract, hackenproof-public/boost-farm, hackenproof-public/burrowland.
- Source access: connected GitHub searches against the HackenProof repository names returned no indexed files. No private invitation or source access obtained.
- Public context: Rhea docs identify NEAR contracts and governance ownership; public audit summaries list older findings, including an unresolved/confirmed status for improper external method invocation in rNEAR drain_unstake. Do not retest as new without establishing version and scope.
- Known-issue/duplicate risk: high due extensive audits and prior April 2026 incident; exact incident root cause and remediation need primary-source confirmation.
- Reproduction: none; no commands/tests executed.
- Confidence: no vulnerability established.
- Next step: obtain authorized repository access or choose another fully public in-scope target; compare current deployed package IDs and commit against audit versions before testing.

## Lead B — Current Finance (HackenProof)
- Programme: https://hackenproof.com/programs/current-smart-contracts/
- Status: active at lookup; scope lists four Sui mainnet package/object identifiers (governance, protocolPackageId, leveragePackageId, xOraclePackageId).
- Rules: reproducible PoC required; theoretical findings, imported-contract issues, best-practice-only issues and front-run-only issues excluded.
- Source access: no matching public source repository identified in this run. No source code or package bytecode was downloaded or analyzed.
- Reproduction: none.
- Confidence: no vulnerability established.
- Next step: identify exact verified source/version for the four package IDs, then use a local Sui test environment; do not interact with production.

## Other platform checks
- BNB Chain official scope policy checked: https://bugbounty.bnbchain.org/scope-policy. Automated/AI-generated reports are prohibited; known issues, DoS and no-impact issues excluded.
- HackerOne: December changelog confirms public-launch/campaign freeze through 2027-01-11 UTC; existing programs may continue.
- Bugcrowd: Capable for Confluence engagement is ongoing; only its designated test namespace is authorized, customer instances/data excluded, automated scanners prohibited. No testing performed.
- Corda Smart Contracts (HackenProof): active, but source repository requires access request through Discord; no access request made.
- Hinkal: active; private-only disclosure, no external discussion; no new Hinkal source review or testing this run.
- Intigriti, YesWeHack, Cantina, Sherlock, Code4rena and Hats Finance: public listings/policy discovery performed; no additional target passed both scope-verification and source-access gates in this run.
- Immunefi excluded.

## Exact test output
No tests executed. Therefore there is no test command/output to report.

## Decision
Stop both leads at source-access/verification gates. No report, PoC, or severity assigned.
