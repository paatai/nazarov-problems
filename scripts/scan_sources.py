#!/usr/bin/env python3
"""Keyword scan of downloaded sources: writes data/scan/<Pid>.txt with numbered context around
phrases that typically introduce open problems, questions and conjectures."""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAT = re.compile(
    r"(open problem|open question|\\begin\{(question|problem|conjecture|openproblem|oproblem|quest)|"
    r"\bquestions?\b|\bconjectur|we do not know|we don't know|do not know|it is not known|is unknown|"
    r"remains? open|still open|would be interesting|it is natural to ask|natural question|we ask|ask whether|"
    r"we wonder|unsolved|not clear|we believe|we expect|it seems|plausible|unfortunately|cannot (prove|decide)|"
    r"we were unable|we could not|leave (it|this|the)|left open|beyond the scope|interesting problem|"
    r"challenging|mystery|mysterious|puzzle|\bopen\b)",
    re.I,
)


def main():
    os.makedirs(os.path.join(ROOT, "data", "scan"), exist_ok=True)
    for d in sorted(glob.glob(os.path.join(ROOT, "data", "src", "P*"))):
        pid = os.path.basename(d)
        files = [f for f in glob.glob(os.path.join(d, "**", "*"), recursive=True)
                 if f.endswith((".tex", ".txt", ".ltx")) and os.path.isfile(f)]
        out = []
        for f in sorted(files):
            try:
                lines = open(f, errors="ignore").read().splitlines()
            except OSError:
                continue
            hits = [i for i, l in enumerate(lines) if PAT.search(l) and not l.lstrip().startswith("%")]
            if not hits:
                continue
            rel = os.path.relpath(f, ROOT)
            out.append(f"===== {rel} ({len(lines)} lines, {len(hits)} hits)")
            shown = set()
            for i in hits:
                lo, hi = max(0, i - 3), min(len(lines), i + 5)
                if all(j in shown for j in range(lo, hi)):
                    continue
                out.append("-----")
                for j in range(lo, hi):
                    if j not in shown:
                        out.append(f"{j + 1:6d}| {lines[j][:300]}")
                        shown.add(j)
        open(os.path.join(ROOT, "data", "scan", pid + ".txt"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
