#!/usr/bin/env bash
# One-time workbench setup. Idempotent — safe to re-run.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> forge-std"
if [ ! -d lib/forge-std ]; then
  git submodule add https://github.com/foundry-rs/forge-std lib/forge-std || \
    forge install foundry-rs/forge-std
fi

echo "==> DeFiHackLabs (runnable ground truth + historical corpus — submodule, not copied in)"
if [ ! -d lib/DeFiHackLabs ]; then
  git submodule add --depth 1 https://github.com/SunWeb3Sec/DeFiHackLabs lib/DeFiHackLabs
fi

# init our own submodules (shallow); do NOT recurse into DeFiHackLabs' nested libs —
# ingestion only needs its README + src/test/*.sol, which ship in the main repo.
git submodule update --init --depth 1 lib/forge-std lib/openzeppelin-contracts lib/DeFiHackLabs

echo "==> DeFiHackLabs -> knowledge-base/findings (real historical-exploit corpus)"
python3 scripts/ingest_defihacklabs.py

echo "==> knowledge-base index"
python3 scripts/ingest.py

echo
echo "Done. Next:"
echo "  export ETH_RPC_URL=<archive-rpc>   # required for fork/exploit runs"
echo "  Drop a contract in targets/<name>/ and run the detection-agent."
