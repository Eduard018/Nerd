# Bug bounty research tooling

## 1. Discover public programmes

The public-directory crawler only fetches public pages, checks each site's robots.txt, stays on the seed host, waits between requests, and stops on access-denied or rate-limit responses. It does not authenticate, evade bot controls, or probe programme targets.

Example:

```bash
python3 scripts/public_program_catalog.py \
  --seed https://hackerone.com/opportunities \
  --seed https://www.intigriti.com/researchers/bug-bounty-programs \
  --seed https://cantina.xyz/competitions \
  --seed https://www.bugcrowd.com/bug-bounty-list/ \
  --seed https://yeswehack.com/programs \
  --seed https://hackenproof.com/programs \
  --seed https://audits.sherlock.xyz/ \
  --seed https://hats.finance/ \
  --seed https://www.bnbchain.org/en/bounty \
  --out results/platforms
```

Some directories are rendered by JavaScript or require login; the crawler will not bypass those controls. Review each platform's terms and the programme's own scope before testing.

## 2. Triage authorized source code locally

```bash
python3 scripts/bounty_sweep.py --self-test
python3 scripts/bounty_sweep.py --repo /path/to/authorized/repository --out results/target-name
```

The source triager emits heuristic review leads only. It is not a vulnerability verdict and does not replace manual call-graph, authorization, invariant, regression-test, or fork analysis.

## 3. Evidence gates

Do not submit unless the exact programme scope is active, the attacker-controlled path is reachable, the security invariant is violated, the impact is in scope, a runnable PoC passes against the actual implementation, and known issues / audits / duplicates have been checked. Keep sensitive findings out of public repositories and obey confidentiality rules.
