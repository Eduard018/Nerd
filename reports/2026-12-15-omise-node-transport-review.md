# Omise Node SDK transport review — 2026-12-15

## Scope and authorization
- Programme: Omise public HackerOne programme, first listed 2026-12-08.
- Scope evidence: https://bugbountytips.org/programs/hackerone/omise
- Official programme: https://hackerone.com/omise
- In-scope source-code asset is listed as GitHub; repository mapping used: https://github.com/omise/omise-node. Confirm repository-level eligibility in the live HackerOne scope before any submission.
- No live API requests, scanning, or service interaction performed.

## Target and version
- Repository: omise/omise-node; default branch master; package version 1.2.0.
- Files reviewed: package.json, README.md, index.js, lib/api.js, lib/apiResources.js, lib/logger.js, lib/errors/api-error.js, test/config.js.
- Commit SHA not pinned in this review; do not infer one.

## Hypotheses

### 1. HTTP transport downgrade
Source: lib/api.js, _httpsRequest(), _prepareOptionsFor().
The transport selects HTTP when process.env.OMISE_SCHEME == 'http' or options.scheme == 'http'. The request options include the configured API key in an HTTP Basic Authorization header.

Assessment: not reportable. The environment/configuration is controlled by the integrating application; README documents backend secret-key configuration and the library exposes configurable scheme/host for integrations and testing. No attacker-controlled path from an untrusted remote user to these settings was established. Deliberately configuring HTTP is deployment misconfiguration, not a demonstrated remote defect.

### 2. Custom host and credential destination
Source: lib/api.js, _prepareOptionsFor().
The host can be supplied by options and the Basic authorization header is sent to that host.

Assessment: rejected absent an attacker-controlled host injection path. SDK configuration is application-controlled. No remote attacker can change the host based on inspected code.

### 3. Logging of response bodies
Source: lib/api.js, _responseHandler(); lib/logger.js.
Response bodies are passed to logger.log. Logger emits only when DEBUG_OMISE=true and redacts Basic authorization strings from request-option logs.

Assessment: no credential leak established. No evidence that API responses contain reusable secret API keys or that a remote attacker can enable DEBUG_OMISE in a victim backend. No PoC executed.

## Source observations
- _authenticate() creates Basic auth from options.key.
- _prepareOptionsFor() attaches Authorization to the request.
- OMISE_SCHEME can override configured scheme.
- OMISE_SCHEME=http causes Node's http.request to be used with the same Authorization header.
- README documents backend usage and instructs applications to use HTTPS directly from browser to Omise for card-data tokenization.
- README documents local mocked tests (npm test) and separate live API tests requiring explicit test keys. No live test was run.

## Reproduction
No vulnerability PoC was run. Static path only: configure a secret key; set OMISE_SCHEME=http or options.scheme=http; invoke an SDK resource method; the SDK uses HTTP and places Basic authorization in request headers. This demonstrates configurable insecure transport, not attacker exploitation. Do not submit this as a finding.

## Tests and exact output
- No tests executed.
- No local checkout/build available in this run.
- No runtime reproduction claimed.

## Known-issue / duplicate review
- Checked README, package metadata, source and open security issue search.
- No specific duplicate found for an attacker-controlled downgrade path; however, no such path was demonstrated.
- The design/configuration explanation is sufficient to reject the lead.

## Conclusion
No confirmed vulnerability, no submission-ready PoC, no report submitted. Next step: local checkout and offline npm test, then inspect resource serializers and response handling for a concrete untrusted-input boundary. Keep this investigation closed unless new evidence shows remote control of transport configuration, host selection, or logging settings.
