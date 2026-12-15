#!/usr/bin/env bash
set -u

cd "$(dirname "$0")/.." || exit 1
OUT="bug-hunt-preflight.txt"

{
  echo "BUG-HUNT ENVIRONMENT PREFLIGHT"
  echo "Generated: $(date -u '+%Y-%m-%dT%H:%M:%SZ' 2>/dev/null || date)"
  echo
  echo "== SYSTEM =="
  uname -a 2>&1 || true
  echo
  echo "== WORKSPACE =="
  pwd
  git remote -v 2>&1 || true
  git status --short --branch 2>&1 || true
  echo
  echo "== TOOLS =="
  for tool in git python3 python node npm cargo rustc cmake clang++ make; do
    if command -v "$tool" >/dev/null 2>&1; then
      printf '%-10s %s\n' "$tool" "$(command -v "$tool")"
    else
      printf '%-10s NOT INSTALLED\n' "$tool"
    fi
  done
  echo
  echo "== VERSIONS =="
  git --version 2>&1 || true
  python3 --version 2>&1 || true
  cargo --version 2>&1 || true
  rustc --version 2>&1 || true
  cmake --version 2>&1 | head -n 1 || true
  echo
  echo "== RESOURCES =="
  echo "CPU cores: $(nproc 2>/dev/null || echo unknown)"
  free -h 2>&1 || true
  df -h . 2>&1 || true
  echo
  echo "== NETWORK CHECK (read-only) =="
  if command -v curl >/dev/null 2>&1; then
    curl -I --max-time 8 -sS https://github.com 2>&1 | head -n 5 || true
  else
    echo "curl not installed; skipped"
  fi
  echo
  echo "== SAFETY =="
  echo "This preflight only reads system and repository metadata."
  echo "It does not install packages, modify source files, or contact any RPC endpoint."
} | tee "$OUT"

echo
echo "Saved report to: $OUT"
