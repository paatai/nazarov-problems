#!/usr/bin/env python3
"""Apply the replacements of AUDIT_paper_2.md to a copy of main.tex and write fixes.diff.
Usage: make_fixes.py ../main.tex /tmp/outdir
Every old text must occur exactly once."""
import sys, os, subprocess, shutil

R = []

# 1. credit for Lemma 5.1
R.append(('M1', r"""The next lemma contains Ptolemy's inequality for quasi-metrics \cite[Lemma~2.2]{FNV}.""",
r"""The next lemma says that $h$ is itself a modifier of $G$ on $E_h$. For $h=G(\cdot,y)$ this is due to Hansen and Netuka \cite[Proposition~8.1 and Corollary~8.2]{HN}; see also the end of \cite[Section~3]{FNV} and \cite[Lemma~3.4]{FV17}. The proof uses Ptolemy's inequality for quasi-metrics \cite[Lemma~2.2]{FNV}, which we prove again."""))
R.append(('M1 bib', r"""\bibitem{Hei}
""", r"""\bibitem{HN}
W.~Hansen and I.~Netuka, \emph{On the Picard principle for $\Delta+\mu$}, Math. Z. \textbf{270} (2012), no.~3--4, 783--807.

\bibitem{Hei}
"""))

# 2. publication data of FV20
R.append(('M2', r"""\emph{Positive solutions and harmonic measure for Schr\"odinger operators in uniform domains}, arXiv:2011.04083 (2020).""",
r"""\emph{Positive solutions and harmonic measure for Schr\"odinger operators in uniform domains}, Pure Appl. Funct. Anal. \textbf{7} (2022), no.~3, 993--1024; arXiv:2011.04083."""))

# 3. credit for quasi-metric kernels
R.append(('M3', r"""The upper bound in \eqref{eq:FNV}, and hence (1.10), is due to Frazier, Nazarov and Verbitsky. They prove it""",
r"""Quasi-metric kernels were studied before by Kalton and Verbitsky \cite{KV}. The upper bound in \eqref{eq:FNV}, and hence (1.10), is due to Frazier, Nazarov and Verbitsky. They prove it"""))
R.append(('M3 bib', r"""\bibitem{Ke}
""", r"""\bibitem{KV}
N.~J.~Kalton and I.~E.~Verbitsky, \emph{Nonlinear equations and weighted norm inequalities}, Trans. Amer. Math. Soc. \textbf{351} (1999), no.~9, 3441--3497.

\bibitem{Ke}
"""))

# 4. hypotheses in Remark 3.3
R.append(('M4', r"""For a quasi-metrically modifiable Borel kernel $\mathcal K$ on a Lusin space, the kernel""",
r"""Let $\mathcal K$ be a symmetric, quasi-metrically modifiable Borel kernel with values in $(0,\infty]$ and $\omega$ a $\sigma$-finite measure on a Lusin space. Then the kernel"""))

# 5. double use of r in Section 6
R.append(('M5', r"""$\mathsf Bg(u)=\sum_vr(u,v)(g(u)-g(v))+\Lambda\one_{\{u=y\}}g(u)$, where $r(u,v)$ are the rates.""",
r"""$\mathsf Bg(u)=\sum_va(u,v)(g(u)-g(v))+\Lambda\one_{\{u=y\}}g(u)$, where $a(u,v)$ are the rates."""))

# 6. later work on the stable case
R.append(('M6', r"""Frazier and Verbitsky \cite{FV17,FV20}.""", r"""Frazier and Verbitsky \cite{FV17,FV20,FV21}, the last one for $0<\alpha<2$; see also the survey \cite{F24}."""))
R.append(('M6 bib', r"""\bibitem{Fr}
""", r"""\bibitem{FV21}
M.~W.~Frazier and I.~E.~Verbitsky, \emph{Existence of the gauge for fractional Laplacian Schr\"odinger operators}, J. Geom. Anal. \textbf{31} (2021), no.~9, 9016--9044; arXiv:1802.07173.

\bibitem{Fr}
"""))

R.append(('M6 bib survey', r"""\bibitem{FNV}
""", r"""\bibitem{F24}
M.~W.~Frazier, \emph{Positive solutions and estimates for the Poisson and Martin kernels for the time-independent Schr\"odinger equation}, La Matematica \textbf{3} (2024), no.~4, 1565--1587.

\bibitem{FNV}
"""))

# 7. abstract: "symmetric" followed by "needs neither symmetry"
R.append(('M7', r"""It needs neither symmetry nor a lower bound for the potential kernel, and it gives""",
r"""Its general form needs neither symmetry nor a lower bound for the potential kernel, and it gives"""))


def main(src, out):
    os.makedirs(out + '/a', exist_ok=True)
    os.makedirs(out + '/b', exist_ok=True)
    s = open(src, encoding='utf-8').read()
    shutil.copy(src, out + '/a/main.tex')
    for name, old, new in R:
        n = s.count(old)
        if n != 1:
            print('PROBLEM', name, 'occurs', n, 'times')
            sys.exit(1)
        s = s.replace(old, new)
    open(out + '/b/main.tex', 'w', encoding='utf-8').write(s)
    d = subprocess.run(['diff', '-u', 'a/main.tex', 'b/main.tex'], cwd=out, capture_output=True, text=True).stdout
    here = os.path.dirname(os.path.abspath(__file__))
    open(here + '/fixes.diff', 'w', encoding='utf-8').write(d)
    print('replacements:', len(R), ' diff lines:', d.count('\n'))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
