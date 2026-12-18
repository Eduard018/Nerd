# Multi-platform bug bounty iteration — 2026-12-18 21:38 UTC

## Outcome
No confirmed, reproduced, submission-ready vulnerability. Fresh web research completed; connected GitHub checked. No production or public-testnet probing, builds, PoCs, reports, contacts, or payments occurred. Immunefi excluded.

## 1. NEAR AI — new active HackenProof programme (highest-priority new lead)
- Official programme: https://hackenproof.com/programs/near-ai
- Live status verified 2026-12-18; launched and last updated 18 Dec 2026.
- Listed assets: cloud-api.near.ai (Inference API); cloud.near.ai (web console); agent.near.ai (agent hosting web app while online); cloud-platform.near.ai (sign-in, organizations, API keys and billing API); cloud-admin.near.ai (admin console); *.near.ai (subdomain takeover only).
- Out of scope: docs.near.ai and trust.near.ai (third-party hosted); staging/development unless it exposes production data/access; customer, partner, model-provider and other third-party systems.
- Reward range $100–$50,000; Critical $20k–$50k, High $10k–$20k, Medium $5k–$10k, Low $100–$1k. 100 reputation points, KYC for payment, runnable PoC, $5 submission fee. Programme listing showed 16 submissions, $0 paid at search time.
- Policy: https://hackenproof.com/programs/near-ai
- Accepted impacts include unauthorized cross-user request/response/conversation/file access or account/API-key takeover; unauthorized admin; material billing manipulation; RCE on production or sandbox escape reaching host/internal systems/another user's data.
- Prompt injection only in scope if researcher-controlled content makes platform reach another user's data or bypass a platform control; must use two accounts owned by researcher. A victim's own request exposing its own data through tools it enabled is excluded. Own-account tool execution/network access inside sandbox is excluded unless it reaches host/internal NEAR AI systems/another user's data.
- Rules: only accounts/orgs owned by researcher; stop immediately if another person's data is reached, do not save/copy/share; ask via HackenProof for inference credits if needed; no scanner-generated heavy traffic; no DoS; report through HackenProof within 24 hours of discovery; AI allowed only with reproduced issue and runnable PoC.
- Architecture context: NEAR AI public materials describe private inference/chat using Intel TDX and NVIDIA confidential computing, with attestation. Trust Center: https://trust.near.ai/ . This is vendor architecture context, not independent verification of each deployed component.
- Connected GitHub installed-repository search for nearai returned no installed repositories. Public legacy nearai/nearai is explicitly deprecated and its server components were shut off in 2025; it is not evidence for the current cloud service.
- No API requests, account creation, cross-account tests, or production interactions performed. No source-to-deployment correspondence established.
- Initial research hypotheses only: tenant isolation between org/API-key/billing identifiers; authorization binding between inference requests and stored conversations/files; attestation/verification state binding; agent hosting isolation. Do not probe until current docs/API contract and allowed researcher-account setup are understood.
- Next: inspect current official developer docs and any public current service SDK/repositories; establish a two-owned-account, synthetic-data test design; do not access third-party data.

## 2. Unitus V2 — scope materially updated 17 Dec
- Programme: https://hackenproof.com/programs/unitus-v2-smart-contracts
- Active; last updated 17 Dec 2026; $1k–$50k; funded deposit; 100 reputation points and PoC required.
- Scope limited to already deployed and active contracts listed at https://github.com/UnitusLabs/Contracts/wiki/Deployments#base-contracts. Programme says active only on Ethereum mainnet and Conflux eSpace as of 15 Dec 2026. Deprecated chains (Arbitrum, Optimism, Polygon, BSC, Base) are removed; only withdraw/repay/liquidate allowed on those deprecated deployments. Contracts and Oracle repos are reference only unless listed in deployment scope.
- Rules prohibit testing mainnet or public testnet contracts; all testing must be on private testnets. Oracle/third-party contract testing, DoS, mass scanners and third-party applications are excluded.
- In-scope impacts include principal theft/locking, insolvency, treasury theft, yield theft, temporary principal lock, unintended interest-rate manipulation, and limited accounting/infrastructure impacts.
- Important new lead: 17 Dec scope update narrows active deployment targets. Do not use stale multi-chain deployment assumptions. Next step is retrieve deployment table and exact code/commit, then build local private harness for correlated-price Supercharged Mode and cross-chain accounting only where active deployed contract is listed. No test executed.

## 3. BNB Chain Hooke — current official schedule and policy
- Official upgrade: https://docs.bnbchain.org/announce/hooke-bsc/
- Official release notes: https://www.bnbchain.org/en/releases
- Chapel testnet activation: 21 Dec 2026 06:30 UTC; mainnet targeted mid-to-late Jan 2027, exact time TBD.
- Mandatory clients: BSC-Geth v1.8.3 and BSC-Reth v1.0.1. BEP-736 precompiles: ML-DSA-65 at 0x71; SLH-DSA-SHA2-128s at 0x72. MEV Builder Key Registry configuration takes effect independently of hardfork; MEV-enabled Geth nodes need admission mode configured or startup fails. Operational configuration requirement, not a vulnerability.
- Current bounty scope/policy: https://bugbounty.bnbchain.org/scope-policy
- In-scope source repos include bnb-chain/bsc, bnb-chain/reth, bnb-chain/reth-bsc, tss-lib and listed genesis/Greenfield contracts.
- Policy prohibits testing mainnet/public-testnet contracts; PoCs should fork mainnet. AI/automated reports prohibited unless independent researcher analysis. Known audit issues excluded. Do not test Chapel simply because upgrade is imminent; no authorization for public testnet testing.
- Next: local differential test vectors across Geth/Reth implementations and precompile boundary/canonical-encoding behavior, only against source/local clients.

## 4. Beldex — active contest status refreshed
- Official: https://hackenproof.com/audit-programs/beldex-audit-contest
- Exact target commit 51bdf7030e724e7e6defac0c103024432be80188; contest 9–30 Dec 2026; private testnet only; KYC, PoC, $5 non-refundable fee.
- Current search listing showed 565–583 submissions depending on page snapshot, $0 paid. Do not treat submission count as evidence of issue quality.
- CI workflow commands previously retrieved, not executed. Known fixed classes remain excluded absent a distinct regression. Next step remains obtain exact checkout and run tests locally; no build or test result claimed.

## 5. Other platform sweep
Fresh searches completed for HackerOne, Intigriti, Bugcrowd, YesWeHack, Cantina, Sherlock, Code4rena, Hats Finance, HackenProof and BNB Chain.
- HackerOne December changelog: public launch/new campaign freeze 3 Dec 2026 through 11 Jan 2027; campaigns booked before freeze may continue.
- YesWeHack Hacktivity showed 18 Dec entries: Open Redirect, XXE and Improper Authentication; 17 Dec included Business Logic, IDOR and Request Smuggling. Platform trends only, not findings against tested assets.
- Cantina: Paxos public bounty advertised up to $1m USDG; official Paxos launch post dated 27 Mar 2026. Need current Cantina policy/scope before choosing contract.
- Sherlock: Mezzanine remains live, up to $250k critical; scope removed woof-software/mezzanine-sc on 15 Dec. In-scope repo is mezzanine-finance/smart-contracts; Ethereum mainnet only. Policy copied 16 Dec; recheck live policy before testing.
- HackenProof: new NEAR AI programme 18 Dec; Unitus V2 materially updated 17 Dec; HSuite/Beldex contests end 30 Dec; Bitcoin Hyper contest ends 22 Dec.
- Hats Finance and Code4rena: no fresh verified source-backed target from this search.
- Immunefi explicitly excluded.

## Execution ledger
- Web search: completed twice during this run.
- Connected GitHub: confirmed Eduard018/Nerd; searched installed repositories for HSuiteNetwork and nearai, no matching installed repos.
- GitHub research branch created: research/2026-12-18-2138-near-ai-and-unitus-refresh.
- Local builds: 0. PoC/exploit tests: 0. Production/public-testnet interactions: 0.
- Reports submitted / programmes contacted: 0. Fees paid: $0. Confirmed vulnerabilities: 0.

## Next iteration priorities
1. NEAR AI: source/docs/API contract mapping and a safe two-owned-account tenant-isolation test design; stop on any exposure of another user's data.
2. Unitus: verify exact deployed active contracts on Ethereum and Conflux eSpace and inspect the 17 Dec scope change; private local harness only.
3. Beldex: obtain exact pinned checkout and run documented CI suite.
4. BNB Hooke: local cross-client signature verification vectors; no public testnet interactions.
5. Mezzanine: proxy-to-implementation mapping and local accounting invariants.