# Curated by Paata Ivanisvili
# Dated notes for the older papers after the answer to N133 (beta* = 1).
# Usage: python3 apply_notes_papers.py REPO_ROOT [--write]     (without --write: only checks that every old text occurs exactly once)
# Base: commit 210d5686e. To be used only when the sheet N133 is published with the header "solved".
# No theorem, proof or number of a statement is changed.
import sys

R = []


def rep(paper, old, new):
    R.append(('paper/%s/main.tex' % paper, old, new))


BIB = r"""Curated by Paata Ivanisvili, \emph{The exponent in Nazarov's quantitative Zygmund theorem}, preprint, 2026.

"""

# ---------------------------------------------------------------- zygmund-exponent (version 1.4 -> 1.5)
Z = 'zygmund-exponent'
rep(Z, r"\date{Version 1.4, 22 December 2026}", r"\date{Version 1.5, 29 December 2026}")
rep(Z, r"""The optimal power $\beta^*$ is not known. This paper is a partial answer: it does not determine $\beta^*$.""",
    r"""The optimal power $\beta^*$ was not known when this paper was written; a later paper shows that $\beta^*=1$ (see the note in Section~1.1). This paper is a partial answer: it does not determine $\beta^*$.""")
rep(Z, r"""The question whether $\beta^*<2$ for general measurable sets remains open.""",
    r"""The question whether $\beta^*<2$ for general measurable sets was open when this paper was written. (Note added in version~1.5, 29 December 2026: $\beta^*=1$. By \cite{ZO} there is an absolute constant $C$ with $\log C(E,\Lambda)\le C\frac R{\mu(E)}\log^{20}\frac{2eR}{\mu(E)}$ for all $R\ge1$, $\Lambda\in\cZ_R$ and measurable $E$ with $\mu(E)>0$. The proof uses neither of the two lemmas. For the classes of sets and spectra studied here the bounds of this paper have explicit constants and fewer logarithms.)""")
rep(Z, r"""The main question remains open.
""",
    r"""The main question was open when this paper was written. (Note added in version~1.5, 29 December 2026: $\beta^*=1$ \cite{ZO}. This answers Problems~\ref{prob:main} and~\ref{prob:beta>1}. The statements (ML1) and (ML2), with the first power of the logarithm, are not decided by this.)
""")
rep(Z, r"""The bound $\beta^*\le2$ of Theorem~3.6 has not been improved for general measurable sets.""",
    r"""The bound $\beta^*\le2$ of Theorem~3.6 is not improved here for general measurable sets; see the note at the beginning of this section.""")
rep(Z, r"""\bibitem[Ko]{Ko}
""", r"""\bibitem[Iv4]{ZO}
""" + BIB + r"""\bibitem[Ko]{Ko}
""")

# ---------------------------------------------------------------- zygmund-dust-sets
D = 'zygmund-dust-sets'
rep(D, r"""The optimal power is not known. The number $\eps$ can be omitted""",
    r"""The optimal power was not known when this paper was written. (Note added on 29 December 2026: it is $1$. By \cite{ZO}, $\log C(E,\Lambda)\le C\frac R{|E|}\log^{20}\frac{2eR}{|E|}$ for all $E$ if $R\ge1$ and $R(\Lambda)\le R$. For the sets of Theorem~\ref{thm:main} the bound given there is sharper as long as $\sum_j\rho_j$ is not larger than a certain power of $\log\frac{2R}{|E|}$.) The number $\eps$ can be omitted""")
rep(D, r"""So the question is whether the power $2$ can be lowered.""",
    r"""So the question was whether the power $2$ can be lowered.""")
rep(D, r"""\bibitem[Ko]{Ko}
""", r"""\bibitem[Iv2]{ZO}
""" + BIB + r"""\bibitem[Ko]{Ko}
""")

# ---------------------------------------------------------------- log-integrability-spectra (version 1.2 -> 1.3)
L = 'log-integrability-spectra'
rep(L, r"\date{Version 1.2, 22 December 2026}", r"\date{Version 1.3, 29 December 2026}")
rep(L, r"""is allowed in this question for every $\eps>0$, and $\varphi(x)=\log x/\log\log\log x$ (for large $x$) is not.""",
    r"""is allowed in this question for every $\eps>0$, and $\varphi(x)=\log x/\log\log\log x$ (for large $x$) is not. (Note added in version~1.3, 29 December 2026: by \cite{ZO} the function $\varphi(x)=\log^s(1+x)$ is allowed for every $s<1$, and also $\varphi(x)=\log x/(\log\log x)^a$, for large $x$, if $a>21$. So the powers of the logarithm that are allowed are exactly those with an exponent $s<1$.)""")
rep(L, r"""The results of this paper are not affected.)""",
    r"""Since 29 December 2026 more is known: in \eqref{eq:naz} the power $2+\eps$ can be replaced by $1+\eps$, and $\log^{\frac12-\eps}$ by $\log^{1-\eps}$ \cite{ZO}. The results of this paper are not affected.)""")
rep(L, r"""\bibitem{Iva2}
""", r"""\bibitem{ZO}
""" + BIB + r"""\bibitem{Iva2}
""")


def main():
    root = sys.argv[1].rstrip('/')
    write = '--write' in sys.argv
    texts = {}
    ok = True
    for f, old, new in R:
        if f not in texts:
            texts[f] = open(root + '/' + f, encoding='utf-8').read()
        n = texts[f].count(old)
        print('%-45s %d  %s' % (f, n, old[:70].replace('\n', ' ')))
        if n != 1:
            ok = False
            continue
        texts[f] = texts[f].replace(old, new)
    if not ok:
        print('NOT applied: some old text was not found exactly once')
        sys.exit(1)
    if write:
        for f, s in texts.items():
            open(root + '/' + f, 'w', encoding='utf-8').write(s)
        print('written:', len(texts), 'files')


if __name__ == '__main__':
    main()
