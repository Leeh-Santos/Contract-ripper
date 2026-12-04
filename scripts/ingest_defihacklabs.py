#!/usr/bin/env python3
"""Turn the DeFiHackLabs submodule into a real RAG corpus of historical findings.

DeFiHackLabs (lib/DeFiHackLabs) is ~950 runnable PoCs of real on-chain exploits, each
with a structured header (loss, chain, attacker/victim addresses, and links to the
rekt / PeckShield / BlockSec / Medium post-mortems) plus a root-cause writeup in the
README files. This script joins the two and emits ONE finding markdown file per
incident into knowledge-base/findings/defihacklabs/, in the schema ingest.py expects.

It is the "ingest a real corpus of past hacks" step of the two-layer design: the
submodule is the source of truth, this regenerates the findings, and ingest.py then
builds the search index. Adding newer PoCs = `git submodule update --remote` + re-run.

Stdlib only. Usage:
    python3 scripts/ingest_defihacklabs.py            # regenerate the corpus
    python3 scripts/ingest_defihacklabs.py --limit 20 # sample, for a dry run
Run with -I when treating the submodule as an untrusted dump.
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DHL = os.path.join(ROOT, "lib", "DeFiHackLabs")
OUT = os.path.join(ROOT, "knowledge-base", "findings", "defihacklabs")

URL = re.compile(r"https?://[^\s)\]]+")
HEADING = re.compile(r"^###\s+(\d{8})\b[ \t]*(.*)$")

# block-explorer domains -> chain label (used both to tag the chain and to tell
# address/tx links apart from analysis/post-mortem links)
EXPLORERS = {
    "etherscan.io": "ethereum", "bscscan.com": "bsc", "arbiscan.io": "arbitrum",
    "polygonscan.com": "polygon", "ftmscan.com": "fantom", "snowtrace.io": "avalanche",
    "snowscan.xyz": "avalanche", "basescan.org": "base", "optimistic.etherscan.io":
    "optimism", "era.zksync.network": "zksync", "explorer.zksync.io": "zksync",
    "celoscan.io": "celo", "gnosisscan.io": "gnosis", "moonriver.moonscan.io":
    "moonriver", "moonscan.io": "moonbeam", "scrollscan.com": "scroll",
    "lineascan.build": "linea", "blastscan.io": "blast", "cronoscan.com": "cronos",
    "era.zksync.dev": "zksync",
}

# README anchor-suffix / heading keywords -> taxonomy class in vuln-classes.md
CLASS_MAP = [
    (r"price|oracle|manipulat", "oracle-manipulation"),
    (r"reentr", "reentrancy"),
    (r"flash ?loan|flashloan", "flashloan-logic"),
    (r"4626|inflation|donat|exchangerate|exchange rate", "erc4626-inflation"),
    (r"round|precision", "rounding-precision"),
    (r"proxy|upgrade|initiali[sz]", "upgradeable-proxy"),
    (r"signature|eip ?712|permit|ecrecover", "signature"),
    (r"access|privileg|ownership|modifier|permission|only ?owner", "access-control"),
    (r"bridge|cross ?chain", "bridge-logic"),
    (r"4337|account abstraction|userop|paymaster", "account-abstraction"),
    (r"mev|sandwich|ordering|transient", "mev-ordering"),
    (r"business ?logic|logic ?flaw|fault ?logic|accounting|reward|incentive|input "
     r"validation|arbitrary|miscalculat", "accounting-drift"),
]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def classify(text):
    low = text.lower()
    for pat, cls in CLASS_MAP:
        if re.search(pat, low):
            return cls
    return "accounting-drift"


def parse_loss(s):
    """'~$500K' / '~3.3M US$' / '$130M' -> integer USD, 0 if unknown."""
    if not s:
        return 0
    m = re.search(r"\$?\s*([\d,]+(?:\.\d+)?)\s*([kKmMbB])?", s.replace(",", ""))
    if not m:
        return 0
    val = float(m.group(1))
    mult = {"k": 1e3, "m": 1e6, "b": 1e9}.get((m.group(2) or "").lower(), 1)
    return int(val * mult)


def severity_for(loss):
    if loss >= 10_000_000:
        return "critical"
    if loss >= 1_000_000:
        return "high"
    if loss > 0:
        return "medium"
    return "high"  # a real in-the-wild exploit with unknown size: treat as serious


def read_text(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def collect_readme_sections():
    """date8+slug(name) -> {'name','desc','class_hint','refs'} from all README files."""
    files = [os.path.join(DHL, "README.md")]
    past = os.path.join(DHL, "past")
    if os.path.isdir(past):
        for dp, _, fns in os.walk(past):
            for fn in fns:
                if fn.lower() == "readme.md":
                    files.append(os.path.join(dp, fn))

    sections = {}
    for fp in files:
        lines = read_text(fp).splitlines()
        i = 0
        while i < len(lines):
            m = HEADING.match(lines[i])
            if not m:
                i += 1
                continue
            date8, rest = m.group(1), m.group(2).strip()
            # body: until the next ### / ## heading
            body = []
            j = i + 1
            while j < len(lines) and not re.match(r"^##+\s", lines[j]):
                body.append(lines[j])
                j += 1
            bodytext = "\n".join(body)

            # name vs trailing class/description (split on first " - "/en/em dash)
            rest = re.sub(r"^[\s\-–—]+", "", rest)  # strip stray lead dashes
            parts = re.split(r"\s[-–—]\s", rest, 1)
            name = parts[0].strip(" -–—")
            tail = parts[1].strip() if len(parts) > 1 else ""
            # short tail = a class label; long tail = an inline root-cause writeup
            class_hint = tail if (tail and len(tail) <= 60 and "\n" not in tail) else ""
            desc = tail if not class_hint else ""
            refs = [u for u in URL.findall(bodytext)
                    if not any(e in u for e in EXPLORERS)]
            key = date8 + "|" + slug(name)
            prev = sections.get(key)
            # keep the richest description if the same incident appears twice
            if not prev or len(desc) > len(prev["desc"]):
                sections[key] = {"name": name, "desc": desc,
                                 "class_hint": class_hint, "refs": refs}
            i = j
    return sections


def parse_poc(path):
    head = read_text(path)[:4000]
    loss = ""
    m = re.search(r"Total Lost\s*[:\-]?\s*(.+)", head)
    if m:
        loss = m.group(1).strip()
    urls = URL.findall(head)
    chains = sorted({EXPLORERS[d] for u in urls for d in EXPLORERS if d in u})
    refs = [u for u in urls if not any(e in u for e in EXPLORERS)]
    return {"loss": loss, "chains": chains, "refs": refs}


def iter_pocs():
    base = os.path.join(DHL, "src", "test")
    if not os.path.isdir(base):
        return
    for dp, _, fns in os.walk(base):
        folder = os.path.basename(dp)
        mdate = re.match(r"(\d{4})-(\d{2})$", folder)
        if not mdate:
            continue
        yyyymm = mdate.group(1) + mdate.group(2)
        for fn in sorted(fns):
            if not fn.endswith(".sol"):
                continue
            if fn in ("interface.sol", "basetest.sol") or fn.startswith("interface"):
                continue
            name = re.sub(r"_exp(_?\d*)?$", "", fn[:-4])
            name = re.sub(r"_\d+$", "", name)
            yield {"path": os.path.join(dp, fn), "file": fn,
                   "yyyymm": yyyymm, "name": name,
                   "rel": os.path.relpath(os.path.join(dp, fn), DHL)}


def best_section(sections, yyyymm, name):
    nslug = slug(name)
    cand = None
    for key, sec in sections.items():
        d8, s = key.split("|", 1)
        if d8[:6] != yyyymm:
            continue
        if s == nslug or s.startswith(nslug) or nslug.startswith(s):
            # prefer the one with the longest description
            if cand is None or len(sec["desc"]) > len(cand[1]["desc"]):
                cand = (d8, sec)
    return cand


def build():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="only emit N (dry sampling)")
    args = ap.parse_args()

    if not os.path.isdir(DHL):
        print("DeFiHackLabs submodule missing: %s\n"
              "  git submodule update --init --depth 1 lib/DeFiHackLabs" % DHL,
              file=sys.stderr)
        sys.exit(1)

    sections = collect_readme_sections()
    os.makedirs(OUT, exist_ok=True)
    # clear previously generated corpus so regen is idempotent
    for fn in os.listdir(OUT):
        if fn.endswith(".md"):
            os.remove(os.path.join(OUT, fn))

    written, seen = 0, set()
    for poc in iter_pocs():
        info = parse_poc(poc["path"])
        sec = best_section(sections, poc["yyyymm"], poc["name"])
        date8 = sec[0] if sec else poc["yyyymm"] + "00"
        s = sec[1] if sec else {}
        name = s.get("name") or poc["name"]
        desc = s.get("desc", "")
        class_hint = s.get("class_hint", "")
        refs = list(dict.fromkeys((s.get("refs") or []) + info["refs"]))[:6]

        loss_usd = parse_loss(info["loss"])
        cls = classify(" ".join([class_hint, desc, poc["name"]]))
        sev = severity_for(loss_usd)

        fid = "%s-%s" % (date8, slug(name))[:80]
        if fid in seen:
            fid = "%s-%s" % (fid, slug(poc["file"]))[:90]
        seen.add(fid)

        gh = "https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/" + \
            poc["rel"].replace(os.sep, "/")
        mechanism = desc.strip() if desc.strip() else (
            "Real on-chain exploit of %s%s. Root cause tagged '%s'. See the runnable "
            "PoC and the post-mortem links for the exact sequence." % (
                name, (" on " + ", ".join(info["chains"])) if info["chains"] else "",
                class_hint or cls))
        ref_block = "\n".join("- " + u for u in refs) if refs else \
            "- (see DeFiHackLabs PoC header for post-mortem links)"

        md = """---
id: "{id}"
title: {title}
class: {cls}
severity: {sev}
source: DeFiHackLabs
ref: {gh}
chains: [{chains}]
loss_usd: {loss}
---

## Invariant broken
{title} — an attacker extracted value the protocol's accounting assumed was safe
({human_loss}).

## Mechanism
{mechanism}

## Tell (how detection spots it)
Class: {cls}{hint}. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
{refs}

## DeFiHackLabs
Runnable PoC: {rel}
""".format(
            id=date8,
            title="%s — %s" % (name, class_hint) if class_hint else name,
            cls=cls, sev=sev, gh=gh,
            chains=", ".join(info["chains"]),
            loss=loss_usd,
            human_loss=("~$%s lost" % info["loss"].lstrip("~$ ")) if info["loss"]
            else "loss not recorded",
            mechanism=mechanism,
            hint=(" (DeFiHackLabs tag: %s)" % class_hint) if class_hint else "",
            refs=ref_block,
            rel=poc["rel"].replace(os.sep, "/"),
        )
        with open(os.path.join(OUT, fid + ".md"), "w", encoding="utf-8") as f:
            f.write(md)
        written += 1
        if args.limit and written >= args.limit:
            break

    print("DeFiHackLabs corpus: wrote %d findings -> %s" %
          (written, os.path.relpath(OUT, ROOT)))
    print("next: python3 scripts/ingest.py   (rebuild the search index)")


if __name__ == "__main__":
    build()
