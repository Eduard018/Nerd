# Scope clarification and follow-up — 2026-12-17 21:38 UTC

## NAVI has two distinct HackenProof programmes

The earlier ledger compared the NAVI Protocol Web page with NAVI's general smart-contract bounty documentation. These are separate programmes, not necessarily conflicting scope statements:

1. Web programme: https://hackenproof.com/programs/navi-protocol-web
   - Its current page (last updated 2026-12-17) lists both `https://naviprotocol.io` and `https://app.naviprotocol.io`.
   - This page is the controlling scope for the web programme.
   - No web asset was tested.

2. Smart-contract programme: https://hackenproof.com/programs/navi-protocol
   - The official smart-contract bounty docs at https://docs.naviprotocol.io/docs/protocol/security/bug-bounty list `lending_core` and `oracle`, and state that the web app/API are not in scope for this separate smart-contract programme.
   - Do not conflate the two programmes or transfer scope between them.

## Unitus V2 screening

- HackenProof current listing: https://hackenproof.com/programs/unitus-v2-smart-contracts/
- The programme is active; its page shows a last update of 2026-10-17 (not 2026-12-17; the sorted directory listing timestamp was not the programme's actual update date).
- Exact scope is only contracts and functions already deployed and currently active, referenced through the deployments wiki: https://github.com/UnitusLabs/Contracts/wiki/Deployments#base-contracts
- Rewards $1,000–$50,000; PoC required; report within 24 hours exclusively through HackenProof; no public disclosure.
- All testing must use private testnets; mainnet/public-testnet contract testing is prohibited. Admin-key ownership attacks and privileged-address prerequisites are excluded. Oracle manipulation/flash-loan attacks are not categorically excluded, but incorrect third-party oracle data is.
- Critical requires direct theft of principal, permanent lock of principal/treasury or insolvency; critical theft must meet the programme's specified materiality condition.
- No Unitus source was retrieved and no tests were run. Candidate remains unselected until exact active deployed contract addresses and matching source commit can be established.

## Other fresh search checks

- HackerOne December changelog: public-launch/campaign freeze remains through 2027-01-11 UTC; pre-booked campaigns can continue.
- Bugcrowd Capable for Confluence became public on 2026-12-15; it is a potential isolated researcher-controlled instance, not permission to test customer instances.
- Code4rena official homepage states the platform is closed.
- HackenProof updated-programme directory on 2026-12-17 listed Unitus V2, NonKyc.io, Bitunix Web and NAVI Protocol Web as active/updated entries; programme-specific detail must be verified before selection.
- Immunefi remains excluded.

No new vulnerability, test result or PoC is claimed in this addendum.
