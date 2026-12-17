# Multi-platform bug bounty research ledger — 2026-12-17 03:38 UTC

## Run outcome
No confirmed, reproduced, submission-ready vulnerability. No production interaction, report submission, programme contact, or spend. No test/build was executed in this run.

## Lead A — Hex Vulnerability Disclosure Program (Intigriti)

- Official programme: https://app.intigriti.com/programs/hex/hex/detail
- Exact in-scope assets shown by current official page: `https://app.hex.tech`, `https://hex.tech`, `https://bugbounty.hex.tech` (third asset added 14 Dec 2026).
- Reward: disclosure-only, no bounty.
- Critical rules: do not test production app.hex.tech; only use owned/explicitly authorized accounts; obtain test environment access by emailing bug-bounty@hex.tech with an @intigriti.me address; the test environment supplies two separate enterprise org admin accounts.
- Focus: cross-org/workspace data leaks, authn/authz across web/API/CLI/MCP/agents, RCE outside kernels, container/microVM escapes, core-domain XSS, AI security affecting customer data.
- Exclusions include kernel code execution, cell-output domain JS, tier bypass, rate-limit-only findings, prompt disclosure alone, and no-impact/theoretical issues.
- Policy source reviewed: https://app.intigriti.com/programs/hex/hex/detail
- Source of activity and 14 Dec scope addition: https://bugbounty.fyi/programs/hex-vulnerability-disclosure-program
- Source revision / source files: not applicable; this is a hosted service.
- Attack preconditions: not established.
- Reproduction steps / exact command / output: none; no environment access was requested and no application was tested.
- Impact: none demonstrated.
- Competing explanations: authorized staging environment is deliberately provisioned for cross-org testing; production is explicitly prohibited.
- Known issue/duplicate check: programme page shows recent accepted submission activity, but no public report details adequate for duplicate analysis.
- Confidence: programme/scope verified; no vulnerability hypothesis yet.
- Next validation: only after the user independently has an Intigriti account and the programme's approved test-environment access. Do not email the programme or create accounts without authorization.

## Lead B — BNB Chain reth-bsc MEV gRPC listener exposure (rejected as reportable)

- Programme/policy: https://bugbounty.bnbchain.org/scope-policy
- Exact in-scope asset: https://github.com/bnb-chain/reth-bsc
- Examined release/revision: `b37a9b4798c44d42933d5cda3e8666cad4a6e29b` (v1.0.0).
- Relevant files:
  - `src/main.rs`: listener host is taken from `builder.config().rpc.http_addr`; configured gRPC port is then bound.
  - `src/grpc/mev.rs`: plaintext tonic gRPC listener; concurrency semaphore, timeout, max message size, RLP decoding and common MEV submitter path.
  - `src/node/miner/config.rs`: gRPC enabled only when mining and BidBlock are enabled and gRPC is not disabled; default port 8552.
  - `proto/mev.proto`: SendBidBlock request contains RLP, builder signature and validator_host_name routing hint.
  - `MINING_QUICKSTART.md`: explicitly says listener binds to configured HTTP host, is plaintext, and must be kept on a private validator/sentry network or protected by trusted proxy, network ACL or mTLS termination.
- Hypothesis considered: when HTTP RPC host is configured to a public interface, the optional gRPC service inherits that bind address and may also be publicly reachable.
- Source path: `main.rs` sets `mev_grpc_host = builder.config().rpc.http_addr`; when configured gRPC is enabled, it binds `SocketAddr(mev_grpc_host, port)`; `start_mev_grpc_server` starts a plaintext service.
- Attacker prerequisites: would require a publicly reachable validator gRPC port and BidBlock listener enabled. No deployment or reachable instance was probed.
- Why rejected: the project explicitly documents this exact binding and plaintext transport and instructs operators to use private networking/ACL/mTLS. BNB excludes DoS; no unauthorized accepted bid or meaningful confidentiality/integrity impact was demonstrated. This is currently a deployment-hardening concern, not a reportable code vulnerability.
- Tests: none run. Existing source includes tests for listener operation, malformed/oversized payload rejection, concurrency admission, panic recovery and timeout, but those tests were inspected, not executed.
- Exact test command/output: none.
- Confidence: high confidence that source binds to HTTP host and is plaintext; low confidence of any bounty-eligible vulnerability.
- Next validation: do not retest absent new evidence of a real configuration or authorization bypass. A purely exposed listener is not sufficient.

## Lead C — BNB Chain reth-bsc CAS20 policy registry (static review only)

- Programme/policy: https://bugbounty.bnbchain.org/scope-policy
- Exact in-scope asset: https://github.com/bnb-chain/reth-bsc
- Revision: `b37a9b4798c44d42933d5cda3e8666cad4a6e29b`.
- Files reviewed: `src/evm/precompiles/cas20/policy.rs`, `src/evm/precompiles/cas20/mod.rs`, `src/evm/precompiles/cas20/tests.rs`, `src/evm/precompiles/cas20/test_host.rs`, `src/node/evm/cas20_seed_tests.rs`.
- Security invariants examined: only policy admins may mutate policy/member sets; malformed IDs are denied; sentinel allow/block policies are immutable; composite policies may only reference existing non-sentinel non-composite child policies; policy writes require feature activation and non-static execution.
- Static trace: `create_composite_policy` calls `validate_children` before allocating its own ID; `validate_children` requires 2–4 children, checks existence, then rejects sentinels and composite children. `update_composite` checks existence, type and caller admin before replacing children. `is_authorized` evaluates only direct allow/block or bounded composite children; nesting/cycles are rejected.
- Attack preconditions: none identified.
- Reproduction steps / command / output: none; no tests executed.
- Impact: none demonstrated.
- Competing explanations: bounded, non-nesting composites are an intentional design; admin-only updates are expected.
- Known issue/duplicate check: in-tree CAS20 test suite includes policy and composite coverage; no independent audit/known-issue comparison completed in this run.
- Confidence: static review only; no candidate.
- Next validation: compare the exact BNB implementation with go-bsc reference implementation and external BEP-702 audits before deeper testing.

## Platform rotation / fresh public checks

- HackerOne: holiday freeze on new public launches/campaigns remains in effect through 11 Jan 2027 UTC; existing campaigns booked before freeze may continue. https://docs.hackerone.com/en/articles/18777795-december-2026-changelog
- Intigriti: Hex VDP (newly added test environment on 14 Dec) and Hostinger Sprint (7 assets; $100–$25,000) verified from current public listings. Hostinger scope: https://bugbountytips.org/programs/intigriti/hostingersprintprogrampov
- Cantina: Plasma One listed active, up to $25,000; no authoritative source repository and full programme policy verified in this run, so no source audit claimed. https://bountyhunte.rs/programs/plasma-95c90aa2
- Sherlock: Mezzanine remains listed as a 14 Dec launch, but not retested. https://bugbounty.fyi/research/new-bug-bounty-programs
- Bugcrowd: Capable for Confluence managed engagement newly listed 15 Dec; no test performed. https://bugbountytips.org/programs/new
- YesWeHack, HackenProof, Code4rena and Hats Finance: current public listings searched; no additional candidate cleared exact-scope + accessible-source gates during this run.
- BNB Chain: official scope page checked; AI-generated/automated reports prohibited; exact evidence and human-authored report required.
- Immunefi explicitly excluded.

## Execution summary

- Web searches: completed.
- Connected GitHub source retrieval: completed for reth-bsc.
- GitHub code searches: completed for gRPC listener, admission delegation, CAS20 policy.
- Files fetched: six reth-bsc source/docs files plus CAS20 source/test files.
- Build/tests/fork: 0.
- Production interactions: 0.
- Report/contact/payment: 0.
- Confirmed reportable findings: 0.
