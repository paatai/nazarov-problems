# Blind reconstruction — two-point-bellman (level 1)

**Role.** Blind reconstructor, **level 1**: I received only the hypotheses and the claimed conclusions T1–T3 (plus the
permitted level-1 hint for T2(i): "(29) with $a=0$, $b=y$ gives $2M(x,y)\ge M(x,2y)+M(x,0)$").
**Read:** `targets/ROLES.md`, `NOTE.md` §§1–3 only, `problems/N209-*/problem.tex`, `data/src/P120/ivanisvili2017.tex`.
**Not read:** `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any audit file. Hence the "compare with the written proof"
step of the protocol is left to the coordinator; everything below was reconstructed independently.
**Code:** `code_blind/` (numerics are evidence only; every claim below is proved without them).

**Summary of verdicts (level 1).**

| claim | verdict | key idea |
|---|---|---|
| T1 (i) | VALID (in fact with the sharper right side $2(\mathbb Ef)_+^2$) | $\mathbb E\lvert\nabla f\rvert^2\ge 2\operatorname{Var}f-W_1(f)$ and $W_1(f)\le\frac12(\lVert f_+\rVert_2+\lVert f_-\rVert_2)^2$ |
| T1 (ii) | VALID | $\int S(g)^2=\operatorname{Var}g$, so the functional is $\frac14\int g_+^2-\int g_-^2+p^2$; one tall narrow spike |
| T1 (iii) | VALID | dyadic Bellman induction under (25), and (29) ⟹ (25) |
| T2 (i) | VALID (for every $\Lambda$) | explicit self-similar finite two-point tree whose value $T_N$ obeys $T_N=\alpha+\rho T_{N-1}$ with $\rho>1$, $\alpha/(\rho-1)>\Lambda$ |
| T2 (ii) | VALID, threshold $\Lambda\ge\pi/2$ confirmed in the present normalisation | self-contained semigroup proof of $\mathbb E\lvert f-\mathbb Ef\rvert\le\frac\pi2\mathbb E\lvert\nabla f\rvert$ |
| T3 | VALID | concatenation (the first relaxed component absorbs the move $(a,b)$) + vector form of (29) along the coordinate filtration |

Consequently (T1 or T2 alone) the answer to N209 as restated (real-valued $M$) is **NO**.

---

## 0. Conventions and tools

Cube $\{-1,1\}^n$, uniform $\mathbb E$, $\partial_jf(x)=\frac12(f(x)-f(S_jx))$, $|\nabla f|^2=\sum_j(\partial_jf)^2$.
Walsh functions $w_S(x)=\prod_{i\in S}x_i$, $f=\sum_S\hat f(S)w_S$. Since $w_S(S_jx)=-w_S(x)$ for $j\in S$ and $=w_S(x)$ otherwise,
$\partial_jw_S=\mathbf 1_{j\in S}\,w_S$, hence

$$\mathbb E|\nabla f|^2=\sum_S|S|\,\hat f(S)^2 .\tag{0.1}$$

$\mathcal F_j=\sigma(x_1,\dots,x_j)$, $f_j=\mathbb E[f\mid\mathcal F_j]$, $\Delta_jf=f_j-f_{j-1}$.

**Two-point trees.** A finite two-point tree of depth $N$ started at $(x,y)\in\mathbb R\times[0,\infty)$ consists of
predictable parameters $a_k=a_k(\epsilon_1,\dots,\epsilon_k)$, $b_k=b_k(\epsilon_1,\dots,\epsilon_k)$ ($0\le k<N$), with
$\epsilon_i$ i.i.d. fair signs, and states
$$(X_0,Y_0)=(x,y),\qquad X_{k+1}=X_k+\epsilon_{k+1}a_k,\qquad Y_{k+1}=\sqrt{a_k^2+(Y_k+\epsilon_{k+1}b_k)^2}.$$
The move $a=b=0$ maps a state to itself on both branches ("freezing"), so branches of unequal length are allowed.
Its value is $\mathbb E\,\widetilde O(X_N,Y_N)$.

**Lemma 0.1 (tree lemma).** If $M:\mathbb R\times[0,\infty)\to(-\infty,+\infty]$ satisfies (29) and $M\ge\widetilde O$, then
for every finite tree started at $(x,y)$: $\mathbb E\,\widetilde O(X_N,Y_N)\le\mathbb E\,M(X_N,Y_N)\le M(x,y)$.

*Proof.* (29) at the node $(X_k,Y_k)$ with parameters $(a_k,b_k)$ is exactly
$\mathbb E[M(X_{k+1},Y_{k+1})\mid\epsilon_1..\epsilon_k]\le M(X_k,Y_k)$. Take expectations and induct on $k$ (finite averages
of elements of $(-\infty,+\infty]$, no $\infty-\infty$ issue). Finally $M\ge\widetilde O$. ∎

**Lemma 0.2 (dyadic version).** If $U:\mathbb R\times[0,\infty)\to\mathbb R$ satisfies (25) and $U\ge O$, then
$\int_0^1O(g,S(g))\le U(\int_0^1g,0)$ for every finite dyadic martingale $g$.

*Proof.* Let $g$ be a step function on dyadic intervals of rank $N$, $g_k$ its conditional expectations and
$S_k^2=\sum_{i<k}(g_{i+1}-g_i)^2$ ($S_0=0$, $S_N=S(g)$). On a dyadic interval $I$ of rank $k$, $g_k\equiv p_I$, $S_k\equiv q_I$
are constant, and on the two halves $g_{k+1}=p_I\pm a_I$, $S_{k+1}=\sqrt{q_I^2+a_I^2}$. So $(g_k,S_k)_{k\le N}$ (Lebesgue
measure, halves = fair signs) is a two-point tree with $b\equiv0$, and the proof of Lemma 0.1 uses (29) only at $b=0$, i.e. (25). ∎

**Lemma 0.3 (monotonicity in $y$).** Let $M:\mathbb R\times[0,\infty)\to(-\infty,+\infty]$ satisfy (29) and be bounded below
on bounded sets (true if $M\ge\widetilde O$ with $\widetilde O$ continuous). Fix $x$ and put $\phi(t)=M(x,|t|)$, $t\in\mathbb R$.
Then either $\phi\equiv+\infty$, or $\phi$ is a real-valued concave even function. In both cases $y\mapsto M(x,y)$ is
non-increasing on $[0,\infty)$.

*Proof.* (29) with $a=0$ at $y=|t|$ reads $2\phi(t)\ge\phi(|t|+b)+\phi(|t|-b)$; using evenness of $\phi$ this is
$2\phi(t)\ge\phi(t+b)+\phi(t-b)$ for all $t,b\in\mathbb R$ (for $t<0$ replace $b$ by $-b$). If $\phi(t_0)=+\infty$, then for any
$t$, with $b=t_0-t$: $2\phi(t)\ge\phi(t_0)+\phi(2t-t_0)=+\infty$ since $\phi>-\infty$; so $\phi\equiv+\infty$. Otherwise $\phi$ is
real, midpoint concave, and bounded below on bounded intervals, so $-\phi$ is midpoint convex and locally bounded above; by the
Bernstein–Doetsch theorem (a midpoint-convex function on an open interval that is bounded above on a nonempty open subinterval is
convex and continuous) $\phi$ is concave. An even concave function on $\mathbb R$ is non-increasing on $[0,\infty)$. ∎

**Lemma 0.4 (vector form of (29)).** Under the hypotheses of Lemma 0.3, for $x,a\in\mathbb R$ and
$\mathbf y,\mathbf b\in\mathbb R^m$,
$$\tfrac12\Big[M\big(x+a,\sqrt{a^2+\|\mathbf y+\mathbf b\|^2}\big)+M\big(x-a,\sqrt{a^2+\|\mathbf y-\mathbf b\|^2}\big)\Big]\le M(x,\|\mathbf y\|).$$

*Proof.* Let $s_\pm=\|\mathbf y\pm\mathbf b\|$, $y'=\frac{s_++s_-}2\ge0$, $b'=\frac{s_+-s_-}2$, so $y'\pm b'=s_\pm$. Scalar (29) at
$(x,y')$ gives LHS $\le M(x,y')$, and $y'\ge\|\mathbf y\|$ by the triangle inequality, so $M(x,y')\le M(x,\|\mathbf y\|)$ by
Lemma 0.3. (This is the source's Corollary 2.3 argument; Lemma 0.3 shows its footnote's monotonicity hypothesis is automatic.) ∎

---

## T1. $\widetilde O(x,y)=\frac54x_+^2-y^2$

### T1(i) — VALID (stronger form)

**Theorem T1(i).** For all $n$ and $f:\{-1,1\}^n\to\mathbb R$, with $\mu=\mathbb Ef$:
$$\mathbb E\big[\tfrac54f_+^2-|\nabla f|^2\big]\le 2\mu_+^2\;\le\;3\mu_+^2+\tfrac12\mu_-^2 .$$
Moreover, if $\mu=0$ then $\mathbb E|\nabla f|^2\ge\frac43\,\mathbb Ef_+^2$.

*Proof.* Write $u=f_+$, $w=f_-$ ($f=u-w$, $u,w\ge0$), $U=\|u\|_2$, $W=\|w\|_2$, so $\mathbb Ef^2=U^2+W^2$. Let
$W_1=\sum_i\hat f(\{i\})^2$.

*Step 1 (spectral).* By (0.1), $\mathbb E|\nabla f|^2\ge\sum_{|S|=1}\hat f(S)^2+2\sum_{|S|\ge2}\hat f(S)^2
=2\sum_{S\ne\emptyset}\hat f(S)^2-W_1=2(U^2+W^2-\mu^2)-W_1$.

*Step 2 (level-1 weight).* If $W_1>0$ put $\ell=\sum_i a_ix_i$ with $a_i=\hat f(\{i\})/\sqrt{W_1}$; then $\mathbb E\ell^2=1$,
$\sqrt{W_1}=\mathbb E[f\ell]$, and $\ell\overset d=-\ell$ (the map $x\mapsto-x$ preserves the uniform measure), so
$\mathbb E\ell_+^2=\mathbb E\ell_-^2=\frac12$. Since $u,w\ge0$:
$\mathbb E[f\ell]=\mathbb E[u\ell]-\mathbb E[w\ell]\le\mathbb E[u\ell_+]+\mathbb E[w\ell_-]\le\frac{U}{\sqrt2}+\frac W{\sqrt2}$
(Cauchy–Schwarz). Hence $W_1\le\frac12(U+W)^2$.

*Step 3.* Combining,
$$\tfrac54U^2-\mathbb E|\nabla f|^2\le\tfrac54U^2-2U^2-2W^2+2\mu^2+\tfrac12(U+W)^2
=-\big(\tfrac U2-W\big)^2-\tfrac12W^2+2\mu^2\le2\mu^2 .$$
*Step 4 ($\mu\le0$).* Put $g=f-\mu$ ($\mathbb Eg=0$, $|\nabla g|=|\nabla f|$). Since $\mu\le0$, $f_+=(g+\mu)_+\le g_+$, so by
Step 3 for $g$: $\mathbb E[\frac54f_+^2-|\nabla f|^2]\le\mathbb E[\frac54g_+^2-|\nabla g|^2]\le0$. Together:
$\le2\mu_+^2$.

*Mean-zero refinement.* For $\mu=0$, Steps 1–2 give $\mathbb E|\nabla f|^2\ge\frac32U^2-UW+\frac32W^2\ge\frac43U^2$ (minimum
over $W\ge0$ at $W=U/3$). ∎

*Remarks.* (1) The same proof works for $\widetilde O_c=c\,x_+^2-y^2$ for every $c\le\frac43$ (the quadratic form
$(c-\frac32)U^2+UW-\frac32W^2$ is $\le0$ iff $c\le\frac43$); $c=\frac54$ is one admissible choice with $c>1$.
(2) Lower bounds: $f\equiv\mu$ gives $\frac54\mu_+^2$; for $n=1$, $f=1+\frac53x_1$ gives $\frac54\cdot\frac{32}9-\frac{25}9=\frac53$,
so $\sup_{\mathbb Ef=1}\mathbb E[\frac54f_+^2-|\nabla f|^2]\in[\frac53,2]$; for $\mathbb Ef\le0$ the sharp right side is $0$.
Numerics (`code_blind/t1_cube_check.out`, $n\le6$) find exactly $1.666667$, $0$, and mean-zero ratio $1.6\ge\frac43$.

### T1(ii) — VALID

For a finite dyadic martingale, orthogonality of martingale differences gives $\int S(g)^2=\int g^2-(\int g)^2$. Hence with
$\int g=p$:
$$\int_0^1\widetilde O(g,S(g))=\tfrac54\!\int g_+^2-\int g^2+p^2=\tfrac14\!\int g_+^2-\int g_-^2+p^2 .$$
Take $K=|p|+1$ and $g=p+K(2^k\mathbf 1_{[0,2^{-k})}-1)$ (a step function on rank-$k$ dyadic intervals, $\int g=p$). For $k\ge1$:
on $[0,2^{-k})$, $g=p+K(2^k-1)\ge1$; elsewhere $g=p-K\le-1$. So $\int g_+^2=2^{-k}(p+K(2^k-1))^2\ge2^{-k}(K(2^k-1)-|p|)^2\to\infty$
while $\int g_-^2\le(K+|p|)^2$. The supremum is $+\infty$ for every $p$. ∎

### T1(iii) — VALID

If a real-valued $U\ge\widetilde O$ satisfied (25), Lemma 0.2 would give $\int\widetilde O(g,S(g))\le U(p,0)<\infty$ for all $g$
with $\int g=p$, contradicting (ii). Since (29) with $b=0$ is (25), no real-valued $M\ge\widetilde O$ satisfies (29). With (i),
$(\widetilde O,F)=(\frac54x_+^2-y^2,\;3x_+^2+\frac12x_-^2)$ (or $F=2x_+^2$) is a counterexample to N209. ∎

---

## T2. $\widetilde O(x,y)=|x|-\Lambda y$

### T2(i) — VALID (any $\Lambda>0$; the same argument works for any real $\Lambda$)

**Theorem T2(i).** If $M:\mathbb R\times[0,\infty)\to(-\infty,+\infty]$ satisfies (29) and $M\ge\widetilde O$, then
$M(0,y)=+\infty$ for every $y\ge0$. In particular no real-valued such $M$ exists.

*Proof (explicit trees).* Fix $\tau>0$, an integer $k\ge0$, and put $c=\sqrt{1+\tau^2}$. A **cycle** started at $(0,Y)$, $Y>0$:

1. move $a=\tau Y$, $b=0$: children $(\pm\tau Y,\,cY)$ (probability $\frac12$ each);
2. $k$ **doublings** (the hint): at $(x,y)$ use $a=0$, $b=y$; children $(x,2y)$ (continue) and $(x,0)$ (freeze: leaf);
3. at $(x,2^kcY)$, $x=\pm\tau Y$: move $a=x$, $b=-2^kcY$; children $(x+a,\sqrt{x^2+0})=(2x,|x|)$ (leaf) and
   $(0,\sqrt{x^2+4^{k+1}c^2Y^2})=(0,RY)$, $R=\sqrt{\tau^2+4^{k+1}(1+\tau^2)}$ (continuation).

Bookkeeping (both mirror branches are identical because $\widetilde O$ is even in $x$): leaves $(\pm\tau Y,0)$ have total
probability $1-2^{-k}$ and value $\tau Y$; leaves $(\pm2\tau Y,\tau Y)$ have total probability $2^{-k-1}$ and value
$(2-\Lambda)\tau Y$; the continuation point $(0,RY)$ is reached with total probability $2^{-k-1}$.

Let $\mathcal T_N(Y)$ be the tree "$N$ cycles, then freeze", with $\mathcal T_0(Y)$ the trivial tree (value
$\widetilde O(0,Y)=-\Lambda Y$). All moves and leaf values scale linearly in $Y$ and $\widetilde O$ is positively
1-homogeneous, so $\operatorname{val}\mathcal T_N(Y)=Y\,T_N$ with
$$T_0=-\Lambda,\qquad T_N=\alpha+\rho\,T_{N-1},\qquad \alpha=\tau\big(1-2^{-k-1}\Lambda\big),\quad
\rho=2^{-k-1}R=\sqrt{1+\tau^2+\tau^2 4^{-k-1}} .$$
Hence $T_N=\rho^N\big(\frac{\alpha}{\rho-1}-\Lambda\big)-\frac{\alpha}{\rho-1}$. Choose $\tau=\frac1{2\Lambda}$ and $k$ with
$2^{k+1}\ge4\Lambda$. Then $\alpha\ge\frac34\tau$, and $\sqrt{1+z}\le1+\frac z2$ gives
$\rho-1\le\frac{\tau^2(1+4^{-k-1})}2\le\frac58\tau^2$, so $\frac{\alpha}{\rho-1}\ge\frac6{5\tau}=\frac{12}5\Lambda>\Lambda$, while
$\rho>1$. Therefore $T_N\to+\infty$. (For $\Lambda\le0$ take any $\tau>0$, $k=0$: then $\alpha>0$, $T_0\ge0$, $\rho>1$.) By Lemma 0.1, $M(0,1)\ge T_N$ for all $N$, i.e. $M(0,1)=+\infty$; scaling the trees by
$y>0$ gives $M(0,y)=+\infty$, and (29) with $a=0$, $y=0$, $b=1$ gives $M(0,0)\ge M(0,1)$. ∎

*Cross-check.* `code_blind/t2_tree.py` builds these trees move by move from rule (29), enumerates all leaves (total probability
1) and reproduces the recursion to 12 digits; e.g. for $\Lambda=\pi/2$, $\tau=1/\pi$, $k=2$: $T_{10}\approx0.657$,
$T_{100}\approx467$.

*Remarks.* (1) Mechanism: the $b$-moves let the tree first spend gradient budget to move $x$ off $0$ cheaply (step 1 costs
only $\approx\frac{\tau^2}2Y$ in $y$ but gains $\tau Y$ in $|x|$), then the doublings dump the whole $y$-budget onto an
exponentially rare branch, where step 3 transfers it back to $x=0$ at almost no cost; the cycle renews with a net gain.
(2) The same tree shows: for **every** continuous, even-in-$x$, positively 1-homogeneous $\widetilde O$ with
$\widetilde O(1,0)>0$ there is no real-valued $M\ge\widetilde O$ satisfying (29) (then $\alpha\approx\tau\widetilde O(1,0)$
and $\alpha/(\rho-1)\approx2\widetilde O(1,0)/\tau\to\infty$).
(3) A shorter non-constructive variant: the least supersolution $V$ (tree value) is 1-homogeneous; with $v(s)=V(s,1)$ the hint
plus homogeneity gives $v(s)-s\ge v(s/2)-s/2$; step 3 gives $\liminf_{\sigma\downarrow0}v(\sigma)\ge v(0)$; step 1 gives
$v(\sigma)\le\sqrt{1-\sigma^2}\,v(0)$; together $v(0)+\sigma\le\sqrt{1-\sigma^2}\,v(0)$, impossible for small $\sigma>0$.

### T2(ii) — VALID; the constant $\pi/2$ is correct in the present normalisation

**Theorem ($L^1$ Poincaré).** For all $n$ and $f$: $\mathbb E|f-\mathbb Ef|\le\frac\pi2\,\mathbb E|\nabla f|$ (with
$\partial_jf=\frac12(f-f\circ S_j)$).

*Self-contained proof.* Let $P_t w_S=e^{-t|S|}w_S$, i.e. $P_tg(x)=\mathbb E_\xi\,g(x\xi)$ with $\xi_i$ i.i.d.,
$\mathbb P(\xi_i=1)=\frac{1+\rho}2$, $\rho=e^{-t}$ (coordinatewise product).

(a) For $g$ with $\|g\|_\infty\le1$ let $h=\sum_{S\ne\emptyset}\frac{\hat g(S)}{|S|}w_S=\int_0^\infty P_t(g-\mathbb Eg)\,dt$.
By Parseval and $\partial_jw_S=\mathbf 1_{j\in S}w_S$:
$\mathbb E[(f-\mathbb Ef)g]=\sum_{S\ne\emptyset}\hat f(S)\hat g(S)=\sum_j\mathbb E[\partial_jf\,\partial_jh]\le
\mathbb E\big[|\nabla f|\,|\nabla h|\big]$.

(b) Gradient bound. For $0<\rho<1$: $\partial_jP_tg(x)=\frac{\rho}{1-\rho^2}\mathbb E_\xi[(\xi_j-\rho)\,g(x\xi)]$ (check on
$w_S$: for $j\in S$ the right side is $\frac\rho{1-\rho^2}(1-\rho^2)\rho^{|S|-1}w_S=\rho^{|S|}w_S$, for $j\notin S$ it is 0).
For a unit vector $c\in\mathbb R^n$, since the $\xi_j-\rho$ are independent, centred, of variance $1-\rho^2$:
$\big|\sum_jc_j\partial_jP_tg(x)\big|\le\frac\rho{1-\rho^2}\,\mathbb E\big|\sum_jc_j(\xi_j-\rho)\big|\le\frac{\rho}{\sqrt{1-\rho^2}}$.
So $|\nabla P_tg|\le\frac{e^{-t}}{\sqrt{1-e^{-2t}}}$ pointwise and, by Minkowski,
$|\nabla h|\le\int_0^\infty\frac{e^{-t}\,dt}{\sqrt{1-e^{-2t}}}=\int_0^1\frac{du}{\sqrt{1-u^2}}=\frac\pi2$.

(c) Take $g=\operatorname{sign}(f-\mathbb Ef)$: $\mathbb E|f-\mathbb Ef|\le\frac\pi2\mathbb E|\nabla f|$. ∎

*Normalisation check.* The proof is written directly in the convention $\partial_jf=\frac12(f-f\circ S_j)$ (the one in which
$\partial_j w_S=w_S$ for $j\in S$ and $\sum_j\partial_j$ is the number operator); the source quotes Ben-Efraim–Lust-Piquard in
exactly this convention ("$\frac2\pi(\mathbb E|f-\mathbb Ef|^p)^{1/p}\le(\mathbb E|\nabla f|^p)^{1/p}$, $1\le p\le2$", TeX
l. 168, and "$T_p\ge\frac2\pi$", l. 650). For the un-halved difference $D_jf=f-f\circ S_j$ the constant would read $\pi/4$.
So for T2 the citation is not even needed.

*Consequence.* For $\Lambda\ge\pi/2$: $\mathbb E[|f|-\Lambda|\nabla f|]\le|\mathbb Ef|+\mathbb E|f-\mathbb Ef|-\frac\pi2\mathbb E|\nabla f|\le|\mathbb Ef|$.
Tight at constants: $f\equiv x$ gives equality, so $F(x)=|x|$ is the least admissible $F$. The exact threshold is
$K_1:=\sup_f\frac{\mathbb E|f-\mathbb Ef|}{\mathbb E|\nabla f|}=\sup_f\frac{\mathbb E|f|-|\mathbb Ef|}{\mathbb E|\nabla f|}\in[1,\frac\pi2]$
($n=1$ gives 1). Numerics (`code_blind/t2_l1_check.out`): exhaustive Boolean $f$ and local search for $n\le4$ give ratio $1$;
exhaustive sign $g$, $n\le4$, give $\max|\nabla L^{-1}g|\le1.0607<\pi/2$.

With T2(i): $(\widetilde O,F)=(|x|-\Lambda y,\;|x|)$, $\Lambda\ge\pi/2$, is a counterexample to N209 that is tight at constants.

---

## T3. The relaxed class — VALID

*Reading.* $n\ge0$ arbitrary; $f,G_0,\dots,G_n$ arbitrary real functions on $\{-1,1\}^n$ (no sign condition on $G_0$);
constraint $\mathbb E[G_j\mid\mathcal F_j]=\mathbb E[\partial_jf\mid\mathcal F_j]$ ($1\le j\le n$), $\mathbb EG_0=y\ge0$;
$\widetilde O$ continuous as in N209 (only "bounded below on bounded sets" is used, in (c)).

**Lemma T3.0.** $\mathbb E[\partial_jf\mid\mathcal F_j]=\Delta_jf$. *Proof.* Averaging over $x_{j+1},\dots,x_n$ commutes with
$S_j$, so $\mathbb E[\partial_jf\mid\mathcal F_j]=\frac12(f_j-f_j\circ S_j)$, and $f_{j-1}=\frac12(f_j+f_j\circ S_j)$. ∎
So the constraint is $\mathbb E[G_j\mid\mathcal F_j]=\Delta_jf$; e.g. $G_j=\partial_jf$ (cube) and $G_j=\Delta_jf$ (dyadic
square function) are admissible, with $G_0\equiv y$.

**(a) $\mathbf M\ge\widetilde O$:** $n=0$ (or $f\equiv x$, $G_0\equiv y$, $G_j\equiv0$) gives $\widetilde O(x,y)$.

**(b) $\mathbf M$ satisfies (29).** Given $x,a,b$, $y\ge0$, put $y_\pm=\sqrt{a^2+(y\pm b)^2}$ and take admissible pairs
$(f^\pm,G^\pm)$ for $(x\pm a,y_\pm)$; by appending dummy coordinates **at the end** (nothing depends on them, $G_j\equiv0$
there, $\Delta_jf=0$; the earlier constraints are unchanged) both live on $\{-1,1\}^n$. On $\{-1,1\}^{1+n}\ni(\epsilon,x')$ ($\epsilon$ the new **first** coordinate) set $f(\epsilon,x')=f^\epsilon(x')$,
$G_{j+1}(\epsilon,x')=G^\epsilon_j(x')$ for $j\ge1$, and on the branch $\epsilon$, with $\theta_\epsilon=G^\epsilon_0/y_\epsilon$:
$G_0=\theta_\epsilon\,(y+\epsilon b)$, $G_1=\theta_\epsilon\,\epsilon a$ (if $y_\epsilon=0$, i.e. $a=0=y+\epsilon b$, put
$G_0=G^\epsilon_0$, $G_1=0$). Then $\mathbb Ef=x$; $\Delta_1f=\epsilon a=\mathbb E[G_1\mid\mathcal F_1]$ because
$\mathbb E\theta_\epsilon=1$; $\mathbb EG_0=\frac12\sum_\epsilon(y+\epsilon b)=y$; the constraints for $j\ge2$ are those of
$(f^\epsilon,G^\epsilon)$; and $G_0^2+G_1^2=\theta_\epsilon^2y_\epsilon^2=(G_0^\epsilon)^2$, so $|G|=|G^\epsilon|$ on branch
$\epsilon$. Hence $\mathbb E\widetilde O(f,|G|)=\frac12\sum_\epsilon\mathbb E\widetilde O(f^\epsilon,|G^\epsilon|)$, and taking
suprema, $2\mathbf M(x,y)\ge\mathbf M(x+a,y_+)+\mathbf M(x-a,y_-)$ in $(-\infty,+\infty]$.

**(c) Leastness.** Let $M\ge\widetilde O$ satisfy (29) with values in $(-\infty,+\infty]$; it is locally bounded below, so
Lemmas 0.3–0.4 apply. Given an admissible pair with $\mathbb Ef=x$, $\mathbb EG_0=y$, put
$\Gamma^{(k)}=(\mathbb E[G_0\mid\mathcal F_k],\dots,\mathbb E[G_k\mid\mathcal F_k])\in\mathbb R^{k+1}$ and
$Z_k=(f_k,|\Gamma^{(k)}|)$; $Z_0=(x,y)$, $Z_n=(f,|G|)$. Conditionally on $\mathcal F_k$, with $\epsilon=x_{k+1}$:
$f_{k+1}=f_k+\epsilon a$, $\mathbb E[G_i\mid\mathcal F_{k+1}]=\mathbb E[G_i\mid\mathcal F_k]+\epsilon\beta_i$ ($i\le k$),
$\mathbb E[G_{k+1}\mid\mathcal F_{k+1}]=\Delta_{k+1}f=\epsilon a$, with $a,\beta_i$ $\mathcal F_k$-measurable (a function of
$x_1..x_{k+1}$ with zero $\mathcal F_k$-mean is $x_{k+1}$ times an $\mathcal F_k$-measurable function). Thus
$|\Gamma^{(k+1)}|^2=a^2+\|\Gamma^{(k)}+\epsilon\boldsymbol\beta\|^2$ and Lemma 0.4 gives
$\mathbb E[M(Z_{k+1})\mid\mathcal F_k]\le M(Z_k)$. Iterating, $\mathbb E\widetilde O(f,|G|)\le\mathbb EM(f,|G|)\le M(x,y)$;
so $\mathbf M\le M$. With (a), (b): $\mathbf M$ is the least such function. ∎

*Consequences.* N209 holds for $(\widetilde O,F)$ iff $\mathbf M(\cdot,0)\le F$; $\mathbf M$ dominates both the cube value
$\sup\mathbb E\widetilde O(f,\sqrt{y^2+|\nabla f|^2})$ and the dyadic value (27). For T1 and T2, $\mathbf M\equiv+\infty$
while the cube values are finite: in T1, $\mathbf M(p,0)=+\infty$ for all $p$ (by (ii), dyadic pairs), hence $\mathbf M\equiv+\infty$
by Lemma 0.3; in T2, $\mathbf M(0,\cdot)\equiv+\infty$ and (29) with $a=x$ gives
$2\mathbf M(x,y)\ge\mathbf M(2x,\cdot)+\mathbf M(0,\cdot)=+\infty$.

*Points for the hostile auditor.* (1) T3(b) uses the literal reading "no sign constraint on $G_0$"
($G_0=\theta_\epsilon(y+\epsilon b)$ may be negative); with a constraint $G_0\ge0$ the construction would need
monotonicity of $\mathbf M$ and was not checked. (2) Lemma 0.3 uses the Bernstein–Doetsch theorem (only for real-valued
$M(x,\cdot)$, locally bounded below). (3) T1(i) Step 2 is trivial when $W_1=0$. (4) T2(ii) does not depend on the
Ben-Efraim–Lust-Piquard citation. (5) T2(i) needs only finitely many applications of (29) per tree; no limit interchange
except $N\to\infty$ in the scalar bound $M(0,1)\ge T_N$.

---

## Numerical evidence (summary; details in `code_blind/*.out`)
- `t1_cube_check`: $n\le6$, multistart L-BFGS: $\sup_{\mathbb Ef=1}=1.666667\ (\le2)$, $\sup_{\mathbb Ef=-1}=0$,
  $\inf_{\mathbb Ef=0}\mathbb E|\nabla f|^2/\mathbb Ef_+^2=1.6\ (\ge\frac43)$.
- `t2_l1_check`: $n\le4$, ratio $\mathbb E|f-\mathbb Ef|/\mathbb E|\nabla f|\le1$; $\max|\nabla L^{-1}g|\le1.0607$.
- `t2_tree`: explicit trees, exact leaf enumeration agrees with the recursion; $T_N\to\infty$ for $\Lambda=\pi/2,5,50$.
- `t3_check`: 20000 random relaxed pairs ($n\le6$, random lifts $G_j=\Delta_jf+$ noise with zero $\mathcal F_j$-mean, random
  $G_0$): $\mathbb EM(f,|G|)\le M(\mathbb Ef,\mathbb EG_0)$ for the source's supersolution $M=\operatorname{Re}(x+iy)^{3/2}$ with
  0 violations, while the control $x^2-\frac12y^2$ (which violates (29) whenever $|a|>|b|$) is violated in 13144 cases; the
  concatenation of T3(b) is admissible with the averaged value (error $\le1.5\cdot10^{-14}$) in 2000/2000 random cases.

All scripts are single-process (at most 2 BLAS threads), run in seconds, and produce outputs well under 1 MB.

## Verdicts (level 1)
- **T1: VALID** (i) with the sharper bound $2(\mathbb Ef)_+^2$; (ii); (iii).
- **T2: VALID** (i) for every $\Lambda$; (ii) for $\Lambda\ge\pi/2$, normalisation confirmed by an independent proof.
- **T3: VALID** (under the reading stated: no sign constraint on $G_0$, arbitrary $n$, values in $(-\infty,+\infty]$).
