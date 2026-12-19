#!/usr/bin/env python3
"""Local, low-noise bug-bounty source triage. No network requests or live testing."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

SKIP = {".git", ".hg", ".svn", "node_modules", "vendor", "dist", "build",
        "target", ".next", ".venv", "venv", "out", "cache", "artifacts"}
EXT = {".sol", ".vy", ".rs", ".ts", ".tsx", ".js", ".jsx", ".go", ".py",
       ".move", ".cairo", ".yul"}
MAX_BYTES = 1_500_000

# Heuristic leads only. A match is never a vulnerability verdict.
RULES = [
 ("SOL-001","tx.origin authorization",r"\btx\s*\.\s*origin\b","Solidity"),
 ("SOL-002","low-level external call",r"\.\s*call\s*(?:\{|\()","Solidity"),
 ("SOL-003","delegatecall",r"\.\s*delegatecall\s*\(","Solidity"),
 ("SOL-004","signature recovery",r"\becrecover\s*\(","Solidity"),
 ("SOL-005","unchecked arithmetic",r"\bunchecked\s*\{","Solidity"),
 ("SOL-006","token transfer path",r"\.(?:transferFrom|safeTransferFrom)\s*\(","Solidity"),
 ("SOL-007","timestamp-dependent logic",r"\bblock\s*\.\s*timestamp\b","Solidity"),
 ("SOL-008","assembly / storage-slot path",r"\b(?:assembly|sload|sstore)\b","Solidity"),
 ("RS-001","unsafe Rust block",r"\bunsafe\s*\{","Rust"),
 ("RS-002","unwrap / expect path",r"\.(?:unwrap|expect)\s*\(","Rust"),
 ("RS-003","Solana CPI / signer path",r"\b(?:invoke_signed|invoke)\s*\(","Rust"),
 ("RS-004","account data access",r"\b(?:try_borrow_mut_data|borrow_mut_data|AccountInfo)\b","Rust"),
 ("API-001","HTTP route declaration",r"\b(?:app|router|server)\s*\.\s*(?:get|post|put|patch|delete)\s*\(","API"),
 ("API-002","signature verification path",r"(?:verify|validate).{0,35}(?:signature|webhook)|(?:signature|webhook).{0,35}(?:verify|validate)","API"),
 ("API-003","nonce / replay protection path",r"\b(?:nonce|replay|idempotency|requestId)\b","API"),
 ("API-004","authorization / ownership checks",r"\b(?:authorize|authorization|isAuthorized|requireRole|onlyOwner|hasRole|permission|ownership)\b","API"),
 ("API-005","request identity / headers",r"\b(?:req|request|ctx)\s*\.\s*(?:user|auth|headers|cookies)\b","API"),
 ("GEN-001","dynamic code execution",r"\b(?:eval|exec)\s*\(","General"),
]
COMPILED = [(rid, label, re.compile(pattern, re.I), family) for rid,label,pattern,family in RULES]

def family(path: Path) -> str:
    if path.suffix.lower() in {".sol",".vy",".yul"}: return "Solidity"
    if path.suffix.lower() == ".rs": return "Rust"
    return "API"

def sources(root: Path):
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in EXT and not any(x in SKIP for x in p.parts):
            try:
                if p.stat().st_size <= MAX_BYTES: yield p
            except OSError:
                pass

def scan(path: Path, root: Path):
    try: lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError: return []
    lang, found = family(path), []
    for n,line in enumerate(lines,1):
        s=line.strip()
        if not s or s.startswith(("//","#","*")): continue
        for rid,label,rx,kind in COMPILED:
            if kind in (lang,"General") and rx.search(line):
                found.append({"rule":rid,"lead":label,"file":str(path.relative_to(root)),
                              "line":n,"excerpt":s[:240],"status":"REVIEW_REQUIRED"})
    return found

def self_test():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root=Path(d); f=root/"Probe.sol"
        f.write_text("function auth() external { require(tx.origin == owner); target.call(data); }\n")
        ids={x["rule"] for x in scan(f,root)}
        want={"SOL-001","SOL-002"}
        if not want.issubset(ids):
            print("SELF-TEST FAILED", sorted(ids), file=sys.stderr); return 1
    print("SELF-TEST PASSED"); return 0

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo",type=Path,help="authorized local source tree")
    ap.add_argument("--out",type=Path,default=Path("bounty-sweep-results"))
    ap.add_argument("--self-test",action="store_true")
    a=ap.parse_args()
    if a.self_test: return self_test()
    if not a.repo or not a.repo.is_dir(): ap.error("--repo must be an existing directory")
    root=a.repo.resolve(); files=list(sources(root))
    hits=[]
    for p in files: hits.extend(scan(p,root))
    a.out.mkdir(parents=True,exist_ok=True)
    data={"tool":"bounty_sweep.py","notice":"Heuristic leads only; not proof of a vulnerability.",
          "root":str(root),"files_scanned":len(files),"leads":len(hits),"results":hits}
    (a.out/"leads.json").write_text(json.dumps(data,indent=2),encoding="utf-8")
    rows=["# Bounty Sweep — manual review leads","",
          f"- Source tree: {root}",f"- Files scanned: {len(files)}",f"- Leads: {len(hits)}",
          "- Every row is a review lead, not a confirmed vulnerability.","",
          "| Rule | Lead | File:line | Excerpt |","|---|---|---|---|"]
    for h in hits:
        excerpt=h["excerpt"].replace("|","\\\\|")
        rows.append(f"| {h['rule']} | {h['lead']} | {h['file']}:{h['line']} | {excerpt} |")
    (a.out/"leads.md").write_text("\n".join(rows)+"\n",encoding="utf-8")
    print(f"Scanned {len(files)} files; emitted {len(hits)} manual-review leads.")
    print(f"Reports: {a.out/'leads.md'} and {a.out/'leads.json'}")
    return 0

if __name__=="__main__": raise SystemExit(main())
