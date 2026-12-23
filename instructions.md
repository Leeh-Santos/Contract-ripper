Data layer

1. The RAG knowledge base — knowledge-base/findings/ (the ~932-incident DeFiHackLabs corpus + any Solodit/C4/Sherlock findings you add), searched via scripts/search_kb.py (vector or BM25).
2. The DeFiHackLabs submodule — lib/DeFiHackLabs/src/test/ — the actual runnable PoCs of real historical hacks.