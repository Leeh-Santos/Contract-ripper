#!/usr/bin/env bash
# Detection-time FORK-ECONOMIC fuzzing (detection-agent Step 3c).
#
# Runs the invariant fuzzer against a target's ForkEconomic*.t.sol harness ON A MAINNET
# FORK, so flash-loan + oracle attacks that need real liquidity become SEARCHABLE (not
# just reasoned about). You choose the chain and the RPC.
#
# Usage:
#   bash scripts/fuzz_fork.sh targets/<name> [--chain <name|id>] [--rpc <url>] [--block <n>]
#
# RPC resolution (first hit wins):
#   --rpc <url>  >  $FORK_RPC_URL  >  the chain's default env var (below)
# Chain default env vars: ethereum->ETH_RPC_URL  arbitrum->ARB_RPC_URL
#   optimism->OPT_RPC_URL  base->BASE_RPC_URL  polygon->POLYGON_RPC_URL  bsc->BSC_RPC_URL
#
# The harness reads $FORK_RPC_URL and $FORK_BLOCK; the forked chain id selects addresses
# from templates/ForkAddresses.sol automatically.
set -uo pipefail
cd "$(dirname "$0")/.."

TARGET=""; CHAIN=""; RPC=""; BLOCK=""
while [ $# -gt 0 ]; do
  case "$1" in
    --chain) CHAIN="${2:-}"; shift 2;;
    --rpc)   RPC="${2:-}"; shift 2;;
    --block) BLOCK="${2:-}"; shift 2;;
    -h|--help) grep '^#' "$0" | sed 's/^# \{0,1\}//'; exit 0;;
    *) TARGET="$1"; shift;;
  esac
done

if [ -z "$TARGET" ]; then
  echo "usage: fuzz_fork.sh targets/<name> [--chain <name|id>] [--rpc <url>] [--block <n>]" >&2
  exit 1
fi

# chain name -> (default RPC env var, expected chain id) — informational + RPC fallback
rpc_env=""; expect_id=""
case "$CHAIN" in
  ethereum|eth|1)        rpc_env="ETH_RPC_URL";     expect_id=1;;
  arbitrum|arb|42161)    rpc_env="ARB_RPC_URL";     expect_id=42161;;
  optimism|op|10)        rpc_env="OPT_RPC_URL";     expect_id=10;;
  base|8453)             rpc_env="BASE_RPC_URL";    expect_id=8453;;
  polygon|matic|137)     rpc_env="POLYGON_RPC_URL"; expect_id=137;;
  bsc|bnb|56)            rpc_env="BSC_RPC_URL";     expect_id=56;;
  "")                    rpc_env="";;
  *) echo "unknown --chain '$CHAIN' (ethereum|arbitrum|optimism|base|polygon|bsc or a chain id)"; ;;
esac

# resolve the RPC URL
if [ -z "$RPC" ]; then RPC="${FORK_RPC_URL:-}"; fi
if [ -z "$RPC" ] && [ -n "$rpc_env" ]; then RPC="${!rpc_env:-}"; fi
if [ -z "$RPC" ]; then
  echo "No RPC URL. Provide one with --rpc <url>, or export FORK_RPC_URL"
  [ -n "$rpc_env" ] && echo "(or export $rpc_env for --chain $CHAIN)."
  echo "An ARCHIVE node is required to fork at a historical block."
  exit 1
fi

HARNESS_GLOB="$TARGET/test/ForkEconomic*.t.sol"
# shellcheck disable=SC2086
if ! ls $HARNESS_GLOB >/dev/null 2>&1; then
  echo "No fork-economic harness under $TARGET/test/."
  echo "Copy templates/ForkEconomic.t.sol + templates/ForkAddresses.sol there, fill the"
  echo "TODOs (TARGET, PROFIT_TOKEN, _attackBody, obligations), then re-run."
  exit 1
fi

export FORK_RPC_URL="$RPC"
[ -n "$BLOCK" ] && export FORK_BLOCK="$BLOCK"

echo "============================================================"
echo " FORK-ECONOMIC FUZZING — $TARGET"
echo "   chain : ${CHAIN:-<from RPC>}${expect_id:+  (expect chainid $expect_id)}"
echo "   block : ${BLOCK:-latest}"
echo "   rpc   : (set; hidden)"
echo "============================================================"
echo " economic invariants: no single-tx attacker profit; reserves >= obligations"
echo

# shellcheck disable=SC2086
forge test --match-path $HARNESS_GLOB -vv 2>&1 | tail -60
code=${PIPESTATUS[0]}
echo
echo "   (exit: $code — nonzero = an economic invariant broke = flash-loan/oracle FINDING)"
echo "Capture any failing call sequence; it is a pre-evidenced candidate for the exploitation-agent."
exit "$code"
