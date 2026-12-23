Curated by Paata Ivanisvili

# Blind reconstruction of N013, supplement D

- Level 1. Statements: `blind_statements_D.md`, md5 `2739f609335fa0e12442a4fe2ded5861`. Files opened and disclosure: as in `blind_reconstruction_C.md`.
- Time: Tuesday 22 December 2026. Start 07:24 PT; proofs written down at 07:32 PT; literature search after that.

## Verdict

| Statement | Verdict |
|---|---|
| D, direct part | **VALID**, complete proof, with $\alpha_j=\frac12\overline{\Phi^*Va_j}$ (Section 3) |
| D, converse | **VALID**, complete proof (Section 3) |
| D2 | **VALID**, complete direct proof, without Bessonov's theorem and for every probability measure $\mu$ (Section 4) |
| Bessonov's theorem ($\operatorname{rank}(XU-UX)\le2$) | **direct proof**, complete (Section 5); in substance it is known (Bessonov-Kapustin 2015, see Section 7) |

No correction is necessary.

**Two ideas.** (1) *Diagonal lemma:* for a singular measure and a bounded $X$ with $XU-UX=\sum_j(\cdot,a_j)b_j$ one has $\sum_jb_j\overline{a_j}=0$ almost everywhere. This is what makes the term $(X1)p$ in Statement D correct: for $p=1$ the formula says $\sum_jb_j\Phi\alpha_j=0$, and $\Phi\alpha_j=-\frac12\overline{e_1a_j}$. (2) *Symmetry:* the operation $X\mapsto X^t$ (kernel $k(x,y)\mapsto k(y,x)$) changes the sign of $D_N$, but it fixes every multiplication operator, and all weak limit points of $D_N(X)$ are multiplication operators. So $D_N(X)\to0$ whenever $X^t$ equals $X$ up to multiplication operators. This is the case for $\alpha(V)$ and, piecewise, for every $X$ with a commutator of rank at most $2$.

## 0. Conventions

$\mu$ is a probability measure on $\mathbb T$; it is singular where this is said. For $\eta\in L^\infty(\mu)$ let $\eta(U)$ be the multiplication by $\eta$. For $E\subset\mathbb T$, $\chi_E$ also denotes $\chi_E(U)$.

**(0.1) Commutant.** Trigonometric polynomials are dense in $L^2(\mu)$, so $1$ is a cyclic vector of $U$ and the bounded operators that commute with $U$ are exactly the $\eta(U)$, $\eta\in L^\infty(\mu)$.

**(0.2) Weak limit points.** $\|D_N(X)\|\le2\|X\|$, and the balls of bounded operators on the separable space $L^2(\mu)$ are compact and metrizable in the weak operator topology. Moreover
$$\|U\,D_N(X)\,U^{-1}-D_N(X)\|\le\tfrac4N\|X\| ,$$
because both averages telescope. So every weak limit point of the sequence $D_N(X)$ commutes with $U$, that is, it is $\eta(U)$ with $\eta\in L^\infty(\mu)$; and $D_N(X)\to0$ weakly if and only if $0$ is the only weak limit point.

**Transposition.** Let $Jf=\bar f$ and $X^t=JX^*J$, that is, $(X^tf,\bar g)=(Xg,\bar f)$. The map $X\mapsto X^t$ is linear and weakly continuous, $(XY)^t=Y^tX^t$, $(X^t)^t=X$,
$$\eta(U)^t=\eta(U)\quad(\eta\in L^\infty(\mu)),\qquad\bigl((\cdot,a)b\bigr)^t=(\cdot,\bar b)\bar a .\tag{0.3}$$
Hence $(U^nXU^{-n})^t=U^{-n}X^tU^n$ and
$$D_N(X)^t=-D_N(X^t).\tag{0.4}$$

**Lemma 0.** Let $X$ be bounded and $X^t=\theta(U)X\theta(U)^{-1}$ with a function $\theta$ such that $\theta,\theta^{-1}\in L^\infty(\mu)$. Then $D_N(X)\to0$ weakly.

*Proof.* Let $Y=\eta(U)$ be a weak limit point. By (0.4), $D_N(X)^t=-\theta(U)D_N(X)\theta(U)^{-1}$. In the limit $Y^t=-\theta(U)Y\theta(U)^{-1}=-Y$. But $Y^t=Y$ by (0.3). So $Y=0$. $\square$

## 1. The diagonal lemma

**Lemma 1.** Let $\mu$ be singular, $X$ bounded and $XU-UX=\sum_{j=1}^r(\cdot,a_j)b_j$ with $a_j,b_j\in L^2(\mu)$. Then $\sum_{j=1}^rb_j\overline{a_j}=0$ $\mu$-almost everywhere.

*Proof.* $\mu$ is carried by a Borel set of Lebesgue measure $0$, and by inner regularity by a countable union of compact sets of Lebesgue measure $0$. So let $E$ be such a compact set and let $\chi$ be a bounded Borel function that vanishes outside $E$. It suffices to show $\int\chi\sum_jb_j\overline{a_j}\,d\mu=0$.

Let $\epsilon>0$. Cover $E$ by finitely many disjoint open arcs $I_1,\dots,I_m$ of total length less than $\epsilon$. Let $E_i=E\cap I_i$. We keep only the indices with $\mu(E_i)>0$. Let $\varphi_i=\mu(E_i)^{-1/2}\chi_{E_i}$ and $P_\epsilon=\sum_i(\cdot,\varphi_i)\varphi_i$, a projection of finite rank. Choose $x_i\in E_i$ and put $c_i=e^{ix_i}$. Then $\|(U-c_i)\varphi_i\|\le|I_i|$ and $\|(U-c_i)^*\varphi_i\|\le|I_i|$, and
$$UP_\epsilon-P_\epsilon U=\sum_i\bigl[(\cdot,\varphi_i)(U-c_i)\varphi_i-(\cdot,(U-c_i)^*\varphi_i)\varphi_i\bigr]$$
has trace norm at most $2\sum_i|I_i|<2\epsilon$.
If $f$ is continuous, then $P_\epsilon f$ is on $E_i$ the mean value of $f$ over $E_i$ and vanishes outside $E$. So $P_\epsilon f\to\chi_Ef$ as $\epsilon\to0$, uniformly up to a set of $\mu$-measure $0$, and since $\|P_\epsilon\|\le1$, $P_\epsilon\to\chi_E$ strongly.

Let $C=XU-UX$. On the one hand
$$\operatorname{tr}(P_\epsilon\chi C)=\sum_j(P_\epsilon\chi b_j,a_j)\to\sum_j(\chi b_j,a_j)=\int\chi\sum_jb_j\overline{a_j}\,d\mu .$$
On the other hand $\chi$ commutes with $U$ and $P_\epsilon$ has finite rank, so
$$\operatorname{tr}(P_\epsilon\chi C)=\operatorname{tr}(P_\epsilon\chi XU)-\operatorname{tr}(P_\epsilon U\chi X)=\operatorname{tr}\bigl((UP_\epsilon-P_\epsilon U)\chi X\bigr),$$
and this is at most $2\epsilon\|\chi\|_\infty\|X\|$ in absolute value. $\square$

## 2. The operator $V$

Here $\mu$ is an arbitrary probability measure on $\mathbb T$. Let $R=I-2(\cdot,1)1$. Since $\|1\|=1$, $R=R^*=R^{-1}$. We have
$$V=RU,\qquad U=RV,\qquad V^*=U^*R,\qquad V^*1=-e_{-1}.\tag{2.1}$$

**Lemma 2.** (a) $V\mathcal P=\mathcal P$. The vector $1$ is cyclic for $V$ and $V^*$ together. $\Phi^*$ maps $\mathcal P$ into the trigonometric polynomials in $w$. So for $\alpha\in L^2(\nu)$ and $p\in\mathcal P$, $\alpha(V)p=\Phi(\alpha\,\Phi^*p)\in L^2(\mu)$ is defined, and $\alpha(V)1=\Phi\alpha$.
(b) For $\alpha\in L^2(\nu)$ and $p\in\mathcal P$
$$\alpha(V)Up-U\alpha(V)p=2(p,V^*\Phi\bar\alpha)\,1+2(p,e_{-1})\,\Phi\alpha .\tag{2.2}$$
(c) $\Phi\bar h=2\overline{(\Phi h,1)}\,1-\overline{\Phi h}$ for all $h\in L^2(\nu)$.
(d) If $a\in L^2(\mu)$ and $\alpha=\frac12\overline{\Phi^*Va}$, then $\alpha\in L^2(\nu)$, $V^*\Phi\bar\alpha=\frac12a$, $\Phi\alpha=-\frac12\overline{e_1a}$, and
$$\alpha(V)Up-U\alpha(V)p=(p,a)\,1-(p,e_{-1})\,\overline{e_1a}\qquad(p\in\mathcal P).\tag{2.3}$$
(e) $V^t=UVU^{-1}$, and $\alpha(V)^t=U\alpha(V)U^{-1}$ for all $\alpha\in L^\infty(\nu)$.

*Proof.* (a) $R$ and $U^{\pm1}$ map $\mathcal P$ onto $\mathcal P$, so $V^{\pm1}\mathcal P=\mathcal P$. For $n\ge0$, $e_{n+1}=Ue_n=Ve_n-2(Ve_n,1)1$, so by induction $e_n$ lies in the linear span of $1,V1,\dots,V^n1$. For $n\le0$, $e_{n-1}=U^*e_n=V^*(e_n-2(e_n,1)1)$, so by induction $e_n$ is a linear combination of the $V^k1$ with $n\le k\le0$. Hence $\mathcal P$ is the linear span of the vectors $V^k1=\Phi e^{ikw}$, $k\in\mathbb Z$. This gives the cyclicity and $\Phi^*\mathcal P\subset\mathcal P$; the rest is clear.

(b) $\Phi$ intertwines the multiplication by $e^{iw}$ with $V$, so $\alpha(V)Vp=V\alpha(V)p$. With $Uq=RVq=Vq-2(Vq,1)1$ for $q=p$ and for $q=\alpha(V)p$ we get
$$\alpha(V)Up-U\alpha(V)p=-2(Vp,1)\,\alpha(V)1+2(V\alpha(V)p,1)\,1 .$$
Here $(Vp,1)=(p,V^*1)=-(p,e_{-1})$ and $\alpha(V)1=\Phi\alpha$. Moreover $V\alpha(V)p=\Phi(e^{iw}\alpha\,\Phi^*p)$ and $1=\Phi1$, so $(V\alpha(V)p,1)=\int e^{iw}\alpha\,\Phi^*p\,d\nu=(\Phi^*p,e^{-iw}\bar\alpha)_{L^2(\nu)}=(p,V^*\Phi\bar\alpha)$.

(c) Both sides are continuous and conjugate linear in $h$, so it suffices to take $h=e^{inw}$, $n\in\mathbb Z$. We have $JUJ=U^*$ and $JRJ=R$, so $JVJ=RU^*=R(U^*R)R=RV^*R$ and $JV^nJ=RV^{-n}R$. Since $R1=-1$, $\overline{V^n1}=JV^nJ1=-RV^{-n}1$. We apply $-R$: $V^{-n}1=-R\,\overline{V^n1}=-\overline{V^n1}+2(\overline{V^n1},1)1$. This is (c), because $\Phi h=V^n1$, $\Phi\bar h=V^{-n}1$ and $(\overline{V^n1},1)=\overline{(V^n1,1)}$.

(d) $\bar\alpha=\frac12\Phi^*Va$, so $V^*\Phi\bar\alpha=\frac12a$. We use (c) with $h=\bar\alpha$, $\Phi h=\frac12Va$:
$$\Phi\alpha=\overline{(Va,1)}\,1-\tfrac12\overline{Va},\qquad Va=e_1a-2\tau\,1,\qquad(Va,1)=-\tau,\qquad\tau=\int e_1a\,d\mu .$$
So $\Phi\alpha=-\bar\tau-\frac12\overline{e_1a}+\bar\tau=-\frac12\overline{e_1a}$. Insert this into (2.2).

(e) $R^t=R$ and $U^t=U$, so $V^t=(RU)^t=UR=U(RU)U^{-1}=UVU^{-1}$. Hence $(V^n)^t=UV^nU^{-1}$ for $n\in\mathbb Z$, and the claim holds for trigonometric polynomials $\alpha$. For $\alpha\in L^\infty(\nu)$ there are trigonometric polynomials $p_i$, uniformly bounded, with $p_i\to\alpha$ $\nu$-almost everywhere (theorems of Lusin and Fejer). Then $p_i(V)\to\alpha(V)$ strongly, and transposition is weakly continuous. $\square$

## 3. Proof of Statement D

**Direct part.** Let $X$ be bounded, $XU-UX=\sum_{j=1}^r(\cdot,a_j)b_j$. Put
$$\boxed{\ \alpha_j=\tfrac12\,\overline{\Phi^*Va_j}\ }\in L^2(\nu).$$
It depends only on $a_j$. For $p\in\mathcal P$ let $Yp=Xp-\sum_jb_j\cdot\alpha_j(V)p$, a function in $L^1(\mu)$. By (2.3) and Lemma 1
$$YUp-e_1\,Yp=\sum_j(p,a_j)b_j-\sum_jb_j\bigl[(p,a_j)-(p,e_{-1})\overline{e_1a_j}\bigr]=(p,e_{-1})\,\overline{e_1}\sum_jb_j\overline{a_j}=0 .$$
So $Y(e_{n+1})=e_1Y(e_n)$ for all $n\in\mathbb Z$, hence $Ye_n=e_nY1$ and $Yp=p\cdot Y1$ for all $p\in\mathcal P$. Finally, by Lemma 2(a), (d) and Lemma 1,
$$Y1=X1-\sum_jb_j\,\Phi\alpha_j=X1+\tfrac12\,\overline{e_1}\sum_jb_j\overline{a_j}=X1 .$$
So $Xp=(X1)p+\sum_jb_j\cdot\alpha_j(V)p$ for all $p\in\mathcal P$. $\square$

**Converse.** Let $X$ be bounded and $Xp=mp+\sum_jb_j\cdot\alpha_j(V)p$ on $\mathcal P$. The functions $m$ and $b_j$ commute with the multiplication by $e_1$. By (2.2)
$$XUp-UXp=\sum_{j=1}^r2(p,V^*\Phi\bar\alpha_j)\,b_j+2(p,e_{-1})\,\beta,\qquad\beta=\sum_{j=1}^rb_j\cdot\Phi\alpha_j\in L^1(\mu)\qquad(p\in\mathcal P).$$
For $p=e_{-1}$ all other terms are in $L^2(\mu)$ and $(e_{-1},e_{-1})=1$, so $\beta\in L^2(\mu)$. Both sides are then bounded operators on $L^2(\mu)$ that agree on a dense subspace. So $\operatorname{rank}(XU-UX)\le r+1$. $\square$

*Remarks.* 1. For $p=1$ the formula of Statement D says $\sum_jb_j\Phi\alpha_j=0$. For one fixed $j$ this would force $\alpha_j=0$; only the sum vanishes, by Lemma 1.
2. *Singularity cannot be dropped in the direct part.* Let $\mu$ be the normalized Lebesgue measure and $X=P_+$ the projection onto the span of $e_n$, $n\ge0$. Then $XU-UX=(\cdot,e_{-1})1$ and $X1=1$. A formula $Xp=p+\alpha(V)p$ would give $\Phi\alpha=0$ for $p=1$, so $\alpha=0$ and $X=I$, a contradiction. Here $b\,\bar a=e_1\ne0$.
3. An equivalent form without $V$: $(Xp)(x)=(X1)(x)p(x)+\sum_jb_j(x)\int\frac{p(y)-p(x)}{e^{iy}-e^{ix}}\,\overline{a_j(y)}\,d\mu(y)$. The quotient is extended continuously to $y=x$. (Both sides have the same commutator with $U$ on $\mathcal P$ and the same value at $p=1$. This holds for every $\mu$.)

## 4. Proof of Statement D2

Let $m,b_j\in L^\infty(\mu)$, $\alpha_j\in L^\infty(\nu)$. By Lemma 2(e), $\alpha_j(V)^t=U\alpha_j(V)U^{-1}$. So Lemma 0 with $\theta=e_1$ gives $D_N(\alpha_j(V))\to0$ weakly. Since $m(U)$ and $b_j(U)$ commute with $U$,
$$D_N(X)=\sum_{j=1}^rb_j(U)\,D_N(\alpha_j(V))\to0\quad\text{weakly}.\qquad\square$$

*Remarks.* 1. This proof uses neither Bessonov's theorem nor the singularity of $\mu$.
2. *With Bessonov's theorem* the statement is also immediate for singular $\mu$: by (2.2), $\operatorname{rank}(\alpha_j(V)U-U\alpha_j(V))\le2$, and the last formula applies.

## 5. A direct proof of Bessonov's theorem

**Theorem.** Let $\mu$ be a singular probability measure on $\mathbb T$ and let $X$ be a bounded operator on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)\le2$. Then $D_N(X)\to0$ in the weak operator topology.

*Proof.* Write $XU-UX=(\cdot,a_1)b_1+(\cdot,a_2)b_2$; vectors may be $0$. By (0.2) it suffices to show that $\eta=0$ almost everywhere for every weak limit point $\eta(U)=\lim_kD_{N_k}(X)$. Up to a set of measure $0$, $\mathbb T$ is the union of the sets
$$F_1=\{b_1=b_2=0\},\qquad F_2=\{a_1=a_2=0\},\qquad E=\{(b_1,b_2)\ne0,\ (a_1,a_2)\ne0\}.$$

*On $F_1$.* $\chi_{F_1}(XU-UX)=0$, so $\chi_{F_1}X$ commutes with $U$. Hence $\chi_{F_1}D_N(X)=D_N(\chi_{F_1}X)=0$ and $\chi_{F_1}\eta=0$.

*On $F_2$.* $(XU-UX)\chi_{F_2}=0$, so $X\chi_{F_2}$ commutes with $U$. Hence $D_N(X)\chi_{F_2}=0$ and $\chi_{F_2}\eta=0$.

*On $E$.* By Lemma 1, $b_1\overline{a_1}+b_2\overline{a_2}=0$ almost everywhere. At a point where $(b_1,b_2)\ne0$, the solutions $(s_1,s_2)\in\mathbb C^2$ of $b_1s_1+b_2s_2=0$ are the multiples of $(-b_2,b_1)$. So there is a measurable function $c:E\to\mathbb C\setminus\{0\}$ with
$$\overline{a_1}=-c\,b_2,\qquad\overline{a_2}=c\,b_1\qquad\text{on }E,\qquad\text{namely}\quad c=\frac{\overline{b_1}\,\overline{a_2}-\overline{b_2}\,\overline{a_1}}{|b_1|^2+|b_2|^2}.$$
Let $E_k=\{x\in E:\frac1k\le|c(x)|\le k\}$; $E=\bigcup_kE_k$. Fix $k$ and let $\chi=\chi_{E_k}$, $\gamma=\chi/c\in L^\infty(\mu)$ and
$$Z=\chi(U)\,X\,\gamma(U).$$
Since $\chi$ and $\gamma$ commute with $U$ and $\gamma\,\overline{a_1}=-\chi b_2$, $\gamma\,\overline{a_2}=\chi b_1$,
$$ZU-UZ=\sum_{j=1}^2(\cdot,\overline\gamma a_j)\,\chi b_j=-(\cdot,\overline{\chi b_2})\,\chi b_1+(\cdot,\overline{\chi b_1})\,\chi b_2=:C .$$
By (0.3), $C^t=-(\cdot,\overline{\chi b_1})\chi b_2+(\cdot,\overline{\chi b_2})\chi b_1=-C$. Transposing $ZU-UZ=C$ gives $UZ^t-Z^tU=C^t=-C$, that is, $Z^tU-UZ^t=C=ZU-UZ$. So $Z^t-Z$ commutes with $U$, and by (0.1) $Z^t-Z=\phi(U)$ with $\phi\in L^\infty(\mu)$. Transposing once more, $Z-Z^t=\phi(U)^t=\phi(U)$, so $\phi=0$ and $Z^t=Z$.
By Lemma 0 with $\theta=1$, $D_N(Z)\to0$ weakly. But $D_N(Z)=\chi(U)D_N(X)\gamma(U)$, and along $N_k$ this tends to $(\chi\eta\gamma)(U)=(\chi\eta/c)(U)$. So $\eta=0$ almost everywhere on $E_k$, for every $k$, and therefore on $E$. $\square$

*Remarks.* 1. The case of rank $1$ is contained in the proof: then $b_1\overline{a_1}=0$, so $E$ is a null set and $\mathbb T=F_1\cup F_2$ up to a null set. Point masses are allowed.
2. Singularity is used only in Lemma 1. It cannot be dropped: for Lebesgue measure and $X=P_+$ the commutator has rank $1$ and $D_N(X)\to-I$.
3. *Why the proof stops at rank $2$.* For rank $3$ the condition $\sum_{j\le3}b_j\overline{a_j}=0$ leaves a plane of possible vectors $(\overline{a_1},\overline{a_2},\overline{a_3})(x)$, so the commutator need not be antisymmetric up to a factor that depends on $y$. By Theorem A of supplement C the statement is false for rank $3$ and some $\mu$.

## 6. Checks

- *Degenerate cases.* $r=0$: $X$ commutes with $U$ and $Xp=(X1)p$. $\mu$ a point mass: $L^2(\mu)=\mathbb C$, $V=-U$, all commutators vanish. $a_j=0$: $\alpha_j=0$. The $a_j,b_j$ need not be linearly independent.
- *Numerics* (`code_blind_CD/check_D.py`, output `check_D.txt`): $200$ random measures with $2$ to $8$ atoms (these are singular) and random complex $X$. The $a_j,b_j$ come from the singular value decomposition of $XU-UX$. Largest errors: formula of Statement D with $\alpha_j=\frac12\overline{\Phi^*Va_j}$: $7\cdot10^{-12}$; Lemma 1: $2\cdot10^{-13}$; $\Phi\alpha_j=-\frac12\overline{e_1a_j}$: $7\cdot10^{-13}$; $\alpha(V)^t=U\alpha(V)U^{-1}$: $2\cdot10^{-14}$; (2.2): $10^{-14}$.

## 7. Literature (searched from 07:41 PT, after the proofs for C, D and E had been written; it covers all three reports)

- *Bessonov's theorem:* R. V. Bessonov, The past and future wave operators on the singular spectrum, Zap. Nauchn. Sem. POMI 389 (2011), 5-20, arXiv:1106.5203, Theorem 1. It is stated there for two singular unitary operators and a class of summation methods that contains the Cesaro means. The form quoted in Statement D2 is a special case.
- *Lemma 1 is known:* V. V. Kapustin, On wave operators on the singular spectrum, Zap. Nauchn. Sem. POMI 376 (2010), 48-63, Theorem 6.1 (as quoted in the next two papers; I did not see the original).
- *The symmetry argument of Section 5 is known in substance:* R. Bessonov, V. Kapustin, Averaged wave operators and complex-symmetric operators, arXiv:1504.03820. By Theorem 6.1 the kernel $k$ of a commutator of rank two satisfies $\gamma(z)k(\xi,z)=-\gamma(\xi)k(z,\xi)$, and they show that this implies $D_N(X)\to0$. They use an identity for matrix elements and Wiener's theorem, for measures without point masses. The proof above compares weak limit points instead. I had written it before I saw this paper.
- *Formula (2.3)* is, with $f=-\overline{e_1a}$, formula (11) of V. V. Kapustin, Cauchy-type integrals and singular measures, Algebra i Analiz 24 (2012), no. 5, 72-93: $XU-UX=(\cdot,\bar z)f-(\cdot,\bar z\bar f)1$. In that paper $V$ appears as a unitary operator of Clark for the parameter $-1$.
- *The conjecture* that $D_N(X)\to0$ for all commutators of finite rank is Conjecture 1.2 of Kapustin (2010); the paper of 2015 calls it open for rank three and higher.
- *Not found:* Statement D for general $r$, Statement D2 for general $r$, and Statements C, C′ and E. This was a short search (three queries on the web, and the texts of the papers above), not a complete one. No result showed text from a copy of this repository.
