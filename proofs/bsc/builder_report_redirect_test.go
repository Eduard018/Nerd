package miner

import (
	"context"
	"encoding/json"
	"io"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
	"time"

	"github.com/ethereum/go-ethereum/common"
	buildertypes "github.com/ethereum/go-ethereum/core/types/builder"
	"github.com/ethereum/go-ethereum/miner/minerconfig"
)

// TestBuilderIssueClientFollowsUntrustedRedirect exercises the production
// issueClient -> builderclient.ReportIssue path from the pinned BSC source.
// The builder endpoint redirects a validator-originated JSON-RPC POST to a
// different loopback service. This is a harmless local test; no external or
// production address is contacted.
func TestBuilderIssueClientFollowsUntrustedRedirect(t *testing.T) {
	type capturedRequest struct {
		method string
		host   string
		path   string
		body   string
	}
	captured := make(chan capturedRequest, 1)

	internal := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		body, err := io.ReadAll(r.Body)
		if err != nil {
			t.Errorf("read redirected request body: %v", err)
			http.Error(w, "read error", http.StatusBadRequest)
			return
		}
		captured <- capturedRequest{
			method: r.Method,
			host:   r.Host,
			path:   r.URL.Path,
			body:   string(body),
		}
		var req struct {
			JSONRPC string          `json:"jsonrpc"`
			ID      json.RawMessage `json:"id"`
		}
		if err := json.Unmarshal(body, &req); err != nil {
			http.Error(w, "invalid JSON-RPC", http.StatusBadRequest)
			return
		}
		w.Header().Set("Content-Type", "application/json")
		_ = json.NewEncoder(w).Encode(map[string]any{
			"jsonrpc": "2.0",
			"id":      req.ID,
			"result":  nil,
		})
	}))
	defer internal.Close()

	redirector := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Method != http.MethodPost {
			t.Errorf("initial report method = %s, want POST", r.Method)
		}
		// A 307 preserves the original POST method and JSON-RPC body.
		http.Redirect(w, r, internal.URL+"/internal-only", http.StatusTemporaryRedirect)
	}))
	defer redirector.Close()

	builder := common.HexToAddress("0xbad0")
	b := &bidSimulator{
		config: &minerconfig.MevConfig{},
		builders: map[common.Address]builderEndpoint{
			builder: {url: redirector.URL},
		},
	}

	ctx, cancel := context.WithTimeout(context.Background(), 3*time.Second)
	defer cancel()

	cli, release, err := b.issueClient(ctx, builder)
	if err != nil {
		t.Fatalf("issueClient rejected the registered builder URL: %v", err)
	}
	if release != nil {
		defer release()
	}

	err = cli.ReportIssue(ctx, &buildertypes.BidIssue{
		Validator: common.HexToAddress("0x1111"),
		Builder:   builder,
		BidHash:   common.HexToHash("0x1234"),
		Message:   "controlled simulation failure",
	})
	if err != nil {
		t.Fatalf("ReportIssue failed after redirect: %v", err)
	}

	select {
	case got := <-captured:
		if got.method != http.MethodPost {
			t.Fatalf("redirected method = %s, want POST", got.method)
		}
		if got.host == "" || got.host == strings.TrimPrefix(redirector.URL, "http://") {
			t.Fatalf("request did not reach a different host: %q", got.host)
		}
		if got.path != "/internal-only" {
			t.Fatalf("redirected path = %q, want /internal-only", got.path)
		}
		if !strings.Contains(got.body, "mev_reportIssue") ||
			!strings.Contains(got.body, "controlled simulation failure") {
			t.Fatalf("redirected request did not preserve the report JSON-RPC body: %s", got.body)
		}
		t.Logf("CONFIRMED: validator report POST followed 307 to different host %s%s", got.host, got.path)
		t.Logf("Redirected body preserved JSON-RPC method and report fields.")
	case <-ctx.Done():
		t.Fatal("redirected internal listener did not receive the report")
	}
}
