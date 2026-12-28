#!/usr/bin/env python3
"""
Mutation testing for the detection-agent — "do the invariants/PoCs actually catch bugs?"

Coverage tells you the fuzzer REACHED a line. Mutation testing tells you something
stronger: if that line were WRONG, would a test notice? It injects small faults into the
source ("mutants") and re-runs the target's test suite. A mutant the suite catches
(a test now fails) is KILLED — good. A mutant the suite ignores (tests still pass) SURVIVED
— that's a real gap: logic you can break without any invariant complaining.

This is the technique Gambit / vertigo / universalmutator implement. We ship a dependency-
free native mutator so it works on this machine today; if `gambit` is on PATH a future
version can delegate mutant generation to it. Classic, high-signal operators only.

Usage:
  python3 scripts/mutation_test.py targets/<name> [--max-mutants N] [--timeout S] [--json]

Exit codes: 0 all mutants killed · 2 survivors exist (gap) · 3 N/A (baseline not green).
"""
import argparse, json, os, re, subprocess, sys, glob, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---- Mutation operators: (regex, replacement_fn, label). One match = one mutant. ----
# Spaced operators dodge ++, +=, //, **, etc. Relational/equality swaps flip boundaries
# and directions — exactly the faults solvency/access invariants must catch.
OPERATORS = [
    (r">=", "<",  "relational >= -> <"),
    (r"<=", ">",  "relational <= -> >"),
    (r"(?<![<>=!])>(?![=>])", ">=", "relational > -> >="),
    (r"(?<![<>=!])<(?![=<])", "<=", "relational < -> <="),
    (r"==", "!=", "equality == -> !="),
    (r"!=", "==", "equality != -> =="),
    (r" \+ ", " - ", "arithmetic + -> -"),
    (r" - ",  " + ", "arithmetic - -> +"),
    (r" \* ", " / ", "arithmetic * -> /"),
    (r"\+=", "-=", "assignment += -> -="),   # accounting faults — high value
    (r"-=",  "+=", "assignment -= -> +="),
    (r"\*=", "/=", "assignment *= -> /="),
    (r"/=",  "*=", "assignment /= -> *="),
    (r" && ", " || ", "logical && -> ||"),
    (r" \|\| ", " && ", "logical || -> &&"),
    (r"\btrue\b",  "false", "bool true -> false"),
    (r"\bfalse\b", "true",  "bool false -> true"),
]

# A whole-statement require/assert on one line -> comment it out (guard removal).
GUARD_RE = re.compile(r"^(\s*)(require|assert)\s*\(.*\);\s*$")

SKIP_LINE = re.compile(r"^\s*(//|\*|/\*|pragma|import|/// )")
COMPILE_ERR = re.compile(
    r"(Compiler error|CompilerError|ParserError|TypeError|DeclarationError|"
    r"Compilation failed|failed to (compile|resolve)|error\[|Error \(\d)", re.I)


def src_files(target):
    return sorted(glob.glob(os.path.join(target, "src", "**", "*.sol"), recursive=True))


def test_glob(target):
    return os.path.join(target, "test", "**", "*.t.sol").replace("\\", "/")


def run_forge(target, timeout):
    """Run the target's test suite. Returns (exit_code, combined_output)."""
    cmd = ["forge", "test", "--match-path", test_glob(target), "-q"]
    try:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout + p.stderr)
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT"


def gen_mutants(files):
    """Yield dicts describing every candidate single-point mutation."""
    out = []
    for path in files:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            lines = fh.readlines()
        for i, line in enumerate(lines):
            if SKIP_LINE.match(line):
                continue
            # guard removal
            m = GUARD_RE.match(line)
            if m:
                mutated = m.group(1) + "// [mutant] removed: " + line.strip()
                out.append(dict(file=path, line=i, orig=line, mutated=mutated + "\n",
                                op="guard removal (require/assert deleted)"))
            # operator swaps — one mutant per (operator, occurrence)
            for rx, rep, label in OPERATORS:
                for mt in re.finditer(rx, line):
                    s, e = mt.span()
                    mutated = line[:s] + rep + line[e:]
                    if mutated == line:
                        continue
                    out.append(dict(file=path, line=i, orig=line, mutated=mutated,
                                    op=label, col=s))
    return out


def apply(path, lines_cache, mut):
    with open(path, encoding="utf-8", errors="ignore") as fh:
        lines = fh.readlines()
    lines_cache[path] = list(lines)              # remember original
    lines[mut["line"]] = mut["mutated"]
    with open(path, "w", encoding="utf-8") as fh:
        fh.writelines(lines)


def restore(path, lines_cache):
    if path in lines_cache:
        with open(path, "w", encoding="utf-8") as fh:
            fh.writelines(lines_cache[path])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--max-mutants", type=int, default=25)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    target = args.target.rstrip("/")
    files = src_files(target)
    tests = glob.glob(os.path.join(target, "test", "**", "*.t.sol"), recursive=True)

    def emit(verdict, score, killed, survived, stillborn, survivors, note):
        if args.json:
            print(json.dumps(dict(target=target, verdict=verdict, mutation_score=score,
                                  killed=killed, survived=survived, stillborn=stillborn,
                                  survivors=survivors, note=note), indent=2))
        else:
            print("=" * 60)
            print(f" MUTATION GATE — {target}")
            print("=" * 60)
            print(f" verdict        : {verdict}")
            if score is not None:
                print(f" mutation score : {score:.0f}%  (killed {killed} / {killed+survived})")
            print(f" killed         : {killed}")
            print(f" survived       : {survived}   <- gaps: faults no test caught")
            print(f" stillborn      : {stillborn}  (didn't compile — not scored)")
            if survivors:
                print("\n SURVIVING MUTANTS (harden an invariant/test to kill each):")
                for s in survivors:
                    rel = os.path.relpath(s["file"], ROOT)
                    print(f"   {rel}:{s['line']+1}  [{s['op']}]")
                    print(f"       {s['orig'].strip()}")
            if note:
                print(f"\n note: {note}")

    if not files:
        emit("N/A", None, 0, 0, 0, [], "no src/*.sol under the target")
        return 3
    if not tests:
        emit("N/A", None, 0, 0, 0, [],
             "no test/*.t.sol — write invariant harnesses/PoCs first, then re-run")
        return 3

    # Baseline MUST be green: mutation testing asks "would a PASSING suite catch a fault?"
    base_rc, base_out = run_forge(target, args.timeout)
    if base_rc != 0:
        note = ("baseline test suite is RED (a test already fails or won't compile). "
                "Mutation testing needs a green baseline — a failing invariant means a "
                "finding already exists; fix/separate it, or run the gate on patched code.")
        emit("N/A", None, 0, 0, 0, [], note)
        return 3

    mutants = gen_mutants(files)
    random.Random(args.seed).shuffle(mutants)
    mutants = mutants[: args.max_mutants]

    killed = survived = stillborn = 0
    survivors = []
    cache = {}
    try:
        for mut in mutants:
            cache.clear()
            try:
                apply(mut["file"], cache, mut)
                rc, out = run_forge(target, args.timeout)
                if rc != 0 and COMPILE_ERR.search(out):
                    stillborn += 1               # mutation broke compilation — not a real fault
                elif rc != 0:
                    killed += 1                  # a test failed -> suite caught it. good.
                else:
                    survived += 1                # suite stayed green on a changed contract -> GAP
                    survivors.append(mut)
            finally:
                restore(mut["file"], cache)
    finally:
        for p in list(cache):                    # belt-and-braces: nothing left mutated
            restore(p, cache)

    scored = killed + survived
    score = (100.0 * killed / scored) if scored else None
    verdict = "N/A" if score is None else ("PASS" if survived == 0 else "GAPS")
    note = "" if scored else "every mutant was stillborn — operators didn't alter live logic"
    emit(verdict, score, killed, survived, stillborn, survivors, note)
    return 0 if verdict == "PASS" else (2 if verdict == "GAPS" else 3)


if __name__ == "__main__":
    sys.exit(main())
