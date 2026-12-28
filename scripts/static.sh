#!/usr/bin/env bash
# Static-analysis pass for the detection-agent — TRIANGULATED across several tools.
# No single static tool catches everything, so run a stack and compare:
#   1. Slither  (required-ish; installed here)  — broad detector set
#   2. Aderyn   (optional)                       — Rust analyzer, different detectors
#   3. Semgrep  (optional)                       — pattern rules (p/smart-contracts)
# A lead that MULTIPLE tools flag is worth more; a lead only one flags is still a hint.
# Aderyn/Semgrep are optional — the pipeline still works on Slither alone. They skip
# cleanly (with install hints) when absent, exactly like scripts/symbolic.sh.
#
# Usage: bash scripts/static.sh targets/<name>            # whole target
#        bash scripts/static.sh targets/<name>/src/File.sol
set -uo pipefail
cd "$(dirname "$0")/.."
TARGET="${1:?usage: static.sh targets/<name> | targets/<name>/src/File.sol}"
OUT="${2:-}"   # optional dir to drop machine-readable reports into

ran=0
echo "============================================================"
echo " STATIC PASS (triangulated) — $TARGET"
echo "============================================================"

# ---- 1. Slither: broad detector set ----
echo
echo ">> Slither"
if command -v slither >/dev/null 2>&1; then
  ran=1
  # JSON to a file if an out-dir was given; always print a readable summary.
  if [ -n "$OUT" ]; then mkdir -p "$OUT"; slither "$TARGET" --json "$OUT/slither.json" >/dev/null 2>&1 || true; fi
  slither "$TARGET" 2>&1 \
    | grep -iE "reentrancy|arbitrary|unchecked|uninitialized|incorrect-equality|delegatecall|weak-prng|tx-origin|sends eth|can be|INFO:Detectors" \
    | head -60 || true
  echo "   (keep detectors that map to real loss; discard naming/style noise)"
else
  echo "   slither not installed — skipping.  install: pip install slither-analyzer"
fi

# ---- 2. Aderyn: second opinion (Rust, Cyfrin) ----
echo
echo ">> Aderyn"
if command -v aderyn >/dev/null 2>&1; then
  ran=1
  REPORT="${OUT:-/tmp}/aderyn-report.md"
  # Aderyn analyzes a project root; point it at the repo and scope with its own detection.
  aderyn "$TARGET" -o "$REPORT" >/dev/null 2>&1 || aderyn "$TARGET" >/dev/null 2>&1 || true
  if [ -f "$REPORT" ]; then
    grep -iE "^##|High|Medium|Low|Issue|Instances" "$REPORT" | head -60 || true
    echo "   full report: $REPORT"
  else
    echo "   aderyn ran (see its default report.md); review High/Medium issues."
  fi
else
  echo "   aderyn not installed — skipping."
  echo "   install: cargo install aderyn   (or: curl -L https://raw.githubusercontent.com/Cyfrin/aderyn/dev/cyfrinup/install | bash && cyfrinup)"
fi

# ---- 3. Semgrep: pattern rules ----
echo
echo ">> Semgrep (smart-contract rules)"
if command -v semgrep >/dev/null 2>&1; then
  ran=1
  # p/smart-contracts is the community Solidity pack. --error off so a finding != script fail.
  semgrep --config "p/smart-contracts" "$TARGET" --quiet --no-git-ignore 2>&1 \
    | grep -iE "❯|finding|rule|\.sol:|severity|WARNING|ERROR" | head -60 \
    || echo "   (no pattern findings, or rules pack unavailable offline)"
else
  echo "   semgrep not installed — skipping."
  echo "   install: pip install semgrep   (rules: --config p/smart-contracts, needs network once)"
fi

echo
if [ "$ran" -eq 0 ]; then
  echo "RESULT: static tier produced nothing (no tool installed?). Read the source by hand."
else
  echo "RESULT: static tier ran. TRIANGULATE — a lead several tools agree on ranks higher;"
  echo "        a lead that then SURVIVES fuzzing (HIGH coverage) is likely a false positive."
fi
