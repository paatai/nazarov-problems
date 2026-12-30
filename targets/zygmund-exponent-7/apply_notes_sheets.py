# Curated by Paata Ivanisvili
# Exact replacement texts for the sheets N128, N127, N132, N233, N080 after the answer to N133 (beta* = 1).
# Usage: python3 apply_notes_sheets.py REPO_ROOT [--write]     (without --write: only checks that every old text occurs exactly once)
# Base: commit 210d5686e. To be used only when the sheet N133 is published with the header "solved".
import glob
import sys

R = []


def rep(pattern, old, new):
    R.append((pattern, old, new))


N128 = 'problems/N128-*/problem.tex'
N127 = 'problems/N127-*/problem.tex'
N132 = 'problems/N132-*/problem.tex'
N233 = 'problems/N233-*/problem.tex'
N080 = 'problems/N080-*/problem.tex'

# ---------------------------------------------------------------- N128 (Havin's question)
rep(N128,
    r"""Open: the exact range of $\varphi$, in particular the
powers $\varphi(x)=\log^s(1+x)$ with $\frac12\le s<1$.""",
    r"""The powers are settled since 29~December 2026: $\varphi(x)=\log^s(1+x)$ is allowed
if and only if $s<1$; for $s<1$ there is a bound that depends only on $s$ and $R(\Lambda)$ if $\|f\|_2=1$ (this follows from the answer to problem N133). Open: the exact range of $\varphi$ between $\log x/(\log\log x)^a$, $a>21$, and
$\log x/\log\log\log x$.""")
rep(N128,
    r"""(The $\varepsilon$ in the bound for $C(E,\Lambda)$ can be dropped, also in the bound with $4/p$ below; see problem N133. This gives $\mu\{|f|<e^{-t}\}\le C_ft^{-1/2}$ for $t>0$, but not the integrability of $\log^{1/2}(1+1/|f|)$.)""",
    r"""(Note of 29~December 2026: the exponent $2+\varepsilon$ can be replaced by $1+\varepsilon$; more precisely, $\log C(E,\Lambda)\le C\frac{R(\Lambda)}{\mu(E)}\log^{20}\frac{2eR(\Lambda)}{\mu(E)}$ if $R(\Lambda)\ge1$, see problem N133. So $\int_{\mathbb T}\log^s(1+1/|f|)\,d\mu<\infty$ for every $s<1$.)""")
rep(N128,
    r"""So in Havin's question $\varphi(x)=\log^{1/2-\varepsilon}(1+x)$ is allowed \cite[Corollary~3.7]{N93} and $\varphi(x)=\log(1+x)$ is not.""",
    r"""So in Havin's question $\varphi(x)=\log(1+x)$ is not allowed. The powers $\varphi(x)=\log^s(1+x)$ with $s<1$ are allowed: for $s<\frac12$ this is \cite[Corollary~3.7]{N93}, for $\frac12\le s<1$ it follows from the answer to problem N133 (29~December 2026).""")
rep(N128,
    r"""\noindent\emph{What remains:} the exact range of $\varphi$, between $\log^{1/2-\varepsilon}(1+x)$ and $\log x/\log\log\log x$. In particular, we do not know whether $\int_{\mathbb T}\log^s(1+1/|f|)\,d\mu<\infty$ for
$\frac12\le s<1$ whenever $R(\Lambda)<\infty$, $f\in L^2(\mathbb T)$, $f\not\equiv0$ and $\mathrm{spec}\,f\subset\Lambda$ (see N133).""",
    r"""\noindent\emph{What remains:} the exact range of $\varphi$. If $\|f\|_2=1$ and $R\ge1$ is a bound for $R(\mathrm{spec}\,f)$, then $\mu\{|f|\le e^{-t}\}\le\frac{CR}t\log^{20}(2eRt^2)$ for $t\ge1$ (problem N133, Theorem~2). So every nondecreasing $\varphi$
with $\varphi(x)\le\log x/(\log\log x)^a$ for large $x$ and some $a>21$ is allowed; by the theorem above $\varphi(x)=\log x/\log\log\log x$ is not. In particular, $\log^s(1+x)$ is allowed if and only if $s<1$.""")

# ---------------------------------------------------------------- N127 (Kislyakov-type conjecture)
rep(N127,
    r"""(The $\varepsilon$ in the bounds for $C(E,\Lambda)$, here and in the next item, can be dropped, see problem N133.) For $p=4$ the conjecture would predict $\log^{1-\varepsilon}$.""",
    r"""(Note of 29~December 2026: the exponent $2+\varepsilon$ can be replaced by $1+\varepsilon$, and $\log^{1-\varepsilon}(1+1/|f|)$ is integrable for every $\varepsilon>0$, with a bound that depends only on $\varepsilon$ and $R(\Lambda)$ if $\|f\|_2=1$; see problem N133.) For $p=4$ this is exactly what the conjecture predicts.""")
rep(N127,
    r"""Zygmund spectra: $\log^{1/2-\varepsilon}$; general $\Lambda(p)$-sets: qualitative finiteness of $C(E,\Lambda)$ only.""",
    r"""Zygmund spectra: $\log^{1/2-\varepsilon}$ in the literature, $\log^{1-\varepsilon}$ by the answer to problem N133 (29~December 2026); general $\Lambda(p)$-sets: qualitative finiteness of $C(E,\Lambda)$ only.""")
rep(N127,
    r"""for $p<3$ and $q>4$, (c)$_p$ does not imply (b)$_q$. Indeed, the set $E$ of \cite[Theorem~4.8]{Rud} with $s=2$ has $R(E)=1$ and is not a $\Lambda(q)$-set for any $q>4$, but $K_p(E)<\infty$ for $p<3$ by the bound of \cite{N93} for Zygmund spectra.""",
    r"""for $p<4$ and $q>4$, (c)$_p$ does not imply (b)$_q$. Indeed, the set $E$ of \cite[Theorem~4.8]{Rud} with $s=2$ has $R(E)=1$ and is not a $\Lambda(q)$-set for any $q>4$, but $K_p(E)<\infty$ for $p<3$ by the bound of \cite{N93} for Zygmund spectra, and for $p<4$ by the answer to problem N133.""")

# ---------------------------------------------------------------- N132 (union of two spectra)
rep(N132,
    r"""(the $\varepsilon$ can be dropped, see problem N133)""",
    r"""(note of 29~December 2026: the exponent $2+\varepsilon$ can be replaced by $1+\varepsilon$, and $1$ is optimal, see problem N133)""")

# ---------------------------------------------------------------- N233 (random spectra)
rep(N233,
    r"""(The $\varepsilon$ can be dropped, here and below; see problem N133.)""",
    r"""(Note of 29~December 2026: the exponent $2+\varepsilon$ can be replaced by $1+\varepsilon$, here and below, and $1$ is optimal; see problem N133.)""")

# ---------------------------------------------------------------- N080 (Rademacher Fourier series)
rep(N080,
    r"""For functions without random signs we do not know (iii) for which other spectra
the power $2$ is possible, and how $C(q)$ grows as $q\to1$.""",
    r"""For functions without random signs we do not know (iii) for which other spectra
the power $2$ is possible, and how $C(q)$ grows as $q\to1$. (Note of 29~December 2026: for the whole class of Zygmund, spectra $\Lambda$ with $R(\Lambda)<\infty$, no power of the logarithm is possible; there the best exponent of $1/\mu(E)$ in the bound for $\log C(E,\Lambda)$ is $1$, see problem N133.)""")


def main():
    root = sys.argv[1].rstrip('/')
    write = '--write' in sys.argv
    texts = {}
    ok = True
    for pattern, old, new in R:
        f = glob.glob(root + '/' + pattern)
        assert len(f) == 1, (pattern, f)
        f = f[0]
        if f not in texts:
            texts[f] = open(f, encoding='utf-8').read()
        n = texts[f].count(old)
        print('%-60s %d  %s' % (f[len(root) + 1:][:60], n, old[:60].replace('\n', ' ')))
        if n != 1:
            ok = False
            continue
        texts[f] = texts[f].replace(old, new)
    if not ok:
        print('NOT applied: some old text was not found exactly once')
        sys.exit(1)
    if write:
        for f, s in texts.items():
            open(f, 'w', encoding='utf-8').write(s)
        print('written:', len(texts), 'files')


if __name__ == '__main__':
    main()
