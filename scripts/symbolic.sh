#!/usr/bin/env bash
# Symbolic-execution pass for the detection-agent (optional tier).
# Runs Halmos and/or Mythril if installed; skips cleanly with install hints otherwise.
# Neither is required — the detection pipeline still works on Slither + fuzzing + RAG.
#
# Usage: bash scripts/symbolic.sh targets/<name>/src/<file>.sol [ContractName]
set -uo pipefail
cd "$(dirname "$0")/.."
SRC="${1:?usage: symbolic.sh <path/to/File.sol> [ContractName]}"
CONTRACT="${2:-}"

ran=0

echo "============================================================"
echo " SYMBOLIC PASS — $SRC"
echo "============================================================"

# ---- Halmos: proves/refutes check_* tests over symbolic inputs ----
echo
echo ">> Halmos"
if command -v halmos >/dev/null 2>&1; then
  ran=1
  # Halmos runs over Foundry test functions named check_* / test_. Point it at the test dir.
  halmos --function check_ 2>&1 | tail -40 || true
else
  echo "   halmos not installed — skipping."
  echo "   install: pip install halmos   (needs a recent Python + solvers)"
fi

# ---- Mythril: path-based analysis for assertion/overflow/reentrancy ----
echo
echo ">> Mythril"
if command -v myth >/dev/null 2>&1; then
  ran=1
  ARGS=(analyze "$SRC" --solv 0.8.28)
  [ -n "$CONTRACT" ] && ARGS+=(--contract "$CONTRACT")
  myth "${ARGS[@]}" 2>&1 | tail -60 || true
else
  echo "   myth (mythril) not installed — skipping."
  echo "   install: pipx install mythril   (heavy; optional)"
fi

echo
if [ "$ran" -eq 0 ]; then
  echo "RESULT: symbolic tier skipped (neither halmos nor mythril installed)."
  echo "        This is fine — continue with Slither + fuzzing + RAG."
else
  echo "RESULT: symbolic tier ran. Treat any counterexample like a fuzzer break (high confidence)."
fi
