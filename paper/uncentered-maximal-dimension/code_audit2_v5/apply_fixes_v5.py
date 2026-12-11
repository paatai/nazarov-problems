#!/usr/bin/env python3
"""Paper audit 2, version 5: check and apply the proposed replacements to a copy of main.tex.

Usage: python3 apply_fixes_v5.py OUTDIR
Writes OUTDIR/required/main.tex (fixes R1-R4) and OUTDIR/all/main.tex (R1-R4 and O1-O6), after checking
that every old string occurs exactly once in the audited main.tex and that its line number is as stated.
The audited main.tex is never modified.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "main.tex")
AUDITED_MD5 = "16b788f4cf3856ce2dfe29ea3a601f54"

REQUIRED = [
    ("R1", 1201,
     r"and between $0.497$ and $0.519$ for $\lambda=0.99$, against the bounds $\frac12$ of "
     r"Proposition~\ref{prop:cubeout} and $1+2\lambda$ of Corollary~\ref{cor:out}(a).",
     r"and between $0.497$ and $0.519$ for $\lambda=0.99$, against the bounds $\frac12$ of "
     r"Proposition~\ref{prop:cubeout} and $1+2\lambda$ of Corollary~\ref{cor:out}(a), within the Monte Carlo "
     r"error (at $\lambda=0.99$ the standard error of the ratio is about $0.016$)."),
    ("R2", 1194,
     r"and its strengthening to a single lower level fails (Proposition~\ref{prop:tla}), so a proof must use "
     r"all levels below $t$.",
     r"and its strengthening to a single lower level fails (Proposition~\ref{prop:tla})."),
    ("R3", 1138,
     r"whether it is positive for larger $p$ is the open part of question (a) for cubes and fixed $\lambda<1$.",
     r"whether it is positive for larger $p$ is open; this is the analogue of question (a) for cubes and fixed "
     r"$\lambda<1$."),
    ("R4", 1071,
     r"$\omega X<\omega+\omega\eta\le\omega+\frac\eps2$",
     r"$\omega X\le\omega+\omega\eta\le\omega+\frac\eps2$"),
]

OPTIONAL = [
    ("O1", 256,
     r"found no fatal or serious error, and rated all results valid. It checked the statement and the proof of",
     r"found no fatal or serious error, and rated all results valid, Lemma~\ref{lem:oned} with a fix to its "
     r"equality example. It checked the statement and the proof of"),
    ("O2", 256,
     r"the five statements it was given, version~4 of this paper,",
     r"the five statements it was given, its role instructions, version~4 of this paper,"),
    ("O3", 191,
     r"The bound is explicit for $m\ge n_0(p,\lambda)$;",
     r"The bound is explicit for $m\ge n_0(p,\lambda)$ (Theorem~\ref{thm:ballslambda});"),
    ("O4", 184,
     r"Let $\omega_K(\lambda)$ be the supremum of $\Out_\lambda(U)/|U|$ over all such $U$",
     r"Let $\omega_K(\lambda)$ be the supremum of $\Out_\lambda(U)/|U|$ over all such non-empty $U$"),
    ("O5", 1138,
     r"the proof of \eqref{eq:onelevel} applies,",
     r"the proof of \eqref{eq:onelevel} applies (the null set $\partial Q$, where $f=1>M_\lambda f$, does not "
     r"matter),"),
    ("O6", 1112,
     r"Both points are routine to repair, the blind reconstruction supplied a repair of the second,",
     r"Both points are routine to repair; the blind reconstruction found the first independently and supplied a "
     r"repair of the second,"),
]


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def check(text, fixes):
    ok = True
    for name, line, old, new in fixes:
        n = text.count(old)
        found = line_of(text, text.find(old)) if n else None
        status = "ok" if (n == 1 and found == line) else "FAIL"
        ok &= status == "ok"
        print(f"{name}: occurrences={n} line={found} (stated {line}) {status}")
    return ok


def apply(text, fixes):
    for _, _, old, new in fixes:
        assert text.count(old) == 1
        text = text.replace(old, new)
    return text


def main():
    out = sys.argv[1]
    raw = open(SRC, "rb").read()
    md5 = hashlib.md5(raw).hexdigest()
    print("audited main.tex md5", md5, "(expected", AUDITED_MD5 + ")")
    if md5 != AUDITED_MD5:
        sys.exit("main.tex is not the audited version")
    text = raw.decode("utf-8")
    if not (check(text, REQUIRED) & check(text, OPTIONAL)):
        sys.exit("an old string is not unique or not on the stated line")
    for sub, fixes in (("required", REQUIRED), ("all", REQUIRED + OPTIONAL)):
        d = os.path.join(out, sub)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as fh:
            fh.write(apply(text, fixes))
        print("wrote", os.path.join(d, "main.tex"))


if __name__ == "__main__":
    main()
