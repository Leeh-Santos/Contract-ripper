#!/usr/bin/env bash
# Mutation-testing pass for the detection-agent — the sensitivity check on your tests.
#
# The coverage gate (coverage_gate.py) answers "did the fuzzer REACH the code?".
# This answers the harder question: "if the code were WRONG, would any test NOTICE?"
# It injects small faults into targets/<name>/src and re-runs the target's test suite:
#   - mutant makes a test FAIL  -> KILLED   (good: your invariants/PoCs are sensitive)
#   - mutant leaves tests GREEN -> SURVIVED (gap: logic you can break with no complaint)
#
# A high mutation score means a surviving invariant is trustworthy; a low one means your
# "clean" result rests on tests too blunt to feel the bug. Needs a GREEN baseline suite
# (a target with an already-failing invariant = a finding exists -> reported N/A).
#
# Implemented with a built-in, dependency-free mutator (the Gambit / vertigo technique).
#
# Usage: bash scripts/mutate.sh targets/<name> [--max-mutants N] [--json]
set -uo pipefail
cd "$(dirname "$0")/.."
TARGET="${1:?usage: mutate.sh targets/<name> [--max-mutants N] [--json]}"
shift || true

echo "============================================================"
echo " MUTATION PASS — $TARGET"
echo "============================================================"
echo " Injecting faults and re-running the suite. Survivors = test gaps."
echo

python3 scripts/mutation_test.py "$TARGET" "$@"
rc=$?

echo
case "$rc" in
  0) echo "RESULT: PASS — every mutant was killed. The invariant/PoC suite is sensitive here." ;;
  2) echo "RESULT: GAPS — some mutants SURVIVED. Strengthen the listed invariants/tests," ;
     echo "        then a surviving-property 'clean' can be trusted. (not a bug by itself)" ;;
  3) echo "RESULT: N/A — baseline not green or no tests. See the note above." ;;
  *) echo "RESULT: mutation pass error (exit $rc)." ;;
esac
exit "$rc"
