# Multi-platform bug bounty iteration — 2026-12-17 06:38 UTC

## Outcome

No vulnerability met the reportability gates. No exploit, build, or fork test was run in this iteration. No live target was touched, no report was submitted, and no programme fee was paid.

## Fresh programme and change checks

### Current Finance — HackenProof

- Policy/scope: https://hackenproof.com/programs/current-smart-contracts
- Status: active at lookup; last updated 2026-12-16.
- Exact in-scope Sui package/object targets:
  - governance: `0x7e75229b461c3179e1841deedf313338d9b0380ae7b6725cd7e0823eddb0b41c`
  - protocolPackageId: `0x45bae0425e9098ce5cba3d3fa2836220ad24c9f88aa0dffffb5a52b49319fc70`
  - leveragePackageId: `0xaab00c7753c4843716981350f869af1d0e57de360d3f5f5a3da5a52cd2aade47`
  - xOraclePackageId: `0xec244262968307f6b502f28bbf03aed94140e7467d1638b01a29ec5cc43fd769`
- Scope accepts demonstrated fund loss, unauthorized transactions, transaction manipulation and logic errors. Theoretical issues, imported-contract issues, best-practice-only issues and front-run-only attacks are excluded.
- A runnable PoC is required. Programme rules require private platform-only communication; no external contact or disclosure.
- The page currently lists a $5 submission fee. No fee was paid.
- Source access check: connected GitHub repository search for “Current Finance Sui smart contracts” returned no repositories. No package source revision or source-to-deployment correspondence was established.
- Decision: promising scoped target, but source unavailable in the connected GitHub search; no code-level claim or test.

### NEAR Web — HackenProof

- Policy/scope: https://hackenproof.com/programs/near-web
- Status: active; last updated 2026-12-11.
- In-scope: near.org, docs.near.org, *.near.org.
- Explicit exclusions include gov.near.org and *.mainnet.near.org, *.testnet.near.org, *.shardnet.near.org, *.internal.near.org.
- Web-only scope; not selected for protocol/source-level smart-contract testing.

### Platform-wide new listings and changes

- New-listing feed (2026-12-17): https://bugbountytips.org/programs/new
  - Capable for Confluence Managed Bug Bounty Engagement (Bugcrowd), first seen 2026-12-15; up to $1,500, 15 web assets.
  - Hostinger Sprint Program (POV) (Intigriti), first seen 2026-12-16; $100–$25,000, seven web assets.
- Change feed: https://bugbountytips.org/changes
  - KAYAK (HackerOne): `kayak.com/trips/ical/*` newly marked out of scope on 2026-12-17.
  - Fing (Intigriti): no longer listed on 2026-12-17.
  - Lightspark (Intigriti): `https://github.com/buildonspark/spark` removed on 2026-12-16.
  - GoDaddy VDP (HackerOne): no longer listed on 2026-12-16.
  - Fiserv scope removals recorded on 2026-12-16.
- HackerOne December changelog: https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
  - Holiday freeze on new public launches/new campaigns runs 2026-12-03 through 2027-01-11 UTC; existing campaigns booked before the freeze may continue.
- HackenProof current programme directory: https://hackenproof.com/programs
  - Ticko Testnet Web remains listed as new/live, started 2026-12-09 and updated 2026-12-16.
  - RedStone Settle remains live; prior SNAP known-issue overlaps remain rejected.
  - Rhea Finance remains listed live.
  - Current Smart Contracts is active and has a 2026-12-16 update.

## Connected GitHub research repository

- Checked recent commits in Eduard018/Nerd. Latest returned commit: `4a90ad30110bfd0f68831faa0828213163a5992d`, “Add ERC-8183 response disclosure investigation ledger” (2026-12-16 19:39 UTC).
- Repository code search for “CAS20 policy validate_children” in bnb-chain/bsc returned no results.
- Repository search for “Current Finance Sui smart contracts” returned no repositories.
- Created this non-destructive branch from the latest observed repository commit:
  `research/2026-12-17-0638-current-sui-scope-review`
- This ledger is the only intended addition; no prior files or branches were overwritten.

## Evidence ledger

| Lead | Exact asset / policy | Revision and source locations | Preconditions / reproduction | Impact and alternatives | Duplicate / known-issue check | Confidence / next step |
|---|---|---|---|---|---|---|
| Current Finance | Four Sui package/object targets listed above; HackenProof programme | Source revision unavailable; no source locations can responsibly be named | No reproduction possible without source and verified package source | Potential smart-contract fund/authorization impact is within stated focus, but no behavior established | Public policy excludes theoretical-only claims and imported-contract findings | Scope confidence high; vulnerability confidence none. Obtain public source or authorized source access, then match to package IDs before review |
| NEAR Web | near.org, docs.near.org, *.near.org | Web scope only | No application testing performed | No protocol impact established | Mainnet/testnet NEAR subdomains and gov.near.org expressly excluded | Not selected for this source-led iteration |
| Hostinger Sprint | Seven web assets per current listing; Intigriti | No source/revision reviewed | Full programme-specific testing policy not independently confirmed this run | No impact established | Fresh listing only; scope and launch date verified by change tracker | Candidate only; retrieve official rules before any testing |
| Capable for Confluence | 15 web assets per current listing; Bugcrowd | No source/revision reviewed | Full engagement-specific policy not independently confirmed this run | No impact established | Fresh listing only; scope and first-seen date verified by change tracker | Candidate only; retrieve official rules and authorized test-instance requirements |

## Commands / tests

- GitHub connected repository search: “Current Finance Sui smart contracts” — returned zero repositories.
- GitHub connected code search: “CAS20 policy validate_children” in bnb-chain/bsc — returned zero results.
- GitHub recent commits query on Eduard018/Nerd — returned latest commit listed above.
- Exploit/build/fork tests: none executed.
- Live service requests, scans, wallet interactions and production transactions: none.

## Next validation priorities

1. Establish a public or already-authorized source repository for Current Finance; match exact source package versions to the four in-scope Sui identifiers.
2. Verify full official Hostinger Sprint and Capable programme rules before considering any testing.
3. Ticko remains an alternative only through its stated researcher access process and researcher-controlled test environment.
4. Do not pay the Current Finance submission fee or any other fee without explicit user approval.
5. Continue excluding Immunefi and all previously excluded programmes.
