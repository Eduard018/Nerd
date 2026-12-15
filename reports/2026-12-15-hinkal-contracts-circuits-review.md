# Hinkal Contracts & Circuits review — 2026-12-15

## Outcome
No new reportable vulnerability established. Source-level review only; no Solidity/Circom build, local EVM fork, proof generation, or exploit test was executed. Do not submit this as a vulnerability report.

## Programme / scope
- Hinkal Bug Bounty on HackenProof; listed live, last updated 2026-12-11.
- Exact in-scope asset: https://github.com/Hinkal-Protocol/Hinkal-Contracts-Circuits
- Programme: https://hackenproof.com/programs/hinkal-bug-bounty/
- Official scope/security summary: https://hinkal.io/security
- AI-generated reports without runnable PoC are not accepted; disclosure must remain on HackenProof.
- Inspected source ref: 61b6839aa80fc0c33bfdcde0323753c83cb2ce67.
- Known incident: 2026-07-02 old-note-format double-spend; official post-mortem says old contracts retired and replacements audited. Exclude this known issue.

## Source paths reviewed
contracts/Hinkal.sol (proof verification, root validation, execution, balance conservation, nullifier/commitment insertion); contracts/HinkalBase.sol (nullifier mapping and commitment insertion); contracts/HinkalHelper.sol (calldata integrity, dimensions, on-chain creation, relay checks); contracts/MerkleBase.sol (root history); contracts/VerifierFacade.sol (verifier dispatch); circuits/MainEVMCircuit.circom (commitment reconstruction, nullifier, Merkle path, amount conservation); circuits/NullifierCalculator.circom; circuits/SignatureVerifier.circom; circuits/BabyJubjubSubgroupCheck.circom; contracts/external-actions/emporium/upgradeable/EmporiumUpgradeable.sol; contracts/external-actions/emporium/HinkalWallet.sol.

## Candidate ledger

### HNK-01 — zero-value input / Merkle membership gating
- Status: static hypothesis rejected as currently non-exploitable.
- Observation: MainEVMCircuit gates Merkle-root equality with input amount using ForceEqualIfEnabled; amount-zero inputs therefore do not prove inclusion. Their nullifiers are nevertheless derived and, if nonzero, inserted into the global nullifier mapping.
- Attacker prerequisites: ability to submit a valid proof and transaction with an amount-zero input; no path found to make this yield positive token outflow.
- Competing explanation: the input contributes zero to per-token conservation, while Hinkal.sol checks actual balance delta against the proof's amount equation. No fund-creation path was identified.
- Reproduction: none. No local circuit or EVM test run.
- Impact: none demonstrated; do not report.
- Next validation: build an actual witness with amount=0, satisfy all constraints, then exercise a local Hinkal deployment and determine whether any nonzero balance delta can be authorized. Must show unauthorized value transfer.

### HNK-02 — Emporium unsigned/stateless operation branch
- Status: reviewed; no vulnerability established.
- Observation: verifyWallet returns early when signerAddress is zero, so operations in this mode are not authenticated by an Emporium wallet signature.
- Attacker prerequisites: caller must pass external-action authorization; runAction is onlyAllowedRecipient. Stateless branch explicitly blocks wallet-only selectors.
- Competing explanation: intended allowlisted stateless integrations; registered external-action routing controls entry. No untrusted caller route into runAction was established.
- Reproduction: none.
- Impact: none demonstrated; no report.

### HNK-03 — nullifier replay / July 2026 double spend
- Status: known issue, excluded.
- Official post-mortem: https://hinkal.io/july-2026-incident
- Official account attributes incident to an older note format and says replacements were deployed and audited. Retired implementation not retested.

## Commands / test output
- GitHub tree fetch at inspected ref: successful; Solidity and Circom paths enumerated.
- GitHub file fetches: successful for paths above.
- Build/test commands: NONE.
- Local PoC: NONE.
- Exact test output: NONE. No claim of execution is made.

## Confidence / next validation
High confidence that this pass found no reportable issue. Zero-amount membership gating merits a focused local constraint-and-EVM test only if a runnable development environment and dependencies are obtained. Until then it is a rejected hypothesis, not a finding.
