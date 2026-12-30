# Curated by Paata Ivanisvili
# N104 paper H, audit 2: replacements for main.tex (md5 2c83b779...). Each old text must occur exactly once.
# usage: python3 apply_corrections.py main.tex main_corrected.tex
import sys
R = [
("1", r"""So for a measure $\mu$ with a density there are only two possibilities: either $\mu$ is log-concave, or for the powers of $\mu$ nothing better than the trivial inequality $\mu_{k,m}(A)\ge\mu_{k,m}(A_{\delta_0})$ is true for small sets, on an exponential scale.""",
 r"""So for a measure $\mu$ with a density there are only two possibilities: either $\mu$ is log-concave, or for every $\delta_0$ there is $\kappa>0$ such that the trivial inequality $\mu_{k,m}(A)\ge\mu_{k,m}(A_{\delta_0})$ is an equality up to a factor $1-e^{-\kappa N}$ for some caps $A$ with $\mu_{k,m}(A)\le e^{-\kappa N}\mu_{k,m}(K)$, in dimensions $N\to\infty$. This does not concern all small sets: for $\mu^\eps$ and much smaller sets Theorem~\ref{thm:weak}\,(a) gives more than the trivial inequality."""),
("2", r"""the inequality \eqref{eq:D} cannot be replaced by a weaker one: not by \eqref{eq:D} with a constant $c<1$, not by \eqref{eq:D} with an exponent $\delta'>\delta$, not by its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and not by \eqref{eq:D} in a bounded number of dimensions.""",
 r"""the inequality \eqref{eq:D} cannot be replaced by any of the following weaker ones: \eqref{eq:D} with a constant $c<1$, \eqref{eq:D} with an exponent $\delta'>\delta$, its first-order form near $\mu_m(A_\delta)=\mu_m(K)$, and \eqref{eq:D} in a bounded number of dimensions."""),
("4", r"""We show that the missing parameter is found one dimension higher.""", r"""We show that the missing parameter is found in higher dimensions."""),
("5", r"""It is used in all high dimensions, and only for caps.""", r"""It is used in arbitrarily high dimensions, and only for caps."""),
("6", r"""Let $L\subset\Gamma$ be a convex body, $g$ a non-constant affine function, $W(s)=""", r"""Let $L\subset\Gamma$ be a convex body with $\mu(L)>0$, $g$ a non-constant affine function, $W(s)="""),
("7", r"""We say that one of these inequalities holds \emph{for caps} if it holds whenever $A$ is a cap of $K$.""", r"""We say that one of these inequalities, or \eqref{eq:S} below, holds \emph{for caps} if it holds whenever $A$ is a cap of $K$."""),
]
if __name__ == "__main__":
    t = open(sys.argv[1]).read()
    for k, o, n in R:
        assert t.count(o) == 1, (k, t.count(o)); print("issue", k, "line", t[:t.index(o)].count("\n")+1)
        t = t.replace(o, n)
    open(sys.argv[2], "w").write(t)
