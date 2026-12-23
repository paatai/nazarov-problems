Curated by Paata Ivanisvili

# Supplement D to `constructor_A_v2.md` (N013): what an operator with a commutator of finite rank looks like

Role: constructor A. 22 December 2026, 07:16–07:35 PT. Self-contained.

Scalar products are linear in the first variable. $\mathbb T=\mathbb R/2\pi\mathbb Z$, $e_n(x)=e^{inx}$, $\mathcal P$ is the space of trigonometric polynomials. $\mu$ is a singular probability measure on $\mathbb T$ (atoms are allowed), $U$ is the multiplication by $e_1$ on $L^2(\mu)$,
$$V=(I-2(\cdot,1)1)\,U,$$
$\nu$ is the spectral measure of $V$ and the vector $1$, $\Phi:L^2(\nu)\to L^2(\mu)$ is the unitary operator with $\Phi1=1$ and $\Phi M=V\Phi$, $M=$ multiplication by $e^{iw}$ on $L^2(\nu)$. For $\alpha\in L^2(\nu)$ let $\alpha(V)=\Phi\,\alpha\,\Phi^*$; it is defined on $\mathcal P$, because $\Phi^*$ maps $\mathcal P$ to trigonometric polynomials in $w$, which are bounded. $D_N(X)=\frac1N\sum_{n=1}^N(U^nXU^{-n}-U^{-n}XU^n)$.

> **Theorem D.** Let $X$ be a bounded operator on $L^2(\mu)$ and $XU-UX=\sum_{j=1}^r(\cdot,a_j)b_j$, $a_j,b_j\in L^2(\mu)$, $r<\infty$. Put $A_j=\frac12e_1a_j-(e_1a_j,1)1$ and $\alpha_j=\overline{\Phi^*A_j}\in L^2(\nu)$. Then
> $$Xp=(X1)\,p+\sum_{j=1}^rb_j\cdot\alpha_j(V)p\qquad\text{for all }p\in\mathcal P, \tag{D1}$$
> that is, $X=m(U)+\sum_{j=1}^rb_j(U)\,\alpha_j(V)$ on $\mathcal P$, with $m=X1\in L^2(\mu)$. Conversely, if a bounded operator $X$ has on $\mathcal P$ the form $m(U)+\sum_{j=1}^rb_j(U)\alpha_j(V)$ with $m,b_j\in L^2(\mu)$ and $\alpha_j\in L^2(\nu)$, then $\operatorname{rank}(XU-UX)\le r+1$.

So the operators that commute with a singular unitary operator $U$ (with simple spectrum) up to an operator of finite rank are exactly the bounded operators among the finite sums of products of a function of $U$ and a function of one fixed unitary operator $V$, and $V$ differs from $U$ by an operator of rank one. The functions $b_j,\alpha_j$ are given by the commutator, and only one scalar function, $m=X1$, is free:

> **Corollary D1 (existence).** Let $a_j,b_j\in L^2(\mu)$, $1\le j\le r$. There is a bounded operator $X$ with $XU-UX=\sum(\cdot,a_j)b_j$ if and only if $\sum_j\bar a_jb_j=0$ $\mu$-almost everywhere and there is a function $m\in L^2(\mu)$ such that $\|mp+\sum_jb_j\alpha_j(V)p\|\le C\|p\|$ for all $p\in\mathcal P$, with $\alpha_j$ as in Theorem D.

> **Corollary D2 (bounded symbols).** Let $m,b_j\in L^\infty(\mu)$ and $\alpha_j\in L^\infty(\nu)$, $1\le j\le r$. Then $X=m(U)+\sum_{j=1}^rb_j(U)\alpha_j(V)$ satisfies $D_N(X)\to0$ in the weak operator topology.

So Kapustin's conjecture is true, for every rank and every singular $\mu$, as long as the functions in (D1) are bounded. The counterexamples in rank three and higher come only from sums in which singularities of the single terms cancel.

> **Proposition D3 (Bessonov 2012).** Let $U_1,U_2$ be singular unitary operators on separable Hilbert spaces and let $X$ be bounded with $\operatorname{rank}(XU_1-U_2X)\le2$. Then $\frac1N\sum_{n=1}^N(U_2^nXU_1^{-n}-U_2^{-n}XU_1^n)\to0$ in the weak operator topology.

This is a known theorem. The proof below is short and complete.

**Status:** PROVED (constructor's claim, not audited). Proposition D3 is known; Lemma D0 is known (Kapustin 2010, Theorem 6.1).

## D1. The diagonal

**Lemma D0.** Let $\mu$ be a singular finite measure, $X$ bounded on $L^2(\mu)$ and $K=XU-UX=\sum_{j=1}^r(\cdot,a_j)b_j$. Then $\sum_j\bar a_jb_j=0$ $\mu$-almost everywhere.

*Proof.* Let $|\zeta|<1$, $R=(I-\bar\zeta U)^{-1}$ and $\theta=(U-\zeta)R$, a unitary operator. Then
$$R^{-1}(X\theta-\theta X)R^{-1}=(I-\bar\zeta U)X(U-\zeta)-(U-\zeta)X(I-\bar\zeta U)=(1-|\zeta|^2)K,$$
so $\|(1-|\zeta|^2)RKR\|\le2\|X\|$. Let $\omega(x)=\frac{1-\bar\zeta e^{ix}}{1-\zeta e^{-ix}}$, $|\omega|=1$. The operator $\omega\cdot(1-|\zeta|^2)RKR$ has rank at most $r$, so the absolute value of its trace is at most $2r\|X\|$. The trace is
$$(1-|\zeta|^2)\sum_j(\omega Rb_j,R^*a_j)=\int\frac{1-|\zeta|^2}{|1-\bar\zeta e^{ix}|^2}\,q(x)\,d\mu(x),\qquad q=\sum_j\bar a_jb_j\in L^1(\mu).$$
So the Poisson integral of the measure $q\mu$ is bounded in the disc. Hence $q\mu$ is absolutely continuous with respect to Lebesgue measure. As $\mu$ is singular, $q\mu=0$. ∎

## D2. Proof of Theorem D and of Corollary D1

*Preparations.* The closed span of $\{V^n1\}_{n\in\mathbb Z}$ is invariant for $V^{\pm1}$ and contains $1$; since $U=(I-2(\cdot,1)1)V$, it is invariant for $U^{\pm1}$, so it is $L^2(\mu)$, and $\Phi$ is onto. Let $c_n=\int e_nd\mu$ and $q_n=\Phi^*e_n$. From $U=V+2(\cdot,e_{-1})1$ we get
$$q_0=1,\qquad q_{n+1}=e^{iw}q_n+2c_{n+1}\qquad(n\in\mathbb Z).$$
So $q_n$ is a trigonometric polynomial in $w$ and $q_{-1}=-e^{-iw}$. By induction $q_{-n}=2\overline{c_n}-\overline{q_n}$ for $n\ge0$: if this holds for $n$, then $q_{-n-1}=e^{-iw}(q_{-n}-2\overline{c_n})=-e^{-iw}\overline{q_n}=2\overline{c_{n+1}}-\overline{q_{n+1}}$. Since $U=(I-2(\cdot,1)1)V$ and $V=(I-2(\cdot,1)1)U$, the same holds with the roles of $(\mu,U,\Phi^*)$ and $(\nu,M,\Phi)$ exchanged. So $\Phi\bar f+\overline{\Phi f}=2\int\bar f\,d\nu$ for $f=e^{inw}$, and by linearity and continuity for all $f\in L^2(\nu)$. With $f=\Phi^*A_j$ and $\int\Phi^*A_jd\nu=(A_j,1)=-\frac12(e_1a_j,1)$:
$$\Phi\alpha_j=2\overline{(A_j,1)}-\overline{A_j}=-\tfrac12e_{-1}\overline{a_j}. \tag{D2}$$

*One term.* Let $p\in\mathcal P$. By $U=V+2(\cdot,e_{-1})1$
$$\alpha_j(V)Up-U\alpha_j(V)p=2(p,e_{-1})\,\Phi\alpha_j-2(\alpha_j(V)p,e_{-1})\,1 .$$
Here $(\alpha_j(V)p,e_{-1})=(\alpha_j\Phi^*p,\Phi^*e_{-1})=-\int e^{iw}\alpha_j\,\Phi^*p\,d\nu=-(\Phi^*Vp,\Phi^*A_j)=-(Vp,A_j)$, and $(Vp,A_j)=(Up,A_j-2(A_j,1)1)=\frac12(Up,e_1a_j)=\frac12(p,a_j)$. So
$$\alpha_j(V)Up-U\alpha_j(V)p=2(p,e_{-1})\,\Phi\alpha_j+(p,a_j)\,1 . \tag{D3}$$

*The sum.* Let $Lp=\sum_jb_j\cdot\alpha_j(V)p\in L^1(\mu)$. By (D2) and Lemma D0 $\sum_jb_j\Phi\alpha_j=-\frac12e_{-1}\sum\bar a_jb_j=0$. So (D3) gives $L(Up)-U(Lp)=\sum_j(p,a_j)b_j=XUp-UXp$. Hence $\Delta p:=Xp-Lp\in L^1(\mu)$ satisfies $\Delta(Up)=U\Delta p$ for all $p\in\mathcal P$, and therefore $\Delta e_n=e_n\Delta1$ for all $n\in\mathbb Z$. Finally $\Delta1=X1-\sum_jb_j\Phi\alpha_j=X1$. This is (D1).

*The converse.* For arbitrary $\alpha\in L^2(\nu)$ put $A=\Phi\bar\alpha$; the computation that led to (D3) gives $\alpha(V)Up-U\alpha(V)p=2(p,e_{-1})\Phi\alpha+2(Up,A-2(A,1)1)1$. So on $\mathcal P$ the commutator $XU-UX$ is $2(\cdot,e_{-1})\sum_jb_j\Phi\alpha_j+\sum_j(\cdot,a_j')b_j$ with some $a_j'\in L^2(\mu)$. Its range on $\mathcal P$ has dimension at most $r+1$, and $\mathcal P$ is dense.

*Corollary D1.* If $X$ exists, use Lemma D0 and Theorem D. If $m$ exists, let $X$ be the bounded extension of $p\mapsto mp+Lp$; since $\sum\bar a_jb_j=0$, $L(Up)-U(Lp)=\sum(p,a_j)b_j$ as before, so $XU-UX=\sum(\cdot,a_j)b_j$. ∎

*Remark (kernels).* In terms of the kernel $k(x,y)=\sum_jb_j(x)\overline{a_j(y)}$ of the commutator, (D1) is the formula $Xp(x)=(X1)(x)p(x)+\int\frac{p(y)-p(x)}{e^{iy}-e^{ix}}k(x,y)d\mu(y)$, which one can verify directly for $p=e_n$.

*Remark (two operators).* Let $U_1,U_2$ be singular unitary operators on separable Hilbert spaces, and let $\mu$ be a singular probability measure that dominates their spectral measures. We may regard $U_i$ as the restriction of the multiplication by $e_1$ on $L^2(\mu;\ell^2)$ to a reducing subspace and extend $X$ by $0$. If $XU_1-U_2X$ has rank $r$, then each entry $X_{ik}$ of the infinite matrix of $X$ is a bounded operator on $L^2(\mu)$ with a commutator of rank at most $r$, and Theorem D applies to each entry, with the same $V$.

## D3. Proof of Proposition D3 and of Corollary D2

*Reduction.* By the last remark it is enough to consider $U_1=U_2=U$ on $L^2(\mu)$, $K=XU-UX=(\cdot,a_1)b_1+(\cdot,a_2)b_2$. We represent the points of $\mathbb T$ by $x,y\in(-\pi,\pi]$. We have $D_N(X)=-\frac1N\sum_{n=1}^N\sum_{j=-n}^{n-1}U^jKU^{-j-1}$, so $D_N(X)$ is the integral operator with the kernel $-e^{-i(x+y)/2}k(x,y)G_N(x-y)$, $G_N(t)=\frac{\sin\frac{(N+1)t}2\sin\frac{Nt}2}{N\sin^2\frac t2}$, $G_N(0)=N+1$. $G_N$ is even, $|G_N(x-y)|\operatorname{dist}(x,y)\le C$ with the distance on $\mathbb T$, and $G_N(x-y)\to0$ for $x\ne y$.
Let $Y$ be a weak limit point of $D_N(X)$. Since $\|UD_N(X)U^{-1}-D_N(X)\|\le\frac4N\|X\|$, $Y$ is the multiplication by a function $\eta\in L^\infty(\mu)$. Let $a=(a_1,a_2)$, $b=(b_1,b_2)$. If $f\in L^2(\mu)$ vanishes outside $\{a=0\}$, then $KU^nf=0$ for all $n$, so $D_N(X)f=0$ and $\eta f=0$; in the same way $D_N(X)^*g=0$ if $g$ vanishes outside $\{b=0\}$. So $\eta=0$ outside $S=\{a\ne0,\ b\ne0\}$. By Lemma D0 $\bar a_1b_1+\bar a_2b_2=0$; so on $S$ $b=\gamma\,(\bar a_2,-\bar a_1)$ with a measurable function $\gamma\ne0$, and
$$k(x,y)=\gamma(x)\,\kappa(x,y),\qquad\kappa(x,y)=\overline{a_2(x)a_1(y)}-\overline{a_1(x)a_2(y)}=-\kappa(y,x)\qquad(x\in S).$$
Let $E\subset S$ be a Borel set on which $a$ and $\frac1\gamma$ are bounded, and $\varphi,\psi\in C^1(\mathbb T)$. For $f(y)=e^{iy/2}\varphi(y)\mathbf 1_E(y)$ and $\overline{h(x)}=e^{ix/2}\gamma(x)^{-1}\psi(x)\mathbf 1_E(x)$
$$(D_N(X)f,h)=-\iint_{E\times E}\kappa(x,y)G_N(x-y)\varphi(y)\psi(x)\,d\mu d\mu=-\frac12\iint_{E\times E}\kappa(x,y)G_N(x-y)\bigl(\varphi(y)\psi(x)-\varphi(x)\psi(y)\bigr)d\mu d\mu .$$
The integrand is bounded by $C_{E,\varphi,\psi}$, it vanishes for $x=y$ and tends to $0$ for $x\ne y$. So the integral tends to $0$, and $\int\eta f\bar h\,d\mu=0$. The functions $f$ are dense in $L^2(E)$, and so are the functions $h$, since the multiplication by $\frac1\gamma$ has dense range; so $\eta=0$ on $E$. As $S$ is a countable union of such sets, $Y=0$. ∎

*Corollary D2.* $\alpha_j(V)$ is bounded and $\alpha_j(V)U-U\alpha_j(V)=\alpha_j(V)(U-V)-(U-V)\alpha_j(V)$ has rank at most two. By Proposition D3 $D_N(\alpha_j(V))\to0$. Since $b_j(U)$ and $m(U)$ commute with $U$, $D_N(X)=\sum_jb_j(U)D_N(\alpha_j(V))\to0$. ∎

## D4. Numerical check, open points, credits

`code_A/check_structure.py`, output `check_structure.txt` (evidence only): for random discrete measures and random commutators of rank $2,\dots,5$ with $\sum\bar a_jb_j=0$ formula (D1) holds up to rounding.
*Open:* testing conditions. By Corollary D1 the question is when a function $m$ exists for which $m(U)+\sum b_j(U)\alpha_j(V)$ is bounded; for $r=2$ and $k(x,y)=h(y)-h(x)$, when a function $\alpha(V)$ with unbounded $\alpha$ differs from a function of $U$ by a bounded operator.
*Verdict:* Lemma D0 and Proposition D3 KNOWN (Kapustin; Bessonov). Theorem D, Corollaries D1, D2: NEW AS FAR AS WE CAN TELL (searches of Section 15 of the main file). The representation of functions of rank-one perturbations by $\Phi$ is classical (Clark, Aleksandrov).
*To attack:* (D2), the sign and the constant; (D3); in D3 the claim that only the set $S$ matters.
