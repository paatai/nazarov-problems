"""Check that each required fix's old text occurs exactly once in main.tex,
and that applying all fixes leaves each new text present exactly once.

Usage: python3 check_fixes.py [OUT.tex]   (OUT.tex: write main.tex with the fixes applied)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")

FIXES = [
    ("F1, Sec. 1.3, paragraph after Corollary 1.14",
     r"For $D_1,D_2\le n$, Corollary~\ref{cor:poly}(c), with $k_0=2$ and $C_0=1$, gives the positive answer for these sets with probability tending to one, and without Bourgain's theorem.",
     r"For $|D_1|,|D_2|\le n$, Corollary~\ref{cor:poly}(c), with $C_0=1$ and with $k_0=2$ for boxes and $k_0=2k$ for unions of cells, gives the positive answer for these sets with probability tending to one, and without Bourgain's theorem."),
    ("F2, abstract",
     r"and a union bound extends the result, with other exponents, to families of polynomial size, such as Boolean combinations of boundedly many sets $\{x:Dx\in I\}$ with arcs $I$ and $D\le n^C$.",
     r"and a union bound extends the result, with other exponents, to families of polynomial size and, through an approximation by such families, to Boolean combinations of boundedly many sets $\{x:Dx\in I\}$ with arcs $I$ and $D\le n^C$."),
    ("F3, Sec. 12",
     r"and so do, with other exponents, all sets of a family of polynomial size at once (Theorem~\ref{thm:fixed} and Corollary~\ref{cor:poly});",
     r"and so do, with other exponents, all sets of measure at least $n^{-\theta}$, for a small $\theta>0$, in a family of polynomial size at once (Theorem~\ref{thm:fixed} and Corollary~\ref{cor:poly}; by Remark~\ref{rem:range} the restriction on the measure cannot be dropped);"),
    ("F4a, l. 250", r"Let $\cS_K(k)$ be the family of the sets $E_{D,B}$",
     r"Let $\mathcal G_K(k)$ be the family of the sets $E_{D,B}$"),
    ("F4b, l. 250", r"Up to null sets, $\cS_1(2k)$ contains the periodizations",
     r"Up to null sets, $\mathcal G_1(2k)$ contains the periodizations"),
    ("F4c, l. 259", r"and every $E\in\cS_K(k)$ with $\mu(E)\ge m$, we have",
     r"and every $E\in\mathcal G_K(k)$ with $\mu(E)\ge m$, we have"),
    ("F4d, l. 260", r"for every $E\in\cS_K(k)$ with $\mu(E)\ge m$.",
     r"for every $E\in\mathcal G_K(k)$ with $\mu(E)\ge m$."),
    ("F4e, l. 267", r"holds for the family $\cS_K(k)$:",
     r"holds for the family $\mathcal G_K(k)$:"),
    ("F4f, l. 267", r"for all $E\in\cS_K(k)$ with $\mu(E)>0$.",
     r"for all $E\in\mathcal G_K(k)$ with $\mu(E)>0$."),
    ("F4g, l. 838", r"let $E=E_{D,B}\in\cS_K(k)$ with",
     r"let $E=E_{D,B}\in\mathcal G_K(k)$ with"),
    ("F4h, l. 914", r"for the Bohr-type sets of $\cS_K(k)$ with",
     r"for the Bohr-type sets of $\mathcal G_K(k)$ with"),
    ("F4i, l. 1002", r"they also cover the sets of $\cS_K(k)$ with",
     r"they also cover the sets of $\mathcal G_K(k)$ with"),
]

OPTIONAL = [
    ("O1, Lemma 9.2 statement",
     r"such that $|h_{uv}|\le\tau$ and $\sum_{v\in[n]}|h_{uv}|^2\le\beta^2$ for all $u,v\in[n]$, and $\|H\|\le\bar h$.",
     r"such that $|h_{uv}|\le\tau$ for all $u,v\in[n]$, $\sum_{v\in[n]}|h_{uv}|^2\le\beta^2$ for all $u\in[n]$, and $\|H\|\le\bar h$."),
    ("O2, proof of Lemma 9.2",
     r"and the matrix Bernstein inequality, with $d_1+d_2=n$, gives",
     r"and the matrix Bernstein inequality, applied to the $Z_u$ regarded as $I\times J$ matrices, so that $d_1+d_2=n$, gives"),
    ("O3, remark after Lemma 9.2",
     r"compare \cite[Theorem~1.1]{Tr1}, which bounds the expected norm and is proved with the decoupling inequality \cite[Proposition~2.1]{Tr1}, a refinement of \cite[Proposition~1.9]{BT}. We need an explicit tail bound, and \eqref{eq:decoupling} is a tail form of this decoupling.",
     r"compare \cite[Theorem~1.1]{Tr1}, which bounds the moments $(\EE\|H_U\|^p)^{1/p}$, $p\ge2$, up to an unspecified absolute constant, and is proved with the decoupling inequality \cite[Proposition~2.1]{Tr1}, which \cite{Tr1} describes as a refinement of \cite[Proposition~1.9]{BT}. We need a tail bound with explicit constants, and \eqref{eq:decoupling} is a tail form of this decoupling."),
    ("O5, Remark 9.6",
     r"and to every family that contains the arcs with endpoints in $n^{-C}\Z$, $C\ge1+\eps'$.",
     r"and to every family that contains the arcs with endpoints in $n^{-C}\Z$, $C\ge1-p+\eps'$."),
    ("O6, proof of Theorem 1.13(b)",
     r"(b) Fix $q\in(2,2/p)$, $r=q/(q-2)$ and $\eta\in(0,1)$, let",
     r"(b) Fix $\eta\in(0,1)$, let"),
]

src = open(TEX, encoding="utf-8").read()
for name, old, new in OPTIONAL:
    print(f"{name}: old occurs {src.count(old)} time(s)")
out = src
for name, old, new in FIXES:
    print(f"{name}: old occurs {src.count(old)} time(s); new occurs {src.count(new)} time(s) before")
    out = out.replace(old, new)
for name, old, new in FIXES:
    print(f"{name}: after applying, old {out.count(old)}, new {out.count(new)}")
print(f"after applying: occurrences of \\cS_K( : {out.count(chr(92) + 'cS_K(')}, "
      f"of \\cS_1(2k): {out.count(chr(92) + 'cS_1(2k)')}, of \\mathcal G: {out.count(chr(92) + 'mathcal G')}")
if len(sys.argv) > 1:
    with open(sys.argv[1], "w", encoding="utf-8") as fh:
        fh.write(out)
    print(f"wrote {sys.argv[1]}")
