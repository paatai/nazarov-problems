# Constructor C (third pass) — heat-smoothing-real (N213), Problem prob:L1 at exponents the power trick does not reach

Curated by Paata Ivanisvili

STATUS (2026-12-10, version 2, written incrementally; nothing here is audited). Target: Problem prob:L1 at $p=4$
(primary), then $2<p<6$. **Problem prob:L1 at $p=4$ is NOT proved here, nor at any new exponent, nor prob:sym.** What is proved:
the exact algebra of the obstruction (the even power trick controls only the off-antipodal part of the influences, at every even $p$);
equivalent forms of prob:L1 at every even $p$ with explicit constants, in particular an antipodal-mass form; the flat case at every $p>2$;
and, for prob:sym, a reduction to a weighted Bernstein inequality for the continuous binomial weight. Numerics are evidence only.

## 0. Summary

| # | Claim | Tag |
|---|---|---|
| C1 | Lemma 2.1: $D_i(g^m)=\sum_{j\ \mathrm{odd}}\binom mj(E_ig)^{m-j}(D_ig)^j$. For odd $m$ the pure term $(D_ig)^m$ is present and every term has the sign of $D_ig$ (this is the power trick); for even $m$ every term carries a factor $E_ig$, so $D_i(g^m)=0$ on the antipodal set $\{g\circ\sigma_i=-g\}$, which is exactly where $\lvert D_ig\rvert=\lvert g\rvert$ | [proved] |
| C2 | Proposition 2.2 (exact $L^4$ splitting): $\lVert g\rVert_4^4=\lVert E_ig\rVert_4^4+\lVert D_ig\rVert_4^4+\tfrac32\lVert D_i(g^2)\rVert_2^2$ for every real $g$ and every $i$; summed, with $\deg g^2\le2k$: $\sum_i\lVert D_ig\rVert_4^4+\sum_i\lVert E_ig\rVert_4^4=n\lVert g\rVert_4^4-\tfrac32\mathcal E(g^2)$, $0\le\tfrac32\mathcal E(g^2)\le3k\lVert g\rVert_4^4$. The even power $g^2$ controls only the cross term | [proved] |
| C3 | Theorem 3.1: for $p=4$, prob:L1 $\Leftrightarrow$ (AV$_4$) the flip averages keep a fixed fraction of the $L^4$ mass $\Leftrightarrow$ $\sum_i\lVert D_ig\rVert_4^4\le\eta n\lVert g\rVert_4^4$ $\Leftrightarrow$ $\mathbb E[g^3\Delta g]\le\eta n\,\mathbb Eg^4$ $\Leftrightarrow$ $\mathbb E[g^2\Gamma(g)]\le\eta n\,\mathbb Eg^4$ $\Leftrightarrow$ (AM$_4$) an antipodal-mass bound; explicit constants | [proved] |
| C4 | Proposition 4.1 / Corollary 4.2: prob:L1 at $p=4$ holds on "flat" $g$ ($\lVert g\rVert_6\le A\lVert g\rVert_4$, $\varepsilon<1/(3A^6)$); any counterexample family must have $\lVert g\rVert_6/\lVert g\rVert_4\ge(1-c)(3\varepsilon)^{-1/6}$ and degree $k\ge\log\frac{(1-c)^6}{3\varepsilon}/(3\log5)$ | [proved] (immediate from Theorem thmH) |
| C5 | Proposition 4.3: conj:infl with constant 1 holds at every even $p$ for $g$ with nonnegative Walsh coefficients | [proved] (trivial) |
| C6 | Proposition 4.4 (localized power trick): for every $v\ge0$ of degree $\le K_v$, $\sum_i\mathbb E[v(D_ig)^4]\le\frac{K}{2}\mathbb E[g^2(g^2+v)^2]+\frac12\sum_i\mathbb E[(D_iv)^2(E_ig)^2]$, $K=\max\{3k,k+K_v\}$; every choice of $v$ needs flatness of $g$ | [proved]; route [failed] |
| C7 | The sharp numerical-range bound $\mathbb E[g^3\Delta g]\le k\,\mathbb Eg^4$ on $\mathcal P^n_k$ is false already for $k=2$ (ratio $1.0652$, $n=6,8$; $1.1584$ at $n=8,k=4$), i.e. (C1) with the sharp rate fails at the levels $n-2,\dots$; conj:infl at $p=4$ stays at ratio $1$ (characters); identity C2 checked to $10^{-16}$ | [numerical] |
| C8 | Lemma 6.1 / Theorem 6.2: at every even $p=2m$, $\lvert D_i(g^m)\rvert\ge m\lvert E_ig\rvert^{m-1}\lvert D_ig\rvert$ controls the off-antipodal part of $\sum_i\lVert D_ig\rVert_p^p$ by $\frac{2k}{p\tau^{p-2}}\lVert g\rVert_p^p$, so prob:L1 at $p$ $\Leftrightarrow$ (AML$_p$): $\mathbb E[\lvert g\rvert^pN_\tau]\le(1-c)n\mathbb E\lvert g\rvert^p$, $N_\tau(x)$ = number of directions that nearly reverse $g$ at $x$ | [proved] |
| C9 | Missing lemma (§7): (AML$_4$) for non-flat $g$; sufficient: the $g^4$-weighted sensitivity of $\operatorname{sgn}g$ is $\le(1-c)n$ | open |
| C9a | Proposition 7.1: the unweighted analogue is false at degree $O(\sqrt n)$ (symmetric alternating polynomials have $\mathbb E[b_g]\ge(1-2e^{-2m^2/n})n$); for them the $g^4$-weighted version holds numerically with value $0$ | [proved]; [numerical] |
| C10 | Proposition 8.1: for every $p>2$, prob:L1 holds on each "flat" class (Hölder between consecutive exponents of $\{2,6,10,\dots\}$); for $2<p<6$ via (KS) | [proved]; [conditional on (KS)] |
| C11 | Lemma 9.1 / Corollary 9.2: for symmetric $g$, $\lVert D_1g\rVert_p^p\le2^{1-p}\int_0^n\lvert G'\rvert^pw$ ($w$ = continuous binomial weight), so prob:sym at $p$ follows from a weighted Bernstein inequality (WB$'_p$) with any constant $\theta<1$ | [proved]; (WB$'_p$) open |
| C12 | (WB$'_4$) holds with margin ($\le0.11$ vs. $<1$) for $n\le200$, $k/n\le0.2$; Freud-type scaling for $k/n\le0.05$ | [numerical] |

## 1. Notation
As in `NOTE.md`, the paper and `constructor_B.md`: $\Omega_n=\{-1,1\}^n$ with uniform measure, $\sigma_i$ flips coordinate $i$,
$D_ig=\frac12(g-g\circ\sigma_i)$, $E_ig=\frac12(g+g\circ\sigma_i)$, $\Delta=\sum_iD_i$, $\mathcal P^n_k$ the real functions of degree $\le k$,
$\mathcal E(h)=\sum_i\lVert D_ih\rVert_2^2=\sum_S|S|\hat h(S)^2$, $\Gamma(g)=\sum_i(D_ig)^2$. Facts used throughout:
(i) $E_ig$ does not depend on $x_i$, and $D_ig=x_i\,\partial_ig$ with $\partial_ig$ independent of $x_i$; hence $g=E_ig+D_ig$,
$g\circ\sigma_i=E_ig-D_ig$, and for $u$ independent of $x_i$ and odd $j$: $\mathbb E[u\,(D_ig)^j]=0$.
(ii) $D_i$ is an orthogonal projection on $L^2$, so $\mathbb E[uD_iv]=\mathbb E[D_iu\,D_iv]$; and $\mathbb E[u\,E_iv]=\mathbb E[uv]$ if $u$ is independent of $x_i$.
(iii) $\deg(gh)\le\deg g+\deg h$ (since $w_Sw_T=w_{S\triangle T}$), so $g\in\mathcal P^n_k\Rightarrow g^m\in\mathcal P^n_{mk}$, and $\mathcal E(h)\le\min\{K,n\}\lVert h\rVert_2^2$ for $h\in\mathcal P^n_K$.

## 2. Where the power trick breaks for even $m$

**Lemma 2.1 [proved].** For real $g$ on $\Omega_n$, every $i$ and every integer $m\ge1$:
$$D_i(g^m)=\sum_{\substack{1\le j\le m\\ j\ \mathrm{odd}}}\binom mj(E_ig)^{m-j}(D_ig)^j .$$
(a) If $m$ is odd, the term $j=m$ is $(D_ig)^m$, and every term equals $(D_ig)^j$ times the nonnegative number
$\binom mj(E_ig)^{m-j}$ ($m-j$ even), so all terms have the sign of $D_ig$ and $|D_i(g^m)|\ge|D_ig|^m$ (Lemma oddpow of the paper).
(b) If $m$ is even, every term contains $(E_ig)^{m-j}$ with $m-j\ge1$; so $D_i(g^m)=E_ig\cdot Q_{i,m}$ with $Q_{i,m}=\sum_{j\ \mathrm{odd}}\binom mj(E_ig)^{m-j-1}(D_ig)^j$,
and $D_i(g^m)(x)=0$ whenever $g(\sigma_ix)=-g(x)$, while there $|D_ig(x)|=|g(x)|$.

*Proof.* By (i), $g^m-(g\circ\sigma_i)^m=(E_ig+D_ig)^m-(E_ig-D_ig)^m=2\sum_{j\ \mathrm{odd}}\binom mj(E_ig)^{m-j}(D_ig)^j$; divide by $2$. (a), (b) are read off. $\square$

So the power trick (Theorem thmH) is the statement "$\mathcal E(g^m)\le mk\lVert g\rVert_{2m}^{2m}$, and $\mathcal E(g^m)$ contains the pure term
$\sum_i\mathbb E(D_ig)^{2m}$" — the second half holds iff $m$ is odd. For even $m$, (b) says that the $L^2$-influences of $g^m$ are blind on the
antipodal set, the only place where the trivial bound $\lVert D_ig\rVert_p\le\lVert g\rVert_p$ can be tight. At $p=4$ this becomes an exact identity.

**Proposition 2.2 (exact $L^4$ splitting) [proved].** For every real $g$ on $\Omega_n$ and every $i$,
$$\lVert g\rVert_4^4=\lVert E_ig\rVert_4^4+\lVert D_ig\rVert_4^4+\tfrac32\lVert D_i(g^2)\rVert_2^2,\qquad \lVert D_i(g^2)\rVert_2^2=4\,\mathbb E\big[(E_ig)^2(D_ig)^2\big].$$
*Proof.* Expand $(E_ig+D_ig)^4$; by (i) the terms $4(E_ig)^3D_ig$ and $4E_ig(D_ig)^3$ have expectation $0$, so
$\mathbb Eg^4=\mathbb E(E_ig)^4+6\,\mathbb E(E_ig)^2(D_ig)^2+\mathbb E(D_ig)^4$. By Lemma 2.1 with $m=2$, $D_i(g^2)=2E_ig\,D_ig$. $\square$

For comparison, at $p=6$ the same expansion and Lemma 2.1 with $m=3$ ($D_i(g^3)=D_ig\,(3(E_ig)^2+(D_ig)^2)$) give
$\lVert g\rVert_6^6=\lVert D_i(g^3)\rVert_2^2+\lVert E_ig\rVert_6^6+6\,\mathbb E(E_ig)^4(D_ig)^2+9\,\mathbb E(E_ig)^2(D_ig)^4$: the controlled quantity
$\lVert D_i(g^3)\rVert_2^2$ contains the pure term $\mathbb E(D_ig)^6$, and summing over $i$ with $\mathcal E(g^3)\le3k\lVert g\rVert_6^6$ is Theorem thmH.
At $p=4$ the controlled quantity $\lVert D_i(g^2)\rVert_2^2$ is exactly the cross term.

**Corollary 2.3 [proved].** For every real $g$:
$$\sum_{i=1}^n\lVert D_ig\rVert_4^4+\sum_{i=1}^n\lVert E_ig\rVert_4^4=n\lVert g\rVert_4^4-\tfrac32\,\mathcal E(g^2),$$
$$\sum_i\lVert D_ig\rVert_4^4=\mathbb E[g^3\Delta g]-\tfrac34\,\mathcal E(g^2)=\mathbb E[g^2\,\Gamma(g)]-\tfrac14\,\mathcal E(g^2).$$
If $g\in\mathcal P^n_k$ then $0\le\mathcal E(g^2)\le\min\{2k,n\}\lVert g\rVert_4^4$.

*Proof.* Sum Proposition 2.2 over $i$; $\sum_i\lVert D_i(g^2)\rVert_2^2=\mathcal E(g^2)$. Next, by (ii) and Lemma 2.1 ($m=3$),
$\mathbb E[g^3\Delta g]=\sum_i\mathbb E[D_i(g^3)D_ig]=\sum_i\mathbb E[(D_ig)^2(3(E_ig)^2+(D_ig)^2)]=\frac34\mathcal E(g^2)+\sum_i\lVert D_ig\rVert_4^4$.
And $(D_ig)^2$ is independent of $x_i$, so by (ii) and (i) $\mathbb E[g^2(D_ig)^2]=\mathbb E[E_i(g^2)(D_ig)^2]$ with $E_i(g^2)=(E_ig)^2+(D_ig)^2$; summing,
$\mathbb E[g^2\Gamma(g)]=\frac14\mathcal E(g^2)+\sum_i\lVert D_ig\rVert_4^4$. Finally $g^2\in\mathcal P^n_{2k}$ and (iii). $\square$

*Reading.* At $p=4$ the "even power trick" (the degree bound for $g^2$) controls exactly the term $\frac32\mathcal E(g^2)\le3k\lVert g\rVert_4^4$,
which is small ($\le3\varepsilon n\lVert g\rVert_4^4$) when $k\le\varepsilon n$, and says nothing about how the remaining mass
$n\lVert g\rVert_4^4-O(\varepsilon n)\lVert g\rVert_4^4$ splits between $\sum_i\lVert D_ig\rVert_4^4$ and $\sum_i\lVert E_ig\rVert_4^4$. That split is the whole problem
(Theorem 3.1). This sharpens `constructor_B.md` §6.1 (no polynomial $\Phi$ of the value) and §6.4 (the mixed term).

## 3. Equivalent forms of Problem prob:L1 at $p=4$

**Theorem 3.1 [proved].** Fix $0<\varepsilon\le\frac14$. Each of the following is a statement about all $n\ge1$ and all real
$g\in\mathcal P^n_k$ with $k\le\varepsilon n$; the constants $c_\bullet\in(0,1]$ are fixed.
- (a) $\lVert\Delta g\rVert_4\le(1-c_a)n\lVert g\rVert_4$ (Problem prob:L1 at $p=4$);
- (b) $\sum_i\lVert D_ig\rVert_4^4\le(1-c_b)n\lVert g\rVert_4^4$;
- (c) (AV$_4$) $\frac1n\sum_i\lVert E_ig\rVert_4^4\ge c_c\lVert g\rVert_4^4$;
- (d) $\mathbb E[g^3\Delta g]\le(1-c_d)n\,\mathbb Eg^4$;
- (e) $\mathbb E[g^2\Gamma(g)]\le(1-c_e)n\,\mathbb Eg^4$;
- (f) (AM$_4$, antipodal mass) for some fixed $\tau\in(0,1)$: $\frac1n\sum_i\mathbb E\big[(D_ig)^4\mathbf 1_{A_i(\tau)}\big]\le(1-c_f)\lVert g\rVert_4^4$,
  where $A_i(\tau)=\{x:\ |E_ig(x)|<\tau|D_ig(x)|\}$ (the $\tau$-antipodal set in direction $i$; it is $\sigma_i$-invariant).

Implications, with constants:
(b)$\Rightarrow$(a) with $1-c_a=(1-c_b)^{1/4}$; (a)$\Rightarrow$(c) with $c_c=c_a^4$; (c)$\Rightarrow$(b) with $c_b=c_c$;
(d)$\Rightarrow$(b) with $c_b=c_d$; (b)$\Rightarrow$(d) with $c_d=c_b-\frac32\varepsilon$ (if positive); (e)$\Rightarrow$(b) with $c_b=c_e$;
(b)$\Rightarrow$(e) with $c_e=c_b-\frac12\varepsilon$; (b)$\Rightarrow$(f) with $c_f=c_b$ (any $\tau$); (f)$\Rightarrow$(b) with
$c_b=c_f-\frac{\varepsilon}{2\tau^2}$ (positive if $\varepsilon<2\tau^2c_f$).
In particular, "there are $\varepsilon,c>0$ with (x)" is the same statement for x $\in\{$a,b,c,d,e,f$\}$ (for (d), (e), (f) shrink $\varepsilon$;
this is legitimate because each statement for a given $\varepsilon$ implies the same statement for every smaller $\varepsilon$).

*Proof.* (b)$\Rightarrow$(a): $\lVert\Delta g\rVert_4\le\sum_i\lVert D_ig\rVert_4\le n^{3/4}(\sum_i\lVert D_ig\rVert_4^4)^{1/4}$ (triangle, Hölder).
(a)$\Rightarrow$(c): $\sum_iE_ig=ng-\Delta g$; by the power-mean inequality and Minkowski,
$\frac1n\sum_i\lVert E_ig\rVert_4^4\ge(\frac1n\sum_i\lVert E_ig\rVert_4)^4\ge\lVert g-\frac1n\Delta g\rVert_4^4\ge(\lVert g\rVert_4-\frac1n\lVert\Delta g\rVert_4)^4\ge c_a^4\lVert g\rVert_4^4$.
(c)$\Rightarrow$(b): Corollary 2.3 and $\mathcal E(g^2)\ge0$. (d)$\Leftrightarrow$(b), (e)$\Leftrightarrow$(b): Corollary 2.3 and $0\le\mathcal E(g^2)\le2k\lVert g\rVert_4^4\le2\varepsilon n\lVert g\rVert_4^4$.
(b)$\Rightarrow$(f): trivial. (f)$\Rightarrow$(b): off $A_i(\tau)$, $(D_ig)^4\le\tau^{-2}(E_ig)^2(D_ig)^2$, so by Proposition 2.2 summed and Corollary 2.3,
$\sum_i\mathbb E[(D_ig)^4\mathbf 1_{A_i(\tau)^c}]\le\tau^{-2}\cdot\frac14\mathcal E(g^2)\le\frac{\varepsilon}{2\tau^2}n\lVert g\rVert_4^4$; with (f),
$\sum_i\lVert D_ig\rVert_4^4\le(1-c_f+\frac{\varepsilon}{2\tau^2})n\lVert g\rVert_4^4$, which is (b) with $c_b=c_f-\frac{\varepsilon}{2\tau^2}$. $\square$

*Remarks.* (1) (a)$\Leftrightarrow$(c) holds at every $p\ge2$, with a loss (Minkowski for $\Rightarrow$; the pointwise Clarkson inequality for
$\Leftarrow$, as in the proof of Theorem 6.2(iii)); at $p=4$ Corollary 2.3 makes (b)$\Leftrightarrow$(c) an identity up to the controlled term. (2) (a)$\Leftrightarrow$(d) at all $p\ge2$ is `constructor_B.md` §6.3; (d) cannot hold with the
sharp form $\mathbb E[g^3\Delta g]\le k\mathbb Eg^4$ (§5). (3) On $A_i(\tau)$ one has $|g|,|g\circ\sigma_i|\in[(1-\tau)|D_ig|,(1+\tau)|D_ig|]$, so (AM$_4$)
says: *in the $g^4$-weighted measure, on average over $x$, at least a fraction $c$ of the directions $i$ are not $\tau$-antipodal at $x$*.
For a character $w_S$, the antipodal directions are exactly $i\in S$, a fraction $k/n\le\varepsilon$.

## 4. What the power trick does give at $p=4$, and where counterexamples must live

**Proposition 4.1 (flat functions) [proved].** For real $g\in\mathcal P^n_k$:
$$\textstyle\sum_i\lVert D_ig\rVert_4^4\le\sqrt3\,k\,\lVert g\rVert_2\lVert g\rVert_6^3,\qquad \lVert\Delta g\rVert_4\le\big(\tfrac{3k}n\big)^{1/6}\tfrac{\lVert g\rVert_6}{\lVert g\rVert_4}\;n\lVert g\rVert_4 .$$
Hence prob:L1 at $p=4$ holds on every class $\{\lVert g\rVert_6\le A\lVert g\rVert_4\}$ with $\varepsilon<1/(3A^6)$, $c=1-A(3\varepsilon)^{1/6}$.

*Proof.* Hölder: $\mathbb E(D_ig)^4\le\lVert D_ig\rVert_2\lVert D_ig\rVert_6^3$; Cauchy–Schwarz over $i$; $\sum_i\lVert D_ig\rVert_2^2\le k\lVert g\rVert_2^2$ and Theorem thmH
($\sum_i\lVert D_ig\rVert_6^6\le3k\lVert g\rVert_6^6$). For the second bound, $\lVert D_ig\rVert_4\le\lVert D_ig\rVert_6$ and the second bound of Theorem thmH with $\min\{3k,n\}\le3k$. $\square$

The first bound is `constructor_B.md` §6.2 ("wrong direction" because $\lVert g\rVert_2\lVert g\rVert_6^3\ge\lVert g\rVert_4^4$); read as a
dichotomy it says where the difficulty is:

**Corollary 4.2 [proved].** If $g\in\mathcal P^n_k$, $k\le\varepsilon n$, and $\lVert\Delta g\rVert_4\ge(1-c)n\lVert g\rVert_4$, then
$\lVert g\rVert_6/\lVert g\rVert_4\ge(1-c)(3\varepsilon)^{-1/6}$ and $\lVert g\rVert_2\lVert g\rVert_6^3/\lVert g\rVert_4^4\ge(1-c)^4/(\sqrt3\,\varepsilon)$; and
$k\ge\log\frac{(1-c)^6}{3\varepsilon}\big/(3\log5)$.

*Proof.* The first bound is the second bound of Proposition 4.1. For the second, $\sum_i\lVert D_ig\rVert_4^4\ge n^{-3}\lVert\Delta g\rVert_4^4\ge(1-c)^4n\lVert g\rVert_4^4$
(Hölder) and $\sum_i\lVert D_ig\rVert_4^4\le\sqrt3\,\varepsilon n\lVert g\rVert_2\lVert g\rVert_6^3$. For the third, (F3) of the paper with $q=6$ gives
$\lVert g\rVert_6\le5^{k/2}\lVert g\rVert_2\le5^{k/2}\lVert g\rVert_4$; combine with the first bound and take logarithms. $\square$

(Only the safe constant $5^{k/2}$ is used: the bound $\lVert g\rVert_6\le(5/3)^{k/2}\lVert g\rVert_4$ would need $T_{1/\rho}$ to be bounded on
$(\mathcal P^n_k,\lVert\cdot\rVert_4)$ with norm $\rho^{-k}$, which is not available.) So a counterexample family to
prob:L1 at $p=4$ must be *non-flat* at the scale $\varepsilon^{-1/6}$, and *antipodal* in the sense of (AM$_4$); flatness is exactly what
every polynomial-in-$g$ substitute needs (Proposition 4.4).

**Proposition 4.3 (nonnegative coefficients) [proved].** If $p=2m$ is an even integer and $\hat g(S)\ge0$ for all $S$, $g\in\mathcal P^n_k$, then
$\sum_i\lVert D_ig\rVert_p^p\le k\lVert g\rVert_p^p$.
*Proof.* $D_ig=\sum_{S\ni i}\hat g(S)w_S$ and $\mathbb E[w_{S_1}\cdots w_{S_{2m}}]=\mathbf 1[S_1\triangle\cdots\triangle S_{2m}=\emptyset]$, so
$\sum_i\mathbb E(D_ig)^{2m}=\sum_{S_1\triangle\cdots\triangle S_{2m}=\emptyset}|S_1\cap\cdots\cap S_{2m}|\prod_l\hat g(S_l)\le k\sum_{S_1\triangle\cdots\triangle S_{2m}=\emptyset}\prod_l\hat g(S_l)=k\,\mathbb Eg^{2m}$,
all terms being nonnegative and $|\bigcap_lS_l|\le|S_1|\le k$. $\square$

**Proposition 4.4 (localized power trick) [proved].** Let $g\in\mathcal P^n_k$ and let $v\ge0$ be a real function of degree $\le K_v$;
put $K=\max\{3k,k+K_v\}$. Then
$$\sum_i\mathbb E\big[v\,(D_ig)^4\big]\le\frac K2\,\mathbb E\big[g^2(g^2+v)^2\big]+\frac12\sum_i\mathbb E\big[(D_iv)^2(E_ig)^2\big].$$
*Proof.* $H=g^3+vg\in\mathcal P^n_K$. Product rule: $D_i(vg)=E_iv\,D_ig+D_iv\,E_ig$ (expand $(E_iv\pm D_iv)(E_ig\pm D_ig)$). With Lemma 2.1,
$D_iH-D_iv\,E_ig=D_ig\,(3(E_ig)^2+(D_ig)^2+E_iv)$, and $E_iv\ge0$, so $|D_iH-D_iv\,E_ig|\ge|D_ig|\,((D_ig)^2+E_iv)\ge2(D_ig)^2\sqrt{E_iv}$.
Hence $4E_iv\,(D_ig)^4\le2(D_iH)^2+2(D_iv)^2(E_ig)^2$. Take expectations ($\mathbb E[E_iv\,(D_ig)^4]=\mathbb E[v(D_ig)^4]$ by (ii)), sum over $i$, and use
$\mathcal E(H)\le K\,\mathbb EH^2$. $\square$

With $v\equiv\lambda^2$ and the optimal $\lambda$ this gives $\sum_i\lVert D_ig\rVert_4^4\le3k(\lVert g\rVert_4^4+\lVert g\rVert_2\lVert g\rVert_6^3)$, i.e. Proposition 4.1 again;
with $v\approx g^2$ (e.g. $v=T_\rho(g^2)$, degree $\le2k$, nonnegative, small influences) it gives an $L^6$-type statement. The term
$\mathbb E[g^6]\le\mathbb E[g^2(g^2+v)^2]$ is always present (the pure term is reached only through $g^3$, Lemma 2.1), so this family cannot beat
flatness: the route [failed] for non-flat $g$.

## 5. Numerics (evidence only) — `code_C/p4_ratios.py`
Full Walsh basis on $\Omega_n$, L-BFGS-B with analytic gradients, random and structured starts (characters plus noise, $1+tw_S$ plus noise);
values are lower bounds for the maxima. Outputs `code_C/p4_ratios_n6.txt`, `code_C/p4_ratios_n8.txt`.

| $n$ | $k$ | $\max\mathbb E[g^3\Delta g]/(k\,\mathbb Eg^4)$ | $\max\sum_i\lVert D_ig\rVert_4^4/(k\lVert g\rVert_4^4)$ |
|---|---|---|---|
| 6 | 1,2,3,4,5 | 1.00000, 1.06523, 1.11657, 1.07919, 1.03221 | 1.00000 (all $k$) |
| 8 | 1,2,3,4 | 1.00000, 1.06523, 1.11480, 1.15840 | 1.00000 (all $k$) |

Identity of Corollary 2.3 at the maximisers: relative error $\le3\cdot10^{-16}$. Reading: (1) conj:infl at $p=4$ survives (maximum $1$, at
characters, as in the earlier passes). (2) The sharp numerical-range bound $\mathbb E[g^3\Delta g]\le k\,\mathbb Eg^4$ fails for $k\ge2$;
by Lemma refl this is the failure of the derivative form of (C1) with the *sharp* rate $d$ at the levels $d=n-k$, $k\ge2$
(for $k=1$ it holds: $\mathbb E[g^3(1-\Delta)g]=a_0\mathbb Eg^3=a_0^4+3a_0^2\sum_ia_i^2\ge0$ for $g=a_0+\sum_ia_ix_i$). So any argument through
$\mathbb E[g^3\Delta g]$ must lose a constant: by Corollary 2.3 the gap between (d) and (b) is $\frac34\mathcal E(g^2)$, which is what the
excess over $1$ measures.

## 6. The antipodal reformulation at every even $p$

For real $g$, $0<\tau<1$ and $i\in[n]$ put $A_i(\tau)=\{\lvert E_ig\rvert<\tau\lvert D_ig\rvert\}=\{x:\lvert g(x)+g(\sigma_ix)\rvert<\tau\lvert g(x)-g(\sigma_ix)\rvert\}$
(the points where direction $i$ nearly reverses $g$) and $N_\tau(x)=\#\{i:x\in A_i(\tau)\}$, the number of $\tau$-antipodal directions at $x$.
On $A_i(\tau)$ one has $(1-\tau)\lvert D_ig\rvert\le\lvert g\rvert\le(1+\tau)\lvert D_ig\rvert$ and $g\cdot g\circ\sigma_i=(E_ig)^2-(D_ig)^2<0$.

**Lemma 6.1 [proved].** For every integer $m\ge2$, every real $g$ and every $i$, pointwise
$\lvert D_i(g^m)\rvert\ge m\,\lvert E_ig\rvert^{m-1}\lvert D_ig\rvert$. Consequently, for $g\in\mathcal P^n_k$,
$$\sum_i\mathbb E\big[(E_ig)^{2m-2}(D_ig)^2\big]\le\frac km\,\lVert g\rVert_{2m}^{2m}.$$
*Proof.* Write $E=E_ig$, $D=D_ig$. If $E=0$ there is nothing to prove. Otherwise, in Lemma 2.1, $E^{m-j}D^j=E^{m-1}D\,(D/E)^{j-1}$
with $j-1$ even, so every term has the sign of $E^{m-1}D$ and the modulus of the sum is at least that of the term $j=1$, which is
$m\lvert E\rvert^{m-1}\lvert D\rvert$. Hence $\sum_i\mathbb E[E^{2m-2}D^2]\le m^{-2}\mathcal E(g^m)\le m^{-2}\cdot mk\,\lVert g^m\rVert_2^2$ by (iii). $\square$

For $m=2$ this is the inequality part of Corollary 2.3 ($\sum_i\mathbb E[(E_ig)^2(D_ig)^2]=\frac14\mathcal E(g^2)$). The point: for every $m$, odd or even,
$D_i(g^m)$ controls $D_ig$ wherever $g$ is **not** antipodal in direction $i$; for odd $m$ the pure term also controls the antipodal part,
for even $m$ nothing does (Lemma 2.1(b)).

**Theorem 6.2 [proved].** Let $p=2m\ge4$ be an even integer, $g\in\mathcal P^n_k$, $0<\tau<1$. Then

(i) $\sum_i\mathbb E\big[\lvert D_ig\rvert^p\mathbf 1_{A_i(\tau)^c}\big]\le\dfrac{2k}{p\,\tau^{p-2}}\lVert g\rVert_p^p$;

(ii) $(1+\tau)^{-p}\,\mathbb E\big[\lvert g\rvert^pN_\tau\big]\le\sum_i\mathbb E\big[\lvert D_ig\rvert^p\mathbf 1_{A_i(\tau)}\big]\le(1-\tau)^{-p}\,\mathbb E\big[\lvert g\rvert^pN_\tau\big]$;

(iii) the following are equivalent:
(P$_p$) Problem prob:L1 at $p$;
(AML$_p$) there are $\varepsilon,\tau,c>0$ such that $\mathbb E\big[\lvert g\rvert^pN_\tau\big]\le(1-c)\,n\,\mathbb E\lvert g\rvert^p$ for all $n$ and all real $g\in\mathcal P^n_k$, $k\le\varepsilon n$.

*Proof.* (i) Off $A_i(\tau)$, $\lvert D_ig\rvert\le\lvert E_ig\rvert/\tau$, so $\lvert D_ig\rvert^p\le\tau^{2-p}(E_ig)^{p-2}(D_ig)^2$; sum over $i$ and apply Lemma 6.1.
(ii) The two-sided comparison of $\lvert g\rvert$ and $\lvert D_ig\rvert$ on $A_i(\tau)$, summed over $i$.
(iii) (P$_p$)$\Rightarrow$(AML$_p$): by (P$_p$), $\lVert\sum_iE_ig\rVert_p=\lVert(n-\Delta)g\rVert_p\ge cn\lVert g\rVert_p$, so by Hölder
$\frac1n\sum_i\lVert E_ig\rVert_p^p\ge c^p\lVert g\rVert_p^p$. The pointwise Clarkson inequality $\lvert a\rvert^p+\lvert b\rvert^p\le\frac12(\lvert a+b\rvert^p+\lvert a-b\rvert^p)$
($p\ge2$), with $a=E_ig$, $b=D_ig$, gives $\lVert E_ig\rVert_p^p+\lVert D_ig\rVert_p^p\le\lVert g\rVert_p^p$, so $\sum_i\lVert D_ig\rVert_p^p\le(1-c^p)n\lVert g\rVert_p^p$,
and by (ii) $\mathbb E[\lvert g\rvert^pN_\tau]\le(1+\tau)^p(1-c^p)\,n\,\mathbb E\lvert g\rvert^p$; choose $\tau$ with $(1+\tau)^p(1-c^p)<1$.
(AML$_p$)$\Rightarrow$(P$_p$): $A_i(\tau)$ shrinks as $\tau$ decreases, so (AML$_p$) persists, with the same $\varepsilon,c$, for every smaller $\tau$;
take $\tau$ with $(1-\tau)^{-p}(1-c)\le1-\frac c2$ and then $\varepsilon'\le\varepsilon$ with $\frac{2\varepsilon'}{p\tau^{p-2}}\le\frac c4$. By (i)–(ii),
$\sum_i\lVert D_ig\rVert_p^p\le(1-\frac c4)n\lVert g\rVert_p^p$ for $k\le\varepsilon' n$, and $\lVert\Delta g\rVert_p\le n^{1-1/p}(\sum_i\lVert D_ig\rVert_p^p)^{1/p}\le(1-\frac c4)^{1/p}n\lVert g\rVert_p$. $\square$

Remarks. (1) For $p=2m$ with $m$ odd, (AML$_p$) holds by Theorem thmH and (ii); for $m$ even it is open, and $m=2$ is the target.
(2) Since $A_i(\tau)\subset\{g\cdot g\circ\sigma_i<0\}$, $N_\tau\le b_g$, where $b_g(x)=\#\{i:\ g(\sigma_ix)\text{ and }g(x)\text{ have opposite signs}\}$ is the
sensitivity of the threshold function $\operatorname{sgn}g$ at $x$. Hence the following *sign-sensitivity bound* is sufficient for (AML$_p$):
(SS$_p$) $\mathbb E[\lvert g\rvert^p\,b_g]\le(1-c)\,n\,\mathbb E\lvert g\rvert^p$ for $g\in\mathcal P^n_k$, $k\le\varepsilon n$. It is a $\lvert g\rvert^p$-weighted average-sensitivity bound
for polynomial threshold functions of degree $\le\varepsilon n$.
(3) The direction (P$_p$)$\Rightarrow$(AML$_p$) and (ii) hold for every real $p\ge2$. The direction (AML$_p$)$\Rightarrow$(P$_p$) uses Lemma 6.1,
i.e. that $\lvert E_ig\rvert^{p-2}(D_ig)^2$ is dominated by $\lvert D_i\varphi(g)\rvert^2$ with $\varphi(g)=g^m$ a polynomial of degree $mk$. For non-even $p$ the natural
substitute $\varphi(g)=g\lvert g\rvert^{p/2-1}$ satisfies the same pointwise bound ($\lvert D_i\varphi(g)\rvert\ge\frac p4\lvert E_ig\rvert^{p/2-1}\lvert D_ig\rvert$, by writing
$\varphi(E+D)-\varphi(E-D)=\frac p2\int_{-D}^{D}\lvert E+s\rvert^{p/2-1}ds$), but $\mathcal E(\varphi(g))$ is controlled only through $\mathbb E[(\Delta g)\,g\lvert g\rvert^{p-2}]$
(Stroock–Varopoulos), which is circular. So the reformulation is proved only at even $p$.

## 7. The missing lemma at $p=4$, with evidence

By Theorem 6.2 (or 3.1) and Proposition 4.1, Problem prob:L1 at $p=4$ is equivalent to:

**Missing Lemma (AML$_4$) [open].** There are $\varepsilon,\tau,c>0$ such that for all $n$ and all real $g$ of degree $\le\varepsilon n$ with
$\lVert g\rVert_6\ge\frac12(3\varepsilon)^{-1/6}\lVert g\rVert_4$:
$$\mathbb E\big[g^4\,N_\tau\big]\le(1-c)\,n\,\mathbb E\big[g^4\big].$$
(Flat $g$, $\lVert g\rVert_6<\frac12(3\varepsilon)^{-1/6}\lVert g\rVert_4$, satisfy prob:L1 with $c=\frac12$ by Proposition 4.1; non-flat $g$ satisfying (AML$_4$) satisfy it by
Theorem 6.2(i)–(ii) after shrinking $\varepsilon$, which keeps the non-flat class inside the old one.)
This is not logically weaker than prob:L1 at $p=4$; it is the localized form: a counterexample must be non-flat **and** put almost all of its
$L^4$ mass on points where almost every direction reverses the sign and nearly the value of $g$. The stronger statement (SS$_4$) (Remark 6.2(2))
is a concrete combinatorial target: the $g^4$-weighted sensitivity of $\operatorname{sgn}g$ is at most $(1-c)n$.

*Evidence for.* (a) Characters $w_S$ have $N_\tau\equiv b_g\equiv\lvert S\rvert\le k$, and the small-cube maxima of conj:infl at $p=4$ are characters (§5).
(b) The off-antipodal part is controlled at every even $p$ (Lemma 6.1, Theorem 6.2(i)) and the flat case is proved (Proposition 4.1).
(c) Lemma loc applied after the measure-preserving maps $x\mapsto x\circ y$ ($y\in\Omega_n$), which preserve $\mathcal P^n_k$ and the
$L^p$ norm: for every $y$, at most the fraction $2e^{a_pk-b_ps^2/(2n)}$ of the $\lvert g\rvert^p$-mass lies in $\{\lvert\langle x,y\rangle\rvert\ge s\}$ (informative for
$\varepsilon<b_p/(2a_p)$, about $0.064$ at $p=4$), so no Hamming ball of radius $\frac n2-O(\sqrt{\varepsilon}\,n)$ carries a fixed fraction of the mass. (d) For fixed degree, the uniform-measure average sensitivity of degree-$k$ threshold
functions is known to be $o(n)$ (published bounds have the form $2^{O(k)}n^{1-1/O(k)}$; I did not re-check the exact exponents); this covers neither
$k\asymp\varepsilon n$ nor the weight $\lvert g\rvert^p$.
(e) Numerics: constructor B's symmetric runs at $p=4$ ($\lVert\Delta g\rVert_4/(n\lVert g\rVert_4)\le0.802$, no counterexample), §5 here, and §9 below.
(f) Numerics [numerical] (`code_C/sym_antipodal.py`, output `code_C/sym_antipodal_p4.txt`, importing constructor B's basis read-only): at the
symmetric maximisers of $\lVert\Delta g\rVert_4/\lVert g\rVert_4$ for $n\in\{100,200\}$, $k/n\in[0.025,0.2]$, the weighted antipodal fraction
$\mathbb E[g^4N_\tau]/(n\mathbb Eg^4)$ is $\le5\cdot10^{-4}$ for $\tau\le0.5$ and the weighted sign sensitivity $\mathbb E[g^4b_g]/(n\mathbb Eg^4)$ is $\le0.003$, while
$\lVert\Delta g\rVert_4/(n\lVert g\rVert_4)$ reaches $0.29$ (at $k/n=0.2$); the off-antipodal part is $\le0.021$ against the bound $2k/(p\tau^{p-2}n)\le1.11$ of
Theorem 6.2(i). For symmetric $g$, antipodality means sign alternation between adjacent Hamming levels, which these near-maximisers do not show.
(g) For symmetric $g=G(\#\{i:x_i=-1\})$, $G$ has at most $k$ real roots, so $b_g$ vanishes outside at most $2k$ Hamming levels and
$\mathbb E[\lvert g\rvert^pb_g]\le n\cdot(\text{the }\lvert g\rvert^p\text{-mass of those levels})$; (SS$_p$) for symmetric $g$ thus says that the levels adjacent to the
sign changes of $G$ do not carry almost all of the mass. The weight is essential, by the next item.

*The weight $\lvert g\rvert^p$ is essential.* **Proposition 7.1 [proved].** Let $n$ be even, $m\ge1$, and $G(j)=\prod_{l=-m}^{m-1}(j-\frac n2-l-\frac12)$, $g(x)=G(\#\{i:x_i=-1\})$,
so $\deg g\le2m$. Then $b_g(x)=n$ whenever $\lvert\#\{i:x_i=-1\}-\frac n2\rvert\le m-1$, hence the uniform average $\mathbb E[b_g]\ge(1-2e^{-2m^2/n})\,n$.
*Proof.* For $j\in[\frac n2-m+1,\frac n2+m-1]$ both $j-\frac12$ and $j+\frac12$ are roots of $G$, all simple, so $G(j\pm1)G(j)<0$ and every direction changes the
sign; Hoeffding bounds the measure of the complement. $\square$

So with degree $O(\sqrt{n\log(1/\delta)})$ the *unweighted* sign sensitivity exceeds $(1-\delta)n$: (SS$_p$) is false for the uniform measure, and any proof of
(SS$_p$) or (AML$_p$) must use that the low-degree constraint pushes the $\lvert g\rvert^p$-mass away from regions of dense sign changes. For these $G$ it does so
completely [numerical] (`code_C/alternating.py`, output `code_C/alternating.txt`): at $n=400$, $p=4$, degree $2m\in\{10,\dots,80\}$, $\mathbb E[b_g]/n$ rises from
$0.38$ to $0.9999$, while $\mathbb E[g^4b_g]/(n\mathbb Eg^4)$ and $\mathbb E[g^4N_\tau]/(n\mathbb Eg^4)$ are $0$ to four digits, the $g^4$-mass inside the alternation window is
$\le10^{-41}$, and $\lVert\Delta g\rVert_4/(n\lVert g\rVert_4)\le0.15$ (similarly at $n=1600$ and at $p=2$). The reason is that $\lvert G\rvert$ grows like $e^{\Theta(m)}$ off the window
of its roots, while the binomial weight decays only like $e^{-O(m^2/n)}$ there.

*Evidence against, or delicacy.* (a) Proposition prop:linf(iii): $B_\infty(n,k)=n$ already for $k\ge\frac\pi2\sqrt n$. If $\lVert\Delta g\rVert_\infty=n\lVert g\rVert_\infty$
and $x_0$ maximizes $\lvert\Delta g\rvert$, then all $D_ig(x_0)$ equal $\pm\lVert g\rVert_\infty$ with one sign, so $g(\sigma_ix_0)=-g(x_0)$ for **every** $i$: full
antipodality at a point of maximal $\lvert g\rvert$ occurs at degree $O(\sqrt n)$. (AML$_4$) asserts that this cannot carry a fixed fraction of
the $L^4$ mass. (b) The analogue fails at $p=1$ (Ivanisvili–Vershynin–Xie), and at $p=\infty$ by (a). (c) The sharp numerical-range bound fails (§5),
so any proof must lose a constant, and Corollary 2.3 identifies the loss as $\frac34\mathcal E(g^2)$. (d) An unrefereed 2026 note claims a failure for
$1<p<2$; it is not used here. By Proposition propJ (a positive answer at $q$ gives one at $3q$), a failure at $q\in(1,2)$ would not decide $p=4$,
while a counterexample at $p=4$ would give a failure at $q=4/3$.

## 8. All $p>2$ and $2<p<6$: what is proved

Let $\mathcal Q=\{2\}\cup\{2m:\ m\ \text{odd}\}=\{2,6,10,14,\dots\}$. For $q\in\mathcal Q$, $\sum_i\lVert D_ig\rVert_q^q\le\frac q2\,k\,\lVert g\rVert_q^q$ on $\mathcal P^n_k$
($q=2$: $\mathcal E(g)\le k\lVert g\rVert_2^2$; $q=2m$, $m$ odd: Theorem thmH).

**Proposition 8.1 (flat dichotomy for every $p>2$) [proved].** Let $p>2$, $p\notin\mathcal Q$, let $q_0<p<q_1$ be consecutive in $\mathcal Q$, and put
$\alpha=\frac{q_1-p}{q_1-q_0}$, $\beta=\frac{p-q_0}{q_1-q_0}$, $F_p(g)=\lVert g\rVert_{q_0}^{q_0\alpha}\lVert g\rVert_{q_1}^{q_1\beta}/\lVert g\rVert_p^p\ (\ge1)$. For $g\in\mathcal P^n_k$,
$$\sum_i\lVert D_ig\rVert_p^p\le\Big(\frac{q_0}2\Big)^\alpha\Big(\frac{q_1}2\Big)^\beta k\,F_p(g)\,\lVert g\rVert_p^p,\qquad
\lVert\Delta g\rVert_p\le\Big(\frac{q_1}2\,\frac knF_p(g)\Big)^{1/p}n\lVert g\rVert_p .$$
So prob:L1 at $p$ holds on every class $\{F_p\le A\}$ (take $\varepsilon<2/(q_1A)$), and a counterexample family must have $F_p(g)\ge\frac{2(1-c)^p}{q_1\varepsilon}$.
For $2<p<6$: $\sum_i\lVert D_ig\rVert_p^p\le3^{(p-2)/4}k\,\lVert g\rVert_2^{(6-p)/2}\lVert g\rVert_6^{3(p-2)/2}$.
*Proof.* $q_0\alpha+q_1\beta=p$ and $\alpha+\beta=1$; Hölder gives $\mathbb E\lvert D_ig\rvert^p\le(\mathbb E\lvert D_ig\rvert^{q_0})^\alpha(\mathbb E\lvert D_ig\rvert^{q_1})^\beta$ and then
$\sum_ia_i^\alpha b_i^\beta\le(\sum a_i)^\alpha(\sum b_i)^\beta$; $F_p\ge1$ is the log-convexity of $q\mapsto\log\mathbb E\lvert g\rvert^q$. The second bound is Hölder over $i$. $\square$

For $p=4$, Proposition 8.1 is Proposition 4.1. For $2<p<6$, $p\ne4$, Theorem 6.2 is not available (Remark 6.2(3)): the off-antipodal part is
not controlled, and I have no reformulation sharper than Proposition 8.1 and the numerical-range form of constructor B §6.3.

*A conditional route [conditional on (KS), which is open; plausibility unclear].* (KS): there is $C$ such that every $g\in\mathcal P^n_k$ and every
$t>0$ admit $g=g_0+g_1$ with $g_0,g_1\in\mathcal P^n_{Ck}$ and $\lVert g_0\rVert_2+t\lVert g_1\rVert_6\le C\,K(t,g;L^2,L^6)$. Under (KS), the map
$g\mapsto(D_ig)_{i\le n}$, bounded $\mathcal P^n_{Ck}\cap L^2\to L^2(\Omega_n\times[n])$ with norm $\sqrt{Ck}$ and $\mathcal P^n_{Ck}\cap L^6\to L^6(\Omega_n\times[n])$
with norm $(3Ck)^{1/6}$, interpolates (real method, $(L^2,L^6)_{\theta,p}=L^p$ with constants independent of the measure space) to
$\sum_i\lVert D_ig\rVert_p^p\le C_pk\lVert g\rVert_p^p$ for $2<p<6$, i.e. conj:infl with a constant, hence prob:L1 for $2<p<6$. (KS) asks for
near-optimal truncations inside low-degree spaces; the low-degree projection is unbounded on $L^p$, so (KS) is a reformulation of the difficulty,
not a way around it.

*Other routes tried [failed].* (1) Hypercontractivity plus Proposition 4.1: (F3) gives $\lVert g\rVert_6/\lVert g\rVert_4\le5^{k/2}$, hence prob:L1 at $p=4$
whenever $3k\cdot5^{3k}\le(1-c)^6n$, i.e. only for $k\le(1-o(1))\log n/(3\log5)$, far below the Bernstein range $(n/20)^{3/4}$ of the paper.
(2) Since $\lvert\Delta g\rvert\le\sqrt n\,(\sum_i(D_ig)^2)^{1/2}$, it would suffice to have $\lVert(\sum_i(D_ig)^2)^{1/2}\rVert_p\le\sqrt{\eta n}\,\lVert g\rVert_p$, $\eta<1$; the
dimension-free Riesz-transform inequalities on the cube compare this square function with $\lVert\Delta^{1/2}g\rVert_p$, and what is then needed is a
Bernstein bound for $\Delta^{1/2}$ on $\mathcal P^n_k$ in $L^p$ of the same strength as the problem. (3) Bounds for smoothed functions $T_\rho g$
are available, but returning to $g$ costs the norm of $T_\rho^{-1}$ on $\mathcal P^n_k$, which is $\ge\rho^{-k}$. (4) Weighted versions of the power
trick (Proposition 4.4) always contain $\mathbb E[g^6]$ and need flatness.

## 9. Symmetric fallback (prob:sym): reduction to a continuous weighted Bernstein inequality

Let $w(t)=\frac{\Gamma(n+1)}{\Gamma(t+1)\Gamma(n-t+1)}2^{-n}$ on $[0,n]$, so $w(j)=w_j=\binom nj2^{-n}$; $\log w$ is concave because $\log\Gamma$ is convex.
For a real polynomial $G$ let $g(x)=G(\#\{i:x_i=-1\})$ (every symmetric $g\in\mathcal P^n_k$ has this form with $\deg G\le k$).

**Lemma 9.1 [proved].** For every real polynomial $G$ and $1\le p<\infty$: $\ \lVert D_1g\rVert_p^p\le2^{1-p}\int_0^n\lvert G'(t)\rvert^p\,w(t)\,dt$.
*Proof.* $\lvert D_1g\rvert=\frac12\lvert G(j+1)-G(j)\rvert$ with $j\sim\mathrm{Bin}(n-1,\frac12)$, so $\lVert D_1g\rVert_p^p=2^{-p}\sum_{j=0}^{n-1}w'_j\lvert G(j+1)-G(j)\rvert^p$,
$w'_j=\binom{n-1}j2^{1-n}=\frac{2(n-j)}nw_j$. Since $w_{j+1}/w_j=\frac{n-j}{j+1}$, $w'_j=2\max\{\frac{n-j}n,\frac{j+1}n\}\min\{w_j,w_{j+1}\}\le2\min\{w_j,w_{j+1}\}\le2w(t)$
for $t\in[j,j+1]$ (log-concavity). With $\lvert G(j+1)-G(j)\rvert^p\le\int_j^{j+1}\lvert G'\rvert^p$ (Hölder), sum over $j$. $\square$

**Corollary 9.2 [proved].** Fix $1<p<\infty$. Suppose
(WB$'_p$) there are $\varepsilon>0$, $\theta<1$ with $\int_0^n\lvert G'\rvert^pw\,dt\le\theta\,2^{p-1}\sum_{j=0}^n\lvert G(j)\rvert^pw_j$ for all $n$ and all real $G$ of degree $\le\varepsilon n$.
Then prob:sym holds at $p$ with $(\varepsilon,\,c=1-\theta^{1/p})$. If the right side can be taken to be $A^p(k/n)^{p/2}\sum_j\lvert G(j)\rvert^pw_j$, then
$\lVert D_1g\rVert_p\le2^{1/p-1}A\sqrt{k/n}\,\lVert g\rVert_p$, which is constructor B's (L2)$_p$.
*Proof.* $\lVert\Delta g\rVert_p\le\sum_i\lVert D_ig\rVert_p=n\lVert D_1g\rVert_p$ by symmetry, and Lemma 9.1. $\square$

So the lattice issue that constructor B flags for (L2)$_p$ disappears from the derivative side: what remains is a weighted Bernstein inequality
for polynomials of degree $\varepsilon n$ against the log-concave varying weight $w\approx e^{-nV}$ (continuous derivative on the left, lattice
norm on the right), needed only with a constant $\theta<1$. It splits into a continuous Bernstein inequality $\int\lvert G'\rvert^pw\le B^p\int\lvert G\rvert^pw$
and a Marcinkiewicz–Zygmund bound $\int\lvert G\rvert^pw\le M\sum_j\lvert G(j)\rvert^pw_j$. In the bulk the second follows from the first: on $[j,j+1]$,
$\lvert G(t)\rvert^p\le2^{p-1}(\lvert G(j)\rvert^p+\int_j^{j+1}\lvert G'\rvert^p)$ and $w(t)\le e^{1/2}\max\{w_j,w_{j+1}\}$, because a concave function exceeds the
larger endpoint value by at most a quarter of the drop of its slope, here $(\log w)'(j)-(\log w)'(j+1)=\frac1{n-j}+\frac1{j+1}\le2$. Near the ends of
$[0,n]$, where $\max\{w_j,w_{j+1}\}/\min\{w_j,w_{j+1}\}\asymp n$, a continuous analogue of Lemma loc is needed. The continuous inequality belongs to the
theory of weighted polynomials with varying weights; I have not checked which $L^p$ forms are available in the literature, so nothing is
claimed from it. [open]

*Numerics [numerical]* (`code_C/sym_cont.py`, output `code_C/sym_cont_p4.txt`; $p=4$; basis orthonormal for $w^{2/p}$ on the lattice, computed in
mpmath, polynomials evaluated off the lattice by the three-term recurrence; 6-point Gauss–Legendre on every $[j,j+1]$; L-BFGS-B, lower bounds):

| $n$ | $k$ | $k/n$ | $\max$ WB$'$ $/2^{p-1}$ (need $<1$) | $\max$ WB$'/(k/n)^2$ | $\max$ WB$/(k/n)^2$ (continuous) | $\max$ MZ | Lemma 9.1 ratio at WB$'$ maximiser |
|---|---|---|---|---|---|---|---|
| 120 | 3, 6, 12, 24 | .025, .05, .1, .2 | .0004, .0016, .0086, .0953 | 4.84, 5.17, 6.88, 19.06 | 4.84, 5.17, 6.88, 19.13 | 1.0000 | .48, .45, .38, .21 |
| 200 | 5, 10, 20, 40 | .025, .05, .1, .2 | .0004, .0016, .0090, .1124 | 4.71, 5.17, 7.23, 22.48 | 4.71, 5.17, 7.23, 22.49 | 1.0000 | .48, .45, .36, .18 |

Reading: (WB$'_4$) holds with a large margin in every run ($\le0.11$ against the needed $<1$). For $k/n\le0.05$ the normalized constant is stable in $n$
($\lVert G'\rVert_{L^4(w)}\approx1.5\sqrt{k/n}\,\lVert G\rVert_{L^4(w)}$, Freud-type scaling); at $k/n=0.2$ it grows with $n$ (19.1 to 22.5), and at the maximiser the
lattice difference is much smaller than the continuous derivative (ratio $0.18$–$0.21$): an end effect. The route therefore needs $\varepsilon$ small,
which the problem allows.

## 10. Novelty remarks

Lemma 2.1, Proposition 2.2, Lemma 6.1 and Lemma 9.1 are elementary identities and inequalities of the kind that is probably folklore; I know of no
source that states them in this form. Propositions 4.1 and 8.1 are immediate from Theorem thmH (version 2 of the paper) and Hölder.
Theorems 3.1 and 6.2 (the antipodal reformulation at even $p$, and the explanation of the power trick by the split into antipodal and
off-antipodal parts) are, as far as I know, not in the literature, but they are reformulations, not progress on the open problem. Proposition 4.3
is trivial. Nothing here uses the unrefereed 2026 note on $1<p<2$ or any unrefereed preprint. The status of Problem prob:L1 at $p=4$, $2<p<6$
($p\ne4$), and of prob:sym at $p=4$, is unchanged: open.

## 11. Ledger

| Item | Statement | Status | Where |
|---|---|---|---|
| L1 | $D_i(g^m)=\sum_{j\ \mathrm{odd}}\binom mj(E_ig)^{m-j}(D_ig)^j$; odd $m$: pure term, one sign; even $m$: vanishes on $\{g\circ\sigma_i=-g\}$ | [proved] | Lemma 2.1 |
| L2 | $\lVert g\rVert_4^4=\lVert E_ig\rVert_4^4+\lVert D_ig\rVert_4^4+\frac32\lVert D_i(g^2)\rVert_2^2$; summed form; $p=6$ analogue | [proved] | Prop. 2.2, Cor. 2.3 |
| L3 | prob:L1 at $p=4$ $\Leftrightarrow$ (b) $\Leftrightarrow$ (AV$_4$) $\Leftrightarrow$ (d) $\Leftrightarrow$ (e) $\Leftrightarrow$ (f), explicit constants | [proved] | Thm. 3.1 |
| L4 | Flat case at $p=4$; counterexamples need $\lVert g\rVert_6/\lVert g\rVert_4\ge(1-c)(3\varepsilon)^{-1/6}$, $k\ge\log\frac{(1-c)^6}{3\varepsilon}/(3\log5)$ | [proved] | Prop. 4.1, Cor. 4.2 |
| L5 | conj:infl at even $p$ for nonnegative Walsh coefficients | [proved] (trivial) | Prop. 4.3 |
| L6 | Localized power trick with a weight $v\ge0$ | [proved]; route [failed] (needs flatness) | Prop. 4.4 |
| L7 | $\lvert D_i(g^m)\rvert\ge m\lvert E_ig\rvert^{m-1}\lvert D_ig\rvert$; $\sum_i\mathbb E[(E_ig)^{2m-2}(D_ig)^2]\le\frac km\lVert g\rVert_{2m}^{2m}$ | [proved] | Lemma 6.1 |
| L8 | Every even $p$: prob:L1 $\Leftrightarrow$ (AML$_p$) (weighted count of antipodal directions $\le(1-c)n$); (SS$_p$) sufficient | [proved] | Thm. 6.2 |
| L9 | Missing lemma (AML$_4$) on non-flat $g$ ($\Leftrightarrow$ prob:L1 at $p=4$) | open | §7 |
| L10 | Every $p>2$: prob:L1 on $\{F_p\le A\}$; counterexamples have $F_p\ge2(1-c)^p/(q_1\varepsilon)$ | [proved] | Prop. 8.1 |
| L11 | conj:infl and prob:L1 for $2<p<6$ | [conditional on (KS)], (KS) open | §8 |
| L12 | $\lVert D_1g\rVert_p^p\le2^{1-p}\int_0^n\lvert G'\rvert^pw$ for symmetric $g$ | [proved] | Lemma 9.1 |
| L13 | prob:sym at $p$ $\Leftarrow$ (WB$'_p$) with any $\theta<1$; (L2)$_p$ $\Leftarrow$ (WB$'_p$) with $A^p(k/n)^{p/2}$ | [proved]; (WB$'_p$) open | Cor. 9.2 |
| L14 | Sharp numerical-range bound fails for $k\ge2$; conj:infl ratio 1 at $p=4$ on $n\le8$ | [numerical] | §5 |
| L15 | (WB$'_4$) margin $\le0.11$ for $n\le200$, $k/n\le0.2$; Freud scaling for $k/n\le0.05$; end effect at $k/n=0.2$ | [numerical] | §9 |
| L15a | Symmetric near-maximisers of $\lVert\Delta g\rVert_4/\lVert g\rVert_4$ ($n\le200$, $k/n\le0.2$): antipodal fraction $\le5\cdot10^{-4}$, sign sensitivity $\le0.003$ | [numerical] | §7(f) |
| L15b | Degree-$2m$ symmetric alternating $g$: unweighted sign sensitivity $\ge(1-2e^{-2m^2/n})n$, so (SS$_p$) needs the weight $\lvert g\rvert^p$ | [proved] | Prop. 7.1 |
| L15c | For those $g$ the $g^4$-weighted sensitivity is $0$ to four digits ($n\le1600$) | [numerical] | §7 |
| L15d | Lemma 6.1 and Theorem 6.2(i)–(ii) checked on random $g$, $n\le8$ (`code_C/check_thm62.py`): pointwise bound tight (ratio $1.0000$), sums within bounds | [numerical] | `code_C/check_thm62.txt` |
| L16 | Substitutes for the even power trick tried (weighted power trick, hypercontractivity plus Hölder, Riesz transforms, $T_\rho$-smoothing) | [failed] | §4, §8 |
