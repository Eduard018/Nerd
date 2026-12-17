# Multi-platform bug bounty iteration — 2026-12-17 22:38 UTC

## Outcome
No confirmed new exploitable/reportable vulnerability. No local build or exploit test was run. This iteration materially narrowed Unitus eligibility, checked a fresh NonKyc audit, and selected DeXe as a possible next source-level target. This is evidence tracking, not a vulnerability report.

## Unitus V2 Smart Contracts — HackenProof

- Programme: https://hackenproof.com/programs/unitus-v2-smart-contracts/
- Status: active now; current page shows last updated 2026-10-17, reward range $1,000–$50,000, PoC required.
- Exact programme scope points to: https://github.com/UnitusLabs/Contracts/wiki/Deployments#base-contracts
- Programme policy: https://hackenproof.com/programs/unitus-v2-smart-contracts/
- Current deployment wiki: https://github.com/UnitusLabs/Contracts/wiki/Deployments
- Deployment wiki says edited 2026-12-17.
- Crucial scope/operational restriction: Base section explicitly labels deployment “Off-boarded, only withdraw, repay, liquidate allowed.” Therefore do NOT investigate fresh supply/borrow or assume normal Base market activity. Any candidate must be confined to permitted withdraw/repay/liquidate flows on the listed Base deployments.
- Base listed contracts include proxyAdmin 0x3BbB16351059D7405b2C41D9Fb9B89d71A8A1A4f, timelock 0xa4e5ebEdcD1129Ed30C77644a70F4dd3c2d482cc, msdController 0x82a295b259316c6180BBb7405909a2D1dB63e6D8, USX 0xc142171B138DB17a1B7Cb999C44526094a4dae05, oracle V3 0x4B60aA7777c96D595c4a662B654D73F579fF3650, controller 0xBae8d153331129EB40E390A7Dd485363135fcE22, controllerExtraImplicit 0x95c06b4b6902b0aE37dDFf281d2c785313C86691, controllerExtraExplicit 0xd556fb139a36F5EA809636B9858C5e3fe1613EA4, iETH 0x76B5f31A3A6048A437AfD86be6E1a40888Dc8Bba, iwstETH 0xf8fBD6202FBcfC607E31A99300e6c84C2645902f, icbETH 0x6D9Ce334C2cc6b80a4cddf9aEA6D3F4683cf4a50, iUSDC 0xBb81632e9e1Fb675dB5e5a5ff66f16E822c9a2FD, iUSX 0x82AFc965E4E18009DD8d5AF05cfAa99bF0E605df.
- Explicitly marked out-of-scope on Base: rewardDistributor, defaultTimeLock, timeLockStrategy.
- Critical rule: no testing against mainnet or public testnet contracts; all testing must be on private testnets. Third-party oracle/smart-contract testing, DoS, social engineering, and automated high-traffic testing prohibited.
- Qualifying impact includes principal theft/permanent lock, insolvency, treasury/yield theft, temporary principal/treasury lock, unintended rate manipulation, unexpected infrastructure behavior. Admin-key/privileged-address attacks excluded.
- Attack preconditions/source path: not established. Public GitHub connected-repository search for UnitusLabs/Contracts returned no installed repository, and the web source could not retrieve repository code. Do not claim source review or PoC.
- Exact reproduction command/output: none; no local test performed.
- Known issue check: programme links https://github.com/UnitusLabs/Contracts/wiki/Bounty-Program-Disclaimers-&-Scope-Clarification; content could not be retrieved this run.
- Assessment: Unitus remains only a narrowed candidate for the Base withdraw/repay/liquidate surface. Previous broad framing of Base as a normal active lending market is inaccurate. Confidence in eligibility: medium for the three allowed actions, low for any unverified implementation hypothesis.
- Next step: obtain the actual Contracts repository source through an authorized/public source route, pin the deployed implementation versions, read the linked disclaimer, then create a local fork of the relevant Base deployment and test only withdraw/repay/liquidate with synthetic actors. No test until exact code and deployed implementation mapping are confirmed.

## NonKyc.io — HackenProof

- Programme: https://hackenproof.com/programs/nonkyc-dot-io
- Status: active; current listing updated 2026-12-17; $50–$5,000; PoC required; $5 submission fee.
- In-scope assets: https://nonkyc.io, https://api.nonkyc.io, wss://ws.nonkyc.io, https://nonkyc.io/download/latestAPK, https://ios.nonkyc.io/.
- Hard exclusion: support-ticket system is out of scope in all web/API/mobile forms since 2026-10-30. No ticket creation, reply, close, attachment, staff panel or scripted endpoint testing. Violations can result in removal and blocking.
- Fresh independent assessment: https://hacken.io/audits/nonkyc-io/pt-nonkyc-web-api-sep2026/
- Audit published/finalized 2026-12-17; scope web https://nonkyc.io/wsapi and API/WS https://api.nonkyc.io; 0 findings, 0 accepted, 0 mitigated.
- Programme permits business logic, payments, RCE, injection, IDOR, sensitive disclosure, SSRF, CSRF, XSS and directory traversal with clear impact. Do not test any production system under this run's non-interaction constraint.
- No source repository retrieved; no source path, exploit prerequisites, test command or output established.
- Assessment: fresh audit is a useful baseline, but zero findings is not proof of absence. Avoid ticket subsystem completely. No candidate promoted.

## NAVI Protocol smart contracts — HackenProof

- Programme: https://hackenproof.com/programs/navi-protocol/
- Current scope: lending_core and oracle. incentive.move and incentive_v2.move excluded, except where impact lands on in-scope contracts.
- Policy: https://docs.naviprotocol.io/docs/protocol/security/bug-bounty-program
- Current known issue/audit exclusion policy must be checked before any further candidate. Prior liquidation/accounting and dynamic-calculator hypotheses remain rejected; no new premise found this run.
- No tests or builds run.

## DeXe Protocol Smart Contracts — fresh candidate

- Programme: https://hackenproof.com/programs/dexe-protocol-smart-contracts/
- Status: active; last updated 2026-12-11; scope repository https://github.com/dexe-network/DeXe-Protocol/tree/master/contracts; rewards $500–$500,000; KYC and PoC required.
- Testing must occur on local forks of public testnet or mainnet; no testing on deployed mainnet/public-testnet contracts.
- Previous audit findings are excluded: https://github.com/dexe-network/DeXe-Protocol/tree/master/audits
- SphereX on-chain protection can revert suspicious transactions; this is expected. Findings whose transaction can be reverted by SphereX are discounted by one severity level; any candidate must demonstrate it can overcome the protection for Critical impact.
- No source was retrieved and no exploit hypothesis or test established this run. Next step: retrieve exact current contract commit and audit corpus, map active deployed contracts, then perform local-fork review only.

## Current platform and policy sweep

- Unitus V2: active, updated 2026-10-17; exact Base deployment scope checked against wiki edited 2026-12-17. Base off-boarded except withdraw/repay/liquidate.
- NonKyc.io: active, updated 2026-12-17; hard support-ticket exclusion confirmed. Independent Hacken web/API pentest finalized 2026-12-17 with zero findings.
- DeXe Protocol: active, updated 2026-12-11; local-fork-only, prior audit findings excluded, SphereX behavior affects severity.
- NAVI smart contracts: active; source scope remains lending_core/oracle.
- Hostinger Sprint: current page still shows seven assets and 23 Nov 2026–17 Jan 2027 window; exact policy is available at https://app.intigriti.com/programs/hostinger/hostingersprintprogrampov/detail. No account or target interaction.
- YesWeHack current public listing: Louis Vuitton, Telenor Sweden, FDJ United; Telenor policy change permits multiple researcher-owned accounts but forbids any access to other users' data.
- Cantina: current public Cantina Bounty is limited to cantina.xyz and spearbit.com; no new external programme target selected.
- Sherlock: latest contest tracker reports zero active audit contests.
- Code4rena: official homepage says platform closed.
- BNB Chain: official scope confirms bnb-chain/bsc, bnb-chain/reth and bnb-chain/reth-bsc in scope; DoS and known issues excluded; reports must be independently authored. Official policy https://bugbounty.bnbchain.org/scope-policy.
- BNB v1.8.3 released 2026-12-17; Chapel testnet Hooke activation 2026-12-21 06:30 UTC; mainnet activation not scheduled in this release. Release https://www.bnbchain.org/en/releases.
- Immunefi excluded as instructed.

## Execution ledger

- Web lookups completed this run: current Unitus policy and deployments wiki, BNB policy and release, NonKyc programme and independent audit, NAVI scope, DeXe policy, YesWeHack listing, Cantina listing, Sherlock tracker, Code4rena homepage, Hostinger programme.
- Connected GitHub: confirmed Eduard018/Nerd repository is available. Search for UnitusLabs/Contracts returned no repository in connected installation; no private access or authorization bypass attempted.
- Source files fetched this run for target programmes: 0.
- Local builds/tests executed: 0.
- PoCs created: 0.
- Production requests/interactions: 0.
- Reports submitted: 0.
- Money spent: $0.

## Conclusion and next actions

No qualifying vulnerability was found. The most important change is a scope correction: Unitus Base is off-boarded for normal supply/borrow; only withdraw, repay and liquidate are allowed, and all testing must be on a private testnet. NonKyc's 17 Dec independent pentest reported zero findings, but its ticket subsystem is expressly forbidden. DeXe is a new local-fork-only candidate with substantial prior-audit and SphereX exclusions.

Do not submit anything from this run. Continue with source retrieval and private local-fork analysis of DeXe and Unitus's permitted Base flows.