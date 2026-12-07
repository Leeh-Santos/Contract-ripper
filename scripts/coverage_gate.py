#!/usr/bin/env python3
"""Fuzzing coverage gate — turn a 'surviving invariant' into a trustworthy signal.

A property that survives millions of fuzz runs means NOTHING if the fuzzer never
reached the vulnerable code. This measures how much of the target contract the
invariant/fuzz harnesses actually executed, so the detection-agent can tell
"proven safe over covered code" apart from "never even ran".

It runs `forge coverage` over a target's Invariant_*.t.sol harnesses, parses the
LCOV tracefile, and reports per-FUNCTION reach (lcov FNDA hit-counts) plus overall
line/branch coverage for the files under targets/<name>/src/. Then it applies a
threshold and prints a VERDICT:

    HIGH          -> a surviving invariant is real evidence of absence (over covered code)
    LOW           -> treat surviving invariants as INCONCLUSIVE, keep the lead alive
    N/A           -> no coverage data (a test failed = a finding already, or no harness)

Usage:
    python3 scripts/coverage_gate.py targets/<name>           # human table
    python3 scripts/coverage_gate.py targets/<name> --json    # machine-readable
    MIN_LINE_COV=50 python3 scripts/coverage_gate.py targets/<name>

Stdlib only. `forge` must be on PATH.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_LINE_COV = float(os.environ.get("MIN_LINE_COV", "50"))  # % lines, headline gate


def run_forge_coverage(test_glob, lcov_path):
    """Run forge coverage over the harnesses; return (ok, combined_output)."""
    cmd = ["forge", "coverage", "--match-path", test_glob,
           "--report", "lcov", "--report-file", lcov_path]
    try:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=1800)
    except FileNotFoundError:
        return False, "forge not found on PATH"
    except subprocess.TimeoutExpired:
        return False, "forge coverage timed out"
    out = (p.stdout or "") + (p.stderr or "")
    ok = os.path.exists(lcov_path) and os.path.getsize(lcov_path) > 0
    return ok, out


def parse_lcov(lcov_path, src_prefix):
    """Parse LCOV; keep only records whose SF is under src_prefix. Returns list of
    {file, lines_found, lines_hit, branches_found, branches_hit, funcs: [(name,hits)]}"""
    files = []
    cur = None
    with open(lcov_path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("SF:"):
                sf = line[3:]
                keep = src_prefix in sf.replace(os.sep, "/")
                cur = {"file": sf, "keep": keep, "lf": 0, "lh": 0,
                       "brf": 0, "brh": 0, "funcs": []} if keep else None
            elif cur is None:
                continue
            elif line.startswith("FNDA:"):
                m = re.match(r"FNDA:(\d+),(.+)", line)
                if m:
                    cur["funcs"].append((m.group(2), int(m.group(1))))
            elif line.startswith("LF:"):
                cur["lf"] = int(line[3:] or 0)
            elif line.startswith("LH:"):
                cur["lh"] = int(line[3:] or 0)
            elif line.startswith("BRF:"):
                cur["brf"] = int(line[4:] or 0)
            elif line.startswith("BRH:"):
                cur["brh"] = int(line[4:] or 0)
            elif line.startswith("end_of_record"):
                if cur and cur["keep"]:
                    files.append(cur)
                cur = None
    return files


def pct(hit, found):
    return (100.0 * hit / found) if found else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target", help="target dir, e.g. targets/ethereal")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    target = args.target.rstrip("/")
    name = os.path.basename(target)
    src_prefix = "%s/src/" % target.replace(os.sep, "/")
    test_glob = "%s/test/Invariant_*.t.sol" % target

    # No invariant harness -> nothing to gate.
    import glob as _glob
    if not _glob.glob(os.path.join(ROOT, target, "test", "Invariant_*.t.sol")):
        return emit(args, {"verdict": "N/A", "reason":
                    "no Invariant_*.t.sol harness to measure", "files": []})

    lcov = tempfile.NamedTemporaryFile(suffix=".lcov", delete=False).name
    try:
        ok, out = run_forge_coverage(test_glob, lcov)
        if not ok:
            # forge coverage aborts without a report when a test FAILS — which means
            # an invariant broke = a finding already exists; the gate is moot there.
            reason = ("a harness test failed (an invariant broke = finding already "
                      "captured); coverage gate applies only to SURVIVING properties"
                      if re.search(r"FAIL|failed", out) else
                      "forge coverage produced no report")
            return emit(args, {"verdict": "N/A", "reason": reason, "files": []})
        files = parse_lcov(lcov, src_prefix)
    finally:
        try:
            os.remove(lcov)
        except OSError:
            pass

    if not files:
        return emit(args, {"verdict": "N/A",
                    "reason": "no coverage rows for %s" % src_prefix, "files": []})

    lf = sum(x["lf"] for x in files)
    lh = sum(x["lh"] for x in files)
    brf = sum(x["brf"] for x in files)
    brh = sum(x["brh"] for x in files)
    line_cov = pct(lh, lf)
    branch_cov = pct(brh, brf)

    zero_hit, covered = [], 0
    for x in files:
        for fn, hits in x["funcs"]:
            if hits == 0:
                zero_hit.append(fn)
            else:
                covered += 1
    total_fns = covered + len(zero_hit)

    verdict = "HIGH" if line_cov >= MIN_LINE_COV else "LOW"
    result = {
        "verdict": verdict,
        "min_line_cov": MIN_LINE_COV,
        "line_cov": round(line_cov, 1),
        "branch_cov": round(branch_cov, 1),
        "lines": [lh, lf],
        "branches": [brh, brf],
        "funcs_reached": [covered, total_fns],
        "zero_hit_functions": zero_hit,
        "files": [x["file"] for x in files],
    }
    emit(args, result)
    # Non-zero exit on LOW so callers/CI can branch on the gate.
    sys.exit(0 if verdict in ("HIGH", "N/A") else 2)


def emit(args, r):
    if args.json:
        print(json.dumps(r, indent=2))
        return
    print("------------------------------------------------------------")
    print(" COVERAGE GATE")
    print("------------------------------------------------------------")
    if r["verdict"] == "N/A":
        print(" VERDICT: N/A — %s" % r.get("reason", ""))
        return
    print(" target files : %s" % ", ".join(r["files"]))
    print(" line coverage : %.1f%%  (%d/%d)   [gate >= %.0f%%]"
          % (r["line_cov"], r["lines"][0], r["lines"][1], r["min_line_cov"]))
    print(" branch cover  : %.1f%%  (%d/%d)"
          % (r["branch_cov"], r["branches"][0], r["branches"][1]))
    print(" functions hit : %d/%d" % (r["funcs_reached"][0], r["funcs_reached"][1]))
    if r["zero_hit_functions"]:
        print(" NEVER REACHED (FNDA:0) — a 'surviving' invariant proves NOTHING here:")
        for fn in r["zero_hit_functions"]:
            print("    - %s" % fn)
    print("------------------------------------------------------------")
    if r["verdict"] == "HIGH":
        print(" VERDICT: HIGH — surviving invariants are real evidence of absence")
        print("          over the covered code. Trust the fuzz 'clean' here.")
    else:
        print(" VERDICT: LOW — the fuzzer under-reached the target. Treat any")
        print("          surviving invariant as INCONCLUSIVE, not clean: keep the")
        print("          lead alive and strengthen the harness (fix silent reverts in")
        print("          the handler, widen actors/args) before trusting a pass.")
    print("------------------------------------------------------------")


if __name__ == "__main__":
    main()
