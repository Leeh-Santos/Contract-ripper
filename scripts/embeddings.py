#!/usr/bin/env python3
"""Pluggable embedding backend for the knowledge-base vector index.

Resolves ONE backend, in priority order, from what's available in the environment:

  1. Voyage AI   — if $VOYAGE_API_KEY set   (model: voyage-3; great for code/security)
  2. OpenAI      — if $OPENAI_API_KEY set   (model: text-embedding-3-small)
  3. local       — if `sentence-transformers` importable (model: all-MiniLM-L6-v2)
  4. none        — returns (None, None); callers fall back to BM25

API backends send text to an external service. The knowledge base is PUBLIC
vulnerability knowledge, so that's fine; for a PRIVATE engagement where even queries are
sensitive, prefer the local backend (no network). See docs in README / vector section.

Uses only stdlib for the API path (urllib) so no extra pip install is needed to call an
API. numpy is used by callers for cosine math.
"""
import json
import os
import sys
import urllib.request


def _voyage(texts, key):
    req = urllib.request.Request(
        "https://api.voyageai.com/v1/embeddings",
        data=json.dumps({"input": texts, "model": "voyage-3"}).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    return [d["embedding"] for d in data["data"]]


def _openai(texts, key):
    req = urllib.request.Request(
        "https://api.openai.com/v1/embeddings",
        data=json.dumps({"input": texts, "model": "text-embedding-3-small"}).encode(),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    return [d["embedding"] for d in data["data"]]


_LOCAL_MODEL = None


def _local(texts):
    global _LOCAL_MODEL
    from sentence_transformers import SentenceTransformer  # noqa: imported lazily
    if _LOCAL_MODEL is None:
        _LOCAL_MODEL = SentenceTransformer("all-MiniLM-L6-v2")
    return [v.tolist() for v in _LOCAL_MODEL.encode(texts, normalize_embeddings=False)]


def get_backend():
    """Return (name, embed_fn) where embed_fn(list[str]) -> list[list[float]],
    or (None, None) if no backend is available (caller should use BM25)."""
    vk = os.environ.get("VOYAGE_API_KEY")
    if vk:
        return "voyage", (lambda ts: _voyage(ts, vk))
    ok = os.environ.get("OPENAI_API_KEY")
    if ok:
        return "openai", (lambda ts: _openai(ts, ok))
    try:
        import sentence_transformers  # noqa: F401
        return "local", _local
    except Exception:
        return None, None


if __name__ == "__main__":
    name, fn = get_backend()
    if not name:
        print("backend: none (install sentence-transformers or set VOYAGE_API_KEY / "
              "OPENAI_API_KEY to enable vector search; BM25 is used otherwise)")
        sys.exit(0)
    v = fn(["reentrancy drains funds via external call before state update"])[0]
    print("backend: %s  (dim=%d)" % (name, len(v)))
