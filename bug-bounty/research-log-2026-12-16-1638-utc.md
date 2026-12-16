# Bug bounty research log — 2026-12-16 16:38 UTC

## Outcome
No confirmed reportable vulnerability. No PoC against a production-relevant attacker path was established. No report submitted; no live system tested; no money spent.

## Fresh programme intelligence
- Intigriti Hostinger Sprint Program (POV), first indexed 2026-12-16: seven reported in-scope web assets: ai-builder.hostinger.com, builder.hostinger.com, ecommerce.hostinger.com, hpanel.hostinger.com, mail.hostinger.com, payments.hostinger.com, reach.hostinger.com. Secondary trackers list $100–$25,000 and full safe harbour, but authoritative Intigriti programme terms were not retrieved in this run. Hostinger's own responsible disclosure policy is a separate programme/policy and must not be assumed to govern this Sprint. No testing performed.
- YesWeHack public directory on 2026-12-16 lists FDJ United (33 scopes, €50–€15,000), EZVIZ (21 scopes, $1–$1,000), and Telenor Sweden (20 scopes, €50–€6,000). FDJ listing requires prescribed user-agent suffix and self-register; no testing performed.
- Ticko Testnet Web (HackenProof) currently active; exact target https://testnet.ticko.xyz only. Rules require Discord access code and researcher-owned wallets/accounts/test funds; mainnet beta, contracts, mobile, third-party services excluded. No access code, no testnet interactions. https://hackenproof.com/programs/ticko-testnet-web
- BNB Chain official scope lists bnb-chain/bnbagent-sdk. Policy prohibits AI-generated/automated reports; reports must reflect independent researcher analysis and include a reproducible PoC. https://bugbounty.bnbchain.org/scope-policy

## BNB Agent SDK source review
Repository: https://github.com/bnb-chain/bnbagent-sdk
Retrieved revision from GitHub code search: 9ccb752beeaabe699810aac748e028dac965d247 (search-index revision; full repository checkout and build not performed).

Files retrieved: python/bnbagent/x402/budget.py; python/bnbagent/x402/signer.py; typescript/src/x402/budget.ts; typescript/src/x402/signer.ts; docs/twak.md; python/bnbagent/wallets/README.md.

### Lead: public budget.rollback arithmetic
- Observation: Python rollback subtracts int(amount) and floors at zero; TypeScript rollback subtracts bigint and floors at zero. Neither rollback API validates non-negative input or binds rollback to a reservation identifier.
- Source path: X402Signer.sign_payment/signPayment reserves before wallet signing; on signing exception it calls rollback exactly once. TWAK payer paths similarly rollback only when code establishes payment could not have been sent. TS Altana payer has additional reconciliation for lower-than-quoted payment.
- Potential concern: arbitrary negative or repeated rollback can alter the in-memory tracker, but the caller needs access to the local signer/tracker API. No untrusted remote request path to invoke rollback was established. A local agent/tool with arbitrary method access could already misuse its own signer object; this is not an independent remote security boundary bypass.
- Impact: not demonstrated beyond local policy-state corruption/availability misuse. Do not report.
- Competing explanation: public method is an application-level bookkeeping API; integrations are responsible for encapsulating it. Existing tests explicitly exercise reservation rollback and preservation of pre-existing spend.
- Reproduction: no actual package tests executed. Source inspection only.
- Status: rejected as unproven/non-reportable.

### ERC-8183 checks
- Docs state permissionless settle, non-pausable/non-hookable claimRefund after expiry, optimistic policy (silence after dispute window => approval; whitelisted voter quorum => rejection).
- fund now pins expected budget and reverts atomically with BudgetMismatch; docs state this replaced prior client-side status pre-check and closed a check-then-fund race.
- No contract implementation source or deployed contract version was validated in this run; no claim of an ERC-8183 contract vulnerability.
- Prior SDK security fixes are documented in release history; do not repeat known fixes without evidence of regression.

## Execution record
- Web searches: completed for current programme changes, Hostinger, YesWeHack, Ticko and BNB policy.
- GitHub connector: searched repository code and fetched five files/docs.
- Local clone/build/tests: not executed.
- Foundry/Hardhat: not executed.
- Testnet/live service interactions: none.
- Submission: none.

## Next validation priorities
1. Obtain and read the authoritative Intigriti Hostinger Sprint policy before considering any testing; do not infer policy from Hostinger's separate HackerOne responsible-disclosure page.
2. For BNB SDK, focus on externally controllable integration boundaries rather than caller-misuse of local budget methods. Inspect complete ERC-8183 contract deployment/source and verify exact asset/version scope before testing.
3. Ticko only after authorized access code is obtained; test solely on listed testnet with two researcher-controlled accounts and mock funds.
4. Continue excluding Immunefi and all previously excluded programmes.