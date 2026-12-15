# BSC builder report redirect investigation

Pinned in-scope source: `bnb-chain/bsc` at `23c2aad58dc0bfef4510848d4ebac91cdd4d1916` (builder-registry integration commit).

Hypothesis:
- `miner/bid_simulator.go:issueClient` validates only the original URL's scheme and nonempty hostname.
- It creates a `builderclient` with the shared Go `http.Client`.
- `rpc/http.go:httpConn.doRequest` uses `hc.client.Do(req)`; Go's default HTTP client follows redirects, and the JSON-RPC request sets `GetBody`, so 307/308 preserve the POST.
- `reportIssue` sends a JSON-RPC `mev_reportIssue` request to the builder endpoint after a bid-simulation error when an environment exists.

The PoC runs two local HTTP test servers only. The first imitates the registered builder endpoint and returns 307 to the second loopback listener. The second listener captures the request. This demonstrates redirect-following and cross-host request forwarding by the actual BSC helper/client; it does not contact an external or production service.

Important qualification:
This demonstrates a blind server-side request/POST primitive to a different host. It does not yet prove extraction of internal responses, access to credentials, a sensitive state-changing internal operation, or a bounty-eligible impact. The builder registry itself is owner-managed, and a builder must already be allowlisted. Those trust assumptions and the actual report trigger need to be considered during triage. Do not submit this as a confirmed security-impact report until a safe, concrete internal impact is established.
