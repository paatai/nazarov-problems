STATUS (2026-12-07 19:17 UTC): v1 (constructor A); orbit numerics for non-convex bodies (§7.2) running. Theorem A (every periodic point of $I$ in $\mathcal S_n$, $n\ge3$, in
particular every solution of $IK=TK$ and of $I^2K=cRK$, is a centred ellipsoid) is [proved] modulo MSY Thm 1.1. Theorems B
(global attraction for origin-symmetric convex bodies) and C (dichotomy for star bodies) are [proved] modulo MSY (+ FNRZ for C).
Missing lemma for star bodies: §6.2. AUDIT PENDING for everything.

# Constructor A — twisted fixed and periodic points of the intersection body operator (N107)

## 0. Summary

Notation as in `NOTE.md` §2: $K$ a star body in $\mathbb R^n$ (positive continuous radial function, origin symmetry not
assumed), $\rho_{IK}(u)=|K\cap u^\perp|_{n-1}$, $|K|=\frac1n\int_{S^{n-1}}\rho_K^n$,
$\tilde V_1(K,L)=\frac1n\int_{S^{n-1}}\rho_K^{n-1}\rho_L$, and the **Busemann ratio**
$$\beta(K)=\frac{|IK|}{|K|^{n-1}} .$$

The mechanism suggested for this file (rerun MSY's continuous-Steiner first-variation argument with the twist) turned out to
be unnecessary: the twist can be removed *before* any symmetrization, by an elementary monotonicity.

* **Lemma 1** [proved, §2.4]. For every star body $K\subset\mathbb R^n$, $n\ge2$: $|IK|^n\le|K|^{n-1}|I^2K|$, with equality iff
  $I^2K=cK$ for some $c>0$. Equivalently $\beta(IK)\ge\beta(K)$. Moreover $\beta(AK)=\beta(K)$ for all $A\in GL(n)$.
* **Theorem A** [proved modulo MSY Thm 1.1, §3]. Let $n\ge3$. If $K$ is a star body, $m\ge1$, $T\in GL(n)$ and $I^mK=TK$, then
  $K$ is a centred ellipsoid. (So the FNRZ/Lutwak question has a complete positive answer in $\mathcal S_n$; in particular the
  twisted equations $IK=TK$ and $I^2K=cRK$ have only ellipsoidal solutions.)
* **Proposition 4.1** [proved, MSY-free, $n\ge2$]. $I^2K=cRK$ with $R\in O(n)$ forces $RK=K$ and $R(IK)=IK$.
* **Proposition 4.2** [proved modulo MSY]. $I^mK=TK$ has a star-body solution iff $T=\lambda AVA^{-1}$ ($m$ even), resp.
  $T=\lambda A^{-t}VA^{-1}$ ($m$ odd), with $\lambda>0$, $A\in GL(n)$, $V\in O(n)$; the solutions are then exactly the
  ellipsoids $AB_n$ compatible with $T$.
* **Theorem B** [proved modulo MSY + Busemann's convexity theorem + John + Blaschke, §5]. $n\ge3$, $K$ an origin-symmetric
  convex body: $d_{BM}(I^jK,B_n)\to1$ and $\beta(I^jK)\uparrow\beta(B_n)$. (Global version of FNRZ's Theorem 1 for convex
  bodies.)
* **Theorem C** [proved modulo MSY + FNRZ Thm 1, §6]. $n\ge3$, $K$ a star body: either $d_{BM}(I^jK,B_n)\to1$, or the sequence
  $([I^jK])_{j\ge0}$ has no accumulation point in $(\mathcal S_n,d_{BM})$.
* **Missing lemma** (§6.2): every $I$-orbit of a star body has an accumulation point in $(\mathcal S_n,d_{BM})$ (would give
  global attraction for all star bodies). Lemma 1 alone cannot give it (§6.3).

The scalar periodic case $I^{2r}K=cK$ is implicit in Lin, arXiv:2611.23812, Thm 1.2 at the endpoint $m=n-1$ (see `NOTE.md`
§3.4), combined with MSY; Lin does not state it for $I$. The $GL$-twisted statements and Theorems B, C were not found in the
literature read (MSY, FNRZ, Spektor, Lin, Lin–Xiong); novelty check pending.

## 1. Cited results (with hypotheses)

* **[MSY, Thm 1.1]** (Invent. Math. 241 (2025); arXiv:2408.08171 v4). Let $K$ be a star body in $\mathbb R^n$, $n\ge3$. Then
  $I^2K=cK$ for some $c>0$ iff $K$ is a centred ellipsoid. [Remark 1.4: same for star-shaped bounded Borel sets, equation and
  conclusion up to null sets.]
* **[FNRZ, Thm 1]** (Adv. Math. 226 (2011) 2629–2642). For $d\ge3$ there is $\delta_d>0$ such that for every origin-symmetric
  star-shaped body $L\subset\mathbb R^d$ with $d_{BM}(L,B_d)<1+\delta_d$: $d_{BM}(I^mL,B_d)\to1$ as $m\to\infty$. (Stated as
  "$I^mL\to B_d$ in $S_d$ … for all $L$ sufficiently close to $B_d$ in the Banach–Mazur distance".)
* **[Busemann]** (Gardner, *Geometric Tomography*, 2nd ed., Thm 8.1.10). If $K$ is an origin-symmetric convex body in
  $\mathbb R^n$, then $IK$ is an origin-symmetric convex body.
* **[John]** For every origin-symmetric convex body $C\subset\mathbb R^n$ there is $T\in GL(n)$ with $B_n\subseteq TC\subseteq\sqrt n\,B_n$.
* **[Blaschke selection]** Every sequence of convex bodies contained in a fixed ball has a subsequence converging in the
  Hausdorff metric to a compact convex set.
* **[Busemann intersection inequality]** (Busemann for convex bodies; Petty, Gardner for star bodies): $\beta(K)\le\beta(B_n)
  =\omega_{n-1}^n/\omega_n^{n-2}$, with equality for $n\ge3$ iff $K$ is a centred ellipsoid. (Used only as a convenient upper
  bound; Lemma 2 below gives a substitute in each application.)
* **Hölder's inequality with equality case**: for $f,g\ge0$ measurable, $1<p<\infty$, $\frac1p+\frac1q=1$, $\int fg\le\|f\|_p\|g\|_q$;
  if $0<\|f\|_p,\|g\|_q<\infty$, equality holds iff $f^p=\lambda g^q$ a.e. for some $\lambda>0$.

## 2. Preliminaries (all [proved])

### 2.1 Linear images
$\rho_{AL}(x)=\rho_L(A^{-1}x)$ for $A\in GL(n)$ ($\rho$ extended $(-1)$-homogeneously), since $x\in tAL\iff A^{-1}x\in tL$.

**Lemma 2.1** ($I(AK)=|\det A|A^{-t}IK$; Gardner GT Thm 8.1.6). *Proof.* Fix $u\in S^{n-1}$. $AK\cap u^\perp=A(K\cap H)$ with
$H=A^{-1}u^\perp=(A^tu)^\perp$, unit normal $\nu=A^tu/|A^tu|$. For a Borel $E\subset H$ consider the prism $P=E+[0,1]\nu$,
$|P|=|E|_{n-1}$. Then $AP=AE+[0,1]A\nu$ is a prism over $AE\subset AH$; the unit normal of $AH$ is $\nu'=A^{-t}\nu/|A^{-t}\nu|$
(as $\langle Ax,A^{-t}\nu\rangle=\langle x,\nu\rangle=0$ for $x\in H$), and its height is
$\langle A\nu,\nu'\rangle=\langle A\nu,A^{-t}\nu\rangle/|A^{-t}\nu|=1/|A^{-t}\nu|$. So
$|\det A|\,|E|_{n-1}=|AP|=|AE|_{n-1}/|A^{-t}\nu|$. Here $A^{-t}\nu=u/|A^tu|$, so
$\rho_{I(AK)}(u)=|\det A|\,|K\cap(A^tu)^\perp|_{n-1}/|A^tu|=|\det A|\,\rho_{IK}(A^tu)=|\det A|\,\rho_{A^{-t}IK}(u)$. $\square$

Consequences: $I(\lambda K)=\lambda^{n-1}IK$ ($\lambda>0$); $I(UK)=U\,IK$ ($U\in O(n)$);
$I^2(AK)=|\det A|^{n-2}A\,I^2K$; by induction $I^m(AK)=c\,A^{(-t)^m}I^mK$ with $c=c(A,m)>0$, $A^{(-t)^m}=A$ for $m$ even and
$A^{-t}$ for $m$ odd. $I$ maps star bodies to origin-symmetric star bodies (continuity of $u\mapsto\int_{S^{n-1}\cap u^\perp}\rho^{n-1}$
follows from uniform continuity of $\rho$; positivity from $\min\rho>0$). $I$ is monotone: $K\subseteq L\Rightarrow IK\subseteq IL$.

### 2.2 Polar formulas
$|K|=\frac1n\int_{S^{n-1}}\rho_K^n\,d\theta$, and by polar coordinates in $u^\perp$,
$\rho_{IK}(u)=\int_{S^{n-1}\cap u^\perp}\int_0^{\rho_K(\theta)}r^{n-2}\,dr\,d\theta=\frac1{n-1}\int_{S^{n-1}\cap u^\perp}\rho_K^{n-1}(\theta)\,d\theta$,
where $d\theta$ on $S^{n-1}\cap u^\perp$ is $\mathcal H^{n-2}$. $\tilde V_1(K,K)=|K|$.

### 2.3 Symmetry of the incidence measure (Lutwak's identity)
**Lemma 2.2.** For continuous $f,g$ on $S^{n-1}$ ($n\ge2$):
$\int_{S^{n-1}}f(u)\int_{S^{n-1}\cap u^\perp}g(\theta)\,d\theta\,du=\int_{S^{n-1}}g(\theta)\int_{S^{n-1}\cap\theta^\perp}f(u)\,du\,d\theta$.

*Proof.* Fix $u$ and write $\theta=tu+\sqrt{1-t^2}\,w$, $t\in(-1,1)$, $w\in S^{n-1}\cap u^\perp$; then
$d\theta=(1-t^2)^{(n-3)/2}\,dt\,dw$. Hence for $0<\varepsilon<1/2$,
$$G_\varepsilon(u):=\frac1{2\varepsilon}\int_{S^{n-1}}g(\theta)\,\mathbf 1\{|\langle\theta,u\rangle|<\varepsilon\}\,d\theta
=\frac1{2\varepsilon}\int_{-\varepsilon}^{\varepsilon}(1-t^2)^{\frac{n-3}2}\int_{S^{n-1}\cap u^\perp}g(tu+\sqrt{1-t^2}w)\,dw\,dt ,$$
and $|G_\varepsilon(u)-\int_{S^{n-1}\cap u^\perp}g|\le|S^{n-2}|\big(\omega_g(2\varepsilon)+\|g\|_\infty\sup_{|t|<\varepsilon}|(1-t^2)^{(n-3)/2}-1|\big)\to0$
uniformly in $u$ ($\omega_g$ = modulus of continuity; $|tu+\sqrt{1-t^2}w-w|\le2|t|$). The kernel
$(2\varepsilon)^{-1}\mathbf 1\{|\langle\theta,u\rangle|<\varepsilon\}$ is symmetric in $(u,\theta)$, so by Fubini
$\int fG_\varepsilon=\int gF_\varepsilon$ with $F_\varepsilon$ defined symmetrically; let $\varepsilon\to0$. $\square$

Both sides of Lemma 2.2 are $\int f(u)g(\theta)\,d\mu_i(u,\theta)$ for the finite Borel measures $\mu_1$ (inner integral over
$\theta\perp u$) and $\mu_2$ (its image under the swap) on $S^{n-1}\times S^{n-1}$; they agree on products of continuous functions,
hence on $C(S^{n-1}\times S^{n-1})$ (Stone–Weierstrass) and as measures (Riesz). So the identity holds for all non-negative Borel
$f,g$, the iterated integrals being computed by Tonelli.

**Corollary 2.3** (Lutwak 1988, Lemma 8.9). $\tilde V_1(K,IL)=\tilde V_1(L,IK)$ for star bodies $K,L$.
*Proof.* By §2.2, $\tilde V_1(K,IL)=\frac1{n(n-1)}\int f(u)\int_{S^{n-1}\cap u^\perp}g\,d\theta\,du$ with $f=\rho_K^{n-1}$,
$g=\rho_L^{n-1}$; apply Lemma 2.2. $\square$

**Lemma 2.4** (dual Minkowski inequality; Lutwak 1988, (4.2)). $\tilde V_1(K,L)\le|K|^{(n-1)/n}|L|^{1/n}$, with equality iff
$L=\lambda K$ for some $\lambda>0$.
*Proof.* Hölder on $(S^{n-1},d\theta)$ with $p=\frac n{n-1}$, $q=n$, $f=\rho_K^{n-1}$, $g=\rho_L$:
$\frac1n\int\rho_K^{n-1}\rho_L\le\frac1n(\int\rho_K^n)^{\frac{n-1}n}(\int\rho_L^n)^{\frac1n}=|K|^{\frac{n-1}n}|L|^{\frac1n}$. Equality iff
$\rho_K^n=\lambda^{-n}\rho_L^n$ a.e., i.e. $\rho_L=\lambda\rho_K$ a.e., hence everywhere by continuity. $\square$

### 2.4 The one-step inequality
**Lemma 1.** For every star body $K\subset\mathbb R^n$, $n\ge2$:
$$|IK|=\tilde V_1(K,I^2K)\le|K|^{\frac{n-1}n}|I^2K|^{\frac1n},$$
with equality iff $I^2K=cK$ for some $c>0$. Equivalently $\beta(IK)\ge\beta(K)$, with equality iff $I^2K=cK$.

*Proof.* Corollary 2.3 with $(K,L)\to(IK,K)$ gives $\tilde V_1(IK,IK)=\tilde V_1(K,I(IK))$, and $\tilde V_1(IK,IK)=|IK|$.
Apply Lemma 2.4 to $(K,I^2K)$. For the equivalent form divide $|IK|^n\le|K|^{n-1}|I^2K|$ by $|K|^{n-1}|IK|^{n-1}>0$:
$\beta(K)=|IK|/|K|^{n-1}\le|I^2K|/|IK|^{n-1}=\beta(IK)$. $\square$

**Lemma 2** ($GL$-invariance and Banach–Mazur continuity of $\beta$; continuity of $I$ on $\mathcal S_n$).
(a) $\beta(AK)=\beta(K)$ for $A\in GL(n)$. (b) If $aK\subseteq TL\subseteq bK$ with $0<a\le b$, $T\in GL(n)$, then
$\beta(L)\le(b/a)^{n(n-1)}\beta(K)$; hence $|\log\beta(K)-\log\beta(L)|\le n(n-1)\log d_{BM}(K,L)$. (c)
$d_{BM}(IK,IL)\le d_{BM}(K,L)^{n-1}$.

*Proof.* (a) $|I(AK)|=|\det A|^n|\det A^{-t}|\,|IK|=|\det A|^{n-1}|IK|$ and $|AK|^{n-1}=|\det A|^{n-1}|K|^{n-1}$.
(b) By monotonicity and homogeneity, $|I(TL)|\le|I(bK)|=b^{n(n-1)}|IK|$ and $|TL|\ge a^n|K|$; with (a),
$\beta(L)=\beta(TL)\le b^{n(n-1)}|IK|/(a^{n(n-1)}|K|^{n-1})$. The hypothesis also reads $b^{-1}TL\subseteq K\subseteq a^{-1}TL$,
so the same argument gives $\beta(K)\le(b/a)^{n(n-1)}\beta(TL)=(b/a)^{n(n-1)}\beta(L)$; take the infimum over $(a,b,T)$. (c) $aK\subseteq TL\subseteq bK$ gives $a^{n-1}IK\subseteq I(TL)=|\det T|T^{-t}IL\subseteq b^{n-1}IK$. $\square$

### 2.5 Reductions of the twisted equations (for orientation; R1–R4 of `NOTE.md`)
(R1) $IK=TK\Rightarrow I^2K=I(TK)=|\det T|T^{-t}IK=|\det T|\,T^{-t}TK$. For $T=\lambda U$, $U\in O(n)$, $\lambda>0$:
$T^{-t}=\lambda^{-1}U$, so $I^2K=\lambda^nU^2K$.
(R2) If $K'=A^{-1}K$ and $IK=TK$ then $IK'=|\det A|^{-1}A^tTA\,K'$ (congruence). If $S=\frac12(T+T^t)$ is positive definite,
put $P=S^{1/2}$; $P^{-1}TP^{-1}=I+W'$ with $W'$ skew, and an orthogonal $O$ gives $O^tW'O=\bigoplus_ja_jJ\oplus0$,
$J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. With $A=P^{-1}O$: $A^tTA=N:=\bigoplus_j\begin{pmatrix}1&a_j\\-a_j&1\end{pmatrix}\oplus I$,
$N=\bigoplus_j r_j\mathrm{Rot}(-\varphi_j)\oplus I$ ($r_j=\sqrt{1+a_j^2}$, $\tan\varphi_j=a_j$), and $N^{-t}N=\bigoplus_j\mathrm{Rot}(-2\varphi_j)\oplus I=:Q\in SO(n)$,
so $I^2K'=cQK'$. (If $S$ is negative definite use $-T$; $K$ is origin-symmetric since $K=T^{-1}IK$.)
(R3) $I^2K=cRK$, $R\in O(n)$: $I^4K=I^2(cRK)=c^{(n-1)^2}R\,I^2K=c^{(n-1)^2+1}R^2K$, and inductively $I^{2k}K=c_kR^kK$.

## 3. Theorem A (all periodic points in $\mathcal S_n$)

**Theorem A.** Let $n\ge3$, let $K\subset\mathbb R^n$ be a star body, and suppose $I^mK=TK$ for some integer $m\ge1$ and some
$T\in GL(n)$. Then $K$ is a centred ellipsoid. Conversely every centred ellipsoid $K$ satisfies $I^2K=cK$ (and $I^mK=TK$ for
suitable $T$, see Prop. 4.2). [proved modulo MSY Thm 1.1]

*Proof.* Put $K_j=I^jK$; these are star bodies (§2.1). By Lemma 1, $\beta(K_0)\le\beta(K_1)\le\dots\le\beta(K_m)$, and by
Lemma 2(a), $\beta(K_m)=\beta(TK_0)=\beta(K_0)$. Hence all these numbers are equal; in particular $\beta(IK)=\beta(K)$, and the
equality case of Lemma 1 gives $I^2K=cK$ for some $c>0$. By [MSY, Thm 1.1] ($n\ge3$), $K$ is a centred ellipsoid. The converse
is MSY's computation: $K=AB_n\Rightarrow I^2K=|\det A|^{n-2}A\,I^2B_n=\omega_{n-1}^n|\det A|^{n-2}K$. $\square$

**What is used where.** The only input specific to $n\ge3$ is MSY's theorem. The reduction "$I^mK=TK\Rightarrow I^2K=cK$"
holds for every $n\ge2$ and uses only Lemmas 1, 2 (no symmetrization, no regularity). For $n=2$ it is consistent with
$I^2K=4K$ for all origin-symmetric planar $K$.

**Remark 3.1 (Borel sets)** [proved modulo MSY Remark 1.4]. Let $K$ be a star-shaped bounded Borel set with $|K|>0$
($0\le\rho_K\in L^\infty$, $\rho_{IK}(u)=\mathcal H^{n-1}(K\cap u^\perp)$, which equals $\frac1{n-1}\int_{S^{n-1}\cap u^\perp}\rho_K^{n-1}$
for every $u$ by Tonelli in polar coordinates). Then $|I^jK|>0$ for all $j$ (since $\int\rho_{IK}\,du=\frac{|S^{n-2}|}{n-1}\int\rho_K^{n-1}>0$
by Lemma 2.2 with $f\equiv1$, and $|IK|\ge\frac1n|S^{n-1}|^{1-n}(\int\rho_{IK})^n$ by Hölder), Lemma 2.2 holds for the non-negative
bounded Borel functions involved (§2.3), Hölder's equality case gives $\rho_{I^2K}=c\rho_K$ a.e., and Lemma 2(a) is unchanged
(change of variables). Hence if $I^mK=TK$ up to a null set, then $I^2K=cK$ up to a null set, and [MSY, Remark 1.4] shows
that $K$ coincides with a centred ellipsoid up to a null set.

## 4. The twisted equations in detail

### 4.1 Rotation twists are trivial (MSY-free)
**Proposition 4.1.** Let $n\ge2$, $K$ a star body, $c>0$, $R\in O(n)$ with $I^2K=cRK$. Then $RK=K$ and $R(IK)=IK$; hence
$I^2K=cK$. [proved]

*Proof.* Lemma 1 (its identity part) and Lemma 2.4 with $|RK|=|K|$:
$|IK|=\tilde V_1(K,I^2K)=c\,\tilde V_1(K,RK)\le c|K|$. Corollary 2.3 with $(K,L)\to(IK,RK)$ and $I(RK)=R\,IK$:
$c|K|=\tilde V_1(RK,cRK)=\tilde V_1(RK,I(IK))=\tilde V_1(IK,I(RK))=\tilde V_1(IK,R\,IK)\le|IK|$.
So both inequalities are equalities: $RK=\lambda K$ with $|RK|=|K|$, i.e. $RK=K$; and $R\,IK=IK$ likewise. $\square$

Thus in (T2) the twist $R$ is automatically a symmetry of $K$; together with MSY, $K$ is an ellipsoid $AB_n$ with
$RAB_n=AB_n$, i.e. $A^{-1}RA\in O(n)$.

### 4.2 Which twists occur
**Proposition 4.2.** Let $n\ge3$, $m\ge1$, $T\in GL(n)$. For $A\in GL(n)$ let $c_m(A)>0$ be defined by
$I^m(AB_n)=c_m(A)\,A^{(-t)^m}B_n$. Then the star bodies $K$ with $I^mK=TK$ are exactly the ellipsoids $K=AB_n$ with
$T=c_m(A)\,A^{(-t)^m}VA^{-1}$ for some $V\in O(n)$. Consequently a solution exists iff $T=\lambda A^{(-t)^m}VA^{-1}$ for some
$\lambda>0$, $A\in GL(n)$, $V\in O(n)$, i.e. $T=\lambda AVA^{-1}$ ($m$ even) or $T=\lambda A^{-t}VA^{-1}$ ($m$ odd). [proved modulo MSY]

*Proof.* $c_m(A)$ exists by §2.1 ($I^m(AB_n)=c\,A^{(-t)^m}I^mB_n$ and $I^mB_n$ is a centred ball). By Theorem A every solution is
$K=AB_n$, and $I^mK=TK\iff c_m(A)A^{(-t)^m}B_n=TAB_n\iff V:=c_m(A)^{-1}(A^{(-t)^m})^{-1}TA$ maps $B_n$ onto itself
$\iff V\in O(n)$. For the existence statement, given $T=\lambda A^{(-t)^m}VA^{-1}$ replace $A$ by $sA$, $s>0$: by
$I^m(sL)=s^{(n-1)^m}I^mL$ one gets $c_m(sA)=s^{(n-1)^m\mp1}c_m(A)$ ($-$ for $m$ even, $+$ for $m$ odd), while
$(sA)^{(-t)^m}V(sA)^{-1}=s^{0}AVA^{-1}$ resp. $s^{-2}A^{-t}VA^{-1}$. In both cases
$c_m(sA)(sA)^{(-t)^m}V(sA)^{-1}=s^{(n-1)^m-1}c_m(A)A^{(-t)^m}VA^{-1}$, and $(n-1)^m-1\ge1$, so $s$ can be chosen to make this
equal to $T$. $\square$

*Consequences.* (i) $m$ even: $T$ must be diagonalizable over $\mathbb C$ with all eigenvalues of modulus $|\det T|^{1/n}$
(e.g. no solution for a Jordan block or a hyperbolic $T$). (ii) $m$ odd: the cosquare $T^{-t}T=AV^2A^{-1}$ must be similar to an
orthogonal matrix. Example: $T=\begin{pmatrix}1&2\\0&-1\end{pmatrix}\oplus1$ has cosquare $\begin{pmatrix}1&2\\2&5\end{pmatrix}\oplus1$
with eigenvalue $3+2\sqrt2$, so no star body in $\mathbb R^3$ satisfies $I^mK=TK$ for any odd $m$. (iii) Every $T$ with definite
symmetric part is admissible for $m$ odd (by (R2), $T$ is congruent to $\bigoplus_jr_j\mathrm{Rot}(-\varphi_j)\oplus I$, which is
congruent, via $\mathrm{diag}(s_j,s_j,\dots,1,\dots)$, to $\bigoplus_j\mathrm{Rot}(-\varphi_j)\oplus I$).

### 4.3 Where MSY use $I^2K=cK$, and why the direct rerun fails [failed, superseded]
In MSY the equation enters only through Prop 6.2: for an admissible perturbation with $f=\dot\rho_{K_t}|_{0^+}$,
$\frac d{dt}|IK_t|=(n-1)\int\rho_{I^2K}\rho_K^{n-2}f$, which equals $(n-1)c\frac d{dt}|K_t|=0$ when $I^2K=cK$ and $K_t=S^t_uK$
(volume-preserving). For $I^2K=cRK$ one gets instead
$$\tfrac d{dt}|I(S^t_uK)|\big|_{0^+}=(n-1)c\int_{\partial K}w\,\langle V_u,\nu\rangle\,d\mathcal H^{n-1},\qquad w(x)=\rho_K(R^{-1}x)\ (x\in\partial K),$$
where $V_u=-m_u u$ is the Steiner velocity ($m_u$ = midpoint height of the chord through $x$); by fibrewise integration this is
$-(n-1)c\int_{u^\perp}\sum_i m_i(y)\,[w(y+g_i(y)u)-w(y+f_i(y)u)]\,dy$, which has no reason to vanish unless $w\equiv$ const, i.e.
$RK=K$. The equation (T2) is not an Euler–Lagrange equation of a functional of $\rho$ (the derivative of
$\rho\mapsto(\rho\circ R^{-1})\rho^{n-2}$ is not symmetric unless $R^2=I$ and $\rho\circ R=\rho$). Averaging over
$\overline{\{R^k\}}$ or symmetrizing only in $R$-fixed directions does not produce a vanishing derivative either. This route
is unnecessary: Prop. 4.1 shows $RK=K$ first, after which MSY applies verbatim.

### 4.4 The local twisted problem
Already settled by FNRZ (their Corollary is in $S_d$, i.e. modulo $GL(d)$; see `NOTE.md` §3.2). For completeness: at the ball,
the linearization of $K\mapsto R^{-1}I^2K$ (normalized) acts on $\mathcal H_{2l}$ as $\varphi\mapsto((n-1)v_{n,2l})^2\,\varphi\circ R$,
and $\varphi\mapsto\varphi\circ R$ is unitary on each $\mathcal H_{2l}$; so the spectrum is that of FNRZ/Spektor (neutral
$\mathcal H_2$, contraction $\le9/(n+1)^2$ on $\mathcal H_{\ge4}$) up to unimodular factors. [proved; not needed]

## 5. Theorem B (global attraction for origin-symmetric convex bodies)

**Theorem B.** Let $n\ge3$ and let $K\subset\mathbb R^n$ be an origin-symmetric convex body. Then
$d_{BM}(I^jK,B_n)\to1$ as $j\to\infty$, and $\beta(I^jK)\uparrow\beta(B_n)$. More generally the conclusion holds for every star
body $K$ such that $I^{j_0}K$ is an origin-symmetric convex body for some $j_0\ge0$ (symmetry is automatic if $j_0\ge1$).
[proved modulo MSY, Busemann, John, Blaschke]

*Proof.* By [Busemann] and induction, $K_j=I^jK$ are origin-symmetric convex bodies for all $j\ge0$ (in the general statement,
for $j\ge j_0$; discard the first $j_0$ terms). By [John] choose $T_j$ with $B_n\subseteq L_j:=T_jK_j\subseteq\sqrt nB_n$.

*Step 1 (convergence of $\beta$).* By Lemma 1 and Lemma 2(a), $\beta_j:=\beta(K_j)=\beta(L_j)$ is non-decreasing; by Lemma 2(b)
with $B_n\subseteq L_j\subseteq\sqrt nB_n$, $\beta_j\le n^{n(n-1)/2}\beta(B_n)$. So $\beta_j\to\beta_\infty<\infty$.

*Step 2 (radial vs Hausdorff).* If $C,C'$ are convex with $B_n\subseteq C,C'$ and Hausdorff distance $\le\delta$, then
$C\subseteq C'+\delta B_n\subseteq(1+\delta)C'$ (for $x\in C'$, $b\in B_n\subseteq C'$: $x+\delta b=(1+\delta)\big(\frac x{1+\delta}+\frac{\delta b}{1+\delta}\big)$),
and symmetrically; so $(1+\delta)^{-1}C\subseteq C'\subseteq(1+\delta)C$ and $d_{BM}(C,C')\le(1+\delta)^2$.

*Step 3.* Suppose the claim fails: there are $\varepsilon>0$ and $j_1<j_2<\dots$ with $d_{BM}(L_{j_k},B_n)\ge1+\varepsilon$. By
[Blaschke] pass to a subsequence with $L_{j_k}\to L$ in the Hausdorff metric; $L$ is compact convex, origin-symmetric, with
$B_n\subseteq L\subseteq\sqrt nB_n$, hence a star body, and $d_{BM}(L_{j_k},L)\to1$ by Step 2. By Lemma 2(b),
$\beta(L)=\lim\beta(L_{j_k})=\beta_\infty$. By Lemma 2(c), $d_{BM}(IL_{j_k},IL)\to1$, and
$IL_{j_k}=I(T_{j_k}K_{j_k})=|\det T_{j_k}|T_{j_k}^{-t}K_{j_k+1}$, so by Lemma 2(a),(b)
$\beta(IL)=\lim\beta(K_{j_k+1})=\beta_\infty$. Thus $\beta(IL)=\beta(L)$; by Lemma 1, $I^2L=cL$; by [MSY, Thm 1.1], $L$ is a centred
ellipsoid, so $d_{BM}(L,B_n)=1$. Since $d_{BM}$ is submultiplicative, $d_{BM}(L_{j_k},B_n)\le d_{BM}(L_{j_k},L)\to1$, a
contradiction. Hence $d_{BM}(K_j,B_n)=d_{BM}(L_j,B_n)\to1$, and $\beta_\infty=\beta(B_n)$ by Lemma 2(b). $\square$

*Remarks.* (1) No rate is claimed. Once $d_{BM}(I^jK,B_n)<1+\delta_n$, the local results of FNRZ/Spektor apply.
(2) Only MSY's theorem for convex bodies is used (the limit $L$ is convex).
(3) This is a global version, for origin-symmetric convex bodies, of FNRZ's Theorem 1 (local in $S_d$).

## 6. Star bodies: Theorem C and the missing lemma

**Theorem C.** Let $n\ge3$ and $K$ a star body in $\mathbb R^n$. Then exactly one of the following holds:
(i) $d_{BM}(I^jK,B_n)\to1$; (ii) the sequence $([I^jK])_{j\ge0}$ has no accumulation point in $(\mathcal S_n,d_{BM})$, i.e. there
is no star body $L$ with $\liminf_j d_{BM}(I^jK,L)=1$. [proved modulo MSY + FNRZ Thm 1]

*Proof.* Suppose $L$ is a star body and $d_{BM}(I^{j_k}K,L)\to1$ along $j_k\to\infty$. Exactly as in Step 3 of Theorem B
(Lemma 2(b),(c) and Lemma 1): $\beta(L)=\beta_\infty=\beta(IL)$, so $I^2L=cL$ and $L$ is a centred ellipsoid (MSY), hence
$d_{BM}(I^{j_k}K,B_n)\to1$. Take $k$ with $j_k\ge1$ and $d_{BM}(I^{j_k}K,B_n)<1+\delta_n$; $I^{j_k}K$ is origin-symmetric, so
[FNRZ, Thm 1] gives $d_{BM}(I^{j_k+i}K,B_n)\to1$ as $i\to\infty$, i.e. (i). (i) and (ii) are exclusive since $B_n$ is a star body. $\square$

### 6.2 The missing lemma
**Missing Lemma M.** For every star body $K\subset\mathbb R^n$, $n\ge3$, the orbit $([I^jK])_j$ has an accumulation point in
$(\mathcal S_n,d_{BM})$.
By Theorem C, Lemma M is equivalent to "$B_n$ attracts every star body in $\mathcal S_n$". Sufficient conditions:
(a) some iterate $I^{j_0}K$, $j_0\ge1$, is convex (then Theorem B applies);
(b) $\sup_jd_{BM}(I^jK,B_n)<\infty$ together with equicontinuity of the normalized radial functions $\rho_{T_jI^jK}$ (Arzelà–Ascoli +
Lemma 2). Under $\sup_jd_{BM}(I^jK,B_n)=:M<\infty$, equicontinuity should follow from the smoothing of $\mathcal R$ (gain of $\frac{n-2}2$
Sobolev derivatives per step, $L^\infty$ bounds from $M$, Moser/Kato–Ponce for the power $\rho^{n-1}$, bounded linear
normalizations), as in MSY's Appendix A; not written out here [conditional on that bootstrap].
So the essential missing input is an a priori bound $\sup_jd_{BM}(I^jK,B_n)<\infty$.

### 6.3 Lemma 1 alone cannot give compactness
[proved, sketch] There are star bodies $K_\varepsilon$ with $\beta(K_\varepsilon)\ge\beta_0>0$ and
$d_{BM}(K_\varepsilon,B_n)\to\infty$, $d_{BM}(IK_\varepsilon,B_n)\to\infty$ ($\varepsilon\to0$): $K_\varepsilon=B_n\cup C_\varepsilon$, $C_\varepsilon$ the
double cone of half-angle $\varepsilon$ around $\pm e_n$ truncated at height $h=\varepsilon^{-(n-1)/n}$ (smoothed to a star body).
Then $|K_\varepsilon|\le C$ and $|IK_\varepsilon|\ge|IB_n|$ (monotonicity), so $\beta(K_\varepsilon)\ge\beta_0$. An ellipsoid $E\subseteq K_\varepsilon$
with $K_\varepsilon\subseteq sE$ either has $r:=\rho_E(e_n)\le2$ (then $s\ge h/2$) or $r>2$; in the latter case, for $q\in E$ at distance
$d$ from $\mathbb Re_n$ the points $(1-\lambda)re_n+\lambda q\in E$ with $\lambda=\frac{r-1}{2(r+h)}$ lie outside $B_n$, hence in the cone, so
$\lambda d\le\tan\varepsilon\,(r+\lambda h)$, i.e. $d=O(\varepsilon h)$: $E$ lies in a cylinder of radius $O(\varepsilon h)$ around $\mathbb Re_n$, and
$B_n\subseteq sE$ forces $s\gtrsim1/(\varepsilon h)=\varepsilon^{-1/n}$. Similarly $IK_\varepsilon$ is $\omega_{n-1}B_n$ plus a "plate"
of radius $\asymp\varepsilon^{-1/n}$ and thickness $\asymp\varepsilon^{1-1/n}$ around $e_n^\perp$, and the same ellipsoid argument gives
$d_{BM}(IK_\varepsilon,B_n)\to\infty$. So the monotone quantity $\beta$ does not control Banach–Mazur distance, even on intersection
bodies; Lemma M needs a different input.

## 7. Numerical evidence

`code_A/beta_check.py` (output `code_A/beta_check_out.txt`), $n=3$, spectral quadrature (Gauss–Legendre $48\times96$ on $S^2$,
96-point trapezoid on great circles; $\beta(I^2K)$ on a $24\times48$ grid). [numerical]

| body | $\beta(K)$ | $\beta(IK)$ | $\beta(I^2K)$ | $|IK|-\tilde V_1(K,I^2K)$ |
|---|---|---|---|---|
| ball | 7.4022033008 | 7.4022033008 | 7.4022033008 | $-3\cdot10^{-14}$ |
| ellipsoid (1,2,0.5) | 7.4022033013 | 7.4022033008 | 7.40230 (coarse grid) | $3\cdot10^{-9}$ |
| $\ell_4$ ball | 7.3522508241 | 7.3753664207 | 7.3876517061 | $-6\cdot10^{-14}$ |
| $\ell_{1.5}$ ball | 7.3851214382 | 7.3925130789 | 7.3966942309 | $7\cdot10^{-4}$ (non-smooth $\rho$) |
| $\ell_6$ box (1,1.5,0.7) | 7.3115425041 | 7.3543761863 | 7.3766757285 | $9\cdot10^{-9}$ |
| non-symmetric, $\varepsilon=0.5$ | 7.3864304577 | 7.3999754358 | 7.4010329678 | $9\cdot10^{-13}$ |
| non-symmetric, $\varepsilon=1.5$ | 7.2684637685 | 7.3659458273 | 7.3842897407 | $1\cdot10^{-11}$ |

$\beta(B_3)=3\pi^2/4=7.4022033008$. The monotonicity and the Lutwak identity hold to quadrature accuracy; the ratio approaches
the ball value along the orbit (consistent with Theorems B, C). Orbit experiments for non-convex bodies: §7.2 (to be added).

## 8. Claim ledger (constructor A)
| claim | tag |
|---|---|
| Lemma 2.1, Lemma 2.2, Cor 2.3, Lemma 2.4 (classical; full proofs here) | [proved] |
| Lemma 1 (one-step inequality, equality case), Lemma 2 | [proved] |
| Theorem A (all $m$, all $T\in GL(n)$, $n\ge3$) | [proved] modulo MSY Thm 1.1; audit pending |
| Remark 3.1 (Borel version) | [proved] modulo MSY Rem 1.4; audit pending |
| Prop 4.1 ($I^2K=cRK\Rightarrow RK=K$, any $n\ge2$) | [proved]; audit pending |
| Prop 4.2 (admissible $T$) and consequences (i)–(iii) | [proved] modulo MSY; audit pending |
| §4.3 direct rerun of MSY's variation for (T2) | [failed] (superseded) |
| §4.4 linearization with twist | [proved]; not needed |
| Theorem B (convex global attraction) | [proved] modulo MSY, Busemann, John, Blaschke; audit pending |
| Theorem C (dichotomy) | [proved] modulo MSY, FNRZ Thm 1; audit pending |
| Lemma M (orbit compactness for star bodies) | open (missing lemma); §6.2(b) bootstrap [conditional] |
| §6.3 spike example | [proved, sketch] |
| §7 numerics | [numerical] |
