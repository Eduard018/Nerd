#!/usr/bin/env python3
"""Conservative crawler for public bug-bounty programme directories.

Only follows same-origin public links, checks robots.txt, sends one request at
a time, and stops on 401/403/429. It does not log in, bypass controls, or test
targets. Use only official directory URLs and respect each platform's terms.
"""
from __future__ import annotations
import argparse, json, re, sys, time
from collections import deque
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse, urldefrag
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser

UA = "BountyResearchCatalog/1.0 (public-directory-indexer)"
PATH_HINT = re.compile(r"(program|bounty|competition|contest|opportunit|research|engagement|hats|audit)", re.I)
SKIP_EXT = re.compile(r"\.(?:png|jpe?g|gif|svg|pdf|zip|woff2?|css|js)(?:$|\?)", re.I)
MAX_BYTES = 2_000_000

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = False
        self.title_parts = []
        self.anchors = []
        self._href = None
        self._anchor_text = []
        self.description = ""
        self._in_desc = False
        self.text_parts = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title": self.title = True
        if tag == "a" and attrs.get("href"):
            self._href = attrs["href"]; self._anchor_text = []
        if tag == "meta" and attrs.get("name", "").lower() == "description":
            self.description = attrs.get("content", "")[:500]
    def handle_endtag(self, tag):
        if tag == "title": self.title = False
        if tag == "a" and self._href is not None:
            label = " ".join(" ".join(self._anchor_text).split())[:220]
            self.anchors.append((self._href, label))
            self._href = None; self._anchor_text = []
    def handle_data(self, data):
        if self.title: self.title_parts.append(data)
        if self._href is not None: self._anchor_text.append(data)
        if data.strip(): self.text_parts.append(data.strip())

def clean_url(url):
    url, _ = urldefrag(url)
    p = urlparse(url)
    if p.scheme not in ("http", "https") or not p.netloc: return None
    return url

def get_robots(origin, cache):
    if origin in cache: return cache[origin]
    rp = RobotFileParser()
    rp.set_url(origin + "/robots.txt")
    try:
        req = Request(rp.url, headers={"User-Agent": UA})
        with urlopen(req, timeout=10) as res:
            body = res.read(256_000).decode("utf-8", "replace")
        rp.parse(body.splitlines())
        cache[origin] = rp
    except Exception:
        cache[origin] = None
    return cache[origin]

def fetch_page(url):
    req = Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    with urlopen(req, timeout=15) as res:
        status = getattr(res, "status", 200)
        ctype = res.headers.get("Content-Type", "")
        if status in (401, 403, 429): raise PermissionError(f"HTTP {status}")
        if "text/html" not in ctype.lower(): return None, status
        body = res.read(MAX_BYTES + 1)
        if len(body) > MAX_BYTES: raise ValueError("page exceeds 2 MB cap")
        return body.decode("utf-8", "replace"), status

def self_test():
    p = PageParser()
    p.feed('<html><title>Public Bounties</title><a href="/programs/alpha">Alpha Program</a></html>')
    assert "".join(p.title_parts) == "Public Bounties"
    assert p.anchors == [("/programs/alpha", "Alpha Program")]
    assert clean_url("javascript:alert(1)") is None
    print("SELF-TEST PASSED"); return 0

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="append", default=[], help="official public programme-directory URL; repeatable")
    ap.add_argument("--out", default="program-catalog", help="output directory")
    ap.add_argument("--max-pages", type=int, default=80, help="total page cap (default 80)")
    ap.add_argument("--max-per-host", type=int, default=15, help="per-host page cap (default 15)")
    ap.add_argument("--delay", type=float, default=2.0, help="minimum seconds between requests to the same host")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test: return self_test()
    if not a.seed: ap.error("provide at least one --seed official directory URL")
    queue, seen, rows = deque(), set(), []
    allowed_domains = set()
    for seed in a.seed:
        u = clean_url(seed)
        if u:
            queue.append(u)
            host = (urlparse(u).hostname or "").lower()
            parts = host.split(".")
            if len(parts) >= 2:
                allowed_domains.add(".".join(parts[-2:]))
    robots, host_count, last_request = {}, {}, {}
    blocked_hosts = set()
    while queue and len(rows) < max(1, a.max_pages):
        url = queue.popleft()
        if url in seen: continue
        seen.add(url)
        parsed = urlparse(url); origin = f"{parsed.scheme}://{parsed.netloc}"
        host = parsed.netloc.lower()
        if host in blocked_hosts or host_count.get(host, 0) >= a.max_per_host: continue
        rp = get_robots(origin, robots)
        if rp is None or not rp.can_fetch(UA, url):
            rows.append({"url":url,"status":"SKIPPED_ROBOTS_OR_UNAVAILABLE","title":"","links":[]})
            continue
        wait = a.delay - (time.time() - last_request.get(host, 0))
        if wait > 0: time.sleep(wait)
        last_request[host] = time.time()
        try:
            html, status = fetch_page(url)
        except PermissionError as e:
            rows.append({"url":url,"status":str(e),"title":"","links":[]})
            continue
        except HTTPError as e:
            status = f"HTTP {e.code}"
            rows.append({"url":url,"status":status,"title":"","links":[]})
            if e.code in (401, 403, 429): blocked_hosts.add(host)
            continue
        except (URLError, TimeoutError, ValueError) as e:
            rows.append({"url":url,"status":f"ERROR: {e}","title":"","links":[]})
            continue
        host_count[host] = host_count.get(host, 0) + 1
        if html is None:
            rows.append({"url":url,"status":f"HTTP {status} NON_HTML","title":"","links":[]})
            continue
        parser = PageParser(); parser.feed(html)
        links = []
        for href, label in parser.anchors:
            target = clean_url(urljoin(url, href))
            if not target: continue
            tp = urlparse(target)
            target_host = (tp.hostname or "").lower()
            same_platform = any(target_host == d or target_host.endswith("." + d) for d in allowed_domains)
            if not same_platform or SKIP_EXT.search(tp.path): continue
            links.append({"url":target,"label":label})
            if PATH_HINT.search(tp.path) and target not in seen and len(seen)+len(queue) < a.max_pages*3:
                queue.append(target)
        rows.append({"url":url,"status":f"HTTP {status}","title":" ".join(parser.title_parts).strip()[:250],
                     "description":parser.description,"links":links})
    import os
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out,"catalog.json"),"w",encoding="utf-8") as f:
        json.dump({"pages_fetched":len(rows),"results":rows},f,indent=2)
    with open(os.path.join(a.out,"catalog.md"),"w",encoding="utf-8") as f:
        f.write("# Public programme directory crawl\n\n")
        f.write(f"- Pages processed: {len(rows)}\n- Robots.txt checked; same-origin links only; rate limited.\n\n")
        for row in rows:
            f.write(f"## {row.get('title') or row['url']}\n\n{row['url']} — {row['status']}\n\n")
            if row.get("description"): f.write(row["description"]+"\n\n")
            for link in row.get("links",[])[:100]:
                f.write(f"- [{link['label'] or link['url']}]({link['url']})\n")
            f.write("\n")
    print(f"Processed {len(rows)} pages. See {a.out}/catalog.md and catalog.json.")
    return 0

if __name__ == "__main__": raise SystemExit(main())
