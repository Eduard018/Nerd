# Mezzanine Sherlock triage — 2026-12-15

Status: no novel, reproducible vulnerability established. No report submitted.

## Programme and scope
- Sherlock Mezzanine, reported live from 2026-12-14.
- Public scope tracker lists:
  - https://github.com/mezzanine-finance/smart-contracts
  - https://github.com/woof-software/mezzanine-sc
- Tracker summary: Critical bounty up to 250,000 USDC; accepts Critical/High/Medium; 250 USDC submission deposit returned if valid; coded PoC required.
- Primary Sherlock page could not be retrieved during this run; treat the live platform policy as authoritative before any future testing or submission.
- Immunefi excluded.

## Source snapshot
Repository: mezzanine-finance/smart-contracts
Latest commit visible in connected GitHub commit search: 6d557663c1f3a226646d56fa9c4b7eefafbadb81 (2026-11-05).
Fetched blob SHAs:
- README.md: 983d2f76ca38e41faaf785cf79b108f3c8fa86c6
- contracts/MZUSD.sol: 806dcd3b525f4643a11cd1eb985aa218f8011be6
- contracts/IssuanceVault.sol: 25f6ebfcf452ed756755926daea0792c67871c78
- contracts/Tranche.sol: 176b5a7b466a1aa2559b4f672f19ad8e7eafa747
- contracts/LossManager.sol: 23ba7a97635375eb3ed86ec9f20996f6332aaca3
- contracts/Allowlist.sol: e4890882902aa64d0e607dd6e3e014046132378b
- contracts/automation/UmbrellaEpochFinalizer.sol: ab0d0bbbad19c7a3c603234895a61ada59748bbb
- contracts/automation/NavOracleAutomation.sol: 60c49958dcec29c0966e8a2a24d6dbd5897b7810
- documentation/protocol-overview.md: ef966ca804f91a75494b0d2c3b666671f32a5ea7d
- documentation/access-control.md: 2af030a2e78463754a94b0d94976d7efedce79c6
- documentation/pause-manager.md: 8b4f9532ca503d04d1e3fbb855a91247e9be9e06

## Hypotheses reviewed and rejected
1. MZUSD transaction-wide transient deposit netting: the accounting nets withdrawals against same-transaction deposits in aggregate. A deposit/transfer/withdraw sequence does not create value beyond the net USDC deposited; no cap bypass with economic gain was established.
2. Tranche umbrella claim rounding/reservedAssets: pro-rata floor dust remains reserved; reducing reservedAssets by the full entitlement while transferring any configured yield reduction net amount returns the difference to tranche NAV. No unauthorized payout or accounting insolvency was established.
3. LossManager paired-loss split and pause handling: paused side is explicitly assigned zero TVL; proportional split arithmetic is bounded by pair TVL. No attacker-controlled path to exceed tranche balances was found.
4. Allowlist implementation-initializer issue: historical audit tracker lists an Allowlist initializer hardening observation, but current source constructor calls _disableInitializers(); not a new finding.

## Access / coverage limitations
- Fetch of woof-software/mezzanine-sc/README.md returned GitHub 404; second in-scope source asset was not inspected.
- No local clone, compiler, Foundry, or fork tests were run in this iteration.
- No runtime output or PoC is claimed.
- No production calls, transactions, reports, or payments made.

## Next validation
Obtain current official Sherlock rules and inspect the second scoped repository through an accessible source snapshot. Only proceed to a local harness after confirming dependencies and a specific attacker-controlled invariant violation.
