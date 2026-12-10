#!/usr/bin/env python3
"""Paper audit 1 of version 3 of paper/chemotaxis-bound/main.tex.

1. Each required fix is an exact Old/New pair; check that Old occurs exactly once in main.tex
   (and still exactly once when the fixes are applied in order).
2. Check the two printed roundings behind fixes R1 and R2 (no new constants: only the printed
   inequalities are compared with the formulas and the stored script output they come from).
3. Build main.tex and the fixed copy in fresh directories under /tmp with four pdflatex passes,
   and report errors, warnings, undefined references, '??', bad boxes and page counts.

Usage: python3 check_fixes.py   (needs pdflatex, pdftotext, pdfinfo)
"""
import hashlib
import math
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
TEX = os.path.join(PAPER, "main.tex")
EXPECTED_MD5 = "3abfb3fab4e15a959fcc6e83e0390a75"
RATIO_OUT = os.path.join(PAPER, "code", "radial_bound", "check_Fprime_out.txt")

FIXES = [
    ("R1",
     r"is at most $4/u-0.4268(0.2117u-0.6436)$",
     r"is at most $4/u-0.4267(0.2116u-0.6437)$"),
    ("R2",
     r"is at most $0.217$ times the bound of Theorem~\ref{thm:F}",
     r"is at most $0.2171$ times the bound of Theorem~\ref{thm:F}"),
    ("R3a",
     r"Let $\gamma\ge100$, $a\in[a_1,1)$ and $r_0\in(a,1]$, and put",
     r"\onepass{} Let $\gamma\ge100$, $a\in[a_1,1)$ and $r_0\in(a,1]$, and put"),
    ("R3b",
     r"restricted to $[\frac14,\infty)$, has a density at most",
     r"restricted to $[\frac14,\infty)$, has a density bounded by an absolute constant. "
     r"\onepass{} More precisely, this density is at most"),
    ("R3c",
     r"In particular this density is bounded by an absolute constant. \onepass{} Moreover,",
     r"Moreover,"),
    ("R3d",
     r"Let $\gamma\ge100$, $a\ge a_1$ and $r_0>a$. Then the law",
     r"\onepass{} Let $\gamma\ge100$, $a\ge a_1$ and $r_0>a$. Then the law"),
    ("R3e",
     r"it did not reproduce the value $51.4$ or the monotonicity of $\varepsilon$, "
     r"which are therefore marked~\onepass.",
     r"it did not reproduce the bound $\varepsilon(\gamma)$, its value $51.4$, its monotonicity, "
     r"or Lemmas~\ref{lem:tail} and~\ref{lem:densitya}, which are therefore marked~\onepass."),
    ("R3f",
     r"The proof of Theorem~\ref{thm:I} uses no statement marked~\onepass{} except the numerical "
     r"bound $\varepsilon(\gamma)\le51.4$ of Proposition~\ref{prop:iii}, which enters only its "
     r"constants; the statement of Theorem~\ref{thm:I} was proved independently, with smaller "
     r"constants, by the blind reconstruction of the third pass.",
     r"The proof of Theorem~\ref{thm:I} uses no statement marked~\onepass{} except "
     r"Lemmas~\ref{lem:tail} and~\ref{lem:densitya} and the explicit bound $\varepsilon(\gamma)$ of "
     r"Proposition~\ref{prop:iii}, whose numerical value $\varepsilon(\gamma)\le51.4$ enters only "
     r"its constants; the statement of Theorem~\ref{thm:I} was proved independently, with smaller "
     r"constants and lemmas of its own, by the blind reconstruction of the third pass "
     r"(Remark~\ref{rem:global}(e))."),
    ("R4",
     r"$v_*:=\kappa\gamma^{-1/2}-\sqrt2$ and $R_*:=(\gamma/4-1)/v_*$",
     r"$\kappa:=\gamma(1+r_1)/2$, $v_*:=\kappa\gamma^{-1/2}-\sqrt2$ and $R_*:=(\gamma/4-1)/v_*$"),
    ("R5a",
     r"required thirteen minor changes, all incorporated:",
     r"required thirteen minor changes; twelve are incorporated:"),
    ("R5b",
     r"an annotation of an underflowing part of a script that is not used here; and the upgrade of "
     r"the failure of item~(ii) of Section~\ref{sec:itemii} from numerical evidence to a proved "
     r"statement, by exact scaling (Proposition~\ref{prop:iifalse}).",
     r"and the upgrade of the failure of item~(ii) of Section~\ref{sec:itemii} from numerical "
     r"evidence to a proved statement, by exact scaling (Proposition~\ref{prop:iifalse}). The "
     r"thirteenth asks for an annotation of an underflowing part of a script of the third write-up, "
     r"which is not used here and does not accompany this paper."),
]


def md5(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def check_pairs(src):
    ok = True
    for fid, old, _ in FIXES:
        n = src.count(old)
        print(f"  {fid:4s} Old occurs {n} time(s) in main.tex")
        ok &= n == 1
    patched = src
    for fid, old, new in FIXES:
        n = patched.count(old)
        if n != 1:
            print(f"  {fid}: Old occurs {n} times after the earlier fixes")
            ok = False
            continue
        patched = patched.replace(old, new)
    for fid, _, new in FIXES:
        if patched.count(new) < 1:
            print(f"  {fid}: New not present after patching")
            ok = False
    return ok, patched


def check_roundings():
    ok = True
    r1 = 1 / math.sqrt(2)
    # v_* = kappa*gamma^{-1/2} - sqrt2 = (1+r1)/2 * u - sqrt2 with u = gamma^{1/2}, so
    # 0.248 v_* - 0.2929 = A u - B and d/du log(gamma^2 e^{-(A u - B)^2/0.992}) = 4/u - C (A u - B).
    A = 0.248 * (1 + r1) / 2
    B = 0.248 * math.sqrt(2) + 0.2929
    C = 2 * A / 0.992
    print(f"  exact coefficients: C = {C:.6f}, A = {A:.6f}, B = {B:.6f}")
    u = 10.0
    true_d = 4 / u - C * (A * u - B)
    old_d = 4 / u - 0.4268 * (0.2117 * u - 0.6436)
    new_d = 4 / u - 0.4267 * (0.2116 * u - 0.6437)
    print(f"  u=10: derivative {true_d:.6f}; printed bound {old_d:.6f}; corrected bound {new_d:.6f}")
    old_fails = true_d > old_d
    new_safe = 0.4267 <= C and 0.2116 <= A and 0.6437 >= B and 0.2116 * u - 0.6437 > 0
    print(f"  printed 'at most' fails at u=10: {old_fails}; corrected coefficients are safe "
          f"for u >= 10: {new_safe}; corrected bound negative at u=10: {new_d < 0}")
    ok &= old_fails and new_safe and new_d < 0
    # Monotonicity of the second factor: the printed 0.4268 in d/dgamma log(gamma^2 v_*) is an upper bound.
    print(f"  d/dgamma v_* = {(1 + r1) / 4:.6f} gamma^(-1/2) (printed 0.4268: safe {0.4268 >= (1 + r1) / 4}); "
          f"1/4 - {(1 + r1) / 4:.6f}/10 = {0.25 - (1 + r1) / 40:.6f} >= 0.207")
    ok &= 0.4268 >= (1 + r1) / 4 and 0.25 - (1 + r1) / 40 >= 0.207
    with open(RATIO_OUT) as f:
        m = re.search(r"max ratio \(value/bound\) over all cases:\s*([0-9.]+)", f.read())
    ratio = float(m.group(1))
    print(f"  stored max ratio in code/radial_bound/check_Fprime_out.txt: {ratio} "
          f"(> 0.217: {ratio - 5e-6 > 0.217}; <= 0.2171: {ratio + 5e-6 <= 0.2171})")
    ok &= ratio - 5e-6 > 0.217 and ratio + 5e-6 <= 0.2171
    return ok


def build(src, d):
    if os.path.isdir(d):
        shutil.rmtree(d)
    os.makedirs(d)
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(src)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=d, capture_output=True, text=True)
        if r.returncode != 0:
            print(f"  pdflatex pass {i + 1} failed")
            return False
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^!", log, re.M))
    warnings = [l for l in log.splitlines() if re.search(r"warning", l, re.I)
                and not l.startswith("Package: infwarerr")]
    undefined = len(re.findall(r"undefined", log, re.I))
    boxes = len(re.findall(r"^(Overfull|Underfull)", log, re.M))
    subprocess.run(["pdftotext", "main.pdf", "main.txt"], cwd=d, check=True)
    qq = open(os.path.join(d, "main.txt")).read().count("??")
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=d, capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s*(\d+)", info).group(1))
    author = re.search(r"Author:\s*(.*)", info).group(1).strip()
    print(f"  {d}: errors {errors}, warnings {len(warnings)}, 'undefined' {undefined}, "
          f"bad boxes {boxes}, '??' {qq}, pages {pages}, PDF author '{author}'")
    for l in warnings:
        print("    " + l)
    return errors == 0 and not warnings and undefined == 0 and boxes == 0 and qq == 0


def main():
    src = open(TEX).read()
    h = md5(TEX)
    print(f"main.tex md5 {h} (expected {EXPECTED_MD5}): {h == EXPECTED_MD5}")
    print("Old/New pairs:")
    ok_pairs, patched = check_pairs(src)
    print("Printed roundings:")
    ok_round = check_roundings()
    print("Builds (four pdflatex passes each):")
    ok_orig = build(src, "/tmp/audit1v3_build_orig")
    ok_patched = build(patched, "/tmp/audit1v3_build_patched")
    ok = h == EXPECTED_MD5 and ok_pairs and ok_round and ok_orig and ok_patched
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
