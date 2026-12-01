#!/usr/bin/env python3
"""Retrieve similar historical findings from the knowledge base (RAG front door).

The detection-agent and exploitation-agent call this to pull the closest known bugs:

    python3 scripts/search_kb.py "erc4626 first depositor donation inflation" -k 5

BM25 ranking over the index built by ingest.py. Stdlib only. If the index is missing,
it builds it first. Swap the internals for a vector DB later; keep this CLI stable so
the agents never change.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, "knowledge-base", ".index.json")
VEC_INDEX = os.path.join(ROOT, "knowledge-base", ".vec_index.json")
TOKEN = re.compile(r"[a-z0-9_]+")

K1, B = 1.5, 0.75


def tokenize(text):
    return TOKEN.findall(text.lower())


def ensure_index():
    if not os.path.exists(INDEX):
        subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "ingest.py")],
                       check=True)


def vector_search(query, k):
    """Semantic search via the vector index + live-embedded query. Returns a list of
    (score, doc) or None if unavailable (so the caller falls back to BM25)."""
    if not os.path.exists(VEC_INDEX):
        return None
    try:
        import numpy as np
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import embeddings
    except Exception:
        return None
    name, embed = embeddings.get_backend()
    if not name:
        return None
    with open(VEC_INDEX, encoding="utf-8") as f:
        idx = json.load(f)
    docs = idx["docs"]
    if not docs:
        return None
    try:
        qv = np.array(embed([query])[0], dtype="float32")
    except Exception:
        return None
    mat = np.array([d["vec"] for d in docs], dtype="float32")
    qn = qv / (np.linalg.norm(qv) + 1e-9)
    mn = mat / (np.linalg.norm(mat, axis=1, keepdims=True) + 1e-9)
    sims = mn @ qn
    order = sims.argsort()[::-1][:k]
    return [("%s|%.3f" % (idx["backend"], float(sims[i])), docs[i]) for i in order]


def score(query_tokens, idx):
    docs = idx["docs"]
    avgdl, idf = idx["avgdl"] or 1.0, idx["idf"]
    results = []
    qset = set(query_tokens)
    for d in docs:
        toks = d["tokens"]
        dl = len(toks) or 1
        tf = {}
        for t in toks:
            if t in qset:
                tf[t] = tf.get(t, 0) + 1
        if not tf:
            continue
        s = 0.0
        for t, f in tf.items():
            w = idf.get(t, 0.0)
            s += w * (f * (K1 + 1)) / (f + K1 * (1 - B + B * dl / avgdl))
        results.append((s, d))
    results.sort(key=lambda x: x[0], reverse=True)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", help="natural-language description of the bug shape")
    ap.add_argument("-k", type=int, default=5, help="number of results")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--no-vec", action="store_true", help="force BM25, skip vector search")
    args = ap.parse_args()

    ensure_index()

    # Prefer semantic vector search; fall back to BM25 if no backend/index.
    backend = "bm25"
    ranked = None
    if not args.no_vec:
        v = vector_search(args.query, args.k)
        if v is not None:
            ranked = v
            backend = "vector"
    if ranked is None:
        with open(INDEX, encoding="utf-8") as f:
            idx = json.load(f)
        ranked = [(s, d) for s, d in score(tokenize(args.query), idx)[: args.k]]

    if args.json:
        out = [{"score": s, "backend": backend, "doc_id": d["doc_id"],
                "title": d["title"], "class": d["class"], "severity": d["severity"],
                "ref": d["ref"], "text": d["text"]} for s, d in ranked]
        print(json.dumps(out, indent=2))
        return

    if not ranked:
        print("no matches. (add findings to knowledge-base/findings/ and re-ingest)")
        return
    print("# retrieval backend: %s" % backend)
    for s, d in ranked:
        tag = ("%.2f" % s) if isinstance(s, float) else str(s)
        print("── [%s] %s  (%s, %s)" % (tag, d["title"], d["class"], d["severity"]))
        print("   %s   %s" % (d["doc_id"], d["ref"]))
        snippet = " ".join(d["text"].split())
        print("   " + (snippet[:280] + ("…" if len(snippet) > 280 else "")))
        print()


if __name__ == "__main__":
    main()
