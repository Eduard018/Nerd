# Bug bounty research — NoirWallet authorization-boundary review

Date: 2026-12-15
Programme: HackenProof — NoirWallet
Programme status: Active when checked on 2026-12-15
Policy: https://hackenproof.com/programs/noirwallet
In-scope repositories:
- https://github.com/NoirWallet/noir-wallet
- https://github.com/NoirWallet/zcash-wallet-wasm
- https://github.com/NoirWallet/zcash-wallet-adapter

## Scope and rules checked

The live programme page lists the Chrome extension, Rust/WASM core, dApp SDK, and Zcash wallet adapter. It permits source review and isolated local testing. Production infrastructure testing, third-party systems, user data access, service disruption, and public disclosure of unresolved vulnerabilities are prohibited. Official supported releases/Beta builds are required; source-only observations must be tied to an eligible build. Maximum advertised reward is $5,000. No report fee was paid and no report was submitted.

## Sources inspected

Repository: `NoirWallet/noir-wallet`
- `packages/sdk/src/provider.ts` — blob SHA `25914476ce2c3a1c124cc53f438a0afc6ca87bcf`
- `packages/sdk/src/chains/zcash/api.ts` — blob SHA `01f9d1294bfa9f0dd1f57afd0c9dfbe5e7ba8833`
- `packages/sdk/src/chains/zcash/provider.ts` — blob SHA `e0a529384e01e86bcb97a6ae2d544cd55499e65c`
- `packages/sdk/package.json` — SDK version 2.1.0, blob SHA `c6f2e74bd89386f839652fda23fdcf77cc43bc75`

Repository: `NoirWallet/zcash-wallet-adapter`
- `src/core/BaseWalletAdapter.ts` — blob SHA `c0aef8f02ae2407acca6c12a41b1a22189815d18`
- `src/core/detectInjectedProvider.ts` — blob SHA `1181049c1a5d1b6ab14038b65e5faed782f2cbe8`
- `src/wallets/noir-wallet/provider.ts` — blob SHA `a63fdc4a02199cef6d8d489676daae1192130b72`

Recent extension PR examined:
- https://github.com/NoirWallet/noir-wallet/pull/267
- Merge commit: `8b20ccc3a5ba4ffa808e8a39a565b40168568f45`
- Relevant files include `packages/extension/src/background/extension-prompt-surface.ts`, `dapp-handler.ts`, and `tests/core/security/dapp-approval.test.mjs`.

## Lead A — injected provider trust boundary

Observation: SDK discovery reads `window.noirwallet` and checks a marker plus the presence of a Zcash provider with `request` and `on` methods. It then wraps the object.

Attacker prerequisites considered: a hostile dApp can control its own page JavaScript and therefore the page-global injected object; however, the dApp is the SDK consumer and can already replace its own provider object. This does not demonstrate compromise of the extension, another site's wallet, or wallet-held secrets. Provider authenticity is not established by the SDK marker, but the examined flow alone does not yield an eligible wallet vulnerability.

Verdict: rejected as a bounty finding; likely consumer-side trust limitation / intended injected-provider model.

## Lead B — side-panel approval sender binding

Observation: PR #267 adds side-panel prompt routing and validates approval-message senders using extension ID, extension document URL, document ID where available, active prompt route, and the registered side-panel document. The fallback path allows a missing or unbound document ID only under additional constraints.

Potential hypothesis: determine whether an extension-origin page other than the assigned side panel could satisfy the fallback sender checks and approve an unrelated pending dApp request.

Competing explanation: only extension-origin contexts can send runtime messages as the extension; ordinary web pages/content scripts fail the extension-document checks. The fallback is explicitly documented for Chrome cases where document IDs are absent or disagree. A page-context confusion is not by itself an attacker-controlled external path.

Verdict: plausible boundary question, not demonstrated exploitable. No evidence that a dApp origin can forge a Chrome runtime sender or reach the approval listener as the extension.

## Known changes and tests

PR #267 was merged on 2026-12-15. Its description reports 23 focused tests passing, but says Shield/confidential-funding/multichain tests and full extension E2E/side-panel Chrome checks were not completed for that commit. The patch adds tests for mismatched document IDs, missing document IDs, side-panel dismissal, and popup fallback.

Other recent PRs reviewed through public metadata:
- https://github.com/NoirWallet/noir-wallet/pull/264
- https://github.com/NoirWallet/noir-wallet/pull/265
- https://github.com/NoirWallet/noir-wallet/pull/269
- https://github.com/NoirWallet/noir-wallet/pull/252
- https://github.com/NoirWallet/noir-wallet/pull/258

## Reproduction and execution status

No local checkout or executable harness was available in this run. No command was executed, no automated test was run, and no production/testnet wallet interaction was performed. Therefore there is no reproduced vulnerability and no command output to claim.

Suggested next local-only validation:
1. Check out the exact merge commit `8b20ccc3a5ba4ffa808e8a39a565b40168568f45`.
2. Inspect the complete `extension-prompt-surface.ts` and runtime-message dispatch path.
3. Build a Chrome API mock where the side-panel port is registered without a sender document ID, while a distinct extension-origin document attempts to submit `DAPP_APPROVAL_RESULT`.
4. Verify whether the distinct document can pass `isAssignedSidePanelPromptSender` and settle the pending request. A mock-only acceptance is insufficient unless the Chrome sender state is realistically attainable by an unprivileged attacker in an official build.
5. Reject if only another privileged extension page can trigger the path or if the fallback is unreachable in supported Chrome.

## Outcome

No confirmed vulnerability. No report submitted. No contact with NoirWallet/HackenProof. No fees paid. No production testing. Immunefi excluded.

This is a public, non-sensitive triage record only; it intentionally contains no claim of a vulnerability or exploit.
