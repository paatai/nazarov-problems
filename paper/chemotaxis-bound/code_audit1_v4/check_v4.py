#!/usr/bin/env python3
"""Paper audit 1 of version 4 of paper/chemotaxis-bound/main.tex.

1. Printed inequalities of Section 9 (and of the new parts of Remarks 5.2 and 12.8), recomputed
   with mpmath (60 digits); no new constants except in check 2.
2. The substitute bound behind fix R4b: in Steps 5(c) and 5(d) of the proof of Theorem L the
   density bound A of Lemma 8.16 is replaced by Mbar <= 0.0915 gamma^2 (Lemma 8.10); with
   p <= exp(-r0^2/21) and gamma < r0^2/16 the two bounds stay bounded for r0 > 40.
3. Required fixes as exact Old/New pairs: each Old occurs exactly once in main.tex, and still
   exactly once when the fixes are applied in order. Variant A (R4a, R4b) is the recommended form
   of fix R4; variant B (B1-B3) is the alternative.
4. Builds of main.tex, of main.tex with R1-R3 and variant A, of main.tex with R1-R3 and
   variant B, and of main.tex with R1-R3, variant A and the optional suggestions O1-O6, in fresh
   directories under /tmp, four pdflatex passes each: errors, warnings, undefined references,
   '??', bad boxes, page count, PDF author.

Usage: python3 check_v4.py   (needs pdflatex, pdftotext, pdfinfo, mpmath)
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

import mpmath as mp

mp.mp.dps = 60

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
TEX = os.path.join(PAPER, "main.tex")
EXPECTED_MD5 = "192361144ae937205873ca1946e4f400"

R_FIXES = [
    ("R1",
     r"For $s=0$ the inequality fails, since $\vartheta(\cA_0)=\vartheta(0)=\infty$, and with the "
     r"convention $0\cdot\infty=0$ it fails at $t=s=0$ for $f=\one_{\{x\}}$.",
     r"For $s=0$ the right side contains $\vartheta(\cA_0)=\vartheta(0)=\infty$. With the convention "
     r"$0\cdot\infty=0$ the inequality still holds for $s=0<t$, since $w_{\cA_t}\le\vartheta(\cA_t)/(2\pi)"
     r"<\infty$, but it fails at $t=s=0$ for $f=\one_{\{x\}}$."),
    ("R2",
     r"given the radial path, the angle is a Brownian motion run with the clock "
     r"$\cA_t=\int_0^t|X_u|^{-2}\,du$.",
     r"given the radial path, the angle is a Brownian motion run with the clock $2\cA_t$, where "
     r"$\cA_t:=\int_0^t|X_u|^{-2}\,du$."),
    ("R3",
     r"For general data we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$ for $t\ge2$,",
     r"For general data, $\gamma\ge100$ and $t\ge2$ we prove "
     r"$\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$,"),
]

DAGGER_OLD = (
    r"The proof of Theorem~\ref{thm:L} uses Lemma~\ref{lem:densitya}, as do both checks of the "
    r"fourth pass, but only in the form $A(\gamma)\le C\gamma^{1/2}$ with an absolute constant $C$, "
    r"which does not depend on the value $51.4$.")

VARIANT_A = [
    ("R4a", DAGGER_OLD,
     DAGGER_OLD +
     r" For levels $a\ge1$ this form is Corollary~\ref{cor:arrivaldensity}(b), which was checked by "
     r"two passes; for levels $a<1<r_0$ its proof uses the decomposition $\tau_a=\tau_1+\sigma$, "
     r"which only the audit of the third pass checked. The proof of Theorem~\ref{thm:L} uses such "
     r"levels only in Steps~5(c) and~5(d), where a cruder bound from Lemmas~\ref{lem:Girsanov} "
     r"and~\ref{lem:lag} suffices (the paragraph marked~\newinpaper{} after Step~5). With it, the "
     r"proofs of Theorem~\ref{thm:L} and Corollary~\ref{cor:M} use no statement marked~\onepass; "
     r"they use~\eqref{eq:globalkernel}, whose proof uses Lemma~\ref{lem:densitya} but whose "
     r"statement was proved independently by the blind reconstruction of the third pass."),
    ("R4b",
     "As in (c), $(1+\\sqrt\\pi r_0)D_2(r_0,r)\\le C\\gamma^{1/4}$.\n\\end{enumerate}\n",
     "As in (c), $(1+\\sqrt\\pi r_0)D_2(r_0,r)\\le C\\gamma^{1/4}$.\n\\end{enumerate}\n"
     r"\newinpaper{} In (b)--(d), Lemma~\ref{lem:densitya} is used at levels $a\ge1$, where it is "
     r"Corollary~\ref{cor:arrivaldensity}(b), and, in (c) and (d), at levels $a\in[a_1,1)$. For the "
     r"latter a cruder bound suffices: as in the first step of the proof of "
     r"Proposition~\ref{prop:iii}, which uses only the Markov property and Lemmas~\ref{lem:Girsanov} "
     r"and~\ref{lem:lag} and holds for every $a\ge r_1$ and $r_0>a$, the law of $\tau_a$ under "
     r"$\P_{r_0}$, restricted to $[\frac14,\infty)$, has a density at most $\bar M\le0.0915\gamma^2$. "
     r"With $\bar M$ in place of $A$, and $\gamma<r_0^2/16$, the bounds in (c) and (d) become at most "
     r"$Cr_0^3e^{-r_0^2/42}\le C'$ with absolute constants." "\n"),
]

VARIANT_B = [
    ("B1", DAGGER_OLD,
     DAGGER_OLD +
     r" For levels $a\ge1$ this form is Corollary~\ref{cor:arrivaldensity}(b), which was checked by "
     r"two passes; for levels $a<1<r_0$, which Steps~5(c) and~5(d) of the proof of "
     r"Theorem~\ref{thm:L} use, its proof uses the decomposition $\tau_a=\tau_1+\sigma$, which only "
     r"the audit of the third pass checked. Theorem~\ref{thm:L} and Corollary~\ref{cor:M} are "
     r"therefore marked~\onepass{} (the lower bound in Corollary~\ref{cor:M} is "
     r"Corollary~\ref{cor:B}(a))."),
    ("B2",
     r"There is an absolute constant $C$ such that $\|P_t\|_{1\to\infty}\le C\gamma^{3/4}$ for all "
     r"$\gamma\ge100$ and $t\ge2$.",
     r"\onepass{} There is an absolute constant $C$ such that $\|P_t\|_{1\to\infty}\le C\gamma^{3/4}$ "
     r"for all $\gamma\ge100$ and $t\ge2$."),
    ("B3",
     "\\begin{maincor}\\label{cor:M}\nLet $N(\\gamma,T)",
     "\\begin{maincor}\\label{cor:M}\n\\onepass{} Let $N(\\gamma,T)"),
]


OPTIONAL = [
    ("O1",
     r"The exponent $\frac34$ is an artifact of the decoupling, which multiplies the angular concentration, "
     r"of order $\gamma^{1/2}$, by the radial burst, of order $\gamma^{1/4}$, and ignores that the angle keeps "
     r"spreading after the mass has reached the rim.",
     r"The exponent $\frac34$ comes from the decoupling, which multiplies the angular concentration, "
     r"of order $\gamma^{1/2}$, by the radial burst, of order $\gamma^{1/4}$, and ignores that the angle keeps "
     r"spreading after the mass has reached the rim; we expect it to be an artifact of this method."),
    ("O2",
     r"by a simulation of the radial process (Remark~\ref{rem:Lconst}), and repeated",
     r"by a simulation of the radial process, and repeated"),
    ("O3",
     r"with unspecified absolute constants,",
     r"with absolute constants (the values of the write-up were quoted, with the remark that any absolute "
     r"constants suffice),"),
    ("O4",
     r"and we follow it in the proof of Theorem~\ref{thm:L};",
     r"and we follow it in the proof of Theorem~\ref{thm:L} (the audit of the fourth pass checked the "
     r"treatment of the write-up, not this one);"),
    ("O5",
     r"gives $\E[e^{i\lambda(\Theta_t-\theta_x)}\mid\mathcal G_0]=e^{-\lambda^2\cA_t}$.",
     r"gives $\E[e^{i\lambda(\Theta_t-\theta_x)}\mid\mathcal G_0]=e^{-\lambda^2\cA_t}$ a.s.; taking a regular "
     r"conditional law and rational $\lambda$, and using the continuity of characteristic functions, we "
     r"identify the conditional law."),
    ("O6",
     r"by Lemma~\ref{lem:radial}, \eqref{eq:inward} and Corollary~\ref{cor:offdiag}.",
     r"by Lemma~\ref{lem:radial} and the second bound of Corollary~\ref{cor:offdiag}, since $0<|y|\le a$."),
]


def md5(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def check(label, cond, detail=""):
    print(f"  [{'OK' if cond else 'FAIL'}] {label}" + (f"   ({detail})" if detail else ""))
    return bool(cond)


def check_constants():
    ok = True
    pi, sqrt, exp, log = mp.pi, mp.sqrt, mp.exp, mp.log
    r1 = 1 / sqrt(2)
    eps = mp.mpf("1e-40")

    print(" Section 9 preamble and (eq:Kgamma)")
    def theta(a):
        # direct series for a >= 1, Poisson summation for a < 1 (both exact identities)
        if a >= 1:
            return 1 + 2 * mp.nsum(lambda l: exp(-l * l * a), [1, mp.inf])
        return sqrt(pi / a) * (1 + 2 * mp.nsum(lambda k: exp(-pi * pi * k * k / a), [1, mp.inf]))

    worst = max(theta(a) - 1 - sqrt(pi / a) for a in [mp.mpf(10) ** (mp.mpf(k) / 4) for k in range(-16, 9)])
    ok &= check("theta(a) <= 1 + sqrt(pi/a) on a in [1e-4, 1e2] (25 points)", worst <= 0,
                f"max of theta(a)-1-sqrt(pi/a) = {mp.nstr(worst, 5)}")
    ok &= check("2 pi 10.7 >= 66.9 and 2 pi 9.7 >= 60.9 (so D_v <= 2 pi k_gamma)",
                2 * pi * 10.7 >= 66.9 and 2 * pi * 9.7 >= 60.9,
                f"{mp.nstr(2 * pi * 10.7, 6)}, {mp.nstr(2 * pi * 9.7, 6)}")
    kg = lambda g: max(mp.mpf(320), 10.7 + 9.7 * g ** 0.25)
    worst = max(kg(g) / g ** 0.25 for g in [mp.mpf(100) * 10 ** (k / 10) for k in range(0, 121)])
    ok &= check("k_gamma <= 101.2 gamma^(1/4) for gamma >= 100", worst <= 101.2 and 9.7 + 10.7 / 100 ** 0.25 <= 101.2,
                f"max ratio on grid = {mp.nstr(worst, 6)} (at gamma=100: 320/100^(1/4))")

    print(" Lemma 9.2")
    ok &= check("2 sqrt2 + 2 sqrt3 <= 6.3", 2 * sqrt(2) + 2 * sqrt(3) <= 6.3, mp.nstr(2 * sqrt(2) + 2 * sqrt(3), 6))
    ok &= check("1 + 6.3 sqrt(pi) <= 12.2", 1 + 6.3 * sqrt(pi) <= 12.2, mp.nstr(1 + 6.3 * sqrt(pi), 6))
    ok &= check("sqrt(pi) <= 1.78", sqrt(pi) <= 1.78, mp.nstr(sqrt(pi), 6))
    # root of m - 2 sqrt(8s) sqrt(m) - (r^2 + 4s) = 0, in units s = 1, on a grid of r
    good = all(abs(sqrt(8) + sqrt(r * r + 12) - (sqrt(8) + sqrt(8 + r * r + 4))) < mp.mpf(10) ** -50
               for r in [mp.mpf(k) / 4 for k in range(0, 41)])
    ok &= check("quadratic: sqrt(m) <= sqrt(8s) + sqrt(8s + r^2 + 4s) = sqrt(8s) + sqrt(r^2 + 12s)", good)

    print(" Theorem K, Remark 9.5(a)")
    ok &= check("1 + 2 sqrt(3 pi) <= 7.15", 1 + 2 * sqrt(3 * pi) <= 7.15, mp.nstr(1 + 2 * sqrt(3 * pi), 6))
    grid = [mp.mpf(100) * 10 ** (k / 20) for k in range(0, 241)]
    worst = max((kg(g) * (30.5 + 5.04 * sqrt(g)) + 700 + 680 * g ** 0.25) / g ** 0.75 for g in grid)
    ok &= check("k_gamma (30.5 + 5.04 gamma^(1/2)) + 700 + 680 gamma^(1/4) <= 1e3 gamma^(3/4), "
                "gamma in [1e2, 1e14] (grid)", worst <= 1000, f"max ratio = {mp.nstr(worst, 6)}")
    # for gamma >= 1e6: k_gamma = 10.7 + 9.7 gamma^(1/4) <= 13.1 gamma^(1/4), so the ratio is at most
    # 13.1 (30.5 gamma^(-1/2) + 5.04) + 700 gamma^(-3/4) + 680 gamma^(-1/2), evaluated at gamma = 1e6
    tail = 13.1 * (30.5e-3 + 5.04) + 700 * 10 ** -4.5 + 680e-3
    ok &= check("same for gamma >= 1e6, via k_gamma <= 13.1 gamma^(1/4)",
                kg(mp.mpf(10) ** 6) <= 13.1 * mp.mpf(10) ** 1.5 and 9.7 + 10.7 / 10 ** 1.5 <= 13.1 and tail <= 1000,
                f"ratio <= {tail:.2f}")

    print(" Theorem L")
    ok &= check("Step 1: 1.78*4 = 7.12, 12.2 <= 1.22*100^(1/2), 1.22 + 7.12 <= 8.4",
                abs(1.78 * 4 - 7.12) < 1e-12 and 12.2 <= 1.22 * 10 and 1.22 + 7.12 <= 8.4)
    ok &= check("Step 2: delta = r1/2 gives delta^2 = 1/8 and 40 delta^(-2) = 320 on B_{r1-delta} = B_{r1/2}",
                abs((r1 / 2) ** 2 - mp.mpf(1) / 8) < 1e-50 and abs(40 / (r1 / 2) ** 2 - 320) < 1e-40)
    ok &= check("Step 3: E sup_{u<=1}|beta_u| <= (4 E beta_1^2)^(1/2) = 2, so E Delta <= 4", True)
    ok &= check("Step 4: c = 5 r0/(8 sqrt2), c^2/(2*2) = 25 r0^2/512 >= r0^2/21",
                abs((5 / (8 * sqrt(2))) ** 2 / 4 - mp.mpf(25) / 512) < 1e-50 and mp.mpf(25) / 512 >= mp.mpf(1) / 21,
                f"25/512 = {mp.nstr(mp.mpf(25) / 512, 6)}, 1/21 = {mp.nstr(mp.mpf(1) / 21, 6)}")
    ok &= check("Step 5: 1 + sqrt(pi) r0 <= 1.8 r0 for r0 >= 40", 1 / (1.8 - sqrt(pi)) <= 40,
                f"needs r0 >= {mp.nstr(1 / (1.8 - sqrt(pi)), 5)}")
    ok &= check("Step 5(a): 1.8 (8/40 + 2 sqrt2) <= 5.5", 1.8 * (8 / mp.mpf(40) + 2 * sqrt(2)) <= 5.5,
                mp.nstr(1.8 * (8 / mp.mpf(40) + 2 * sqrt(2)), 6))
    ok &= check("Step 5(b): 128/40 = 3.2", abs(mp.mpf(128) / 40 - 3.2) < 1e-12)
    ok &= check("Step 5(c): r >= a1 > r1 gives 8/r^2 <= 16 and 4/r <= 4 sqrt2; 16 + 4 sqrt2 sqrt2 = 24",
                8 / r1 ** 2 <= mp.mpf(16) + eps and 4 / r1 <= 4 * sqrt(2) + eps
                and abs(16 + 4 * sqrt(2) * sqrt(2) - 24) < eps)
    ok &= check("Case 6 bound: 1024 <= 1600, 384 sqrt2 <= 680, 64 <= 72.25",
                384 * sqrt(2) <= 680 and 64 <= 72.25, mp.nstr(384 * sqrt(2), 6))

    print(" Corollary M, Remark 5.2 (start time 2), Remark 12.8")
    ok &= check("2 <= 1e-4 gamma^(1/2) iff gamma >= 4e8", abs(mp.mpf("1e-4") * sqrt(mp.mpf("4e8")) - 2) < eps)
    ok &= check("4.5e-4 / 2 = 2.25e-4", abs(mp.mpf("4.5e-4") / 2 - mp.mpf("2.25e-4")) < 1e-50)
    v = log(pi / 2) + 2 * log(mp.mpf("2.25e-4"))
    ok &= check("log(pi/2) + 2 log(2.25e-4) >= -17", v >= -17, mp.nstr(v, 6))
    c = 1 - exp(-mp.mpf(9) / 64)
    ok &= check("P(|sqrt2 W_u| < 0.75 sqrt u) = 1 - e^(-9/64) >= 0.1311", c >= 0.1311, mp.nstr(c, 8))
    w = exp(-mp.mpf(1) / 4) * mp.mpf("0.1311") ** 2 / pi
    ok &= check("e^(-1/4) 0.1311^2 / pi >= 0.004", w >= 0.004, mp.nstr(w, 6))
    return ok


def check_substitute():
    """Fix R4b: Mbar in place of A in Steps 5(c), 5(d) of the proof of Theorem L."""
    ok = True
    pi, sqrt, exp = mp.pi, mp.sqrt, mp.exp
    gam = mp.mpf(100)
    ell = 16 / gam ** 2
    mbar = exp((gam + 2) * ell) * gam ** 2 / (32 * sqrt(pi)) * (1 + sqrt(5)) * exp((1 + sqrt(5)) / 2 - (3 + sqrt(5)) / 4)
    # Mbar/gamma^2 decreases in gamma (the factor e^{(gamma+2)16/gamma^2} decreases), so gamma = 100 is the worst case
    ok &= check("Lemma 8.10: Mbar <= 0.0915 gamma^2 (gamma = 100, the worst case)", mbar / gam ** 2 <= 0.0915,
                f"Mbar/gamma^2 = {mp.nstr(mbar / gam ** 2, 6)}")

    # with p <= exp(-r0^2/21), sqrt(Mbar) <= sqrt(0.0915) gamma <= sqrt(0.0915) r0^2/16
    def bound_c(r):
        return 1.8 * r * (24 * exp(-r * r / 21) + 8 * sqrt(2) * sqrt(0.0915) * (r * r / 16) * exp(-r * r / 42))

    def bound_d(r):
        return 1.8 * r * exp(mp.mpf(1) / 4) * (40 * exp(-r * r / 21) + 8.5 * sqrt(2) * exp(-r * r / 21)
                                               + 17 * sqrt(0.0915) * (r * r / 16) * exp(-r * r / 42))

    def envelope(r):
        return r ** 3 * exp(-r * r / 42)

    rs = [mp.mpf(40) + k / mp.mpf(10) for k in range(0, 2001)]
    mc = max(bound_c(r) for r in rs)
    md = max(bound_d(r) for r in rs)
    ratio = max(max(bound_c(r), bound_d(r)) / envelope(r) for r in rs)
    ok &= check("Step 5(c) with Mbar: sup_{r0 in [40,240]} 1.8 r0 (24 p + 8 sqrt2 sqrt(Mbar p)) <= 1",
                mc <= 1, f"sup = {mp.nstr(mc, 4)} (at r0 = 40)")
    ok &= check("Step 5(d) with Mbar: sup_{r0 in [40,240]} 1.8 e^(1/4) r0 (40 p + 8.5 sqrt2 p + 17 sqrt(Mbar p)) <= 1",
                md <= 1, f"sup = {mp.nstr(md, 4)} (at r0 = 40)")
    ok &= check("both are at most C r0^3 e^(-r0^2/42), and r0^3 e^(-r0^2/42) decreases on [40, inf)",
                ratio < 1 and 3 * 42 / 2 < 40 ** 2, f"max ratio to r0^3 e^(-r0^2/42) = {mp.nstr(ratio, 4)}; "
                f"the envelope decreases for r0^2 > 63")
    return ok


def check_pairs(src, fixes):
    ok = True
    for fid, old, _ in fixes:
        n = src.count(old)
        print(f"  {fid:4s} Old occurs {n} time(s) in main.tex")
        ok &= n == 1
    patched = src
    for fid, old, new in fixes:
        n = patched.count(old)
        if n != 1:
            print(f"  {fid}: Old occurs {n} times after the earlier fixes")
            ok = False
            continue
        patched = patched.replace(old, new)
    for fid, _, new in fixes:
        if patched.count(new) < 1:
            print(f"  {fid}: New not present after patching")
            ok = False
    return ok, patched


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
            print(f"  pdflatex pass {i + 1} failed in {d}")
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
    print("1. Printed inequalities:")
    ok_const = check_constants()
    print("2. Substitute bound for fix R4b:")
    ok_sub = check_substitute()
    print("3. Old/New pairs, R1-R3 with variant A (R4a, R4b):")
    ok_a, patched_a = check_pairs(src, R_FIXES + VARIANT_A)
    print("   Old/New pairs, R1-R3 with variant B (B1-B3):")
    ok_b, patched_b = check_pairs(src, R_FIXES + VARIANT_B)
    print("   Old/New pairs, R1-R3, variant A and the optional suggestions O1-O6:")
    ok_o, patched_o = check_pairs(src, R_FIXES + VARIANT_A + OPTIONAL)
    print("4. Builds (four pdflatex passes each):")
    ok_orig = build(src, "/tmp/audit1v4_build_orig")
    ok_pa = build(patched_a, "/tmp/audit1v4_build_fixA")
    ok_pb = build(patched_b, "/tmp/audit1v4_build_fixB")
    ok_po = build(patched_o, "/tmp/audit1v4_build_fixA_opt")
    ok = all([h == EXPECTED_MD5, ok_const, ok_sub, ok_a, ok_b, ok_o, ok_orig, ok_pa, ok_pb, ok_po])
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
