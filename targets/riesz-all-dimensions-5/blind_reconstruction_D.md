Curated by Paata Ivanisvili

# N041, statements D: blind reconstruction

Start time (America/Los_Angeles): Wed Dec 30 03:23:16 AM PST 2026. End time: Wed Dec 30 03:54:21 AM PST 2026

Files read: blind_inputs/n041_D_blind_statements.md (md5 e5ca3c96dd9fd7e0c32f07a021a35e3c), blind_inputs/n041_D2_blind_statements.md (md5 006c6f0f272ad3ab7fb517a4a8679f2c), briefs/CHECK_BRIEF.md. No other file on N041, N045, N050 was opened. No hints were asked for (level 1). One search in the literature, only to check the bibliographic data of the paper quoted in Section 7.

## Status table

| Statement | Verdict | Level | Remarks | Where |
|---|---|---|---|---|
| Proposition 3 | PROVED | 1 | also under the weaker assumption (G1') of Section 0 | Section 1 |
| Theorem 1 | PROVED | 1 | | Section 2 |
| Theorem 2 | PROVED | 1 | stronger: the term Lambda^2 mu(R^d) is not needed | Sections 3, 4 |
| Corollary | PROVED | 1 | | Section 5 |
| Theorem 4 | PROVED | 1 | also with any constant A >= 1 in place of 2 in (Z2) | Sections 3, 6 |

*Plan.* Section 0: tools. Section 1: growth bounds by compactness (stress limit, tidal limit). Section 2: Theorem 1 by touching balls and induction on the dimension. Section 3: one-scale lower bound and almost orthogonality. Sections 4-6: Theorem 2, Corollary, Theorem 4. Section 7: remarks, order of the constants, points to attack.

# 0. Conventions and tools

$U(x,r)$ are open balls, $\lceil s\rceil$ is the smallest integer $>s$. $C,c>0$ depend only on $s,d,C_0$ unless stated otherwise. For matrices $A:B=\sum A_{ik}B_{ik}$. "$\nu_j\to\nu$ weakly" means convergence of the integrals of functions in $C_c(\mathbb R^d)$.

**0.1. Notation.** Let $\nu\ne0$ satisfy (G2). Fix a base point in $\operatorname{supp}\nu$; after a translation it is $0$. Put $h(r)=\nu(B(0,r))>0$ and
$$\theta(r)=\frac{h(r)}{r^s},\quad g(r)=r\,\theta(r),\quad\gamma(r)=\frac{\theta(r)}r,\quad P(r)=\int_0^rg(t)\frac{dt}t,\quad T(r)=\int_r^\infty\gamma(t)\frac{dt}t .$$
Instead of (G1) we use the weaker assumption

(G1') $P(1)<\infty$ and $T(1)<\infty$.

It follows from (G1), and also from $\nu(B(x,r))\le\Lambda r^s\max(r,\frac1r)^{1/2}$. Under (G1') $P,T$ are finite on $(0,\infty)$, $P(0+)=0$, $T(\infty)=0$. By (G2)

(0.1) $C_0^{-1}h(r)\le\nu(B(x,r))\le C_0h(r)$ for $x\in\operatorname{supp}\nu$, $r>0$.

(0.2) *If $\operatorname{supp}\nu$ lies in an affine subspace of dimension $m$, then $h(r')\le C_03^m(\frac{r'}r)^mh(r)$ for $r\le r'$. Always $h(2r)\le D\,h(r)$, $D=5^dC_0$.* [A maximal $r$-separated subset of $\operatorname{supp}\nu\cap B(0,r')$ has at most $(\frac{2r'}r+1)^m$ points $x_i$, and the balls $B(x_i,r)$ cover this set.]

(0.3) *For $M\ge1$ there is $K_M\ge1$ (depending on $M,s,d,C_0$) with $K_M^{-1}g(t)\le g(u)\le K_Mg(t)$ for $t\le u\le Mt$ and $\int_t^{Mt}g\frac{du}u\le K_M\min(g(t),g(Mt))$; hence $\int_t^{Mt}\gamma\frac{du}u\le K_Mt^{-2}\min(g(t),g(Mt))$.* [$h$ is non-decreasing and doubling.]

*Dilations.* $\nu^\lambda(E)=\nu(\lambda E)/h(\lambda)$ satisfies (G2) with the same $C_0$, $h^\lambda(1)=1$, and

(0.4) $g^\lambda(r)=\frac{g(\lambda r)}{g(\lambda)}$, $\ P^\lambda(r)=\frac{P(\lambda r)}{g(\lambda)}$, $\ r^2T^\lambda(r)=\frac{(\lambda r)^2T(\lambda r)}{g(\lambda)}$. The reflectionless property is invariant under translations, dilations and multiplication by constants.

**0.2. Potentials.** Let (G1'), (G2) hold. By integration over the levels, for $x\in\operatorname{supp}\nu$, $R>0$ (note $\nu(\{x\})=0$)

(0.5) $\displaystyle\int_{|x-y|\le R}|x-y|^{1-s}d\nu(y)=(s-1)\int_0^R\frac{\nu(B(x,t))}{t^s}dt+\frac{\nu(B(x,R))}{R^{s-1}}\in\Big[\frac{s-1}{C_0}P(R),\ C_0\big((s-1)P(R)+g(R)\big)\Big]$,

(0.6) $\displaystyle\int_{|y|>R}|y|^{-s-1}d\nu(y)=(s+1)\int_R^\infty\frac{h(t)-h(R)}{t^{s+2}}dt=(s+1)T(R)-\gamma(R)$.

**0.3. The pairing.** Let $\nu$ satisfy (G1'), (G2), $0\in\operatorname{supp}\nu$. For $\rho>0$ and a Lipschitz function $\phi$ with support in $B(0,\rho)$ let
$$I_\rho(\phi)=\frac12\iint_{B(0,2\rho)^2}K(x-y)(\phi(x)-\phi(y))d\nu d\nu+\int\phi(x)\int_{|y|>2\rho}(K(x-y)-K(-y))d\nu(y)d\nu(x)\in\mathbb R^d .$$
As $|K(x-y)-K(-y)|\le C|x||y|^{-s-1}$ for $|y|\ge2|x|$, (0.5) and (0.6) show absolute convergence and

(0.7) $|I_\rho(\phi)|\le C\,\|\phi\|_{Lip}\,h(2\rho)\,\big(P(4\rho)+g(4\rho)\big)+C\rho\,T(2\rho)\int|\phi|d\nu$.

If $\int\phi\,d\nu=0$, then for $R>2\rho$ the integral $\frac12\iint_{B(0,R)^2}K(x-y)(\phi(x)-\phi(y))d\nu d\nu$ is the first term of $I_\rho(\phi)$ plus $\int\phi(x)\int_{2\rho<|y|\le R}K(x-y)d\nu d\nu$, and here $K(-y)$ may be subtracted; so it converges to $I_\rho(\phi)$ for $R\to\infty$. The same is true for the expression $\langle R\nu,\phi\rangle$ with any admissible $a,\rho$. Hence $\langle R\nu,\phi\rangle$ does not depend on $(a,\rho)$ and equals $I_\rho(\phi)$.

Let $\nu$ be reflectionless. Then the linear map $I_\rho$ vanishes on the kernel of the functional $\phi\mapsto\int\phi\,d\nu\not\equiv0$, so $I_\rho(\phi)=c_\rho\int\phi\,d\nu$ with a vector $c_\rho$. For Lipschitz fields $X:\mathbb R^d\to\mathbb R^d$ with support in $B(0,\rho)$ we take the $i$-th component of this identity for $\phi=X_i$ and sum:

(0.8) $\displaystyle\frac12\iint_{B(0,2\rho)^2}K(x-y)\cdot(X(x)-X(y))d\nu d\nu+\int X(x)\cdot\int_{|y|>2\rho}(K(x-y)-K(-y))d\nu(y)d\nu(x)=c_\rho\cdot\int X\,d\nu .$

**0.4. Weak limits. Lemma 0.1.** *Let $\nu_j$ satisfy (G2) with the constant $C_0$, $0\in\operatorname{supp}\nu_j$, $h_j(1)=1$. A subsequence converges weakly to a measure $\nu\ne0$ that satisfies (G2) with the same $C_0$, $0\in\operatorname{supp}\nu$, and for this subsequence*

(0.9) $\limsup_jh_j(r)\le h(r)\le D\liminf_jh_j(r)$ *for all $r>0$.*

Proof. By (0.2) $h_j(R)\le C_R$, so a subsequence converges weakly to some $\nu$. For compact $F$ and open bounded $U$, $\nu(F)\ge\limsup\nu_j(F)$, $\nu(U)\le\liminf\nu_j(U)$. This gives (0.9), as $h(r)\le\nu(U(0,2r))\le\liminf h_j(2r)$. By (0.2), $h_j(\epsilon)\ge c_\epsilon>0$; so $h(\epsilon)>0$ and $0\in\operatorname{supp}\nu\neq\emptyset$. If $x\in\operatorname{supp}\nu$, then $\liminf\nu_j(U(x,\epsilon))>0$ for all $\epsilon>0$, so there are $x_j\in\operatorname{supp}\nu_j$, $x_j\to x$. Let $x,y\in\operatorname{supp}\nu$, $x_j\to x$, $y_j\to y$ such points, $\epsilon>0$. Then
$$\nu(B(x,r))\le\nu(U(x,r+\epsilon))\le\liminf\nu_j(B(x_j,r+2\epsilon))\le C_0\limsup\nu_j(B(y_j,r+2\epsilon))\le C_0\,\nu(B(y,r+3\epsilon)),$$
and $\epsilon\to0$ gives (G2). $\square$

**Lemma 0.2 (stability).** *Let $\nu_j\to\nu$ weakly, $0\in\operatorname{supp}\nu$, let the integrals in $I_\rho^{\nu_j}$ converge absolutely ((G2) is not assumed for $\nu_j$), and assume*

(U1) $\lim_{\delta\to0}\limsup_j\sup\{\int_{|x-y|<\delta}|x-y|^{1-s}d\nu_j(y):x\in\operatorname{supp}\nu_j\cap B(0,R)\}=0$ *for every $R$;*
(U2) $\lim_{R\to\infty}\limsup_j\int_{|y|>R}|y|^{-s-1}d\nu_j(y)=0$;
(U3) $I^{\nu_j}_\rho(\phi_j)\to0$ *for every $\rho>0$ and all sequences of functions $\phi_j$ with support in $B(0,\rho)$, bounded Lipschitz constants and $\int\phi_jd\nu_j=0$.*

*Then all integrals in $I^\nu_\rho$ converge absolutely and $\langle R\nu,\phi\rangle=0$ for every Lipschitz $\phi$ with compact support and $\int\phi\,d\nu=0$.*

Proof. $\sup_j\nu_j(B(0,R))<\infty$ for every $R$. (U1), (U2) pass to $\nu$: for $x\in\operatorname{supp}\nu$ take $x_j\in\operatorname{supp}\nu_j$, $x_j\to x$; if $0\le\omega\le1_{U(0,\delta)}$ is continuous and $L>0$, then $\int\omega(x-y)\min(|x-y|^{1-s},L)d\nu(y)=\lim_j\int\omega(x_j-y)\min(|x_j-y|^{1-s},L)d\nu_j(y)$; let $\omega\uparrow1_{U(0,\delta)}$, $L\to\infty$. (U2) is similar. So the integrals converge absolutely. Let $\phi$ be as in the claim, $\phi_0\ge0$ Lipschitz with compact support and $\phi_0(0)>0$. Choose $\rho$ such that both supports lie in $B(0,\rho)$ and $\nu(\partial B(0,2\rho))=0$. *For every Lipschitz $\psi$ with support in $B(0,\rho)$, $I^{\nu_j}_\rho(\psi)\to I^\nu_\rho(\psi)$:* the part $|x-y|<\delta$ of the first integral is at most $\|\psi\|_{Lip}\nu_j(B(0,2\rho))$ times the supremum in (U1), the part $|y|>R$ of the second is at most $C\rho\int|\psi|d\nu_j$ times the integral in (U2); both are small uniformly for large $j$. What remains (with a continuous cut-off near the diagonal, and with $\nu(\partial B(0,R))=0$) is the integral of a bounded function with compact support that is continuous off a $\nu\otimes\nu$-null set, and $\nu_j\otimes\nu_j\to\nu\otimes\nu$ weakly.
Let $t_j=\int\phi\,d\nu_j/\int\phi_0d\nu_j\to0$, $\phi_j=\phi-t_j\phi_0$. Then $I_\rho^\nu(\phi)=\lim I^{\nu_j}_\rho(\phi)=\lim[I^{\nu_j}_\rho(\phi_j)+t_jI^{\nu_j}_\rho(\phi_0)]=0$. $\square$

**0.5. A quadratic inequality.** *For a finite measure $m$ with $\iint|x-y|^{1-s}dm\,dm<\infty$ and a bounded Borel field $a:\mathbb R^d\to\mathbb R^d$*

(0.10) $\displaystyle\iint\frac{(a(x)\cdot(x-y))(a(y)\cdot(x-y))}{|x-y|^{s+1}}dm\,dm\le\frac1{s-1}\iint a(x)\cdot a(y)|x-y|^{1-s}dm\,dm .$

This is given; here is a short proof. Let $\Gamma_\lambda(z)=e^{-\lambda|z|^2}$, $\lambda>0$. Its Fourier transform is positive, so $\iint a(x)\cdot[-D^2\Gamma_\lambda(x-y)]a(y)dm\,dm=c\int\widehat{\Gamma_\lambda}(\xi)\,|\xi\cdot\widehat{am}(\xi)|^2d\xi\ge0$, and $-D^2\Gamma_\lambda(z)=2\lambda e^{-\lambda|z|^2}(I-2\lambda z\otimes z)$. Multiply by $\frac12\lambda^{\frac{s-1}2-2}d\lambda$ and integrate over $(0,\infty)$: since $\int_0^\infty e^{-\lambda|z|^2}\lambda^{b-1}d\lambda=\Gamma(b)|z|^{-2b}$ and $2\Gamma(\frac{s+1}2)=(s-1)\Gamma(\frac{s-1}2)$, the result is $\Gamma(\frac{s-1}2)$ times the difference $\iint a(x)\cdot a(y)|x-y|^{1-s}-(s-1)\iint(\dots)$. Fubini's theorem applies because of the finite energy. $\square$

# 1. Proposition 3

*Idea.* $P(r)$ is (up to constants) the energy per unit mass that comes from the scales $\le r$, $r^2T(r)$ the one that comes from the field of the far masses, and $g(r)=h(r)r^{1-s}$ the contribution of the scale $r$. The proposition says that $P(r)+r^2T(r)\le Cg(r)$. If $P$ dominates, then in the limit the measure carries a stress tensor $\sigma\ge0$ with $\operatorname{div}(\sigma\nu)=0$, and (0.10) gives $\sigma\le\frac{\operatorname{tr}\sigma}{s-1}I$; a monotonicity formula and a rigidity argument show that $h$ grows faster than $r^{s-1}$. If $T$ dominates, then in the limit the support lies in the kernel of a tidal matrix, whose dimension is $<s+1$.

**Definition.** Let $c_1=\frac{s-1}{C_0}$, $C_1=C_0s$. $\mathcal S$ is the set of all measures $\nu$ with (G2) (constant $C_0$), $0\in\operatorname{supp}\nu$, for which there is a Borel function $\sigma$ with values in the symmetric $d\times d$ matrices and

(S1) $\sigma\ge0$, $\ c_1\le\operatorname{tr}\sigma\le C_1$, $\ \sigma\le\frac{\operatorname{tr}\sigma}{s-1}I\ $ $\nu$-almost everywhere;
(S2) $\int\sigma:DX\,d\nu=0$ for all $X\in C_c^1(\mathbb R^d;\mathbb R^d)$.

**Lemma 1.1 (pressure limits).** *Let $\nu_j$ be reflectionless with (G1'), (G2), $0\in\operatorname{supp}\nu_j$, $h_j(1)=1$, $P_j(1)\to\infty$ and $T_j(1)/P_j(1)\to0$. Then a subsequence converges weakly to a measure $\nu\in\mathcal S$.*

Proof. Write $p_j=P_j(1)\ge1$. By (0.3), $|P_j(R)-p_j|\le C_R$ for every fixed $R>0$. Take the subsequence of Lemma 0.1. For $x\in\operatorname{supp}\nu_j$, $0<\delta\le1$ let
$$\sigma_j^\delta(x)=\frac1{p_j}\int_{|x-y|<\delta}\frac{(x-y)\otimes(x-y)}{|x-y|^{s+1}}d\nu_j(y),\qquad\sigma_j=\sigma_j^1 .$$
$\sigma_j\ge0$, and by (0.5) $c_1\le\operatorname{tr}\sigma_j\le C_0(s-1+\frac1{p_j})\le C_1$ (spheres are irrelevant in (0.5) for almost all radii). Moreover $|\sigma_j-\sigma_j^\delta|\le\delta^{1-s}\nu_j(B(x,1))/p_j\to0$ uniformly. After passing to a subsequence the matrix measures $\sigma_j\nu_j$ converge weakly to a measure that is dominated by $C\nu$, hence of the form $\sigma\nu$; $\sigma\ge0$ and the bounds for the trace pass to the limit.

*(S2).* Let $X\in C_c^1$, $\operatorname{supp}X\subset B(0,\rho)$, $\rho\ge1$, $\omega$ the modulus of continuity of $DX$. Divide (0.8) for $\nu_j$ by $p_j$. The pairs with $|x-y|\ge\delta$ contribute at most $C\|X\|_\infty\delta^{-s}h_j(2\rho)^2/p_j\to0$. For $|x-y|<\delta$, $X(x)-X(y)=DX(x)(x-y)+O(\omega(\delta)|x-y|)$, so this part is $\frac12\int\sigma^\delta_j:DX\,d\nu_j+O(\omega(\delta))C_\rho$. The second integral in (0.8) is at most $C_\rho\|X\|_\infty T_j(2\rho)$, and $T_j(2\rho)/p_j\to0$. Let $j\to\infty$, then $\delta\to0$: with $q_j=c_\rho(\nu_j)/p_j$
$$\lim_jq_j\cdot\int X\,d\nu_j=\frac12\int\sigma:DX\,d\nu .$$
With $X=\varphi e_i$, $0\le\varphi\in C_c^1(U(0,1))$, $\varphi(0)>0$, we see that $q_j$ converges to a vector $q$ that does not depend on $\rho\geq1$. So $\frac12\int\sigma:DX\,d\nu=q\cdot\int X\,d\nu$ for all $X\in C_c^1$. Take $X=\varphi_Rq$ with $\varphi_R=1$ on $B(0,R)$, $\varphi_R=0$ off $B(0,2R)$, $0\le\varphi_R\le1$, $|\nabla\varphi_R|\le\frac2R$: $|q|^2h_\nu(R)\le\frac CR|q|h_\nu(2R)\le\frac{C}R|q|h_\nu(R)$. For $R\to\infty$ we get $q=0$, which is (S2).

*(S1), last inequality.* Let $a\in C_c(\mathbb R^d;\mathbb R^d)$ and let $\rho$ be so large that $\operatorname{supp}a\subset B(0,\rho-1)$. Apply (0.10) to $m=\nu_j\mathbf 1_{B(0,\rho)}$ (finite energy by (0.5)) and divide by $p_j$. On both sides the pairs with $|x-y|\ge\delta$ contribute at most $\|a\|_\infty^2\delta^{1-s}h_j(\rho)^2/p_j\to0$. For $|x-y|<\delta$ replace $a(y)$ by $a(x)$; the error is at most $C\|a\|_\infty\omega_a(\delta)h_j(\rho)$, $\omega_a$ the modulus of continuity. So $\int a\cdot\sigma_ja\,d\nu_j\le\frac1{s-1}\int|a|^2\operatorname{tr}\sigma_jd\nu_j+o(1)$, and in the limit $\int a\cdot\sigma a\,d\nu\le\frac1{s-1}\int|a|^2\operatorname{tr}\sigma\,d\nu$. As $\sigma$ is bounded, this extends to all $a\in L^2(\nu;\mathbb R^d)$. With $a=\mathbf 1_Ev$, $E$ a bounded Borel set, $v$ in a countable dense set, we get $v\cdot\sigma v\le\frac{\operatorname{tr}\sigma}{s-1}|v|^2$ for all $v$, $\nu$-almost everywhere. $\square$

*Remarks.* (i) $\mathcal S$ is invariant under $\nu\mapsto\nu^\lambda$, $\sigma\mapsto\sigma(\lambda\,\cdot)$, and under translations that move a point of the support to $0$ (with normalization). (ii) $\mathcal S$ is closed: if $\nu_j\in\mathcal S$, $h_j(1)=1$, then a subsequence of $\nu_j$ converges weakly to some $\nu\in\mathcal S$ (Lemma 0.1; take a weak limit $\sigma\nu$ of $\sigma_j\nu_j$; (S1) means inequalities for $\int\varphi\,v\cdot\sigma v\,d\nu$ and $\int\varphi\operatorname{tr}\sigma\,d\nu$, $0\le\varphi\in C_c$, and passes to the limit, as (S2) does).

**Lemma 1.2.** *(a) There is $c_2>0$ with $g_\nu(r')\ge c_2g_\nu(r)$ for all $\nu\in\mathcal S$, $0<r<r'$. (b) There is $M_1>1$ with $g_\nu(M_1)\ge3D\,g_\nu(1)$ for all $\nu\in\mathcal S$.*

Proof. *(a)* Let $\psi\in C^1([0,\infty))$ be non-increasing, $\psi=1$ on $[0,\frac12]$, $\psi=0$ on $[1,\infty)$, and $X(x)=\psi(\frac{|x|}r)x\in C_c^1$. With $\hat x=\frac x{|x|}$, $DX=\psi I+\psi'(\frac{|x|}r)\frac{|x|}r\hat x\otimes\hat x$. Let $\mathcal I(r)=\int\psi(\frac{|x|}r)\operatorname{tr}\sigma\,d\nu$. By (S2), $\psi'\le0$ and $\hat x\cdot\sigma\hat x\le\frac{\operatorname{tr}\sigma}{s-1}$
$$0=\int\sigma:DX\,d\nu\ge\mathcal I(r)-\frac1{s-1}\int\Big|\psi'\Big(\frac{|x|}r\Big)\Big|\frac{|x|}r\operatorname{tr}\sigma\,d\nu=\mathcal I(r)-\frac{r\,\mathcal I'(r)}{s-1}.$$
So $r^{1-s}\mathcal I(r)$ is non-decreasing. As $c_1h(\frac r2)\le\mathcal I(r)\le C_1h(r)$ and $h(r)\le Dh(\frac r2)$, (a) follows with $c_2=\frac{c_1}{C_1D}$.

*(b)* Suppose that (b) is false. Then for every integer $m\ge2$ there is $\nu_m\in\mathcal S$ with $g_{\nu_m}(m^2)<3D\,g_{\nu_m}(1)$. By (a), $c_2g_{\nu_m}(1)\le g_{\nu_m}(r)\le c_2^{-1}g_{\nu_m}(m^2)\le3Dc_2^{-1}g_{\nu_m}(1)$ for $1\le r\le m^2$. So the dilated measures $\nu_m^m$ (dilation by $\lambda=m$) satisfy $c\le g(r)\le C$ for $\frac1m\le r\le m$. By Remark (ii) and (0.9) we get $\nu\in\mathcal S$ with

(1.1) $c\le g_\nu(r)\le C$, that is $cr^{s-1}\le h_\nu(r)\le Cr^{s-1}$, for all $r>0$.

*Blow-up.* By the Lebesgue differentiation theorem there is a point $x_0\in\operatorname{supp}\nu$ at which the inequalities (S1) hold for the matrix $\sigma_0=\sigma(x_0)$ and
$$\lim_{r\to0}\frac1{\nu(B(x_0,r))}\int_{B(x_0,\rho r)}|\sigma-\sigma_0|\,d\nu=0\quad\text{for all }\rho>0$$
($\nu$ is doubling at $x_0$). Let $\nu_{(r)}(E)=\nu(x_0+rE)/\nu(B(x_0,r))$. By Lemma 0.1 there are $r_i\to0$ such that $\nu_{(r_i)}\to\nu_0$ weakly, $0\in\operatorname{supp}\nu_0$, and by (1.1), (0.1), (0.9), $cr^{s-1}\le h_{\nu_0}(r)\le Cr^{s-1}$ for all $r>0$. For $X\in C_c^1$ with support in $B(0,\rho)$, (S2) for $X(\frac{\cdot-x_0}r)$ says $\int\sigma(x_0+rx):DX(x)d\nu_{(r)}(x)=0$. Hence
$$\Big|\int\sigma_0:DX\,d\nu_{(r)}\Big|\le\frac{\|DX\|_\infty}{\nu(B(x_0,r))}\int_{B(x_0,\rho r)}|\sigma-\sigma_0|d\nu\to0,\qquad\int\sigma_0:DX\,d\nu_0=0 .$$
For $X=\varphi v$, $\varphi\in C_c^1(\mathbb R^d)$, $v\in\mathbb R^d$, this reads $\int(\sigma_0v)\cdot\nabla\varphi\,d\nu_0=0$. So $\nu_0$ is invariant under all translations by vectors of $V=\sigma_0\mathbb R^d$. Let $n=\dim V$. $\operatorname{tr}\sigma_0>0$ is the sum of $n$ positive eigenvalues, each at most $\frac{\operatorname{tr}\sigma_0}{s-1}$. So $n\ge s-1$, and since $s$ is not an integer, $n>s-1$. For $R\ge1$ the ball $B(0,R)\cap V$ contains at least $cR^n$ points $v_i$ with mutual distances $>2$. The balls $B(v_i,1)$ are disjoint, lie in $B(0,R+1)$ and have the same mass $h_{\nu_0}(1)>0$. Hence $cR^n\,h_{\nu_0}(1)\le h_{\nu_0}(R+1)\le C(R+1)^{s-1}$ for all $R\ge1$, which is false for large $R$. $\square$

**Lemma 1.3 (tidal limits).** *Let $\nu_j$ be reflectionless with (G1'), (G2), $0\in\operatorname{supp}\nu_j$, $h_j(1)=1$, $T_j(1)\to\infty$ and $P_j(1)/T_j(1)\to0$. Then a subsequence converges weakly to a measure $\nu\ne0$ with (G2), $0\in\operatorname{supp}\nu$, whose support lies in a linear subspace of dimension at most $\lceil s\rceil$.*

Proof. Write $T_j=T_j(1)$. By (0.3) $|T_j(R)-T_j|\le C_R$ and $P_j(R)\le P_j(1)+C_R$ for fixed $R$. Take the subsequence of Lemma 0.1. Let $\rho\ge1$. For $|x|\le\rho$, $|y|>2\rho$, with $DK(z)=|z|^{-s-1}\big(I-(s+1)\frac{z\otimes z}{|z|^2}\big)$, which is even,
$$K(x-y)-K(-y)=DK(y)x+O(|x|^2|y|^{-s-2}).$$
Let $\alpha_j=\int_{|y|>2\rho}|y|^{-s-1}d\nu_j$ and $\mathsf P_j=\alpha_j^{-1}\int_{|y|>2\rho}|y|^{-s-1}\frac{y\otimes y}{|y|^2}d\nu_j$. By (0.6) $\alpha_j/T_j\to s+1$; $\mathsf P_j\ge0$, $\operatorname{tr}\mathsf P_j=1$. For every $R>2\rho$, $\int_{|y|>2\rho}|y|^{-s-2}d\nu_j\le C_R+\frac{(s+1)T_j(R)}R$, so this integral is $o(T_j)$.

Divide (0.8) for $\nu_j$ and a Lipschitz field $X$ with support in $B(0,\rho)$ by $T_j$. By (0.5) the first term is at most $C\|X\|_{Lip}h_j(2\rho)(P_j(4\rho)+g_j(4\rho))/T_j\to0$. So
$$\int X(x)\cdot\frac{\alpha_j}{T_j}(I-(s+1)\mathsf P_j)x\,d\nu_j(x)+o(1)=\frac{c_\rho(\nu_j)}{T_j}\cdot\int X\,d\nu_j .$$
After passing to a subsequence $\mathsf P_j\to\mathsf P$, $\mathsf P\ge0$, $\operatorname{tr}\mathsf P=1$ (the limit does not depend on $\rho$, since for two values of $\rho$ the difference of $\alpha_j\mathsf P_j$ is $O(C_{\rho,\rho'})=o(T_j)$). As in Lemma 1.1 the vectors $c_\rho(\nu_j)/T_j$ converge to some $q_\rho$, and
$$\int X(x)\cdot\big[(s+1)(I-(s+1)\mathsf P)x-q_\rho\big]d\nu(x)=0$$
for all Lipschitz $X$ with support in $B(0,\rho)$. So the continuous function in the bracket vanishes on $\operatorname{supp}\nu\cap U(0,\rho)$. At $x=0$ this gives $q_\rho=0$. As $\rho\ge1$ is arbitrary, $\operatorname{supp}\nu\subset W:=\ker(I-(s+1)\mathsf P)$. $\mathsf P$ has the eigenvalue $\frac1{s+1}$ on $W$, so $\frac{\dim W}{s+1}\le\operatorname{tr}\mathsf P=1$ and $\dim W\le\lfloor s+1\rfloor=\lceil s\rceil$. $\square$

**1.4. One-scale statements.** Let $M_1$ be the number of Lemma 1.2, and choose $M_2>1$ with $M_2^{\,s+1-\lceil s\rceil}>2\cdot3^dC_0D$. (Note $s+1-\lceil s\rceil>0$.)

**Lemma 1.4.** *There is $\epsilon_0\in(0,1)$, depending only on $s,d,C_0$, such that for every reflectionless $\nu\neq 0$ with (G1'), (G2), every base point in $\operatorname{supp}\nu$ and every $r>0$:*

(A1) *if $\max(g(r),r^2T(r))\le\epsilon_0P(r)$, then $g(\frac r{M_1})\le\frac12g(r)$;*
(A2) *if $\max(g(r),P(r))\le\epsilon_0r^2T(r)$, then $\gamma(M_2r)\le\frac12\gamma(r)$.*

Proof. *(A1)* If it fails for $\epsilon_0=\frac1j$, $j=1,2,\dots$, there are $\nu_j$ and $r_j$, and by (0.4) we may assume $r_j=M_1$, $h_j(1)=1$. So $g_j(1)=1>\frac12g_j(M_1)$, and $g_j(M_1)\ge M_1^{1-s}$. Hence $P_j(M_1)\ge jM_1^{1-s}\to\infty$; by (0.3) $P_j(1)\ge P_j(M_1)-C$, $T_j(1)\le T_j(M_1)+C\le\frac1jP_j(M_1)+C$. So $P_j(1)\to\infty$, $T_j(1)/P_j(1)\to0$, and by Lemma 1.1 we may assume $\nu_j\to\nu\in\mathcal S$. By (0.9) $g_\nu(1)\ge1$ and $g_\nu(M_1)\le D\liminf g_j(M_1)\le2D$. This contradicts Lemma 1.2(b).

*(A2)* If it fails for $\epsilon_0=\frac1j$, we may assume $r_j=1$, $h_j(1)=1$; then $T_j(1)\ge j$, $P_j(1)\le\frac1jT_j(1)$ and $\gamma_j(M_2)>\frac12$. By Lemma 1.3 we may assume that $\nu_j\to\nu$, $\operatorname{supp}\nu$ in a subspace of dimension $\le\lceil s\rceil$. By (0.9) and (0.2)
$$\tfrac12M_2^{s+1}\le\limsup h_j(M_2)\le h_\nu(M_2)\le3^dC_0M_2^{\lceil s\rceil}h_\nu(1)\le3^dC_0M_2^{\lceil s\rceil}D ,$$
which contradicts the choice of $M_2$. $\square$

**1.5. Proposition 1.5.** *There is $C_4>1$, depending only on $s,d,C_0$, such that for every reflectionless $\nu\ne0$ with (G1'), (G2), every base point in $\operatorname{supp}\nu$ and all $r>0$*

(1.2) $P(r)\le C_4\,g(r)$ and $r^2T(r)\le C_4\,g(r)$.

Proof. Let $K=\max(K_{M_1},K_{M_2})$ and $\epsilon_1=\frac{\epsilon_0}{4(1+2K)}$; so $4K\epsilon_1\le1$.

*(B1) $P(r)<\epsilon_1^{-1}\max(g(r),r^2T(r))$ for all $r$.* Suppose that $\max(g(r),r^2T(r))\le\epsilon_1P(r)$. Let $r_i=M_1^{-i}r$. We show by induction for all $i\ge0$: $g(r_i)\le2^{-i}g(r)$ and $P(r_i)\ge\frac12P(r)$. This is clear for $i=0$. Let it be true for $0,\dots,i$. Then $g(r_i)\le g(r)\le\epsilon_1P(r)\le2\epsilon_1P(r_i)$, and by (0.3)
$$r_i^2T(r_i)=r_i^2T(r)+r_i^2\sum_{l<i}\int_{r_{l+1}}^{r_l}\gamma\frac{du}u\le r^2T(r)+\sum_{l<i}\frac{r_i^2}{r_{l+1}^2}K\,g(r_l)\le\epsilon_1P(r)+2Kg(r)\le2\epsilon_1(1+2K)P(r_i).$$
So (A1) applies at $r_i$ and $g(r_{i+1})\le\frac12g(r_i)$. Moreover $P(r)-P(r_{i+1})\le\sum_{l\le i}Kg(r_l)\le2K\epsilon_1P(r)\le\frac12P(r)$. This completes the induction. But $P(r_i)\to0$ for $i\to\infty$ and $P(r)>0$, a contradiction.

*(B2) $r^2T(r)<\epsilon_1^{-1}\max(g(r),P(r))$ for all $r$.* Suppose that $\max(g(r),P(r))\le\epsilon_1r^2T(r)$, that is $\gamma(r)\le\epsilon_1T(r)$, $P(r)\le\epsilon_1r^2T(r)$. Let $r_i=M_2^ir$. We show: $\gamma(r_i)\le2^{-i}\gamma(r)$, $T(r_i)\ge\frac12T(r)$. Let it be true for $0,\dots,i$. Then $g(r_i)=r_i^2\gamma(r_i)\le\epsilon_1r_i^2T(r)\le2\epsilon_1r_i^2T(r_i)$, and since $g(r_l)=r_l^2\gamma(r_l)\le r_i^22^{-l}\gamma(r)$ for $l\le i$,
$$P(r_i)\le P(r)+\sum_{l<i}Kg(r_l)\le\epsilon_1r_i^2T(r)+2Kr_i^2\gamma(r)\le2\epsilon_1(1+2K)\,r_i^2T(r_i).$$
So (A2) applies at $r_i$, $\gamma(r_{i+1})\le\frac12\gamma(r_i)$, and $T(r)-T(r_{i+1})\le\sum_{l\le i}Kr_l^{-2}g(r_l)=\sum_{l\le i}K\gamma(r_l)\le2K\epsilon_1T(r)\le\frac12T(r)$. But $T(r_i)\to0$ and $T(r)>0$, a contradiction.

*(C) End of the proof.* Let $M'=(8/\epsilon_1)^{1/2}$, $K'=K_{M'}$, $\epsilon_2=\frac{\epsilon_1}{8K'}$. We claim that $\max(P(r),r^2T(r))<\epsilon_2^{-1}g(r)$ for all $r$; so (1.2) holds with $C_4=\epsilon_2^{-1}$.
Case 1: $P(r)\ge r^2T(r)$. Suppose $g(r)\le\epsilon_2P(r)$ and let $r_1=r/M'$. By (0.3) $P(r_1)\ge P(r)-K'g(r)\ge\frac12P(r)$, $g(r_1)\le K'g(r)\le\frac{\epsilon_1}8P(r)\le\frac{\epsilon_1}4P(r_1)$, and $r_1^2T(r_1)\le M'^{-2}r^2T(r)+K'g(r)\le\frac{\epsilon_1}4P(r)\le\frac{\epsilon_1}2P(r_1)$. This contradicts (B1) at $r_1$.
Case 2: $P(r)\le r^2T(r)$. Suppose $g(r)\le\epsilon_2r^2T(r)$ and let $r_1=M'r$. By (0.3) $T(r_1)\ge T(r)-K'r^{-2}g(r)\ge\frac12T(r)$, $g(r_1)\le K'g(r)\le\frac{\epsilon_1}8r^2T(r)\le\frac{\epsilon_1}4r_1^2T(r_1)$, and $P(r_1)\le P(r)+K'g(r)\le2r^2T(r)\le4M'^{-2}r_1^2T(r_1)=\frac{\epsilon_1}2r_1^2T(r_1)$. This contradicts (B2) at $r_1$. $\square$

**1.6. Proposition 3 (proved, also with (G1') in place of (G1)).** *Let $\nu\ne0$ be reflectionless with (G1'), (G2), and $k=\frac1{C_4}\in(0,1)$. Then for all $x\in\operatorname{supp}\nu$, $0<r<r'$*
$$C^{-1}\Big(\frac{r'}r\Big)^{s-1+k}\le\frac{\nu(B(x,r'))}{\nu(B(x,r))}\le C\Big(\frac{r'}r\Big)^{s+1-k},\qquad k,\,C\text{ depend only on }s,d,C_0 .$$

Proof. Take $x$ as the base point, $x=0$. $P$ is locally absolutely continuous on $(0,\infty)$ and $rP'(r)=g(r)\ge kP(r)$ almost everywhere, so $r^{-k}P(r)$ is non-decreasing. In the same way $-rT'(r)=\gamma(r)\ge kT(r)$, so $r^kT(r)$ is non-increasing. By (0.3) $g(r)\le C\int_r^{2r}g\frac{du}u\le CP(2r)$ and $\gamma(r')\le C\int_{r'/2}^{r'}\gamma\frac{du}u\le CT(\frac{r'}2)$. So for $r'\ge2r$, with (1.2),
$$g(r)\le CP(2r)\le C\Big(\frac{2r}{r'}\Big)^kP(r')\le C\Big(\frac r{r'}\Big)^kg(r'),\qquad\gamma(r')\le CT\Big(\frac{r'}2\Big)\le C\Big(\frac{2r}{r'}\Big)^kT(r)\le C\Big(\frac r{r'}\Big)^k\gamma(r).$$
Insert $g(r)=h(r)r^{1-s}$, $\gamma(r)=h(r)r^{-s-1}$. For $r<r'<2r$ the claim follows from $h(r)\le h(r')\le Dh(r)$. $\square$

# 2. Theorem 1

*Idea.* By (G2) the averages of $R\nu$ over small balls are controlled at *every* point of the support. At a point where a ball of the complement touches the support, all mass lies (almost) on one side; so the densities $\theta(r)$ cannot have a peak at scales where the measure is not flat. At flat scales induction on the dimension gives the same. So $\theta$ has no peaks at all below the size of the hole. Together with (G1) this forbids large holes, and then the measure is too large.

In this section $\nu\ne0$ is reflectionless with (G1'), (G2), so Propositions 1.5 and 3 apply.

**2.1. Compactness. Lemma 2.1.** *Let $\nu_j$ be such measures, $0\in\operatorname{supp}\nu_j$, $h_j(1)=1$. Then a subsequence converges weakly to a measure $\nu\neq0$ that is reflectionless with (G1'), (G2) (same $C_0$), $0\in\operatorname{supp}\nu$, and (0.9) holds.*

Proof. By Proposition 3, $h_j(t)\le Ct^{s-1+k}$ for $t\le1$ and $h_j(t)\le Ct^{s+1-k}$ for $t\ge1$. By (0.5), (0.6) and (1.2) the integral in (U1) is at most $C(P_j(\delta)+g_j(\delta))\le Cg_j(\delta)\le C\delta^k$, and the integral in (U2) is at most $(s+1)T_j(R)\le C\gamma_j(R)\le CR^{-k}$. (U3) holds because $I_\rho^{\nu_j}(\phi_j)=\langle R\nu_j,\phi_j\rangle=0$. So Lemmas 0.1 and 0.2 apply; (G1') for $\nu$ follows from the bounds for $h_j$ and (0.9). $\square$

**2.2. Forces from a shell. Lemma 2.2.** *For every base point $0\in\operatorname{supp}\nu$ and $0<r<r'$*
$$\Big|\int_{2r<|y|\le2r'}\frac y{|y|^{s+1}}\,d\nu(y)\Big|\le C_5\big(\theta(r)+\theta(r')\big).$$

Proof. Let $\phi(x)=\min(1,2(1-|x|)_+)$ and $\phi_r=\phi(\frac\cdot r)/\int\phi(\frac\cdot r)d\nu$. So $\operatorname{supp}\phi_r\subset B(0,r)$, $\int\phi_rd\nu=1$ and $\|\phi_r\|_{Lip}\le\frac2{r\,h(r/2)}\le\frac C{r\,h(r)}$. By (0.7), (1.2) and doubling
$$|I_r(\phi_r)|\le\frac C{r\,h(r)}h(2r)\big(P(4r)+g(4r)\big)+C\,r\,T(2r)\le C\,\frac{g(r)}r=C\,\theta(r).$$
Let $S=\{2r<|y|\le2r'\}$. In $I_{r'}(\phi_r)$ and $I_r(\phi_r)$ the integrands with $x,y\in B(0,2r)$ and with $|y|>2r'$ are the same. The pairs with one point in $B(0,r)$ and the other one in $S$ contribute to $I_{r'}(\phi_r)$ the number $\int\phi_r(x)\int_SK(x-y)d\nu(y)d\nu(x)$ (by antisymmetry) and to $I_r(\phi_r)$ the number $\int\phi_r(x)\int_S(K(x-y)-K(-y))d\nu(y)d\nu(x)$. So
$$I_{r'}(\phi_r)-I_r(\phi_r)=\int_SK(-y)d\nu(y)=-\int_S\frac y{|y|^{s+1}}d\nu(y).$$
Since $\int(\phi_r-\phi_{r'})d\nu=0$, $I_{r'}(\phi_r)=I_{r'}(\phi_{r'})$. Hence $\int_S\frac y{|y|^{s+1}}d\nu=I_r(\phi_r)-I_{r'}(\phi_{r'})$. $\square$

**2.3. Touching balls.** Let $E$ be a linear subspace of dimension $n\ge1$, $\operatorname{supp}\nu\subset E$, $0\in\operatorname{supp}\nu$, $e\in E$, $|e|=1$, $\rho_0>0$ and $\operatorname{supp}\nu\cap U(-\rho_0e,\rho_0)=\emptyset$. Then we call $(\nu,e,\rho_0)$ an *$n$-dimensional touching triple*. For $y\in\operatorname{supp}\nu$ we have $|y+\rho_0e|\ge\rho_0$, that is

(2.1) $y\cdot e\ge-\frac{|y|^2}{2\rho_0}$.

For $j\in\mathbb Z$ let $u_j=\theta(2^j)$ and $f_j=\int_{2^j<|y|\le2^{j+1}}\frac{(y\cdot e)_+}{|y|^{s+1}}d\nu(y)$. *For integers $J<J'$ with $2^{J'}\le\rho_0$*

(2.2) $\displaystyle\sum_{j=J}^{J'-1}f_j\le C_6(u_J+u_{J'})$.

Proof. The sum is $\int_S\frac{y\cdot e}{|y|^{s+1}}d\nu+\int_S\frac{(y\cdot e)_-}{|y|^{s+1}}d\nu$ with $S=\{2^J<|y|\le2^{J'}\}$. The first integral is at most $C(u_J+u_{J'})$ by Lemma 2.2 ($r=2^{J-1}$, $r'=2^{J'-1}$) and doubling. By (2.1), (0.5), (1.2) the second is at most $\frac1{2\rho_0}\int_{|y|\le2^{J'}}|y|^{1-s}d\nu\le\frac C{\rho_0}g(2^{J'})=C\frac{2^{J'}}{\rho_0}u_{J'}\le Cu_{J'}$. $\square$

**2.4. Induction on the dimension.** For $0\le n\le d$ let $\mathcal H_n$ be the statement: *there is no reflectionless $\nu\ne0$ with (G1) (for some $\Lambda$) and (G2) (for the given $C_0$) whose support lies in an $n$-dimensional affine subspace of $\mathbb R^d$.* $\mathcal H_d$ is Theorem 1.

*$\mathcal H_n$ holds for $n<s$:* by (0.2), $h(1)\le Cr^{-n}h(r)\le C\Lambda r^{s-n}\to0$ for $r\to0$, but $h(1)>0$.

Let now $s<n\le d$ and assume $\mathcal H_{n-1}$.

**Lemma 2.3 (flat scales).** *There are $\eta\in(0,1)$ and $l\in\mathbb N$, depending only on $s,d,C_0$, with the following property. Let $(\nu,e,\rho_0)$ be an $n$-dimensional touching triple and $j\in\mathbb Z$ with $2^{j+l}\le\rho_0$. If $f_i\le\eta u_i$ for all $i$ with $|i-j|\le l$, then $u_j\le\frac1{10}\max_{|i-j|\le l}u_i$.*

Proof. Otherwise there is for every $m\in\mathbb N$ a counterexample $(\nu_m,e_m,\rho_m)$, $j_m$ with $\eta=\frac1m$, $l=m$. After a rotation all $\nu_m$ live on the same subspace $E$; after a dilation $j_m=0$, $h_m(1)=1$. So $u_0=1$, $\rho_m\ge2^m$, and for $|i|\le m$: $f_i\le\frac1mu_i$, $u_i<10$ (quantities of $\nu_m$). By Lemma 2.1 we may assume $\nu_m\to\nu\ne0$, $\nu$ reflectionless with (G1'), (G2), $\operatorname{supp}\nu\subset E$, $0\in\operatorname{supp}\nu$, and $e_m\to e$. By (0.9) $\theta_\nu(2^i)\le10D$ for all $i\in\mathbb Z$, so $\nu$ satisfies (G1) (use (0.1) for $x\in\operatorname{supp}\nu$ and double the radius for other $x$). Every $y\in\operatorname{supp}\nu$ is a limit of points $y_m\in\operatorname{supp}\nu_m$, and $y_m\cdot e_m\ge-\frac{|y_m|^2}{2\rho_m}$; so $y\cdot e\ge0$. If $0\le\varphi\in C_c(\mathbb R^d\setminus\{0\})$, then
$$\int\varphi(y)(y\cdot e)_+d\nu=\lim_m\int\varphi(y)(y\cdot e_m)_+d\nu_m\le C_\varphi\limsup_m\sum_{|i|\le i(\varphi)}f_i(\nu_m)\le C_\varphi\limsup_m\frac{10\,(2i(\varphi)+1)}m=0 .$$
So $\operatorname{supp}\nu\subset E\cap\{y\cdot e=0\}$, a subspace of dimension $n-1$. This contradicts $\mathcal H_{n-1}$. (The constants depend on $n$ also; take the worst of the finitely many $n\le d$.) $\square$

**Lemma 2.4 (no peaks below the size of a hole).** *There is $C_7$, depending only on $s,d,C_0$, such that for every $n$-dimensional touching triple and all integers $J<J'$ with $2^{J'+l+1}\le\rho_0$*

(2.3) $\displaystyle\sum_{j=J}^{J'}u_j\le C_7(u_J+u_{J'})$.

Proof. Let $C_l$ be such that $C_l^{-1}u_i\le u_{i'}\le C_lu_i$ for $|i-i'|\le l+1$ (doubling and monotonicity of $h$). Call $i$ *fat* if $f_i>\eta u_i$. By (2.2) for $J-l$, $J'+l+1$

(2.4) $\displaystyle\sum_{J-l\le i\le J'+l,\ i\text{ fat}}u_i\le\eta^{-1}\sum_{i=J-l}^{J'+l}f_i\le\eta^{-1}C_6(u_{J-l}+u_{J'+l+1})\le\eta^{-1}C_6C_l(u_J+u_{J'})$.

Let $j\in[J,J']$. We say that $j$ is of type (a) if there is a fat $i$ with $|i-j|\le l$, otherwise of type (b). For $j$ of type (b), $2^{j+l}\le\rho_0$ and Lemma 2.3 gives an index $j^+$ with $|j^+-j|\le l$ and $u_{j^+}\ge10u_j$. Starting with $j$ we pass from an index of type (b) in $[J,J']$ to $j^+$ as long as this is possible. The values $u$ increase at least by the factor $10$ in each step, so no index occurs twice and the chain ends after $q\ge0$ steps at an index $j_*$, which is of type (a) in $[J,J']$, or lies outside of $[J,J']$ at a distance $\le l$ from this interval. As $|j-j_*|\le ql$ and $u_j\le10^{-q}u_{j_*}$, we have $u_j\le10^{-|j-j_*|/l}u_{j_*}$. Hence
$$\sum_{j=J}^{J'}u_j\le\sum_{j_*}u_{j_*}\sum_{j\in\mathbb Z}10^{-|j-j_*|/l}\le C\sum_{j_*}u_{j_*},$$
where $j_*$ runs over the indices of type (a) in $[J,J']$ and over the indices in $[J-l,J)\cup(J',J'+l]$. The latter contribute at most $2l\,C_l(u_J+u_{J'})$. For $j_*$ of type (a), $u_{j_*}\le C_lu_i$ with a fat $i\in[J-l,J'+l]$, $|i-j_*|\le l$, and each $i$ occurs for at most $2l+1$ indices $j_*$; so by (2.4) they contribute at most $C(u_J+u_{J'})$. $\square$

**2.5. $\mathcal H_{n-1}$ implies $\mathcal H_n$ ($s<n\le d$).** Suppose that $\nu$ is a counterexample to $\mathcal H_n$, $\operatorname{supp}\nu\subset E$, $\dim E=n$, base point $0$, and $\theta(r)\le\Lambda$ for all $r$.

*(1) There are holes of arbitrary size:* $\sup_{z\in E}\operatorname{dist}(z,\operatorname{supp}\nu)=\infty$. Otherwise there is $\varrho>0$ such that every $z\in E$ has a distance $<\varrho$ from $\operatorname{supp}\nu$. For $R\ge10\varrho$ choose $c(\frac R\varrho)^n$ points $z_i\in E\cap B(0,\frac R2)$ with mutual distances $\ge4\varrho$ and $x_i\in\operatorname{supp}\nu$ with $|x_i-z_i|\le\varrho$. The balls $B(x_i,\frac\varrho2)\subset B(0,R)$ are disjoint, so $\Lambda R^s\ge h(R)\ge c(\frac R\varrho)^nC_0^{-1}h(\frac\varrho2)$. As $n>s$, this is false for large $R$.

*(2)* So for every $N$ there is $z\in E$ with $\rho_0:=\operatorname{dist}(z,\operatorname{supp}\nu)\ge2^N$. Let $x_0\in\operatorname{supp}\nu$, $|x_0-z|=\rho_0$. After the translation of $x_0$ to $0$, $(\nu,e,\rho_0)$ with $e=\frac{x_0-z}{\rho_0}$ is an $n$-dimensional touching triple. The numbers $\theta(2^j)$ for the base points $x_0$ and $0$ differ at most by the factor $C_0$. So (2.3) holds for the base point $0$ and all $J<J'\le N-l-1$, with $C_0^2C_7$ in place of $C_7$. $N$ is arbitrary; so with $C_8=C_0^2C_7$

(2.5) $\displaystyle\sum_{j=J}^{J'}u_j\le C_8(u_J+u_{J'})$ for all integers $J<J'$.

*(3) End.* By (2.5) and $u_j\le\Lambda$, $\sum_{j\le J'}u_j\le2C_8\Lambda<\infty$ for every $J'$; so $u_J\to0$ for $J\to-\infty$, and $S(J'):=\sum_{j\le J'}u_j\le C_8u_{J'}=C_8(S(J')-S(J'-1))$ for all $J'$. Hence $S(J'-1)\le(1-C_8^{-1})S(J')$ and for all $j<J'$
$$u_j\le S(j)\le(1-C_8^{-1})^{J'-j}S(J')\le(1-C_8^{-1})^{J'-j}\,2C_8\Lambda .$$
Let $J'\to\infty$: $u_j=0$. This contradicts $h(2^j)>0$. So $\mathcal H_n$ holds. By induction $\mathcal H_d$ holds, that is:

**Theorem 1 (proved).** *If $\nu$ satisfies (G1), (G2) and is reflectionless, then $\nu=0$.* $\square$

*Remarks.* 1. (G1) was used in the class of all measures with (G1') only through the boundedness of $\theta$: at scales $\to\infty$ and $\to0$ in 2.5, and for the limits in Lemma 2.3. 2. *Quantitative form.* There is $L=L(s,d,C_0)$ such that for every reflectionless $\nu\ne0$ with (G1'), (G2): $\theta(r)\le\frac1{10}\max_{r/L\le t\le Lr}\theta(t)$ for all $r>0$. [Otherwise there are $\nu_m$ with $h_m(1)=1$ and $\theta_m(t)<10$ for $\frac1m\le t\le m$; the limit of Lemma 2.1 contradicts Theorem 1.] So $\theta$ has no peak at any scale, although measures with (G1') exist (Lebesgue measure on planes of dimension $\lceil s\rceil$ and $\lfloor s\rfloor$). 3. The idea to look at a point where a ball of the complement touches the support is due to Vihtilä (1996), for measures with $\mu(B(x,r))\approx r^s$; see Section 7.

# 3. From Theorem 1 to square function estimates

In this section $\mu\ne0$ is a finite measure with (G1), $\theta(x,r)=\mu(B(x,r))r^{-s}$, and $A\ge1$ is a constant. For $\varsigma\in(0,1)$, $N\ge1$ let $Z=Z(\mu;A,\varsigma,N)$ be the set of all $(x,r)$, $x\in\operatorname{supp}\mu$, $r>0$, with

(Z1) $\mu(B(y,t))\le C_0\mu(B(y',t))$ for all $y,y'\in\operatorname{supp}\mu\cap B(x,Nr)$, $\frac rN\le t\le Nr$;
(Z2)$_A$ $\theta(y,t)\le A(\frac rt)^\varsigma\theta(x,r)$ for $y\in B(x,Nr)$, $0<t\le r$, and $\theta(x,t)\le A(\frac tr)^\varsigma\theta(x,r)$ for $t\ge r$.

(For $A=2$ this is the set $Z$ of Theorem 4 with $\sigma=\varsigma$. Its complement in $\operatorname{supp}\mu\times(0,\infty)$ is a finite union of projections of Borel sets, hence analytic, so $Z$ is measurable for every $\sigma$-finite Borel measure.)

**3.1. Weak limits of $R_\varepsilon\mu$.** Let $\mathcal E=\liminf_{\varepsilon\to0}\int|R_\varepsilon\mu|^2d\mu<\infty$. There are $\varepsilon_j\to0$ and $F\in L^2(\mu;\mathbb R^d)$ with $R_{\varepsilon_j}\mu\to F$ weakly in $L^2(\mu)$ and $\|F\|_{L^2(\mu)}^2\le\mathcal E$. For Lipschitz $\phi$ with compact support, by antisymmetry and dominated convergence (by (G1) and $s>1$, $\int|x-y|^{1-s}d\mu(y)\le C\Lambda+\mu(\mathbb R^d)$)

(3.1) $\displaystyle\int\phi F\,d\mu=\lim_j\frac12\iint_{|x-y|>\varepsilon_j}K(x-y)(\phi(x)-\phi(y))d\mu d\mu=\frac12\iint K(x-y)(\phi(x)-\phi(y))d\mu d\mu .$
If $\int\phi\,d\mu=0$, the right side equals $\langle R\mu,\phi\rangle$ (by the argument of 0.3; for a finite measure with (G1) all integrals converge absolutely).

**Lemma 3.1 (one scale).** *For every $A\ge1$ there are $\varsigma\in(0,\frac14]$, $N\ge1$, $\eta>0$, depending only on $s,d,C_0,A$, such that for every finite $\mu\ne0$ with (G1) and every $(x,r)\in Z(\mu;A,\varsigma,N)$ there is a function $\phi$ with*
$$\operatorname{supp}\phi\subset B(x,Nr),\quad\|\phi\|_{Lip}\le\frac1r,\quad\int\phi\,d\mu=0,\quad|\langle R\mu,\phi\rangle|\ge\eta\,\theta(x,r)\,\mu(B(x,r)).$$

Proof. Suppose this is false for some $A$. Then for every $m\ge4$ it fails for $\varsigma=\eta=\frac1m$, $N=m$: there are $\mu_m$ and $(x_m,r_m)\in Z(\mu_m;A,\frac1m,m)$ such that all $\phi$ with the first three properties satisfy $|\langle R\mu_m,\phi\rangle|<\frac1m\theta(x_m,r_m)\mu_m(B(x_m,r_m))$. Let $\nu_m(E)=\mu_m(x_m+r_mE)/\mu_m(B(x_m,r_m))$. For $\tilde\phi=\phi(\frac{\cdot-x_m}{r_m})$, $\langle R\mu_m,\tilde\phi\rangle=r_m^{-s}\mu_m(B(x_m,r_m))^2\langle R\nu_m,\phi\rangle$, so with $h_m(t)=\nu_m(B(0,t))$, $h_m(1)=1$, $0\in\operatorname{supp}\nu_m$:

(i) $|\langle R\nu_m,\phi\rangle|\le\frac1m$ if $\operatorname{supp}\phi\subset B(0,m)$, $\|\phi\|_{Lip}\le1$, $\int\phi\,d\nu_m=0$;
(ii) $\nu_m(B(y,t))\le C_0\nu_m(B(y',t))$ for $y,y'\in\operatorname{supp}\nu_m\cap B(0,m)$, $\frac1m\le t\le m$;
(iii) $\nu_m(B(y,t))\le A\,t^{s-\frac1m}$ for $|y|\le m$, $0<t\le1$, and $h_m(t)\le A\,t^{s+\frac1m}$ for $t\ge1$.

By (iii) a subsequence converges weakly to a measure $\nu$, and $\nu(B(0,1))\ge1$.

*$\nu$ satisfies (G2) and (G1), $0\in\operatorname{supp}\nu$.* For $0<t\le1$ and $m\ge\frac1t$, $B(0,1)\cap\operatorname{supp}\nu_m$ is covered by $Ct^{-d}$ balls of radius $t$ with centres in this set, so $1\le Ct^{-d}C_0h_m(t)$ by (ii); hence $\nu(B(0,t))\ge ct^d$. (G2) with the constant $C_0$ follows from (ii) as in the proof of Lemma 0.1, since for given $x,y,r$ only finitely many $m$ are excluded. By (iii) $\nu(B(y,t))\le At^s$ for all $y$ and $0<t<1$, and $\nu(B(0,t))\le At^s$ for $t\ge1$ (first for open balls, then for all balls by continuity in $t$). With (G2), $\nu(B(y,t))\le C_0At^s$ for $y\in\operatorname{supp}\nu$, $t\ge1$, and for other $y$ we double the radius. So (G1) holds.

*$\nu$ is reflectionless.* We check the hypotheses of Lemma 0.2. By (iii), for $\delta\le1$, $|x|\le R\le m$: $\int_{|x-y|<\delta}|x-y|^{1-s}d\nu_m(y)\le C_A\delta^{3/4}$, and $\int_{|y|>R}|y|^{-s-1}d\nu_m\le(s+1)\int_R^\infty At^{s+\frac14-s-2}dt\le C_AR^{-3/4}$. (U3) follows from (i), applied to $\phi_m/\sup_i\|\phi_i\|_{Lip}$; note that the integrals in $I_\rho^{\nu_m}$ converge absolutely by (iii), and $I_\rho^{\nu_m}(\phi)=\langle R\nu_m,\phi\rangle$ if $\int\phi\,d\nu_m=0$.

So $\nu\ne0$ contradicts Theorem 1. $\square$

**Lemma 3.2 (almost orthogonality).** *Let $\mu$ be a finite measure, $N\ge1$. For every $i\in\mathbb Z$ let $X_i\subset\mathbb R^d$ be a $2^i$-separated set, and for $Q=(i,x)$, $x\in X_i$, let $\ell_Q=2^i$, $r_Q\in[2^i,2^{i+1})$ and $\phi_Q$ with $\operatorname{supp}\phi_Q\subset B(x,Nr_Q)$, $\|\phi_Q\|_{Lip}\le\frac1{r_Q}$, $\int\phi_Qd\mu=0$. Let $\mu_Q=\mu(B(x,6N\ell_Q))$. Then for every $F\in L^2(\mu)$, the sum over all $Q$ with $\mu_Q>0$ satisfies*
$$\sum_Q\frac1{\mu_Q}\Big|\int F\phi_Q\,d\mu\Big|^2\le C(d,N)\int|F|^2d\mu .$$

Proof. By duality it is enough to show $\|\sum_Qa_Q\mu_Q^{-1/2}\phi_Q\|^2_{L^2(\mu)}\le C\sum_Q|a_Q|^2$ for finite sums. Let $B_Q=B(x,2N\ell_Q)\supset\operatorname{supp}\phi_Q$; $|\phi_Q|\le N$. Let $\ell_{Q'}=2^{-p}\ell_Q$, $p\ge0$, $B_Q\cap B_{Q'}\ne\emptyset$ (otherwise $\int\phi_Q\phi_{Q'}d\mu=0$); write $Q'\sim_pQ$. Then $B_{Q'}\subset B(x_Q,6N\ell_Q)$, and as $\int\phi_{Q'}d\mu=0$
$$\Big|\int\phi_Q\phi_{Q'}d\mu\Big|=\Big|\int(\phi_Q-\phi_Q(x_{Q'}))\phi_{Q'}d\mu\Big|\le\frac{2N\ell_{Q'}}{\ell_Q}N\mu(B_{Q'})\le C\,2^{-p}\mu(B_{Q'}).$$
As $\mu(B_{Q'})\le\mu_{Q'}$, the square of the norm is at most
$$C\sum_{p\ge0}2^{-p}\sum_Q|a_Q|\sum_{Q'\sim_pQ}|a_{Q'}|\Big(\frac{\mu(B_{Q'})}{\mu_Q}\Big)^{1/2}\le C\sum_{p\ge0}2^{-p}\sum_Q|a_Q|\Big(\sum_{Q'\sim_pQ}|a_{Q'}|^2\Big)^{1/2}\Big(\sum_{Q'\sim_pQ}\frac{\mu(B_{Q'})}{\mu_Q}\Big)^{1/2}.$$
For fixed $Q$ and $p$ the balls $B_{Q'}$ have bounded overlap and lie in $B(x_Q,6N\ell_Q)$, so the last factor is at most $C$. For fixed $Q'$ and $p$ there are at most $C$ indices $Q$ with $Q'\sim_pQ$. By Cauchy–Schwarz the sum over $Q$ is at most $C\sum_Q|a_Q|^2$. $\square$

**Proposition 3.3.** *Let $A\ge1$ and let $\varsigma,N$ be the numbers of Lemma 3.1. There is $C=C(s,d,C_0,A)$ such that for every finite measure $\mu$ with (G1) and $Z=Z(\mu;A,\varsigma,N)$*
$$\iint_Z\theta(x,r)^2\,d\mu(x)\frac{dr}r\le C\liminf_{\varepsilon\to0}\int|R_\varepsilon\mu|^2d\mu .$$

Proof. Let the right side be finite and $F$ as in 3.1. For $i\in\mathbb Z$ let $Z_i$ be the set of all $x$ with $(x,r)\in Z$ for some $r\in[2^i,2^{i+1})$, $X_i$ a maximal $2^i$-separated subset of $Z_i$, and for $Q=(i,x)$, $x\in X_i$, choose $r_Q\in[2^i,2^{i+1})$ with $(x,r_Q)\in Z$; $\theta_Q=\theta(x,r_Q)$. Let $(z,r)\in Z$, $r\in[2^i,2^{i+1})$. There is $x\in X_i$ with $|x-z|\le2^i$, and by (Z2)$_A$, as $3\cdot2^i\ge r_Q$,
$$\theta(z,r)\le2^{-is}\mu(B(x,3\cdot2^i))=3^s\theta(x,3\cdot2^i)\le3^{s+1}A\,\theta_Q .$$
Hence $\iint_Z\theta^2d\mu\frac{dr}r\le C_A\sum_Q\theta_Q^2\,\mu(B(x_Q,\ell_Q))\le C_A\sum_Q\theta_Q^2\,\mu(B(x_Q,r_Q))$. For each $Q$ let $\phi_Q$ be the function of Lemma 3.1 for $(x_Q,r_Q)$. By (Z2)$_A$, $\mu_Q\le\mu(B(x_Q,6Nr_Q))\le A(6N)^{s+1}\mu(B(x_Q,r_Q))$, and by (3.1) $\langle R\mu,\phi_Q\rangle=\int F\phi_Qd\mu$. So
$$\sum_Q\theta_Q^2\mu(B(x_Q,r_Q))\le\sum_Q\frac{|\int F\phi_Qd\mu|^2}{\eta^2\mu(B(x_Q,r_Q))}\le\frac{A(6N)^{s+1}}{\eta^2}\sum_Q\frac{|\int F\phi_Qd\mu|^2}{\mu_Q}\le C\int|F|^2d\mu,$$
by Lemma 3.2 for the components of $F$. As $\int|F|^2d\mu\le\mathcal E$, this is the claim. $\square$

# 4. Theorem 2

**Theorem 2 (proved, in a stronger form: the term $\Lambda^2\mu(\mathbb R^d)$ is not needed).** *There is $C=C(s,d,C_0)$ such that for every finite measure $\mu$ with (G1) (for some $\Lambda$) and (G2) (with $C_0$)*
$$\int\int_0^\infty\Big(\frac{\mu(B(x,r))}{r^s}\Big)^2\frac{dr}r\,d\mu(x)\le C\liminf_{\varepsilon\to0}\int|R_\varepsilon\mu|^2d\mu .$$

Proof. Let $\mu\ne0$, $\Theta(r)=\sup_{x\in\operatorname{supp}\mu}\theta(x,r)$. By (G2)

(4.1) $C_0^{-1}\Theta(r)\le\theta(x,r)\le\Theta(r)$ for $x\in\operatorname{supp}\mu$; $\ \theta(y,t)\le5^dC_0\Theta(t)$ for all $y\in\mathbb R^d$, $t>0$.

[If $B(y,t)$ contains a point $x$ of the support, then $\mu(B(y,t))\le\mu(B(x,2t))\le5^dC_0\mu(B(x,t))$ by (0.2).] $0<\Theta\le\Lambda$, and $r^s\Theta(r)$ is non-decreasing. Put $\mathsf m(t,r)=\max(\frac tr,\frac rt)\ge1$; $\mathsf m(t,r)\le\mathsf m(t,t')\,\mathsf m(t',r)$. Let $A=2\cdot5^dC_0^2$, and let $\varsigma,N$ be the numbers of Lemma 3.1 for this $A$. We call $r$ *good* if $\Theta(t)\le2\,\mathsf m(t,r)^\varsigma\,\Theta(r)$ for all $t>0$, and denote the set of good $r$ by $\mathcal G$. (It is a Borel set: $\Theta$ is a Borel function, and $r\mapsto\sup_t\Theta(t)\mathsf m(t,r)^{-\varsigma}$ is continuous.)

*(1) If $r\in\mathcal G$, then $(x,r)\in Z(\mu;A,\varsigma,N)$ for all $x\in\operatorname{supp}\mu$.* (Z1) is contained in (G2). For $y\in\mathbb R^d$ and $t>0$ by (4.1) $\theta(y,t)\le5^dC_0\cdot2\,\mathsf m(t,r)^\varsigma\Theta(r)\le A\,\mathsf m(t,r)^\varsigma\theta(x,r)$; this is more than (Z2)$_A$. So by Proposition 3.3 and (4.1)
$$\mu(\mathbb R^d)\int_{\mathcal G}\Theta(r)^2\frac{dr}r\le C_0^2\int_{\mathcal G}\int\theta(x,r)^2d\mu(x)\frac{dr}r\le C\liminf_{\varepsilon\to0}\int|R_\varepsilon\mu|^2d\mu .\tag{4.2}$$

*(2) The good radii control all radii.* For $r>0$ let $\mathsf M(r)=\sup_{t>0}\Theta(t)\,\mathsf m(t,r)^{-\varsigma/2}\in[\Theta(r),\Lambda]$ and choose $t_0>0$ with $\Theta(t_0)\mathsf m(t_0,r)^{-\varsigma/2}\ge2^{-1/2}\mathsf M(r)$. Then for all $t>0$
$$\Theta(t)\le\mathsf M(r)\,\mathsf m(t,r)^{\varsigma/2}\le2^{1/2}\Theta(t_0)\Big(\frac{\mathsf m(t,r)}{\mathsf m(t_0,r)}\Big)^{\varsigma/2}\le2^{1/2}\Theta(t_0)\,\mathsf m(t,t_0)^{\varsigma/2}.$$
Let $\lambda=2^{\frac1{2(s+1)}}$ and $t_1\in[t_0,\lambda t_0]$. Then $\Theta(t_0)\le\lambda^s\Theta(t_1)$, $\mathsf m(t,t_0)\le\lambda\,\mathsf m(t,t_1)$, so $\Theta(t)\le2^{1/2}\lambda^{s+1}\Theta(t_1)\mathsf m(t,t_1)^{\varsigma/2}\le2\,\Theta(t_1)\mathsf m(t,t_1)^\varsigma$. Hence $[t_0,\lambda t_0]\subset\mathcal G$ and
$$\Theta(r)^2\le\mathsf M(r)^2\le2\,\Theta(t_0)^2\mathsf m(t_0,r)^{-\varsigma}\le C\int_{\mathcal G}\Theta(t)^2\,\mathsf m(t,r)^{-\varsigma}\frac{dt}t .$$
Integrate over $r$: $\int_0^\infty\Theta^2\frac{dr}r\le C\int_{\mathcal G}\Theta(t)^2\int_0^\infty\mathsf m(t,r)^{-\varsigma}\frac{dr}r\frac{dt}t=\frac{2C}\varsigma\int_{\mathcal G}\Theta^2\frac{dt}t$. With $\int\int_0^\infty\theta^2\frac{dr}rd\mu\le\mu(\mathbb R^d)\int_0^\infty\Theta^2\frac{dr}r$ and (4.2) this proves the theorem. $\square$

# 5. The Corollary

**Corollary (proved).** *Let $\mu\ne0$ be a finite measure with (G1), (G2) such that the operators $f\mapsto R_\varepsilon(f\mu)$ are bounded on $L^2(\mu)$ uniformly in $\varepsilon$. Then $\mu(B(x,r))/r^s\to0$ for $r\to0$, uniformly in $x\in\operatorname{supp}\mu$, and $\mu(E)=0$ for every Borel set $E$ with $\mathcal H^s(E)<\infty$.*

Proof. With $f=1\in L^2(\mu)$, $\sup_\varepsilon\int|R_\varepsilon\mu|^2d\mu\le C'\mu(\mathbb R^d)<\infty$. By Theorem 2 and (4.1) $\mu(\mathbb R^d)\int_0^\infty\Theta(r)^2\frac{dr}r\le C_0^2\int\int\theta^2\frac{dr}rd\mu<\infty$. As $\Theta(t)\ge2^{-s}\Theta(r)$ for $r\le t\le2r$, $\Theta(r)^2\le C\int_r^{2r}\Theta^2\frac{dt}t\to0$ for $r\to0$. This is the first claim.

Let $\mathcal H^s(E)<\infty$ and $\delta>0$. There are sets $E_i$, $i\ge1$, that cover $E\cap\operatorname{supp}\mu$, with $\delta_i:=\operatorname{diam}E_i\leq\delta$ and $\sum_i\delta_i^s\le C(\mathcal H^s(E)+1)$; we may assume that each $E_i$ contains a point $x_i\in\operatorname{supp}\mu$. If $\delta_i=0$, then $\mu(E_i)=0$ by (G1). Otherwise $\mu(E_i)\le\mu(B(x_i,\delta_i))\le\Theta(\delta_i)\delta_i^s$. (For non-measurable $E_i$ read outer measure.) So $\mu(E)=\mu(E\cap\operatorname{supp}\mu)\le C(\mathcal H^s(E)+1)\sup_{0<t\le\delta}\Theta(t)\to0$ for $\delta\to0$. $\square$

# 6. Theorem 4

**Theorem 4 (proved, also with an arbitrary constant $A\ge1$ in place of $2$ in (Z2)).** *Let $1<s<d$, $s\notin\mathbb Z$, $C_0\ge1$. There are $\sigma\in(0,1)$, $N\ge1$, $C$, depending only on $s,d,C_0$, such that for every finite measure $\mu$ with (G1) and the set $Z$ defined by (Z1), (Z2)*
$$\iint_Z\theta(x,r)^2\,d\mu(x)\frac{dr}r\le C\liminf_{\varepsilon\to0}\int|R_\varepsilon\mu|^2d\mu .$$

Proof. This is Proposition 3.3 for $A=2$, with $\sigma=\varsigma$: the conditions (Z1), (Z2) of the statement are (Z1), (Z2)$_2$ of Section 3. $C$ does not depend on $\Lambda$; (G1) was used only qualitatively, for the absolute convergence in (3.1). $\square$

*Where the hypotheses enter.* (Z1) gives (G2) for the limit measure in Lemma 3.1, (Z2) gives (G1) for it and the uniform convergence of the integrals near the diagonal and at infinity, and the comparability of $\mu(B(x,6Nr))$ and $\mu(B(x,r))$ that is needed for Lemma 3.2. Nothing is assumed about $\mu$ outside of $Z$.

# 7. Remarks

1. *Main ideas.* (a) Proposition 3: two ways to violate it are excluded by compactness. If the small scales dominate, the limit measure has a stress tensor with $\operatorname{div}(\sigma\nu)=0$; (0.10) says exactly $\sigma\le\frac{\operatorname{tr}\sigma}{s-1}I$, which gives the monotonicity of $r^{1-s}\int_{B(0,r)}\operatorname{tr}\sigma\,d\nu$ (smoothed), and at a Lebesgue point of $\sigma$ the measure is invariant under $\ge s-1$, hence $>s-1$, directions. If the large scales dominate, the support lies in the kernel of a tidal matrix. (b) Theorem 1: (G2) makes the averages of $R\nu$ over balls of radius $r$ of size $\theta(r)$ at every point of the support (Lemma 2.2), in particular where a ball of the complement touches the support; there the force from a shell has one sign. This and induction on the dimension show that $\theta$ has no peak below the size of a hole. (c) Theorems 2 and 4: compactness for one scale and almost orthogonality.

2. *Stronger than asked.* Proposition 3 holds under (G1'), which is weaker than both assumptions in the statement. Theorem 2 holds without the term $\Lambda^2\mu(\mathbb R^d)$. (No contradiction: as $\sup_r\Theta(r)^2\le C\int_0^\infty\Theta^2\frac{dr}r$, the theorem shows that this term, with the best $\Lambda$, is itself at most $C\liminf\int|R_\varepsilon\mu|^2d\mu$.) Theorem 4 holds with any constant in place of $2$. Remark 2 in Section 2 is a form of Theorem 1 with constants that depend only on $s,d,C_0$.

3. *Where $s\notin\mathbb Z$ is used.* $n>s-1$ in Lemma 1.2(b); $\dim W<s+1$ in Lemma 1.3; $n\ne s$ in 2.4 and 2.5. For integers $s$ Lebesgue measure on an $s$-plane satisfies (G1), (G2) and is reflectionless.

4. *Order of the constants.* $D$; $c_1,C_1$; $c_2$, $M_1$ (Lemma 1.2), $M_2$; $\epsilon_0$; $\epsilon_1$; $M'$, $\epsilon_2$; $C_4$, $k$; $C_5$, $C_6$; then for $n=\lceil s\rceil,\dots,d$: $\eta$, $l$, $C_7$, $C_8$; Theorem 1; then for given $A$: $\varsigma,N,\eta$ of Lemma 3.1 and the constants of Lemma 3.2, Proposition 3.3. $M_1$, $\epsilon_0$, $\eta$, $l$, $\varsigma$, $N$ come from compactness and are not explicit. None of them depends on $\Lambda$.

5. *Points on which the validity depends most.* (i) Lemma 1.1: the limit equation (S2) without a constant force $q$, and the last inequality in (S1). (ii) Lemma 1.2(b). (iii) The two inductions over scales in Proposition 1.5; they use $P(0+)=0$ and $T(\infty)=0$; apart from absolute convergence this is the only use of (G1'). (iv) Lemma 2.2 at an arbitrary point of the support. (v) Lemma 2.3: the limit satisfies (G1), so that $\mathcal H_{n-1}$ applies. (vi) Lemma 3.1.

6. *Not used:* ergodic theorem, martingales. *Used without proof:* weak compactness of measures, Lebesgue differentiation for Radon measures, measurability of analytic sets, weak compactness in $L^2$. *Literature:* the touching ball is an idea of M. Vihtilä, The boundedness of Riesz $s$-transforms of measures in $\mathbb R^n$, Proc. Amer. Math. Soc. 124 (1996), 3797–3804 (there for $\mu(B(x,r))\approx r^s$); nothing is quoted from it as a step of the proof.

7. *Not checked:* novelty and further literature. No numerical experiments were made; no step seemed to need one.
