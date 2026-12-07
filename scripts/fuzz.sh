#!/usr/bin/env bash
# Dynamic fuzzing pass for the detection-agent.
# Runs (1) Foundry invariant/fuzz tests and (2) Echidna property contracts found under
# a target's test/ dir, and prints a compact pass/fail summary. A FAIL is a found bug —
# capture the counterexample for the exploitation-agent.
#
# Usage: bash scripts/fuzz.sh targets/<name>
set -uo pipefail
cd "$(dirname "$0")/.."
TARGET="${1:?usage: fuzz.sh targets/<name>}"
TESTDIR="$TARGET/test"

echo "============================================================"
echo " FUZZING PASS — $TARGET"
echo "============================================================"

# ---- 1. Foundry invariant + fuzz tests ----
echo
echo ">> Foundry invariant/fuzz tests (forge)"
if ls "$TESTDIR"/Invariant_*.t.sol >/dev/null 2>&1; then
  forge test --match-path "$TESTDIR/Invariant_*.t.sol" -vv 2>&1 | tail -40
  echo "   (exit: ${PIPESTATUS[0]} — nonzero means an invariant was broken = FINDING)"
else
  echo "   no Invariant_*.t.sol harness yet — write one from templates/Invariant.t.sol"
fi

# ---- 1b. Coverage gate (did the fuzzer actually REACH the target?) ----
echo
echo ">> Coverage gate (forge coverage)"
echo "   A surviving invariant is only trustworthy over code the fuzzer executed."
if ls "$TESTDIR"/Invariant_*.t.sol >/dev/null 2>&1; then
  python3 scripts/coverage_gate.py "$TARGET" || true
else
  echo "   no Invariant_*.t.sol harness — nothing to measure."
fi

# ---- 2. Echidna property contracts ----
echo
echo ">> Echidna property fuzzing"
if ! command -v echidna >/dev/null 2>&1; then
  echo "   echidna not installed — skipping. Install: https://github.com/crytic/echidna"
else
  shopt -s nullglob
  ECHIDNA_FILES=("$TESTDIR"/Echidna_*.sol)
  if [ ${#ECHIDNA_FILES[@]} -eq 0 ]; then
    echo "   no Echidna_*.sol harness yet — write one from templates/EchidnaProperties.sol"
  else
    for f in "${ECHIDNA_FILES[@]}"; do
      # contract name = first `contract X` in the file
      CONTRACT=$(grep -m1 -oE 'contract[[:space:]]+[A-Za-z0-9_]+' "$f" | awk '{print $2}')
      echo "   --- $f (contract $CONTRACT) ---"
      echidna "$f" --contract "$CONTRACT" --config echidna.config.yaml 2>&1 \
        | grep -iE "passed|failed|falsified|call sequence|Error|Analyzing|Property" \
        | head -40
    done
  fi
fi

echo
echo "Done. Any 'failed'/'falsified'/broken invariant above is a pre-evidenced candidate."
