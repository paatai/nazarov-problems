# Curated by Paata Ivanisvili
# Applies the text of section 8 of blind_reconstruction_L.md to a COPY of the sheet N095 (never to the sheet itself).
# usage: python3 apply_sheet_text.py problem.tex /tmp/new.tex [--with-M]
#   default: variant 8.4' (only L1, L2, L3 and what is on the sheet); --with-M: variant 8.4 (uses Proposition M).
# Every old passage must occur exactly once; otherwise nothing is written.
import sys

REPS = [
    ("27-a", r"""For $m=2$ this is the natural speed $n^{m/2}$, and with (8) it gives, for level $0$,
\[
\P\bigl\{\bigl|N(f_n)/n-4\pi\nu_{BF}\bigr|>\varepsilon\bigr\}\le Ce^{-cn}\qquad(m=2,\ n\ge1),
\]
which is the statement of part (b) for Kostlan's ensemble on $\mathbb S^2$.""",
     r"""For $m=2$ this is the natural speed $n^{m/2}$, and with (17), applied with $U=\mathbb S^2$, it gives at every level $\ell$
\[
\P\bigl\{\bigl|N(f_n-\ell)/n-4\pi\nu_{BF}(\ell)\bigr|>\varepsilon\bigr\}\le Ce^{-cn}\qquad(m=2,\ n\ge1),
\]
which for $\ell=0$ is the statement of part (b) for Kostlan's ensemble on $\mathbb S^2$."""),
    ("27-b", r"""The counts in separated discs have joint tails: for every $R\ge1$ there are $c,C>0$, depending only on $m$ and $R$,
such that for all $n\ge1$, all $x_1,\dots,x_k\in\mathbb S^m$ with $\arccos|x_i\cdot x_j|\ge2/\sqrt n$ for $i\ne j$, and all integers
$\kappa_1,\dots,\kappa_k\ge1$, the numbers $X_i$ of components of $Z(f_n)$ contained in the geodesic balls of radius $R/\sqrt n$ about $x_i$ satisfy""",
     r"""The counts in small balls have joint tails, at every level and without any separation of the balls: for all $\ell\in\R$, $R\ge1$ and
$k_0\in\N$ there are $c,C>0$, depending only on $m$, $\ell$, $R$ and $k_0$, such that for all $n\ge1$, all $x_1,\dots,x_k\in\mathbb S^m$ for which every
point of $\mathbb S^m$ lies in at most $k_0$ of the geodesic balls of radius $R/\sqrt n$ about $x_1,\dots,x_k$, and all integers
$\kappa_1,\dots,\kappa_k\ge1$, the numbers $X_i$ of components of $\{f_n=\ell\}$ contained in the ball about $x_i$ satisfy"""),
    ("28-title", r"""\emph{Part (b): the upper tail for the trigonometric and band-limited ensembles at speed $T^2$, the natural speed in dimension two.} Let""",
     r"""\emph{Part (b): the trigonometric and band-limited ensembles, at every level: the upper tail at speed $T^2$, the natural speed in dimension two,
and the lower tail at speed $T^m$.} Let"""),
    ("28-a", r"""$\mathbb S^m$, $0\le\alpha<1$. For every $\varepsilon>0$ there are $c,C>0$, depending only on $m$, $\varepsilon$ and the constants above, with
\[
\P\{N(f_T)\ge\E N(f_T)+\varepsilon T^m\}\le Ce^{-cT^2}\qquad(T\ge1).
\]
Let $\nu$ be the Nazarov--Sodin constant $\nu_B$ or $\nu_\alpha$ of the ensembles of (13), (14) and (19) just named. For these, with (13) and (19),
\[
\P\{|N(f_T)-\nu\operatorname{vol}(M)T^m|>\varepsilon T^m\}\le Ce^{-cT^2}
\]
for all $T\ge1$ for which the band is non-empty. For $m=2$ this is the natural speed $T^m$, in both directions: part (b) holds for random trigonometric
polynomials on $\mathbb T^2$ and for the band-limited ensembles on $\mathbb T^2$ and $\mathbb S^2$. The same holds for the number
of nodal domains.""",
     r"""$\mathbb S^m$, $0\le\alpha<1$. For $\ell\in\R$ let $N(f_T-\ell)$ be the number of components of $\{f_T=\ell\}$. For every $\ell\in\R$ and
$\varepsilon>0$ there are $c,C>0$, depending only on $m$, $\ell$, $\varepsilon$ and the constants above, such that for all $T\ge1$
\begin{gather*}
\P\{N(f_T-\ell)\ge\E N(f_T-\ell)+\varepsilon T^m\}\le Ce^{-cT^2},\\
\P\{N(f_T-\ell)\le\E N(f_T-\ell)-\varepsilon T^m\}\le Ce^{-cT^m}.
\end{gather*}
For $m=2$ both speeds are the natural speed $T^m$. Let now $f_T$ be one of the ensembles of (13), (14) and (19) just named, multiplied by a
constant so that $f_T(x)$ has variance one, let $F$ be the stationary field on $\R^m$ in the definition of its Nazarov--Sodin constant $\nu_B$ or
$\nu_\alpha$, and let $\nu(\ell)$ be the mean number of components of $\{F=\ell\}$ per unit volume, so that $\nu(0)$ is $\nu_B$ or $\nu_\alpha$. Then
$\E N(f_T-\ell)=(\nu(\ell)+o(1))\operatorname{vol}(M)T^m$, and
\[
\P\{|N(f_T-\ell)-\nu(\ell)\operatorname{vol}(M)T^m|>\varepsilon T^m\}\le Ce^{-cT^2}
\]
for all $T\ge1$ for which the band is non-empty. So for $m=2$ part (b) holds, at every level and at the natural speed, for random trigonometric
polynomials on $\mathbb T^2$ and for the band-limited ensembles on $\mathbb T^2$ and $\mathbb S^2$. The same holds for the number
of components of $\{f_T\ne\ell\}$, for $\ell=0$ the number of nodal domains."""),
    ("28-b", r"""\emph{Joint tails.} Choose in every nodal domain of $f_T$ a point where $|f_T|$ is maximal, a \emph{peak}. For $m=2$ the numbers $\kappa_a$ of peaks in
disjoint sets $a\subset M$, each contained in a disc of radius $1/T$, satisfy
$\P\{\kappa_a\ge n_a\ \forall a\in\mathcal B\}\le\prod_{a\in\mathcal B}Ce^{-cn_a}$
for every finite family $\mathcal B$ of such sets and all integers $n_a\ge1$, without any separation of the sets (outer probability).""",
     r"""\emph{Joint tails.} Let $\ell\in\R$, $R\ge1$, $k_0\in\N$, and choose in every component of $\{f_T\ne\ell\}$ a point where $|f_T-\ell|$ is maximal, a
\emph{peak}. Let $\mathcal B$ be a finite family of sets $a\subset M$, each contained in a geodesic ball of radius $R/T$, such that every point of $M$
lies in at most $k_0$ of them; no separation of the sets is needed. For $m=2$ the numbers $\kappa_a$ of peaks in the sets $a$ satisfy
$\P\{\kappa_a\ge n_a\ \forall a\in\mathcal B\}\le\prod_{a\in\mathcal B}Ce^{-cn_a}$ for all $T\ge1$ and all integers $n_a\ge1$ (outer probability), where
$c,C$ depend only on $m$, $\ell$, $R$, $k_0$ and the constants of the ensemble."""),
    ("open", r"""for the band-limited ensembles of (19): the upper tail on other manifolds, for $V\ne0$, for windows and at non-zero levels, the optimality of the speed $D_T$ in (19) for $0<\alpha<1$ and for""",
     r"""for the band-limited ensembles of (19): the upper tail on other manifolds, for $V\ne0$ and for windows, the optimality of the speed $D_T$ in (19) for $0<\alpha<1$ and for"""),
]
FALLBACK_28A = r"""$\mathbb S^m$, $0\le\alpha<1$. For $\ell\in\R$ let $N(f_T-\ell)$ be the number of components of $\{f_T=\ell\}$. For every $\ell\in\R$ and
$\varepsilon>0$ there are $c,C>0$, depending only on $m$, $\ell$, $\varepsilon$ and the constants above, such that for all $T\ge1$
\begin{gather*}
\P\{N(f_T-\ell)\ge\E N(f_T-\ell)+\varepsilon T^m\}\le Ce^{-cT^2},\\
\P\{N(f_T-\ell)\le\E N(f_T-\ell)-\varepsilon T^m\}\le Ce^{-cT^m}.
\end{gather*}
For $m=2$ both speeds are the natural speed $T^m$: at every level the number of components concentrates exponentially around its mean, at the natural
speed, for every ensemble of this class on $\mathbb T^2$ and $\mathbb S^2$. Let $\nu$ be the Nazarov--Sodin constant $\nu_B$ or $\nu_\alpha$ of the
ensembles of (13), (14) and (19) just named. For these, with (13) and (19),
\[
\P\{|N(f_T)-\nu\operatorname{vol}(M)T^m|>\varepsilon T^m\}\le Ce^{-cT^2}
\]
for all $T\ge1$ for which the band is non-empty. For $m=2$ this is the natural speed $T^m$, in both directions: part (b) holds for random trigonometric
polynomials on $\mathbb T^2$ and for the band-limited ensembles on $\mathbb T^2$ and $\mathbb S^2$. The same holds for the number
of components of $\{f_T\ne\ell\}$, for $\ell=0$ the number of nodal domains."""

src, dst = sys.argv[1], sys.argv[2]
with_m = '--with-M' in sys.argv[3:]
s = open(src, encoding='utf-8').read()
for name, old, new in REPS:
    if name == '28-a' and not with_m:
        new = FALLBACK_28A
    if s.count(old) != 1:
        sys.exit('passage %s occurs %d times' % (name, s.count(old)))
    s = s.replace(old, new)
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst, '(variant 8.4)' if with_m else "(variant 8.4')")
