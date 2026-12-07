STATUS (2026-12-07 19:36 UTC): v2 (constructor A), complete for this pass. Theorem A (every periodic point of $I$ in $\mathcal S_n$, $n\ge3$, in
particular every solution of $IK=TK$ and of $I^2K=cRK$, is a centred ellipsoid) is [proved] modulo MSY Thm 1.1. Theorems B
(global attraction for origin-symmetric convex bodies), C and D (for star bodies: converge to $B_n$ or $d_{BM}\to\infty$) are
[proved] modulo MSY (+ FNRZ, standard Sobolev facts). Missing lemma (no escape to infinity): §6.3. §6.5 gives approximate
2-cycles far from the ball [conditional]; §7.2 has orbit numerics [numerical]. AUDIT PENDING for everything.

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
* **Theorem D** [proved modulo MSY + FNRZ Thm 1 + standard Sobolev facts, §6.2]. $n\ge3$, $K$ a star body: either
  $d_{BM}(I^jK,B_n)\to1$ or $d_{BM}(I^jK,B_n)\to\infty$. The key input is Lemma 6.1: $I^3$ maps $\{B_n\subseteq L\subseteq MB_n\}$
  into a uniformly Hölder family.
* **Missing lemma** (§6.3, Lemma M): no orbit escapes, i.e. $\liminf_jd_{BM}(I^jK,B_n)<\infty$ for every star body. This would
  give global attraction for all star bodies. Lemma 1 alone cannot give it (§6.4). Near the cylinder/disc 2-cycles of §6.5,
  orbits linger arbitrarily far from $B_n$ for arbitrarily long [conditional on a leading-order model]. Lingering is seen
  numerically in $\mathbb R^3$: about 8 steps at Banach–Mazur distance about 8–33. All orbits computed in $\mathbb R^3$ converge
  (§7.2) [numerical].

The scalar periodic case $I^{2r}K=cK$ is implicit in Lin, arXiv:2611.23812, Thm 1.2 at the endpoint $m=n-1$ (see `NOTE.md`
§3.4), combined with MSY; Lin does not state it for $I$. The $GL$-twisted statements, Theorems B, C, D and §6.5 were not
found in the literature read (MSY, FNRZ, Spektor, Lin, Lin–Xiong); novelty check pending.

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

## 6. Star bodies: Theorems C, D and the missing lemma

### 6.1 Theorem C
**Theorem C.** Let $n\ge3$ and $K$ a star body in $\mathbb R^n$. Then exactly one of the following holds:
(i) $d_{BM}(I^jK,B_n)\to1$; (ii) the sequence $([I^jK])_{j\ge0}$ has no accumulation point in $(\mathcal S_n,d_{BM})$, i.e. there
is no star body $L$ with $\liminf_j d_{BM}(I^jK,L)=1$. [proved modulo MSY + FNRZ Thm 1]

*Proof.* Suppose $L$ is a star body and $d_{BM}(I^{j_k}K,L)\to1$ along $j_k\to\infty$. Exactly as in Step 3 of Theorem B
(Lemma 2(b),(c) and Lemma 1): $\beta(L)=\beta_\infty=\beta(IL)$, so $I^2L=cL$ and $L$ is a centred ellipsoid (MSY), hence
$d_{BM}(I^{j_k}K,B_n)\to1$. Take $k$ with $j_k\ge1$ and $d_{BM}(I^{j_k}K,B_n)<1+\delta_n$; $I^{j_k}K$ is origin-symmetric, so
[FNRZ, Thm 1] gives $d_{BM}(I^{j_k+i}K,B_n)\to1$ as $i\to\infty$, i.e. (i). (i) and (ii) are exclusive since $B_n$ is a star body. $\square$

### 6.2 Three-step smoothing and Theorem D (converge or escape)
Write $\mathcal R_0g(u)=\int_{S^{n-1}\cap u^\perp}g\,d\mathcal H^{n-2}$ (unnormalized), so $\rho_{IL}=\frac1{n-1}\mathcal R_0(\rho_L^{n-1})$.
Let $H^s=H^s(S^{n-1})$, $\|g\|_{H^s}^2=\sum_k(1+k(k+n-2))^s\|g_k\|_2^2$ ($g_k$ = degree-$k$ component). Standard facts used:
* (S1) Funk–Hecke (Groemer, *Geometric Applications of Fourier Series and Spherical Harmonics*, §3.4; Gardner GT App. C):
  $\mathcal R_0g=\sum_k\lambda_kg_k$, $\lambda_k=|S^{n-2}|P^{(n)}_k(0)$ ($P^{(n)}_k$ the Legendre polynomial of dimension $n$, $P^{(n)}_k(1)=1$);
  $\lambda_k=0$ for odd $k$ and $|\lambda_{2m}|=|S^{n-2}|\prod_{i=1}^m\frac{2i-1}{n+2i-3}\le C_n(1+2m)^{-(n-2)/2}$. Hence
  $\|\mathcal R_0g\|_{H^{s+(n-2)/2}}\le C_n\|g\|_{H^s}$ for $s\ge0$.
* (S2) For $0<s<1$, $\|g\|_{H^s}^2\asymp\|g\|_2^2+\iint|g(x)-g(y)|^2|x-y|^{-(n-1)-2s}\,dx\,dy$; so if $F$ is $\Lambda$-Lipschitz on the
  range of $g$, then $\|F\circ g\|_{H^s}\le C(\|F\circ g\|_2+\Lambda\|g\|_{H^s})$.
* (S3) For $g\in H^1\cap L^\infty$ and $F\in C^1$ near the range of $g$: $F\circ g\in H^1$, $\nabla(F\circ g)=F'(g)\nabla g$.
* (S4) Sobolev embedding $H^s(S^{n-1})\subset C^{0,\alpha}(S^{n-1})$ for $s>\frac{n-1}2+\alpha$, $0<\alpha<1$.

**Lemma 6.1 (smoothing)** [proved modulo (S1)–(S4)]. Let $n\ge3$, $M\ge1$, $0<\alpha<\frac12$. There are $c=c(n)>0$ and
$C=C(n,M,\alpha)$ such that for every star body $L$ with $B_n\subseteq L\subseteq MB_n$: $c\le\rho_{I^3L}\le C$ and
$\|\rho_{I^3L}\|_{C^{0,\alpha}}\le C$.

*Proof.* $\rho_0=\rho_L\in[1,M]$, $f_0=\rho_0^{n-1}$, $\|f_0\|_2\le C$. $\rho_1=\rho_{IL}=\frac{\mathcal R_0f_0}{n-1}$ takes values in
$[c_1,M^{n-1}c_1]$, $c_1=\frac{|S^{n-2}|}{n-1}$, and $\|\rho_1\|_{H^{1/2}}\le\|\rho_1\|_{H^{(n-2)/2}}\le C$ by (S1). $f_1=\rho_1^{n-1}$ is
bounded in $H^{1/2}$ by (S2) ($x\mapsto x^{n-1}$ is Lipschitz on the bounded range). $\rho_2=\frac{\mathcal R_0f_1}{n-1}$ is bounded in
$H^{\frac12+\frac{n-2}2}\subseteq H^1$ (as $n\ge3$), with values in a compact subinterval of $(0,\infty)$; $f_2=\rho_2^{n-1}$ is bounded in $H^1$
by (S3); $\rho_3=\rho_{I^3L}=\frac{\mathcal R_0f_2}{n-1}$ is bounded in $H^{1+\frac{n-2}2}=H^{n/2}$, and $\frac n2>\frac{n-1}2+\alpha$, so (S4)
applies. Lower bounds: $\rho_{k+1}\ge c_1(\min\rho_k)^{n-1}$. $\square$

**Theorem D** [proved modulo MSY, FNRZ Thm 1, (S1)–(S4)]. Let $n\ge3$ and $K$ a star body. If
$\liminf_{j\to\infty}d_{BM}(I^jK,B_n)<\infty$, then $d_{BM}(I^jK,B_n)\to1$. Equivalently: for every star body, either
$d_{BM}(I^jK,B_n)\to1$ or $d_{BM}(I^jK,B_n)\to\infty$.

*Proof.* Take $M$ and $j_k\to\infty$ with $d_{BM}(K_{j_k},B_n)<M$, $K_j=I^jK$; choose $T_k\in GL(n)$ with
$B_n\subseteq T_kK_{j_k}\subseteq MB_n$. By §2.1, $I^3(T_kK_{j_k})=c_kT_k^{-t}K_{j_k+3}$ with $c_k>0$. By Lemma 6.1 and Arzelà–Ascoli a
subsequence of $\rho_{I^3(T_kK_{j_k})}$ converges uniformly to a continuous $\rho\ge c>0$, the radial function of a star body
$L$; uniform convergence with a positive lower bound gives $d_{BM}(K_{j_k+3},L)\to1$. So the orbit has an accumulation point
in $(\mathcal S_n,d_{BM})$, and Theorem C gives $d_{BM}(K_j,B_n)\to1$. $\square$

(This replaces the earlier conditional "bootstrap" remark: bounded Banach–Mazur distance along a subsequence already suffices.)

### 6.3 The missing lemma
**Missing Lemma M (no escape to infinity).** For every star body $K\subset\mathbb R^n$, $n\ge3$:
$\liminf_{j\to\infty}d_{BM}(I^jK,B_n)<\infty$.
By Theorems C and D, Lemma M is equivalent to each of: (i) every orbit has an accumulation point in $(\mathcal S_n,d_{BM})$;
(ii) $B_n$ attracts every star body in $\mathcal S_n$. It holds when some iterate $I^{j_0}K$ ($j_0\ge1$) is convex (Theorem B).
§6.4–§6.5 show that it cannot follow from the Lyapunov function $\beta$ plus local information, and §7.2 gives numerical
evidence for it.

### 6.4 Lemma 1 alone cannot give compactness
[proved] There are origin-symmetric star bodies $K_\varepsilon$ ($\varepsilon\to0$) with $\beta(K_\varepsilon)\ge\beta_0>0$,
$d_{BM}(K_\varepsilon,B_n)\to\infty$ and $d_{BM}(IK_\varepsilon,B_n)\to\infty$.
*Construction.* Let $h=\varepsilon^{-(n-1)/n}$, let $\varphi(\theta)$ be the angle between $\theta$ and the line $\mathbb Re_n$, and let
$\rho_{K_\varepsilon}=\max(1,h\chi(\varphi/\varepsilon))$, where $\chi$ is continuous, $\chi=1$ on $[0,\frac12]$, $\chi=0$ on $[1,\infty)$, $0\le\chi\le1$.
* $K_\varepsilon\subseteq B_n\cup Z(h\sin\varepsilon,h)$ and $he_n\in K_\varepsilon$, so §6.5(b1) gives
  $d_{BM}(K_\varepsilon,B_n)\ge\min(\frac h2,\frac1{3h\sin\varepsilon})\ge c\,\varepsilon^{-1/n}$.
* $|K_\varepsilon|\le|B_n|+2\omega_{n-1}h^n\sin^{n-1}\varepsilon\le C$ (as $h^n\varepsilon^{n-1}=1$), and $|IK_\varepsilon|\ge|IB_n|$ (monotonicity of $I$), so
  $\beta(K_\varepsilon)\ge|IB_n|/C^{n-1}=:\beta_0$.
* $u^\perp$ contains a direction with $\varphi<\varepsilon$ only if $|u_n|<\sin\varepsilon$; hence $\rho_{IK_\varepsilon}(u)=\omega_{n-1}$ for $|u_n|\ge\sin\varepsilon$,
  and $IK_\varepsilon\subseteq\omega_{n-1}B_n\cup D(R,R\sin\varepsilon)$ with $R=\max\rho_{IK_\varepsilon}$. For $u\perp e_n$, $K_\varepsilon\cap u^\perp$ contains the
  $(n-1)$-dimensional sector $\{\varphi\le\varepsilon/2,\ |x|\le h\}$, of volume $\ge c_n\varepsilon^{n-2}h^{n-1}=c_n\varepsilon^{-1/n}$. So
  $c_n\varepsilon^{-1/n}\le R\le\omega_{n-1}+C_n\varepsilon^{n-2}h^{n-1}\le C_n'\varepsilon^{-1/n}$, $t:=R\sin\varepsilon\le C_n'\varepsilon^{1-1/n}$, and §6.5(b2) gives
  $d_{BM}(IK_\varepsilon,B_n)\ge\min(\frac{c_n\varepsilon^{-1/n}}{2\omega_{n-1}},\frac{\omega_{n-1}}{3t})\to\infty$. $\square$

So the monotone quantity $\beta$ does not control Banach–Mazur distance, even on intersection bodies; Lemma M needs a
different input.

### 6.5 Approximate 2-cycles far from the ball (cylinder $\leftrightarrow$ disc)
Write $x=(x',x_n)$, $Z(r,\ell)=\{|x'|\le r,\ |x_n|\le\ell\}$ (cylinder), $D(R,t)=\{|x_n|\le t,\ |x|\le R\}$ (disc), $r,t<\frac13$, $\ell,R>2$.

(a) *Sections* [proved]. If $u_n\ne0$ and $r|u'|\le\ell|u_n|$, then $Z\cap u^\perp$ is the graph over the ball $\{|x'|\le r\}\subset e_n^\perp$ of
$x'\mapsto-\langle u',x'\rangle/u_n$, so $|Z\cap u^\perp|=\omega_{n-1}r^{n-1}/|u_n|$; if $u_n=0$, $|Z\cap u^\perp|=2\ell\,\omega_{n-2}r^{n-2}$. For
$v'\ne0$, $D\cap v^\perp$ is the $(n-1)$-ball of radius $R$ in $v^\perp$ cut by a slab of half-width $t/|v'|$, so
$|D\cap v^\perp|\le2\omega_{n-2}R^{n-2}t/|v'|$, with ratio $\to1$ when $t/|v'|=o(R)$; and $|D\cap v^\perp|=\omega_{n-1}R^{n-1}$ when $t/|v'|\ge R$.

(b) *Distances* [proved]. Let $K$ be a star body. (b1) If $B_n\subseteq K\subseteq B_n\cup Z(r,\ell)$ and $K$ contains a point $y$ with
$|y_n|\ge\ell_0$, then $d_{BM}(K,B_n)\ge\min(\frac{\ell_0}2,\frac1{3r})$. (b2) If $\omega B_n\subseteq K\subseteq\omega B_n\cup D(R,t)$ ($\omega>0$) and $K$
contains a point $y$ with $|y'|\ge R_0$, then $d_{BM}(K,B_n)\ge\min(\frac{R_0}{2\omega},\frac\omega{3t})$. In particular
$d_{BM}(B_n\cup Z(r,\ell),B_n)\ge\min(\frac\ell2,\frac1{3r})$ and $d_{BM}(B_n\cup D(R,t),B_n)\ge\min(\frac R2,\frac1{3t})$.
Proof of (b1). Recall $d_{BM}(K,B_n)=\inf\{s:E\subseteq K\subseteq sE,\ E\text{ a centred ellipsoid}\}$. Let $E\subseteq K\subseteq sE$. If
$E\subseteq\{|x_n|\le2\}$, then $y\in sE$ gives $s\ge\ell_0/2$. Otherwise pick $p\in E$ with $|p_n|>2$; then $p\notin B_n$, so $p\in Z$ and
$|p'|\le r$. For $q\in E$ (replaced by $-q$ if needed so that $p_nq_n\ge0$), $x=\frac{p+q}2\in E\subseteq K$ has $|x_n|>1$, so $x\in Z$ and
$|q'|\le2r+|p'|\le3r$. Thus $E\subseteq\{|x'|\le3r\}$, and $B_n\subseteq sE$ gives $s\ge\frac1{3r}$. (b2) is the same with the roles of $x'$
and $x_n$ exchanged. If $E\subseteq\{|x'|\le2\omega\}$, then $s\ge R_0/(2\omega)$. Otherwise some $p\in E$ has $|p'|>2\omega$, so $p\in D$ and
$|p_n|\le t$; for $q\in E$ with $\langle p',q'\rangle\ge0$ the midpoint has $|x'|\ge|p'|/2>\omega$, so $x\in D$ and $|q_n|\le3t$. Hence
$E\subseteq\{|x_n|\le3t\}$ and $\omega B_n\subseteq sE$ gives $s\ge\omega/(3t)$. $\square$

(c) *Leading-order model* [conditional on: as $r\to0$ with $V:=r^{n-1}\ell$ fixed, the overlap, truncation and union corrections
in (a) change the radial functions by at most a factor $C_n$ everywhere and by a factor $1+o(1)$ outside a set of directions
carrying volume $o(1)$; this is what (a) suggests, since $\rho_{I(B\cup Z)}=|B\cap u^\perp|+|Z\cap u^\perp|-|B\cap Z\cap u^\perp|$ lies
between the maximum and the sum of the two section volumes]. "$\approx$" below is in this sense. From (a), with
$\kappa=2\omega_{n-2}/\omega_{n-1}$,
$$\omega_{n-1}^{-1}I(B_n\cup Z(r,\ell))\approx B_n\cup D(\kappa r^{n-2}\ell,\ r^{n-1}),\qquad
\omega_{n-1}^{-1}I(B_n\cup D(R,t))\approx B_n\cup Z(\kappa tR^{n-2},\ R^{n-1}).$$
The composite $(r,\ell)\mapsto(r',\ell')$ satisfies $r'/\ell'=r/\ell$ exactly and $V'=\kappa^{n(n-1)}V^{(n-1)^2}$. So
$V^*=\kappa^{-(n-1)/(n-2)}$ ($=\pi^2/16$ for $n=3$) is a fixed point, unstable with multiplier $(n-1)^2$ for $\log V$. Hence, in the
model, $K_r:=B_n\cup Z(r,V^*r^{1-n})$ satisfies $I^2K_r\approx cK_r$, while by (b) $d_{BM}(K_r,B_n)\ge\min(\frac{V^*}{2r^{n-1}},\frac1{3r})\to\infty$.
Exact 2-cycles do not exist (Theorem A), so the corrections decide the fate of each orbit. The model predicts that orbits
started near $V^*$ stay far from $B_n$ for about $\log_{(n-1)^2}(1/|\log(V/V^*)|)$ double steps. They then escape either toward
the ball ($V\to0$) or toward a fat cylinder-like body in which the ball becomes negligible ($V\to\infty$), and in both cases
toward a region where the orbit is observed to converge (§7.2). For $n=3$, the excess volume fraction
$E=|K\setminus B|/|B|$ obeys $E\mapsto\frac{32}{3\pi^2}E^2$ per step, so $E^*=\frac{3\pi^2}{32}\approx0.925$. Volumes are modelled
to relative error $o(1)$, so the model gives $\beta(K_r)\to\beta(B_n)(1+E^*)^{-(n-2)}$, where $E^*$ is the excess volume fraction at
$V^*$ (for $n=3$: $7.40/1.925\approx3.85$).

(d) *Consequences.* [conditional on (c); supported by §7.2] (i) There is no stability version of "Lemma 1 equality $\Rightarrow$
ellipsoid" in $(\mathcal S_n,d_{BM})$: along $K_r$ the increment $\beta(IK_r)-\beta(K_r)$ tends to $0$ (as $\beta(I^2K_r)/\beta(K_r)\to1$
and $\beta$ is monotone), while $d_{BM}(K_r,B_n)\to\infty$ and $\beta(K_r)$ stays well below $\beta(B_n)$. (ii) Lemma M is a genuinely global statement: orbits can spend arbitrarily many steps
arbitrarily far from $B_n$. A multi-scale arrangement of such near-cycles (a thin cylinder carrying a much thinner one, and so
on) is the natural candidate for an orbit with $d_{BM}\to\infty$; it was not analysed.

## 7. Numerical evidence

### 7.1 One-step inequality and Lutwak's identity [numerical]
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
the ball value along the orbit (consistent with Theorems B, C).

### 7.2 Orbits of non-convex star bodies in $\mathbb R^3$ [numerical]
$D_j$ denotes $\max/\min$ of the radial function of $M_j^{-1/2}I^jK$, $M_j$ the inertia matrix; $D_j\ge d_{BM}(I^jK,B_3)$.
"Axis ratio" is the square root of the eigenvalue ratio of $M_j$ at the last step (the axis ratio of the limiting ellipsoid).

(a) `code_A/orbit_sh.py` (output `orbit_sh_out.txt`, about 4 min). Spherical harmonics up to degree $L=96$ on a $146\times290$
Gauss–Legendre × uniform grid, with $\rho_{IK}=\pi\sum_kP_k(0)(\rho_K^2)_k$ (Funk–Hecke). Checks: the ball is reproduced exactly
($\rho_{IB}=\pi$, $\beta=3\pi^2/4$ to $10^{-14}$); for the ellipsoid $(1,2,\frac12)$ at $L=24$, $D=1.001$.

| initial body | $\beta_0$ | $\beta(B_3)-\beta_{25}$ | $D_0$ | $D_{25}$ | axis ratio |
|---|---|---|---|---|---|
| 2 Gaussian spikes ($\pm e_1,\pm e_2$; amplitude 4, width 0.15) | 5.842 | $2.4\cdot10^{-6}$ | 5.67 | 1.002 | 3.31 |
| 3 spikes (axes; amplitude 6, width 0.1) | 4.453 | $5.9\cdot10^{-6}$ | 6.98 | 1.003 | 1.00 |
| 1 spike ($\pm e_3$; amplitude 8, width 0.08) | 6.405 | $4.8\cdot10^{-5}$ (resolution floor) | 3.70 | 1.003–1.007 | 17.6 |
| random non-symmetric $\exp(\text{quartic})$ | 4.737 | $6.2\cdot10^{-8}$ | 18.3 | 1.0004 | 4.05 |

$\beta_j$ is strictly increasing in every run.

(b) `code_A/orbit_scan.py` (outputs `orbit_scan_out.txt`, `orbit_scan_L160_out.txt`, `orbit_scan_thin_out.txt`). Single spike
$\rho_0=1+A\exp(-(1-|\theta_3|)/s^2)$, 30 steps.
* $s=0.1$, $L=96$, $A\in\{1,2,3,4,5,6,8,12\}$: all orbits converge, with $D_{30}\le1.0005$ except at $A=8,12$, which floor at
  1.003–1.015 because of resolution. The limiting axis ratio is $1.11,1.36,2.04,4.01,7.82,11.7,16.6,20.4$: it grows continuously
  with $A$, and there is no threshold at this width.
* At $L=160$ the $A=8$ floor disappears ($\beta$-deficit $1.1\cdot10^{-8}$, $D_{30}=1.000$).
* $s=0.05$, $L=160$: $A=3,10$ converge ($D_{30}\le1.001$). $A=30$ (axis ratio about 44) is still resolution-limited
  ($\beta$-deficit $1.9\cdot10^{-3}$, $D_{30}\approx1.04$).

(c) `code_A/orbit_axi.py` (output `orbit_axi_out.txt`, about 30 s). Axisymmetric bodies, computed with 1D quadrature on
6000-point Chebyshev-type grids in the colatitude and on great circles. Checks: the ball is exact, $\beta(B_3)$ is reproduced to
$10^{-8}$, and a spheroid gives $D=1+10^{-7}$. The initial body is $B_3\cup Z(r,\ell)$ with $\ell=E_0/(1.5r^2)$, where $E_0$ is the
excess volume fraction; the model of §6.5(c) has $E^*=0.925$.
* $r=0.1$. $E_0=0.6$: the ball wins, $D_{15}=1.03$. $E_0=0.925,1.0,1.3$: the cylinder wins. The excess grows, $\max\rho$ reaches
  60–420 times the ball radius, and the body tends to a long spheroid ($D_{15}=1.14,1.08,1.02$).
* $r=0.03$ (angular width $4\cdot10^{-5}$). $E_0=0.925$: $D_j\ge7.7$ for $j\le8$ (first values $33,26,25,20,28$), and $\beta$ moves
  only from 3.98 to 4.34 during $j\le4$ (the model gives 3.85); then the ball wins, with $D_{15}=1.02$. $E_0=0.95$: $D_j\ge13$ for
  $j\le8$, and $\beta$ moves from 3.98 to 4.24 during $j\le5$; then the ball wins, with $D_{15}=1.06$.
* Accuracy of the single-step model $E_{j+1}=\frac{32}{3\pi^2}E_j^2$: at $r=0.03$, $E_1=0.991$ against a predicted 0.923; at $r=0.1$,
  $1.32$ against 0.90. The model is qualitatively right and improves as $r\to0$; its constant has an $O(1)$ error at moderate $r$.
* For $r=0.1$, $E_0=1.3$, the late steps ($\max\rho/\text{ball}\approx400$) show $\beta$ fluctuations of order $10^{-3}$, including one
  negative deficit. These are quadrature errors for extremely elongated bodies, not a violation of Lemma 1.

Summary: every orbit tested converges in $\mathcal S_3$ (evidence for Lemma M). Thin cylinders near $E^*$ show the lingering far
from $B_3$ predicted in §6.5: about 8 steps with $D_j\ge7.7$ and an almost stalled $\beta$.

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
| Lemma 6.1 (three-step smoothing) | [proved] modulo (S1)–(S4) (standard); audit pending |
| Theorem D (converge or $d_{BM}\to\infty$) | [proved] modulo MSY, FNRZ Thm 1, (S1)–(S4); audit pending |
| Lemma M (no escape: $\liminf_jd_{BM}(I^jK,B_n)<\infty$) | open (missing lemma) |
| §6.4 spike example | [proved] |
| §6.5(a),(b) cylinder/disc sections and $d_{BM}$ bounds | [proved] |
| §6.5(c),(d) approximate 2-cycles $K_r$, $V^*$, no stability of Lemma 1 far from $B_n$ | [conditional on the leading-order error bounds stated in (c)] |
| §7.1 identity and monotonicity checks; §7.2 orbit experiments | [numerical] |
