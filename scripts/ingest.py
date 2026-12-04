#!/usr/bin/env python3
"""Ingest the knowledge base into a local search index (build artifact).

Reads every knowledge-base/findings/*.md (skips _SCHEMA.md), chunks by section,
builds a BM25-style inverted index, and writes it to knowledge-base/.index.json.

Stdlib only (Python 3.8+), no external services. This is the "ingested once into a
vector store" step from the design, kept dependency-free so it runs anywhere. Swap in
a real embedding store later without changing the agents — they only call search_kb.py.

Usage:
    python3 scripts/ingest.py
Run with -I when the findings come from an untrusted dump:
    python3 -I scripts/ingest.py
"""
import json
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FINDINGS = os.path.join(ROOT, "knowledge-base", "findings")
INDEX = os.path.join(ROOT, "knowledge-base", ".index.json")
VEC_INDEX = os.path.join(ROOT, "knowledge-base", ".vec_index.json")

TOKEN = re.compile(r"[a-z0-9_]+")


def tokenize(text):
    return TOKEN.findall(text.lower())


def parse_frontmatter(text):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            block = text[3:end]
            for line in block.splitlines():
                if ":" in line:
                    k, _, v = line.partition(":")
                    meta[k.strip()] = v.strip().strip('"')
            text = text[end + 4:]
    return meta, text


def chunk(text):
    """One chunk per '## Section'; keep the section title with the body."""
    parts = re.split(r"(?m)^##\s+", text)
    chunks = []
    for p in parts:
        p = p.strip()
        if p:
            chunks.append(p)
    return chunks or [text.strip()]


def main():
    docs = []
    if not os.path.isdir(FINDINGS):
        print("no findings dir:", FINDINGS, file=sys.stderr)
        sys.exit(1)
    paths = []
    for dp, _, fns in os.walk(FINDINGS):           # recurse: top-level + subcorpora
        for fn in fns:
            if not fn.endswith(".md") or fn.startswith("_"):
                continue
            paths.append(os.path.join(dp, fn))
    for path in sorted(paths):
        rel = os.path.relpath(path, FINDINGS).replace(os.sep, "/")  # e.g. defihacklabs/x
        with open(path, encoding="utf-8") as f:
            raw = f.read()
        meta, body = parse_frontmatter(raw)
        for i, ch in enumerate(chunk(body)):
            docs.append({
                "doc_id": "kb://findings/" + rel[:-3],
                "file": rel,
                "chunk": i,
                "title": meta.get("title", fn),
                "class": meta.get("class", ""),
                "severity": meta.get("severity", ""),
                "ref": meta.get("ref", ""),
                "text": ch,
                "tokens": tokenize(meta.get("title", "") + " " +
                                   meta.get("class", "") + " " + ch),
            })

    # BM25 stats
    N = len(docs)
    df = {}
    for d in docs:
        for t in set(d["tokens"]):
            df[t] = df.get(t, 0) + 1
    avgdl = (sum(len(d["tokens"]) for d in docs) / N) if N else 0.0
    idf = {t: math.log(1 + (N - n + 0.5) / (n + 0.5)) for t, n in df.items()}

    index = {
        "version": 1,
        "N": N,
        "avgdl": avgdl,
        "idf": idf,
        "docs": [{k: v for k, v in d.items()} for d in docs],
    }
    with open(INDEX, "w", encoding="utf-8") as f:
        json.dump(index, f)
    print("BM25 index: %d chunks from %d findings -> %s" %
          (N, len({d['file'] for d in docs}), os.path.relpath(INDEX, ROOT)))

    # Optional vector index — built only if an embedding backend is available.
    build_vector_index(docs)


def build_vector_index(docs):
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import embeddings
    except Exception as e:  # pragma: no cover
        print("vector index: skipped (embeddings module error: %s)" % e)
        return
    name, embed = embeddings.get_backend()
    if not name:
        print("vector index: skipped (no embedding backend; search_kb falls back to BM25).")
        print("              enable with: pip install sentence-transformers  (or set "
              "VOYAGE_API_KEY / OPENAI_API_KEY)")
        return
    texts = [d["title"] + "\n" + d["class"] + "\n" + d["text"] for d in docs]
    try:
        vecs = []
        B = 64
        for i in range(0, len(texts), B):
            vecs.extend(embed(texts[i:i + B]))
    except Exception as e:
        print("vector index: backend '%s' failed (%s); BM25 remains the default." % (name, e))
        return
    out = {
        "version": 1,
        "backend": name,
        "dim": len(vecs[0]) if vecs else 0,
        "docs": [{"doc_id": d["doc_id"], "title": d["title"], "class": d["class"],
                  "severity": d["severity"], "ref": d["ref"], "text": d["text"],
                  "vec": v} for d, v in zip(docs, vecs)],
    }
    with open(VEC_INDEX, "w", encoding="utf-8") as f:
        json.dump(out, f)
    print("vector index: %d vectors via '%s' (dim=%d) -> %s" %
          (len(vecs), name, out["dim"], os.path.relpath(VEC_INDEX, ROOT)))


if __name__ == "__main__":
    main()
