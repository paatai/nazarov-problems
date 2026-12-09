"""Auditor 2 (v3): compare outputs of the scripts rerun in a scratch copy (/tmp/a2v3/code) with the shipped logs
(pristine copy /tmp/a2v3/orig). For each script: the regenerated .txt (if the script writes one) and its stdout are
compared with the shipped .txt; lines that differ only in timing fields are ignored."""
import difflib
import os
import re
import sys

RUN, ORIG = "/tmp/a2v3/code", "/tmp/a2v3/orig"
TIMING = re.compile(r"(\bt=\s*[\d.]+s\b|total\s+[\d.]+\s*s\b|time[=:]?\s*[\d.]+\s*s\b|\d+(\.\d+)?\s*s\b)")


def norm(lines):
    return [TIMING.sub("<t>", l.rstrip()) for l in lines if l.strip()]


def read(p):
    with open(p, errors="replace") as fh:
        return fh.read().splitlines()


def compare(script):
    d, b = os.path.dirname(script), os.path.basename(script)[:-3]
    o = os.path.join(ORIG, d, b + ".txt")
    cands = [os.path.join(RUN, d, b + ".txt"), os.path.join(RUN, d, b + ".stdout")]
    if not os.path.exists(o):
        return "no shipped log"
    ol = norm(read(o))
    best = None
    for c in cands:
        if not os.path.exists(c):
            continue
        if c.endswith(".txt") and os.path.getmtime(c) <= os.path.getmtime(o) + 1:
            continue  # the copied shipped log, not regenerated
        cl = norm(read(c))
        if cl == ol:
            return "identical to shipped log (%s)" % os.path.basename(c)
        # shipped log may be a subset (e.g. stdout = log + extra lines)
        if all(l in cl for l in ol):
            return "shipped log contained in regenerated output (%s)" % os.path.basename(c)
        diff = [l for l in difflib.unified_diff(ol, cl, lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]
        if best is None or len(diff) < len(best[1]):
            best = (c, diff)
    if best is None:
        return "not rerun"
    return "DIFFERS (%s): %d changed lines\n      " % (os.path.basename(best[0]), len(best[1])) + "\n      ".join(best[1][:12])


if __name__ == "__main__":
    scripts = sys.argv[1:]
    for s in scripts:
        print("%-45s %s" % (s, compare(s)))
