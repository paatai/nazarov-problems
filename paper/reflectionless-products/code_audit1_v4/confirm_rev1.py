#!/usr/bin/env python3
"""Paper auditor 1, version 4, revision 1: reconstruct the expected source.

Applies to the audited source (git object cb887e26~1, md5 8c73eafb...) the
replacements of revision 1 as announced by the coordinator: R2-R9 of this audit
exactly as specified in check_old_strings.py, R1 in the notation W_nu, and the
other auditor's two additions (Remark 8.6(b) 'closed half-line ... contained in
it' and the legend sentence). Each Old must occur exactly once at the time it is
applied. The result is compared byte for byte with the committed main.tex.
Only read-only git commands are used.
"""
import difflib
import hashlib
import subprocess
import sys

sys.path.insert(0, "/workspace/paper/reflectionless-products/code_audit1_v4")
from check_old_strings import FIXES  # noqa: E402

PATH = "paper/reflectionless-products/main.tex"
OLD_MD5 = "8c73eafba40cc524fc78d8e013a06af6"
NEW_MD5 = "4dc20d0dea52b09d8bf41e707d52bdfb"


def git_show(rev):
    return subprocess.run(["git", "-C", "/workspace", "show", f"{rev}:{PATH}"],
                          check=True, capture_output=True).stdout


def main():
    old_raw = git_show("cb887e26~1")
    new_raw = open(f"/workspace/{PATH}", "rb").read()
    head_raw = git_show("cb887e26")
    md5 = lambda b: hashlib.md5(b).hexdigest()
    print(f"audited source md5 {md5(old_raw)} (expected {OLD_MD5})")
    print(f"working-tree main.tex md5 {md5(new_raw)} (expected {NEW_MD5}); "
          f"identical to cb887e26: {new_raw == head_raw}")

    fixes = []
    for fid, _, old, new in FIXES:
        if fid == "R1":
            new = (r"$k$-reflectionless, $W_\nu\equiv2/\beta$ on $(0,\infty)$ "
                   r"(Lemma~\ref{lem:powerfield}(a),(c)) but $W_\nu(0-)=-\infty$.")
        fixes.append((fid, old, new))
    fixes.append(("A2-RemJ",
                  r"$m_1|_{\supp\nu}\ll\nu$ whose support is a half-line minus one bounded open interval.",
                  r"$m_1|_{\supp\nu}\ll\nu$ whose support is a closed half-line minus one bounded open interval contained in it."))
    fixes.append(("A2-legend",
                  r"numerical values and numerical evidence, which no proof uses.",
                  r"numerical values and numerical evidence, which no proof uses. Statements that rest on marked statements carry the same qualification."))

    text = old_raw.decode("utf-8")
    ok = md5(old_raw) == OLD_MD5 and md5(new_raw) == NEW_MD5 and new_raw == head_raw
    for fid, old, new in fixes:
        n = text.count(old)
        print(f"{fid}: Old occurs {n}x at application time")
        ok &= n == 1
        text = text.replace(old, new, 1)
    expected = text.encode("utf-8")
    same = expected == new_raw
    print(f"expected source md5 {md5(expected)}; byte-identical to committed main.tex: {same}")
    if not same:
        ok = False
        for line in difflib.unified_diff(expected.decode().splitlines(), new_raw.decode().splitlines(),
                                         "expected", "committed", lineterm="", n=0):
            print(line[:400])
    print("ALL OK" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
