Curated by Paata Ivanisvili

**STATUS: PROVED**

**Summary.** Let $m\ge3$ (everything also holds for $m=2$, where it reduces to verified results), $W$ white noise on $\mathbb R^m$ and $F=q*W$, where $q$ is real, $q\not\equiv0$,
holomorphic in the tube $T_\tau=\{x+iy\in\mathbb C^m:|y|<\tau\}$ with $|q(x+iy)|\le A(1+|x|)^{-\beta}$ there, and $\beta>\beta_0(m):=m$ (class $\mathcal A_m$; the
Bargmann–Fock field on $\mathbb R^m$ is $q=(2/\pi)^{m/4}e^{-|x|^2}$, allowed for every τ and β). Let ν>0 be the Nazarov–Sodin constant, $S$ a bounded open convex set containing the
origin, $S(R)=RS$. We prove **Theorem U**: $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-cR}$, and **Theorem L**: for components of diameter
$\ge\delta$, $\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-cR^{m/(m-1)}}$. The proofs follow the planar ones ([CB] Theorems B, B′;
[AU] Theorems AU, AL) with the face recursion of the spherical case ([KU] §12), stationarity replacing the uniform-in-$n$ kernel bounds of [KU]. The key new step is the
$k$-dimensional joint tail bound $\prod Ce^{-c\kappa^{1/k}}$ for component counts on $k$-faces of a fine cubical complex (Proposition 4.3), proved without any polynomial
structure on faces: the Bézout polynomial is the degree-$d$ Taylor polynomial of the restriction, controlled by Cauchy estimates for the complexified field on polydiscs inside
the tube (precise list in Remark 4.6). The speed $R$ in Theorem U comes from the $m$-dimensional boxes (tails $e^{-c\kappa^{1/m}}$ summed over $\asymp R^m$ tiles), and the
speed $R^{m/(m-1)}$ in Theorem L from the facets: large components are detected by a codimension-one skeleton, whose $(m-1)$-dimensional faces carry Bézout bounds
$(d-1)^{m-1}$ (§6). **Corollary 2S:** for the Bargmann–Fock field, and every $q\in\mathcal A_m$ whose covariance satisfies $|K(x)|\le Ce^{-b|x|^\alpha}$ with
$\alpha\ge m/(m-1)$, the lower tail of Beliaev–Muirhead–Rivera [BMR20, Corollary 1.6] (speed $R^{m\alpha/(m+\alpha)}\ge R$; we check its hypotheses) gives two-sided
concentration at speed $R$ unconditionally; for general $q\in\mathcal A_m$ the two-sided statement is conditional on a lower tail at speed $\ge R$. Full speed $R^m$ would follow
from exponential joint tails for $k$-face counts (OBT$_k$), which in turn follow from a joint small-extremum bound (MEP$_k$) (§7); this is an $\mathbb R^m$ analogue of the
open planar Lemma U of the sheet and of (OBT) in [CB] §10, and it is open. Literature verdict: **NEW AS FAR AS WE CAN TELL** (§8).

---

**References inside the repository.**
- [CB] = `targets/nodal-concentration-bf/constructor_B.md` (planar Bargmann–Fock: Lemma T, Lemma C, Prop. E, Prop. J, Lemmas H, H′, Theorems B, B′, §10 (OBT), (MEP\_joint), Thm 10.2, (B5) Borell–TIS, (B6) Jensen).
- [AU] = `targets/analytic-upper-tail/constructor_A.md` (planar class $\mathcal A$: Lemma 0, (C), Lemmas A1, A2, P, D, Col, Prop. E$^\tau$, Prop. J$^\tau$, Theorems AU, AL).
- [KU] = `targets/kostlan-upper-tail/constructor_A.md`, version 2 (§12: Lemma T$_k$ = 12.2, Lemma 12.1 (face recursion) = 12.4, Lemma H$_a$ = 12.5).
- [KL] = `targets/kostlan-lower-tail/constructor_A.md` §9 (tools in $\mathbb R^m$: 9.1 stability, 9.2 counting facts, 9.3 Morrey with $p=2m$, 9.4 Hoeffding, 9.5 few bad cells, 9.6 convex sets).
- "the paper" = `paper/nodal-concentration-bf/main.tex`, cited by label: lem:wn (2.1), lem:NS (2.2), lem:morrey (2.3), lem:remainder (2.4), lem:hoeffding (2.5), lem:convex (2.6), lem:stab (3.1), cor:count (3.2), lem:fewbad (4.1), lem:sigma (4.2).

Audit status of what is cited: [CB] items verified (`targets/nodal-concentration-bf/AUDIT.md`); [AU] VALID WITH FIXES, none touching the cited proofs
(`targets/analytic-upper-tail/AUDIT.md`); [KU] §§12.2, 12.4, 12.5 verified with fix F2 (a constant depending only on $m$; `targets/kostlan-upper-tail/AUDIT.md`),
§12.10 conditional and not used; [KL] §9 verified (`targets/kostlan-lower-tail/AUDIT.md`). Tags below are those of `targets/ROLES.md`; everything here is "claimed, audit pending".

## 0. Claim ledger

| # | Claim | Tag | Where / depends on |
|---|---|---|---|
| 1 | Lemmas 2.1–2.4: derivative bounds on $T_{\tau/2}$, convolution bound, complexification Ψ (holomorphic on $T_{\tau/2}$, covariances $\le K_0(1+\lvert\operatorname{Re}z-\operatorname{Re}w\rvert)^{-\beta}$), real derivatives and point laws | [proved] | §2; [AU] Lemma 0, (C), A1, A2 with $m$-dimensional constants |
| 2 | Lemma 2.5: sums over separated sets and bounded-density families in $\mathbb R^m$; greedy colouring | [proved] | §2 (uses β>m) |
| 3 | Lemmas 2.6, 2.7, 2.9: white-noise smoothing and truncation, remainder small, few bad tiles with row-sum bound, in $\mathbb R^m$ | [proved] | paper lem:wn, lem:remainder, lem:fewbad, lem:sigma; [KL] 9.3, 9.5 |
| 4 | Lemma 2.8: a.s. $F\ne0$ at rational points and 0 is a regular value of $F$ restricted to every rational coordinate affine plane | [proved] | §2 (Bulinskaya-type covering) |
| 5 | Lemma 2.10: ν>0; $\mathbb EN(F;\Lambda^\circ(0,t))/t^m\to\nu$; $\mathbb P\{\mathrm{Crit}_\mu(F;Q)\ne\varnothing\}\to0$ | [proved] | [NS16] Thm 1, App. C.1, Lemma 6; paper lem:NS |
| 6 | Lemma 3.1 (face recursion) and Lemma 3.2 (components meeting facets; box decomposition), $C_m=(m-1)!(m-1)2^{m-2}$ | [proved] | §3; [KU] Lemma 12.1; face combinatorics checked for $m\le5$ in `code_A/` |
| 7 | Proposition 4.1: joint exponential moments of zeros on axis-parallel segments in $\mathbb R^m$ | [proved] | [AU] Prop. E$^\tau$ with listed changes |
| 8 | **Proposition 4.3**: joint tails $\prod C_Fe^{-c_F\kappa^{1/k}}$ for $N^\circ(\sigma)$ on separated $k$-faces, $2\le k\le m$, $c_F=(\log2)/12$ | [proved] | Lemma T$_k$, Taylor–Cauchy on polydiscs in the tube, Borell–TIS, Lemma 4.2 |
| 9 | Corollaries 4.4–4.5: mixed-dimension families; tile sums $S_j$, $S_j^{(\delta)}$ | [proved] | 7, 8 |
| 10 | **Theorem U** for the Bargmann–Fock field on $\mathbb R^m$, speed $R$ | [proved] | special case of 11 (Remark 2.12) |
| 11 | **Theorem U** for every $q\in\mathcal A_m$ (β>m), speed $R$ | [proved] | §5 |
| 12 | **Theorem L** (diameter $\ge\delta$) for every $q\in\mathcal A_m$, speed $R^{m/(m-1)}$ ($R^{3/2}$ for $m=3$) | [proved] | §6 |
| 13 | $\beta_0(m)=m$ suffices | [proved] | Remark 2.11; necessity not claimed |
| 14 | **Corollary 2S(a)**: two-sided concentration at speed $R$ for Bargmann–Fock and for $q\in\mathcal A_m$ with $\lvert K(x)\rvert\le Ce^{-b\lvert x\rvert^\alpha}$, $\alpha\ge m/(m-1)$ | [proved] | 11 + [BMR20, Cor. 1.6], hypotheses checked (Lemma 7.1) |
| 15 | **Corollary 2S(b)**: two-sided concentration at speed $R$ for every $q\in\mathcal A_m$ | [proved] | 11 + N095 sheet item (11) (lower tail at speed $R^m$, which gives (LT$_m$)); the Addendum of `targets/rm-upper-tail/audit_hostile_A.md` checks that every $q\in\mathcal A_m$ satisfies (W1$_m$)–(W3) with the same count and the same ν |
| 16 | Theorem U at speed $R^m$ | [conditional on (OBT$_k$), $2\le k\le m$] | §7 |
| 17 | Theorem L at speed $R^m$ | [conditional on (OBT$_k$), $2\le k\le m-1$] | §7 |
| 18 | (MEP$_k(c_*)$) ⇒ (OBT$_k$) | [proved] | Prop. 7.3; [CB] Thm 10.2 |
| 19 | For $m=2$ the proofs reduce to [CB] Theorems B, B′ and [AU] Theorems AU, AL | [proved] | Remark 5.3 |
| 20 | Gevrey kernels in $\mathbb R^m$ | not attempted | — |
| 21 | Theorems U, L for $m\ge3$ in the literature | NEW AS FAR AS WE CAN TELL | §8 |

Numerics (`code_A/face_counts.py`, output `code_A/face_counts.out`): the facet multiplicity $(m-l)2^{m-1-l}$, the count $m-k$ of facets of an $m$-cube through a $k$-face, the
fact that a face is determined by its centre ($m=2,\dots,5$), and $\binom{n+k-1}{k-1}\le(n+1)^{k-1}$ ($k\le7$, $n<60$). Evidence only; all are proved in the text.

## 1. Setting and statements

**1.1 Notation.** $\Lambda(x,t)=x+[-\frac t2,\frac t2]^m$, $\Lambda^\circ(x,t)$ its interior; $T_\tau=\{z\in\mathbb C^m:|\operatorname{Im}z|<\tau\}$; $z\cdot w=\sum z_jw_j$. For
$u\in C^1$, $A\subset\mathbb R^m$, $\mu>0$: $\mathrm{Crit}_\mu(u;A)=\{x\in A:|u(x)|\le\mu,\ |\nabla u(x)|\le\mu\}$. For open $U$: $N(u;U)$ = number of components of $Z(u)$
contained in $U$, $N^{\ge\delta}(u;U)$ those of diameter $\ge\delta$. For $Q\subset\mathbb R^k$ and $\eta>0$: $E_\eta(u;Q)$ = number of local extrema $x\in Q$ of $u$ with
$0<|u(x)|\le\eta$. $N_S(R;F)=N(F;S(R))$, $N^{\ge\delta}_S(R;F)=N^{\ge\delta}(F;S(R))$. $\sigma_0^2=\|q\|_2^2$. Polydiscs: $D^k(a,\rho)=\{\zeta\in\mathbb C^k:|\zeta_l-a_l|<\rho\ \forall l\}$.

**1.2 The class.** $\mathcal A_m(\tau,A,\beta)$: $q:\mathbb R^m\to\mathbb R$, $q\not\equiv0$, extending holomorphically to $T_\tau$ with
$$|q(x+iy)|\le A(1+|x|)^{-\beta}\qquad(x+iy\in T_\tau),\qquad \beta>m. \tag{H}$$
Examples [proved; elementary]. (E1) $q=(2/\pi)^{m/4}e^{-x\cdot x}$: $q*\tilde q(x)=(2/\pi)^{m/2}e^{-|x|^2/2}\int e^{-2|w+x/2|^2}dw=e^{-|x|^2/2}$ (Bargmann–Fock), and
$|q(x+iy)|=(2/\pi)^{m/4}e^{-|x|^2+|y|^2}\le C_{\tau,\beta}(1+|x|)^{-\beta}$ for every τ, β. Likewise $e^{-x^{\mathsf T}Mx}$, $M$ positive definite, and $P(x)e^{-|x|^2}$.
(E2) $q=(1+x\cdot x)^{-\gamma}$, $\gamma>m/2$, $\tau<1$: on $T_\tau$, $\operatorname{Re}(1+z\cdot z)=1+|x|^2-|y|^2\ge(1-\tau^2)(1+|x|^2)>0$, so the principal power is holomorphic
and $|q(z)|\le(2/(1-\tau^2))^\gamma(1+|x|)^{-2\gamma}$: $q\in\mathcal A_m(\tau,(2/(1-\tau^2))^\gamma,2\gamma)$. As $q>0$, $K(x)\ge\int_{|w|\le1}q(x+w)q(w)dw\ge c(1+|x|)^{-2\gamma}$:
the covariance decays only polynomially. (E3) $\prod_j\operatorname{sech}x_j$, $\tau<\pi/2$ (as [AU] (E2)).

**1.3 Statements.** Let $m\ge2$, $q\in\mathcal A_m(\tau,A,\beta)$, $F=q*W$, ν its Nazarov–Sodin constant (ν>0, Lemma 2.10), $S\subset\mathbb R^m$ bounded open convex with $0\in S$.

> **Theorem U.** For every ε>0 there are $c>0$, $C,R_0<\infty$ (depending on $m,q,S,\varepsilon$) with $\mathbb P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-cR}$ for $R\ge R_0$.

> **Theorem L.** For every ε>0 and $\delta\in(0,1]$ there are $c>0$, $C,R_0<\infty$ with $\mathbb P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-cR^{m/(m-1)}}$ for $R\ge R_0$.

Measurability of $N^{\ge\delta}_S(R;F)$ is not checked; $\mathbb P$ of events defined by it is outer probability, and the proof bounds such an event by inclusion, on $\Omega_*$, in a
finite union of measurable events ([CB] (B11), [AU] §8, [KU] §11).

> **Corollary 2S.** (a) If $|K(x)|\le C_Ke^{-b|x|^\alpha}$ for $|x|\ge1$, with $b>0$ and $\alpha\ge m/(m-1)$ (e.g. Bargmann–Fock, α=2, and every kernel in (E1)), then for every
> ε>0: $\mathbb P\{|N_S(R;F)-\nu\operatorname{vol}S(R)|>\varepsilon\operatorname{vol}S(R)\}\le Ce^{-cR}$ for $R\ge R_0$.
> (b) The same conclusion holds for every $q\in\mathcal A_m$, provided (LT$_m$): for every ε>0, $\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le Ce^{-cR^{s'}}$ for some $s'\ge1$.

**1.4 Cited results (with hypotheses).**
- **(T$_k$)** [KU] 12.2. $k\ge2$, $Q\subset\mathbb R^k$ compact convex, $O\supset Q$ open, $u\in C^2(O)$ with $\nabla u\ne0$ on $Z(u)$. (i) $N(u;Q)\le\#\{$local extrema $x\in Q$ of $u$ with $u(x)\ne0\}$; (ii) if $P$ is a real polynomial of degree $\le d$ ($d\ge1$) with $|u-P|\le\tau'$ on $Q$, then $N(u;Q)\le2(d-1)^k+E_{2\tau'}(u;Q)$. (Here $N(u;Q)$ counts components of $Z(u)$ contained in $Q$.)
- **(H$_a$)** [KU] 12.5. $a\in(0,1]$, $C\ge1$, $c>0$, $(S_j)_{j\in J}$ $\mathbb Z_{\ge0}$-valued, $J=J_1\sqcup\dots\sqcup J_P$, and for every class $J_b$, $B\subset J_b$, integers $\kappa_j\ge1$: $\mathbb P\{S_j\ge\kappa_j\ \forall j\in B\}\le\prod_BCe^{-c\kappa_j^a}$. (i) For η>0 there is $M_0(C,c,a,\eta,P)$ with: for $M\ge M_0$ and $|J|\ge P/\eta$, $\mathbb P\{\sum_J(S_j-M)_+\ge\eta|J|\}\le P\exp(-\frac c8(\eta|J|/P)^a)$. (ii) With $C''=C\sum_{k\ge1}e^{-ck^a/2}$, for $x\ge\max(P,2PC''|J|)$: $\mathbb P\{\sum_JS_j\ge x\}\le P\exp(-\frac c8(x/P)^a)$. For $a=1$ this is [CB] Lemma H′.
- **(Stab)** [KL] 9.1 (stability lemma in $\mathbb R^m$): $u\in C^2$, $g\in C$, $\mu,\lambda>0$, $\ell_s=\mu/\lambda$, Γ a compact component of $Z(u)$, $W_\Gamma$ its open $\ell_s$-neighbourhood; if (a) every $x\in W_\Gamma$ has $|u|>\mu$ or $|\nabla u|>\lambda$ and (b) $\sup_{W_\Gamma}|g|<\mu$, then $Z(u+g)$ has a component $C_\Gamma\subset W_\Gamma$, and $\Gamma\mapsto C_\Gamma$ is injective among components satisfying (a).
- **(Cnt)** [KL] 9.2 (paper cor:count in $\mathbb R^m$): (a) locality — the components of $Z(u)$ contained in an open bounded $U$ are the components of $Z(u)\cap\bar U$ contained in $U$; (b) superadditivity; (c) if $u\in C^2$ and $|u|+|\nabla u|>0$ on $\bar U$ then $N(u;U)<\infty$; (d) measurability of the counts used below.
- **(Mor)** [KL] 9.3: $\sup_U|\phi|^{2m}\le C_{M,m}\int_U(|\phi|^{2m}+\sum_i|\partial_i\phi|^{2m})$ for closed unit cubes $U\subset\mathbb R^m$, $\phi\in C^1$.
- **(Hoe)** paper lem:hoeffding: $X_j\in[0,M]$ with common mean $m_X$, $J=\bigsqcup_{a\le P}J_a$, independence within each $J_a$: $\mathbb P\{\sum_JX_j\ge|J|(m_X+t)\}\le e^{-2t^2|J|/(PM^2)}$.
- **(Few)** [KL] 9.5 (paper lem:fewbad without stationarity): compact $E_j$, $j\in J$, centred continuous Gaussian $H$, $m_H^2=\max_j\mathbb E\sup_{E_j}H^2$, $\sigma_H^2=\max_j\sum_k\sup_{x\in E_j,y\in E_k}|K_H(x,y)|$; if $\mu\sqrt\delta\ge2m_H$, $\delta\in(0,1]$: $\mathbb P\{\#\{j:\sup_{E_j}|H|\ge\mu\}\ge\delta|J|\}\le\exp(-\mu^2\delta|J|/(8\sigma_H^2))$.
- **(BTIS)** Borell–TIS ([CB] (B5); Adler–Taylor, *Random Fields and Geometry*, Thm 2.1.1): for an a.s. bounded centred Gaussian family with $\sup\operatorname{Var}\le\sigma^2$ and supremum $X$, $\mathbb EX<\infty$ and $\mathbb P\{X-\mathbb EX>u\}\le e^{-u^2/(2\sigma^2)}$.
- **(Jen)** [CB] (B6): $\phi$ holomorphic near $\{|\zeta|\le\rho\}$, $\phi(0)\ne0$: the number of zeros in $\{|\zeta|\le\rho/2\}$ is $\le\log_2(\max_{|\zeta|\le\rho}|\phi|/|\phi(0)|)$.
- **(NS)** [NS16] Theorem 1: for a stationary Gaussian $F$ on $\mathbb R^m$ with spectral measure ρ satisfying (ρ1) $\int|\lambda|^4d\rho<\infty$, (ρ2) no atoms, (ρ3) not supported on a hyperplane, there is ν≥0 with $N_S(R;F)/\operatorname{vol}S(R)\to\nu$ a.s. and in $L^1$ for every bounded open convex $S\ni0$; ν>0 under (ρ4), which holds if $\operatorname{spt}\rho$ is not contained in the zero set of a nonzero quadratic polynomial ([NS16] App. C.1). [NS16] Lemma 6: a.s. 0 is not a critical value of $F$ (smooth nondegenerate case).
- **(Ste)** Steiner formula (Schneider, *Convex Bodies*, §4.2): for a convex body $K\subset\mathbb R^m$, $\operatorname{vol}(K+t\bar B)=\sum_{i=0}^m\binom mi W_i(K)t^i$ with $W_i(RK)=R^{m-i}W_i(K)$.

## 2. Field inputs

Fix $q\in\mathcal A_m(\tau,A,\beta)$. Put $\tau_1=\tau/2$, $\ell_\tau=\min(1,\tau/(4\sqrt m))$, $c_{\beta,m}=\int_{\mathbb R^m}(1+|x|)^{-\beta}dx<\infty$.

**Lemma 2.1 (derivative bounds) [proved; [AU] Lemma 0 in $\mathbb C^m$].** For every multi-index α and $z=x+iy\in T_{\tau_1}$:
$|\partial^\alpha q(z)|\le A_\alpha(1+|x|)^{-\beta}$, $A_\alpha:=\alpha!\,(4\sqrt m/\tau)^{|\alpha|}(1+\tau)^\beta A$. Hence $\partial^\alpha q|_{\mathbb R^m}\in L^1\cap L^2$ for all α.
*Proof.* $\rho_0=\tau/(4\sqrt m)$. For $w\in D^m(z,\rho_0)$: $|\operatorname{Im}w-y|\le\sqrt m\rho_0=\tau/4$, so $|\operatorname{Im}w|<\tau$; $|\operatorname{Re}w-x|\le\tau/4<\tau$, so
$1+|x|\le(1+|\operatorname{Re}w|)(1+\tau)$ and $|q(w)|\le A(1+\tau)^\beta(1+|x|)^{-\beta}$ by (H). Cauchy's estimate on the polydisc gives the bound; integrability as β>m. $\square$

**Lemma 2.2 (convolution bound) [proved].** $\int_{\mathbb R^m}(1+|a-y|)^{-\beta}(1+|c-y|)^{-\beta}dy\le2^{\beta+1}c_{\beta,m}(1+|a-c|)^{-\beta}$.
*Proof.* On $\{|y-c|\ge|a-c|/2\}$, $(1+|c-y|)^{-\beta}\le2^\beta(1+|a-c|)^{-\beta}$ and $\int(1+|a-y|)^{-\beta}dy=c_{\beta,m}$; symmetrically on $\{|y-a|\ge|a-c|/2\}$. $\square$

Constants: $A_{(j)}=\max_{|\alpha|=j}A_\alpha$, $A_{\le3}=\max_{|\alpha|\le3}A_\alpha$, $K_0=2^{\beta+1}c_{\beta,m}A^2$, $K_2=2^{\beta+1}c_{\beta,m}A_{\le3}^2$.

**Lemma 2.3 (complexification) [proved; [AU] Lemma A1 with the changes listed].** For $f\in L^2(\mathbb R^m;\mathbb C)$ let $W_{\mathbb C}(f)=W(\operatorname{Re}f)+iW(\operatorname{Im}f)$.
There is a random function Ψ on $T_{\tau_1}$, a.s. holomorphic, with $\Psi(z)=W_{\mathbb C}(q(z-\cdot))$ a.s. for each $z$, such that $\Psi|_{\mathbb R^m}$ is a continuous version of
$F$; we use this version, so $F\in C^\infty$ and $\partial^\alpha F=\partial^\alpha\Psi|_{\mathbb R^m}$. For $z=a+ib$, $w=c+id\in T_{\tau_1}$, $\mathbb E\Psi(z)\Psi(w)=\int q(z-y)q(w-y)dy$
and $\mathbb E\Psi(z)\overline{\Psi(w)}=\int q(z-y)\overline{q(w-y)}dy$, both of modulus $\le K_0(1+|a-c|)^{-\beta}$. The law of Ψ is invariant under real translations.
*Proof.* [AU] Lemma A1, steps (1)–(7), with: $\mathbb R^2\to\mathbb R^m$; in step (2) $\sum_{j,l}|h_jh_l|\le m|h|^2$ (so the Taylor remainder is $\le m|h|^2A_{(2)}2^\beta(1+|a-y|)^{-\beta}$)
and $L_q=\sqrt mA_{(1)}c_{2\beta,m}^{1/2}$; in step (3) Kolmogorov–Chentsov on $\mathbb C^m\cong\mathbb R^{2m}$ with moments of order $2m+2$:
$\mathbb E|\Psi_0(z)-\Psi_0(w)|^{2m+2}\le C_mL_q^{2m+2}|z-w|^{2m+2}$, exponent $2m+2>2m$; in step (4) polydiscs in $T_{\tau_1}$ with rational centre and radius; (6) uses (H) and
Lemma 2.2. Steps (5), (7) verbatim. $\square$

**(B2$^\tau$)$_m$.** $X(z,\varphi):=\operatorname{Re}(e^{i\varphi}\Psi(z))$ is a centred real Gaussian process on $T_{\tau_1}\times\mathbb R$ with $\sup_\varphi X(z,\varphi)=|\Psi(z)|$ and
$|\operatorname{Cov}(X(z,\varphi),X(w,\psi))|\le K_0(1+|\operatorname{Re}z-\operatorname{Re}w|)^{-\beta}$ (from $\mathbb E[\operatorname{Re}P\operatorname{Re}Q]=\frac12\operatorname{Re}(\mathbb EP\bar Q+\mathbb EPQ)$).

**Lemma 2.4 (real derivatives, point laws) [proved; [AU] Lemma A2].** (i) For $|\alpha|,|\alpha'|\le3$, $x,y\in\mathbb R^m$: $\partial^\alpha F(x)=W((\partial^\alpha q)(x-\cdot))$ a.s.,
$\operatorname{Cov}(\partial^\alpha F(x),\partial^{\alpha'}F(y))=\int(\partial^\alpha q)(x-u)(\partial^{\alpha'}q)(y-u)du$, of modulus $\le K_2(1+|x-y|)^{-\beta}$; $|K(x)|\le K_0(1+|x|)^{-\beta}$.
(ii) $(F(x),\nabla F(x))\sim N(0,\Sigma_{m+1})$, $\Sigma_{m+1}=\operatorname{diag}(\sigma_0^2,\Sigma)$, $\Sigma=(\langle\partial_iq,\partial_jq\rangle)$ positive definite; $\lambda_0:=\lambda_{\min}(\Sigma_{m+1})>0$,
and every principal submatrix of $\Sigma_{m+1}$ has smallest eigenvalue $\ge\lambda_0$ (Cauchy interlacing).
*Proof.* (i) Cauchy's formula on a polydisc around $x$ commutes with $W_{\mathbb C}$ (Lemma 2.3 step (4)), and $\partial_z^\alpha q(z-\cdot)=(\partial^\alpha q)(z-\cdot)$ in $L^2_{\mathbb C}$
(derivative of the holomorphic $L^2$-valued map); the covariance is the $L^2$ inner product, bounded by Lemmas 2.1–2.2. (ii) $\int q\partial_iq=\frac12\int\partial_i(q^2)=0$ (Fubini;
$q^2\to0$ along lines, $q\partial_iq\in L^1$). If $a^{\mathsf T}\Sigma a=\|a\cdot\nabla q\|_2^2=0$ for a unit $a$, $q$ is constant on lines parallel to $a$, so $q\equiv0$ by (H). $\square$

**Lemma 2.5 (sums and colouring in $\mathbb R^m$) [proved; [AU] Lemmas P, D, Col].** Let $S_{\beta,m}(D):=5^mD^{-\beta}/(1-2^{m-\beta})$ and
$\Sigma_{\beta,m}(b):=\sum_{t\ge0}(2m(2t+1)^{m-1}+1)(1+(t-1-b)_+)^{-\beta}<\infty$.
- (P) If $D\ge1$, $b\ge0$, $X\subset\mathbb R^m$ has pairwise distances $\ge D$ and $x\in X$: $\sum_{y\in X\setminus x}(1+|x-y|)^{-\beta}\le S_{\beta,m}(D)$ and $\sum_{y\in X\setminus x}(1+(|x-y|-b)_+)^{-\beta}\le(4b+1)^m+2^\beta S_{\beta,m}(D)$.
- (D) If $(x_i)_{i\in I}$ is a finite family with at most $N_0$ indices per closed unit cube $k+[0,1]^m$, then $\sum_i(1+(|x-x_i|-b)_+)^{-\beta}\le N_0\Sigma_{\beta,m}(b)$ for all $x$.
- (Col) With $(x_i)$ as in (D) and $D\ge1$, $I$ splits into $P=N_0(\lfloor2D\rfloor+2)^m$ classes inside which the $x_i$ are pairwise at distance $\ge D$.

*Proof.* (P) The $y$ with $D2^n\le|y-x|<D2^{n+1}$ have disjoint balls $B(y,D/2)\subset B(x,D2^{n+1}+D/2)$, so there are $\le(2^{n+2}+1)^m\le5^m2^{nm}$ of them, each
contributing $\le(D2^n)^{-\beta}$; sum over $n\ge0$ (β>m). The $y\ne x$ with $|x-y|<2b$ number $\le(4b/D+1)^m\le(4b+1)^m$ (disjoint balls in $B(x,2b+D/2)$), each contributing
$\le1$; if $|x-y|\ge2b$ then $1+|x-y|-b\ge(1+|x-y|)/2$. (D) For $x\in k_0+[0,1)^m$ and $x_i\in k(i)+[0,1]^m$: $|x-x_i|\ge|k(i)-k_0|_\infty-1$, and
$\#\{k:|k-k_0|_\infty=t\}=(2t+1)^m-(2t-1)^m\le2m(2t+1)^{m-1}$ ($t\ge1$). (Col) Greedy colouring: the closed unit cubes meeting $B(x_i,D)$ have $k_l\in(x_{i,l}-D-1,x_{i,l}+D)$,
at most $\lfloor2D\rfloor+2$ integers per coordinate, so each vertex has degree $<P$. $\square$

**Lemma 2.6 (white noise and truncation) [proved; paper lem:wn and §2.1 in $\mathbb R^m$].** If $k\in C^3(\mathbb R^m)$, $\partial^\alpha k\in L^2$ ($|\alpha|\le3$), then $k*W$
has a $C^2$ version with $\partial^\alpha(k*W)$ a version of $(\partial^\alpha k)*W$ ($|\alpha|\le2$); if $\operatorname{supp}k\subset\bar B(0,a)$, $(k*W)|_E$ is
$\mathcal F(E+\bar B(0,a))$-measurable. *Proof:* the paper's, with Kolmogorov–Chentsov on $\mathbb R^m$ using
$\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^{2m}=(2m-1)!!\,(\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^2)^m\le(2m-1)!!|x-y|^{2m}\|\nabla\partial^\alpha k\|_2^{2m}$ (exponent $2m>m$). $\square$
Truncation: χ radial $C_c^\infty$, $0\le\chi\le1$, $\chi=1$ on $B(0,1)$, $\operatorname{supp}\chi\subset B(0,2)$, $\chi_r=\chi(\cdot/r)$; $q_r=q\chi_r$, $k_r=q(1-\chi_r)$,
$F_r=q_r*W$, $G_r=k_r*W$. By Lemma 2.1, $\|\partial^\alpha k_r\|_2\to0$ ($|\alpha|\le3$); $F=F_r+G_r$ everywhere a.s.; $F_r,G_r$ stationary; restrictions of $F_r$ to closed sets
at mutual distance $>4r$ are independent.

**Lemma 2.7 (remainder) [proved; paper lem:remainder with (Mor)].** For $s\ge1$, a closed cube $Q$ of side $s$, $r\ge1$, $H\in\{G_r,\partial_1G_r,\dots,\partial_mG_r\}$ with kernel
$k_H\in\{k_r,\partial_ik_r\}$: $\mathbb E\sup_Q|H|^{2m}\le(2m-1)!!\,C_{M,m}\lceil s\rceil^m\sum_{|\gamma|\le1}\|\partial^\gamma k_H\|_2^{2m}\to0$ as $r\to\infty$. Hence
$m_H(Q)^2:=\mathbb E\sup_QH^2\to0$ and $\mathbb P\{\sup_Q|H|\ge\mu\}\to0$ for every μ>0. *Proof:* cover $Q$ by $\lceil s\rceil^m$ unit cubes, apply (Mor) to each, Fubini,
and Gaussian moments. $\square$

**Lemma 2.8 (regularity on coordinate planes) [proved].** Almost surely: $F(v)\ne0$ for all $v\in\mathbb Q^m$, and for every $I=\{i_1<\dots<i_k\}\subset\{1,\dots,m\}$ ($k\ge1$)
and every $v\in\mathbb Q^m$, the function $g(t)=F(v+\sum_lt_le_{i_l})$ on $\mathbb R^k$ has $\nabla g\ne0$ on $Z(g)$. Call this event $\Omega_*$.
*Proof.* Countably many null events: $F(v)\sim N(0,\sigma_0^2)$. Fix $(v,I)$ and a closed unit cube $U\subset\mathbb R^k$; let $G=(g,\nabla g)$ and
$L=\sup_{U+\bar B(0,1)}(|\nabla g|+\|D^2g\|)<\infty$ a.s. Cover $U$ by $n^k$ cubes of side $1/n$ with centres $t_a$. If $G(t)=0$ with $t$ in the $a$-th cube and $L\le K$, then
$|g(t_a)|,|\nabla g(t_a)|\le K\sqrt k/(2n)$. $G(t_a)$ is $N(0,\Sigma_I)$ with $\Sigma_I$ a principal submatrix of $\Sigma_{m+1}$, so its density is $\le(2\pi\lambda_0)^{-(k+1)/2}$
(Lemma 2.4(ii)). Hence $\mathbb P\{\exists t\in U:G(t)=0\}\le\mathbb P\{L>K\}+n^k(2\pi\lambda_0)^{-(k+1)/2}(K\sqrt k/n)^{k+1}$; let $n\to\infty$, then $K\to\infty$. $\square$

**Lemma 2.9 (few bad tiles) [proved; (Few) with paper lem:sigma in $\mathbb R^m$].** Let $s\ge1$, $(E_j)_{j\in J}$ closed cubes with $E_j\subset\Lambda(sj,s+4)$, and
$A':=(1+\|\nabla\chi\|_\infty)\max(A,A_{(1)})$. For $H\in\{G_r,\partial_iG_r\}$ and $r\ge1$: $\sigma_H^2\le\sigma_W^2:=2^{\beta+1}c_{\beta,m}A'^2\big(11^m+\sum_{t\ge6}2m(2t+1)^{m-1}(1+t/6)^{-\beta}\big)<\infty$.
*Proof.* $|k_r|\le|q|\le A(1+|x|)^{-\beta}$ and $|\partial_ik_r|\le|\partial_iq|+\|\nabla\chi\|_\infty|q|\le A'(1+|x|)^{-\beta}$ (Lemma 2.1; $r\ge1$), so
$|K_H(y)|\le\int|k_H(y+w)||k_H(w)|dw\le2^{\beta+1}c_{\beta,m}A'^2(1+|y|)^{-\beta}$ (Lemma 2.2). For $|j-k|_\infty=t\ge6$, points of $E_j,E_k$ are at distance
$\ge st-s-4\ge t-5\ge t/6$; at most $11^m$ indices have $|j-k|_\infty\le5$; at most $2m(2t+1)^{m-1}$ have $|j-k|_\infty=t$. The series converges as β>m. $\square$

**Lemma 2.10 (Nazarov–Sodin inputs) [proved; paper lem:NS in $\mathbb R^m$].** (a) ν>0 and $\mathbb EN(F;\Lambda^\circ(0,t))/t^m\to\nu$. (b) A.s. there is no $x$ with $F(x)=0$,
$\nabla F(x)=0$, and $\mathbb P\{\mathrm{Crit}_\mu(F;Q)\ne\varnothing\}\to0$ as $\mu\downarrow0$, for compact $Q$.
*Proof.* As in the paper (dimension-free): $K(x)=\int e^{2\pi ix\cdot\lambda}|\hat q(\lambda)|^2d\lambda$; (ρ1) is $(2\pi)^{-4}\sum_{i,j}\|\partial_i\partial_jq\|_2^2<\infty$; (ρ2) absolute continuity;
$\hat q$ is continuous and $\not\equiv0$, so $\operatorname{spt}\rho$ has positive measure, hence lies in no hyperplane (ρ3) and in no nonzero quadric's zero set, so (ρ4) holds
([NS16] App. C.1); (NS) with $S=\Lambda^\circ(0,1)$ gives (a). (b): [NS16] Lemma 6 applied to $F/\sigma_0$ (covariance $C^4$ with bounded derivatives, $\Sigma$ nondegenerate),
then monotone limits by compactness. $\square$

**Remark 2.11 (where β>m is used).** Only in: $c_{\beta,m}<\infty$ (Lemmas 2.1, 2.2, hence 2.3, 2.4, 2.9) and $S_{\beta,m}(D),\Sigma_{\beta,m}(b)<\infty$ (Lemma 2.5, hence
Propositions 4.1, 4.3 and Lemma 2.9). Both fail at β=m. We do not claim β>m is necessary for Theorems U, L.

**Remark 2.12 (Bargmann–Fock).** For (E1), Ψ is entire and every τ is allowed; with τ=4√m, $\ell_\tau=1$, $\sigma_0^2=\lambda_0=1$, and the proofs below apply with these values.

## 3. The cubical complex and the face recursion

Fix $N\in\mathbb N$ and $\ell=1/N$. $\mathcal K_\ell$ is the set of faces $\sigma=v+\sum_{i\in I}[0,\ell]e_i$, $v\in\ell\mathbb Z^m$, $I\subset\{1,\dots,m\}$, $\dim\sigma=|I|=k$. Its centre
$c_\sigma=v+\frac\ell2\sum_{i\in I}e_i\in\frac\ell2\mathbb Z^m$ determines σ (the coordinates of $c_\sigma$ outside $\ell\mathbb Z$ are exactly those in $I$). For $k\ge1$,
$I=\{i_1<\dots<i_k\}$, $u_\sigma(t):=F(c_\sigma+\sum_lt_le_{i_l})$ ($t\in\mathbb R^k$), $Q_\ell=[-\frac\ell2,\frac\ell2]^k$, $\operatorname{relint}\sigma=c_\sigma+\{\sum t_le_{i_l}:t\in\operatorname{int}Q_\ell\}$, and
$$N^\circ(\sigma)=\#\{\text{components of }Z(u_\sigma)\text{ contained in }\operatorname{int}Q_\ell\}\ (k\ge2),\qquad N^\circ(\sigma)=\#(Z(F)\cap\operatorname{relint}\sigma)\ (k=1).$$
For $k=m$, $N^\circ(\sigma)=N(F;\operatorname{int}\sigma)$. On $\Omega_*$ (Lemma 2.8; $c_\sigma\in\mathbb Q^m$) every $u_\sigma$ has $\nabla u_\sigma\ne0$ on $Z(u_\sigma)$ and $F\ne0$ at all vertices; so all
$N^\circ(\sigma)$ are finite ((Cnt)(c)) and are random variables ((Cnt)(d)).

**Lemma 3.1 (face recursion) [proved; [KU] Lemma 12.1 for flat faces].** On $\Omega_*$, for every face σ of dimension $k\ge1$,
$$\#\{\text{components of }Z(F)\cap\sigma\}\le\sum_{\tau\subseteq\sigma\text{ face},\ \dim\tau\ge1}(k-\dim\tau)!\,N^\circ(\tau).$$
*Proof.* A component Λ of the compact set $Z(F)\cap\sigma$ either lies in $\operatorname{relint}\sigma$ — then, by (Cnt)(a) in the chart $t\mapsto c_\sigma+\sum t_le_{i_l}$, it is a component of
$Z(u_\sigma)$ contained in $\operatorname{int}Q_\ell$ ($k\ge2$), or a point of $Z\cap\operatorname{relint}\sigma$ ($k=1$) — or it meets a facet τ of σ, and then it contains the component of
$Z(F)\cap\tau$ through any point of $\Lambda\cap\tau$. Distinct Λ are disjoint, so $\#\{\Lambda\}\le N^\circ(\sigma)+\sum_{\text{facets }\tau}\#\{\text{components of }Z(F)\cap\tau\}$.
Induct on $k$: for $k=1$ the facets are vertices, where $F\ne0$. An $l$-face is reached from σ by $(k-l)!$ chains of successive facets. $\square$

**Lemma 3.2 [proved].** Let $C_m:=(m-1)!(m-1)2^{m-2}$. On $\Omega_*$:
(a) for a finite set ℬ of $(m-1)$-faces, the number of components of $Z(F)$ meeting $\bigcup\mathcal B$ is $\le C_m\sum_{\tau\in\mathcal G(\mathcal B)}N^\circ(\tau)$, where
$\mathcal G(\mathcal B)$ is the set of faces τ with $1\le\dim\tau\le m-1$ contained in some member of ℬ;
(b) if $Q$ is a union of closed $m$-cubes of $\mathcal K_\ell$ and $\delta>\ell\sqrt m$, then $N^{\ge\delta}(F;\operatorname{int}Q)\le C_m\sum_{\tau\subseteq Q,\,1\le\dim\tau\le m-1}N^\circ(\tau)$;
(c) for such $Q$, $N(F;\operatorname{int}Q)\le\sum_{m\text{-cubes }C\subseteq Q}N^\circ(C)+C_m\sum_{\tau\subseteq Q,\,1\le\dim\tau\le m-1}N^\circ(\tau)$.
*Proof.* (a) A component meeting $\bigcup\mathcal B$ contains a component of $Z(F)\cap\Phi$ for some $\Phi\in\mathcal B$, injectively. Apply Lemma 3.1 ($k=m-1$). An $l$-face lies in
$(m-l)2^{m-1-l}$ facets of $\mathcal K_\ell$ (choose the missing direction $i_0\notin I$, then $v'_i\in\{v_i-\ell,v_i\}$ for the $m-1-l$ new directions), and
$(m-1-l)!(m-l)2^{m-1-l}\le C_m$. (b) The complement of the $(m-1)$-skeleton is the disjoint union of the open $m$-cubes, each of diameter $\ell\sqrt m<\delta$. So a component
$\Gamma\subset\operatorname{int}Q$ with $\operatorname{diam}\Gamma\ge\delta$ meets the skeleton at some $p\in Q$; $p$ lies in an $m$-cube $C\subseteq Q$ and in $\partial C$, hence in a facet
of $C$, which is $\subseteq Q$. Apply (a) with ℬ = facets contained in $Q$. (c) A component not meeting the skeleton lies in an open $m$-cube $\operatorname{int}C'$ which meets $Q$,
so $C'\subseteq Q$, and it is counted by $N(F;\operatorname{int}C')=N^\circ(C')$; the others are as in (b). $\square$

## 4. Joint tails on faces

Standing: $\ell=1/N\le\ell_\tau$; constants may depend on $m$, $q$ and ℓ.

**Proposition 4.1 (zeros on segments) [proved; [AU] Prop. E$^\tau$ in $\mathbb R^m$].** Let $N_0\ge1$. There are θ>0, $C\ge1$ such that for every finite family $E$ of closed segments
of length $\le1$, each parallel to some $e_i$, with at most $N_0$ midpoints in every closed unit cube: $\mathbb E\exp(\theta\sum_{e\in E}\#(Z(F)\cap e))\le C^{|E|}$.
*Proof.* [AU] Prop. E$^\tau$ Steps 0–4 with these changes. Step 0: a subsegment's midpoint in $k+[0,1]^m$ forces $c_e\in k+[-\frac12,\frac32]^m$, covered by $3^m$ unit cubes,
so $N_0'=3^mn_\tau N_0$, $n_\tau=\lceil1/\ell_\tau\rceil$. Step 1: $v_e\in\{e_1,\dots,e_m\}$; $\phi_e(\zeta)=\Psi(c_e+\zeta v_e)$ is holomorphic on $\{|\operatorname{Im}\zeta|<\tau_1\}\supset\{|\zeta|\le\ell_\tau\}$;
for the fixed finite family, a.s. $F(c_e)\ne0$; (Jen) with $\rho=\ell_\tau$. Step 2: $m_E^2=\max_i\mathbb E\max_{|\zeta|\le\ell_\tau}|\Psi(\zeta e_i)|^2$ (in place of [AU]'s $m^2$), translation invariance (Lemma 2.3),
variance proxy $\sigma_E^2=K_0N_0'\Sigma_{\beta,m}(2\ell_\tau)$ by (B2$^\tau$)$_m$, Schur and Lemma 2.5(D). Step 3: $D_1\ge1$ minimal with $K_0S_{\beta,m}(D_1)\le\sigma_0^2/2$;
Lemma 2.5(Col) gives $P=N_0'(\lfloor2D_1\rfloor+2)^m$ classes; Gershgorin with Lemma 2.4(i) and Lemma 2.5(P) ($b=0$). Step 4 verbatim. $\square$
Two cases are used: edges of $\mathcal K_\ell$ (midpoints in $\frac1{2N}\mathbb Z^m$, distinct; $N_0=(2N+1)^m$; constants $\theta_E,C_E$) and edges with pairwise midpoint distances
$>\sqrt m$ ($N_0=1$; constants $\theta_1,C_1$).

**Lemma 4.2 (discretisation) [proved; [CB] Lemma C / [KU] 12.3 Step 2 in $k$ dimensions].** Let $u\in C^2(\mathbb R^k)$, $Q^+=[-\frac\ell2-1,\frac\ell2+1]^k$, $K\ge1$ with
$\|D^2u\|_{\rm op}\le K$ on $Q^+$, η>0 and $\delta:=\eta/K\le1/k$. If $x\in Q_\ell$ has $\nabla u(x)=0$, $|u(x)|\le\eta$, then the nearest $y\in\delta\mathbb Z^k$ satisfies $y\in Q^+$,
$|u(y)|\le2\eta$ and $|\partial_lu(y)|\le k\eta$ for all $l$. Moreover $\#(\delta\mathbb Z^k\cap Q^+)\le(4/\delta)^k$.
*Proof.* $|y-x|\le\sqrt k\delta/2\le1$, so $[x,y]\subset Q^+$. Taylor: $|u(y)|\le\eta+\frac K2\cdot\frac{k\delta^2}4\le\eta+\frac{k\delta}8\eta\le2\eta$ and
$|\nabla u(y)|\le K\sqrt k\delta/2=\sqrt k\eta/2\le k\eta$. The count: side $\ell+2\le3$, $\delta\le1$. $\square$

**Proposition 4.3 ($k$-face joint tails) [proved; replaces [KU] Prop. J$_K^{\rm mix}$ and [AU] Prop. J$^\tau$].** Let $2\le k\le m$. Let $D_F\ge8\sqrt m$ be minimal with
$(m+1)K_2\,2^\beta S_{\beta,m}(D_F)\le\lambda_0/2$. There is $C_F<\infty$ such that, with $c_F=(\log2)/12$, for every finite family 𝒯 of $k$-faces of $\mathcal K_\ell$ whose centres are
pairwise at distance $\ge D_F$ and all integers $\kappa_\sigma\ge1$:
$$\mathbb P\{N^\circ(\sigma)\ge\kappa_\sigma\ \ \forall\sigma\in\mathcal T\}\le\prod_{\sigma\in\mathcal T}C_Fe^{-c_F\kappa_\sigma^{1/k}}.$$
*Proof.* *Step 0.* It suffices to treat $\kappa_\sigma\ge\kappa_0$ for a $\kappa_0$ chosen below: drop the other faces and take $C_F\ge e^{c_F\kappa_0^{1/k}}$.

*Step 1 (low-degree approximation).* Let $d_\sigma=\lfloor(\kappa_\sigma/4)^{1/k}\rfloor+1$, so $d_\sigma\ge2$, $2(d_\sigma-1)^k\le\kappa_\sigma/2$ and $d_\sigma>(\kappa_\sigma/4)^{1/k}$. The map
$\phi_\sigma(\zeta)=\Psi(c_\sigma+\sum_l\zeta_le_{i_l})$ is holomorphic near $\bar D^k(0,\ell)$, since there $|\operatorname{Im}|\le\sqrt k\ell\le\tau/4<\tau_1$; put
$\Phi^*_\sigma=\max_{\bar D^k(0,\ell)}|\phi_\sigma|$. Let $T_\sigma$ be the Taylor polynomial of $u_\sigma$ at 0 of degree $\le d_\sigma$. Cauchy's estimates give coefficients
$|c_\alpha|\le\Phi^*_\sigma\ell^{-|\alpha|}$, there are $\binom{n+k-1}{k-1}\le(n+1)^{k-1}$ multi-indices of order $n$, and $|t_l|\le\ell/2$ on $Q_\ell$, so
$$|u_\sigma-T_\sigma|\le\Phi^*_\sigma\sum_{n>d_\sigma}(n+1)^{k-1}2^{-n}\le\tau_\sigma:=C_k(d_\sigma+2)^{k-1}2^{-d_\sigma}\Phi^*_\sigma\ \text{ on }Q_\ell,\qquad C_k=\sum_{j\ge0}(1+j)^{k-1}2^{-j}.$$
On $\Omega_*\cap\{N^\circ(\sigma)\ge\kappa_\sigma\}$, (T$_k$)(ii) with $Q=Q_\ell$, $O=\mathbb R^k$, $P=T_\sigma$, $d=d_\sigma$ gives $E_{2\tau_\sigma}(u_\sigma;Q_\ell)\ge\kappa_\sigma/2\ge1$: there is a local
extremum $x\in Q_\ell$ of $u_\sigma$ (so $\nabla u_\sigma(x)=0$) with $0<|u_\sigma(x)|\le2\tau_\sigma$.

*Step 2 (events).* $t_\sigma=2^{d_\sigma/4}$, $\eta_\sigma=2C_k(d_\sigma+2)^{k-1}2^{-3d_\sigma/4}$, $K_\sigma=2^{d_\sigma/(8k)}$, $\delta_\sigma=\eta_\sigma/K_\sigma$ ($\le1/k$ for $\kappa_\sigma\ge\kappa_0$).
$\alpha_\sigma=\{\Phi^*_\sigma>t_\sigma\}$; $\beta_\sigma=\{\Xi_\sigma>K_\sigma/k\}$ with $\Xi_\sigma=\max_{a,b}\sup_{Q_\ell^+}|\partial_a\partial_bu_\sigma|$, $Q_\ell^+=[-\frac\ell2-1,\frac\ell2+1]^k$;
$\gamma_\sigma=\{\exists y\in\delta_\sigma\mathbb Z^k\cap Q_\ell^+:|u_\sigma(y)|\le2\eta_\sigma,\ |\partial_lu_\sigma(y)|\le k\eta_\sigma\ \forall l\}$. On $\alpha_\sigma^c$, $2\tau_\sigma\le\eta_\sigma$; on $\beta_\sigma^c$,
$\|D^2u_\sigma\|_{\rm op}\le k\Xi_\sigma\le K_\sigma$ on $Q_\ell^+$. By Step 1 and Lemma 4.2, a.s. $\{N^\circ(\sigma)\ge\kappa_\sigma\}\subset\alpha_\sigma\cup\beta_\sigma\cup\gamma_\sigma$.

*Step 3 (joint bounds for subfamilies).* Let $A,B,G\subset\mathcal T$.
- (α) $m_\alpha:=\max_I\mathbb E\Phi^*_\sigma<\infty$ does not depend on $c_\sigma$ (Lemma 2.3; (BTIS)). $\Upsilon=\sum_Aw_\sigma\Phi^*_\sigma$, $w=t/|t|$, is the supremum of the countable family $\sum_Aw_\sigma X(z_\sigma,\varphi_\sigma)$; for $z$ in the image of $\bar D^k(0,\ell)$, $|\operatorname{Re}z-c_\sigma|\le\sqrt m$, so by (B2$^\tau$)$_m$, Schur and Lemma 2.5(P) ($b=2\sqrt m$, $D=D_F$) every member has variance $\le\sigma_\alpha^2:=K_0(1+(8\sqrt m+1)^m+2^\beta S_{\beta,m}(1))$. If $t_\sigma\ge2m_\alpha$ then $\mathbb E\Upsilon\le|t|/2$, and (BTIS) gives $\mathbb P(\bigcap_A\alpha_\sigma)\le\mathbb P\{\Upsilon>|t|\}\le\prod_Aa_\sigma$, $a_\sigma=\exp(-2^{d_\sigma/2}/(8\sigma_\alpha^2))$ (as [CB] Prop. J Step 3(α)).
- (β) Likewise with the family $\pm\partial_{i_a}\partial_{i_b}F$ at points within $\frac32\sqrt m$ of $c_\sigma$: variance proxy $\sigma_\beta^2:=K_2(1+(12\sqrt m+1)^m+2^\beta S_{\beta,m}(1))$ (Lemma 2.4(i), Lemma 2.5(P), $b=3\sqrt m$), $m_\beta:=\max_I\mathbb E\Xi_\sigma<\infty$; if $K_\sigma/k\ge2m_\beta$ then $\mathbb P(\bigcap_B\beta_\sigma)\le\prod_Bb_\sigma$, $b_\sigma=\exp(-2^{d_\sigma/(4k)}/(8k^2\sigma_\beta^2))$.
- (γ) Fix grid points $y_\sigma$ ($\sigma\in G$), $Y_\sigma=c_\sigma+\sum_l(y_\sigma)_le_{i_l}$, so $|Y_\sigma-c_\sigma|\le\frac32\sqrt m$ and $|Y_\sigma-Y_{\sigma'}|\ge D_F-3\sqrt m\ge D_F/2$. The vector $((u_\sigma,\nabla u_\sigma)(y_\sigma))_G$ has covariance $\Gamma=\operatorname{blockdiag}(\Sigma_{I_\sigma})+Y$, with diagonal blocks of smallest eigenvalue $\ge\lambda_0$ (Lemma 2.4(ii)) and off-diagonal entries $\le K_2(1+|Y_\sigma-Y_{\sigma'}|)^{-\beta}$; rows have $k+1\le m+1$ entries per block, so Schur and Lemma 2.5(P) give $\|Y\|_{\rm op}\le(m+1)K_2S_{\beta,m}(D_F/2)=(m+1)K_22^\beta S_{\beta,m}(D_F)\le\lambda_0/2$, and Weyl gives density $\le(\pi\lambda_0)^{-\sum_G(k+1)/2}$. The box has volume $\prod_G4\eta_\sigma(2k\eta_\sigma)^k$, and there are $\le\prod_G(4/\delta_\sigma)^k$ choices (Lemma 4.2). So $\mathbb P(\bigcap_G\gamma_\sigma)\le\prod_Gg_\sigma$, $g_\sigma=4(8k)^k(\pi\lambda_0)^{-(k+1)/2}K_\sigma^k\eta_\sigma=8(8k)^kC_k(\pi\lambda_0)^{-(k+1)/2}(d_\sigma+2)^{k-1}2^{-5d_\sigma/8}$.

Choose $\kappa_0\ge4$ so that $\kappa_\sigma\ge\kappa_0$ implies $\delta_\sigma\le1/k$, $t_\sigma\ge2m_\alpha$, $K_\sigma/k\ge2m_\beta$.

*Step 4 (combination).* A.s. $\bigcap_{\mathcal T}\{N^\circ\ge\kappa_\sigma\}\subset\bigcup_{\mathcal T=A\sqcup B\sqcup G}(\bigcap_A\alpha\cap\bigcap_B\beta\cap\bigcap_G\gamma)$, and the minimum of three numbers is
at most their geometric mean, so the probability is $\le\prod_{\mathcal T}(a_\sigma^{1/3}+b_\sigma^{1/3}+g_\sigma^{1/3})$. Each of $a_\sigma,b_\sigma,g_\sigma$ is $\le C_*2^{-d_\sigma/2}$ for a constant
$C_*$ ($a,b$ decay super-exponentially in $d_\sigma$, and $(d+2)^{k-1}2^{-d/8}$ is bounded). As $d_\sigma>(\kappa_\sigma/4)^{1/k}\ge\kappa_\sigma^{1/k}/2$, each factor is
$\le3C_*^{1/3}2^{-d_\sigma/6}\le3C_*^{1/3}e^{-c_F\kappa_\sigma^{1/k}}$. $\square$

**Corollary 4.4 (mixed families) [proved].** Let 𝒯 be a finite family of faces of $\mathcal K_\ell$ of dimensions in $\{1,\dots,m\}$ with centres pairwise $\ge D_F$ apart, and integers
$\kappa_\sigma\ge1$. Then $\mathbb P\{N^\circ(\sigma)\ge\kappa_\sigma\ \forall\sigma\}\le\prod_\sigma C_*'e^{-c_*\kappa_\sigma^{1/\dim\sigma}}$ with $C_*'=\max(C_1,C_F)^{1/m}$, $c_*=\min(\theta_1,c_F)/m$.
*Proof.* Split 𝒯 by dimension into $A_1,\dots,A_m$ and use $\mathbb P(\bigcap_kE_k)\le\prod_k\mathbb P(E_k)^{1/m}$. For $k\ge2$ use Proposition 4.3. For $k=1$: $D_F>\sqrt m$, so a unit cube
contains at most one midpoint, and Chebyshev with Proposition 4.1 ($N_0=1$) gives $\mathbb P\{N^\circ(e)\ge\kappa_e\ \forall e\}\le\prod C_1e^{-\theta_1\kappa_e}$. $\square$

**Corollary 4.5 (tile sums) [proved].** Let $s\in2\mathbb N$, $Q_j=\Lambda(sj,s)$ (a union of $m$-cubes of $\mathcal K_\ell$, corners in $\mathbb Z^m$), and
$$S_j=\sum_{m\text{-cubes }C\subseteq Q_j}N^\circ(C)+C_m\!\!\sum_{\tau\subseteq Q_j,\,1\le\dim\tau\le m-1}\!\!N^\circ(\tau),\qquad S_j^{(\delta)}=C_m\!\!\sum_{\tau\subseteq Q_j,\,1\le\dim\tau\le m-1}\!\!N^\circ(\tau).$$
Let $p_1=\lceil1+D_F/s\rceil$, $P_1=p_1^m$, $n_s$ = number of faces of dimension $\ge1$ in $Q_0$. For every $B\subset\mathbb Z^m$ inside one residue class mod $p_1$ and integers $\kappa_j\ge1$:
$\mathbb P\{S_j\ge\kappa_j\ \forall j\in B\}\le\prod_BC_se^{-c_s\kappa_j^{1/m}}$ and $\mathbb P\{S^{(\delta)}_j\ge\kappa_j\ \forall j\in B\}\le\prod_BC_se^{-c_s^{(\delta)}\kappa_j^{1/(m-1)}}$, with $C_s=n_sC_*'$,
$c_s=c_*(C_mn_s)^{-1/m}$, $c_s^{(\delta)}=c_*(C_mn_s)^{-1/(m-1)}$.
*Proof.* If $S_j\ge\kappa_j$, some face $\sigma_j\subseteq Q_j$ has $N^\circ(\sigma_j)\ge\kappa_j':=\lceil\kappa_j/(C_mn_s)\rceil$, and $(\kappa_j')^{1/\dim\sigma_j}\ge(\kappa_j/(C_mn_s))^{1/m}$ (for
$S^{(\delta)}$, $\dim\sigma_j\le m-1$ and the exponent is $1/(m-1)$). Distinct $j,j'\in B$ have $|j-j'|_\infty\ge p_1$, so $|c_{\sigma_j}-c_{\sigma_{j'}}|\ge s(p_1-1)\ge D_F$. Apply
Corollary 4.4 to each of the $\le n_s^{|B|}$ choices of $(\sigma_j)$. $\square$

**Remark 4.6 (what replaces the polynomial structure; precisely what is used).** On faces $F$ is not a polynomial. The $k$-dimensional box-count bound uses exactly:
(1) Lemma T$_k$ (deterministic: $C^2$, regular zero set, a polynomial $P$ of degree $\le d$ with $|u-P|\le\tau'$ on a compact convex $Q$; Jordan–Brouwer, Sard and the refined Bézout
theorem); (2) $P$ = the degree-$d$ Taylor polynomial of $u_\sigma$ at $c_\sigma$, with $d\asymp\kappa^{1/k}$, and the error bound $C_k(d+2)^{k-1}2^{-d}\Phi^*_\sigma$, which uses only the
holomorphy of $\zeta\mapsto\Psi(c_\sigma+\sum\zeta_le_{i_l})$ on the closed polydisc $\bar D^k(0,\ell)$ inside the tube, and Cauchy's coefficient estimates; (3) Borell–TIS for
$\Phi^*_\sigma$ and for second derivatives, with means independent of the position by stationarity; (4) Gaussian density bounds for $(u_\sigma,\nabla u_\sigma)$ at separated points
(λ₀>0 and $(1+|x|)^{-\beta}$-decay, β>m). The price of (2) is that κ components only force an extremum with $|u|\lesssim2^{-c\kappa^{1/k}}$: hence tails $e^{-c\kappa^{1/k}}$.

## 5. Proof of Theorem U

Fix ε>0, $\eta=\varepsilon/8$, $N=\lceil1/\ell_\tau\rceil$, $\ell=1/N$. Choose, in order:
1. $s\in2\mathbb N$ with (s1) $2m3^{m-1}(s/\ell)^{m-1}\log C_E\le\theta_E\eta s^m/(2(m-1)C_m)$; (s1′) $4m3^{m-1}P_{\mathcal G}C''_k(s/\ell)^{m-1}\le\eta s^m/((m-1)C_m)$ for $2\le k\le m-1$, where $P_{\mathcal G}=(2N+1)^m(\lfloor2D_F\rfloor+2)^m$ and $C''_k=C_F\sum_{\kappa\ge1}e^{-c_F\kappa^{1/k}/2}$; (s2) $\mathbb EN(F;\Lambda^\circ(0,s+4))\le(\nu+\eta)s^m$ (Lemma 2.10(a)).
2. $p_1,P_1,C_s,c_s$ (Corollary 4.5) and $M\ge\max(\eta s^m,M_0(C_s,c_s,\frac1m,\eta s^m,P_1))$ ((H$_{1/m}$)(i)).
3. $\bar\delta=\eta s^m/(3M)\in(0,1]$.
4. μ>0 with $\mathbb P\{\mathrm{Crit}_{4\mu}(F;\Lambda(0,s+4))\ne\varnothing\}\le\bar\delta/2$ (Lemma 2.10(b)).
5. $r\ge1$ with (r1) $\mathbb P\{\sup_{\Lambda(0,s+4)}(|G_r|+|\nabla G_r|)\ge\mu\}\le\bar\delta/2$; (r2) $M\,\mathbb P\{\sup_{\Lambda(0,s+4)}|G_r|\ge\mu\}\le\eta s^m$; (r3) $\frac\mu{m+1}(\frac{\bar\delta}{m+1})^{1/2}\ge2m_H$ for $H\in\{G_r,\partial_iG_r\}$, $m_H^2=\mathbb E\sup_{\Lambda(0,s+4)}H^2$ (Lemma 2.7).
6. $p=\lfloor(s+4+4r)/s\rfloor+1$, $P_2=p^m$.
7. $R_0$ below.

*Tiles and counts.* $Q_j=\Lambda(sj,s)$, $Q_j^{+2}=\Lambda(sj,s+4)$, $J^+=\{j:Q_j\cap S(R)\ne\varnothing\}$. By (Ste), $s^m|J^+|\le\operatorname{vol}(\bar S(R)+\sqrt ms\bar B)=\operatorname{vol}S(R)+O(R^{m-1})$,
and $s^m|J^+|\ge\operatorname{vol}S(R)$. Let
$\tilde Y_j=1[\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing]\,N(F_r;\Lambda^\circ(sj,s+2))$, $\tilde X_j=\min(\tilde Y_j,M)$,
$\mathrm{Good}_j=\{\mathrm{Crit}_{2\mu}(F;Q_j^{+2})=\varnothing\}\cap\{\sup_{Q_j^{+2}}(|G_r|+|\nabla G_r|)<\mu\}$, $\mathrm{Bad}_j$ its complement, $b_j=1[\mathrm{Crit}_{3\mu}(F_r;Q_j^{+2})\ne\varnothing]$.
Let ℬ be the set of facets of $\mathcal K_\ell$ contained in $\bigcup_{J^+}\partial Q_j$, and $\mathcal G=\mathcal G(\mathcal B)$, $\mathcal G^{(k)}$ its $k$-faces; each $\partial Q_j$ is tiled by $2m(s/\ell)^{m-1}$
facets, each with $\le3^{m-1}$ faces, so $|\mathcal G^{(k)}|\le2m3^{m-1}(s/\ell)^{m-1}|J^+|$.

*Deterministic decomposition.* On $\Omega_*$:
$$N(F;S(R))\le\sum_{J^+}\tilde X_j+M\,\#\{j\in J^+:\mathrm{Bad}_j\}+\sum_{J^+}(S_j-M)_++C_m\sum_{\tau\in\mathcal G}N^\circ(\tau).\tag{5.1}$$
Indeed, a component $\Gamma\subset S(R)$ either lies in some $\operatorname{int}Q_j$ (then $j\in J^+$), or meets some $\partial Q_j$ with $j\in J^+$, hence $\bigcup\mathcal B$; the latter are counted
by Lemma 3.2(a). For fixed $j$: $N(F;\operatorname{int}Q_j)\le S_j$ (Lemma 3.2(c)). On $\mathrm{Good}_j$, (Stab) with $u=F$, $g=-G_r$, thresholds $(2\mu,2\mu)$ (tube radius 1,
$W_\Gamma\subset\Lambda^\circ(sj,s+2)$) maps the components of $Z(F)$ in $\operatorname{int}Q_j$ injectively to components of $Z(F_r)$ in $\Lambda^\circ(sj,s+2)$; and on $\mathrm{Good}_j$,
$\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing$ (at each point $|F|>2\mu$ or $|\nabla F|>2\mu$, while $|G_r|,|\nabla G_r|<\mu$). So $N(F;\operatorname{int}Q_j)\le\min(\tilde Y_j,S_j)\le\tilde X_j+(S_j-M)_+$
on $\mathrm{Good}_j$, and $\le M+(S_j-M)_+$ on $\mathrm{Bad}_j$.

*Mean of $\tilde X_j$.* On $\{\mathrm{Crit}_\mu(F_r;Q_j^{+2})=\varnothing\}\cap\{\sup_{Q_j^{+2}}|G_r|<\mu\}$, (Stab) with $u=F_r$, $g=G_r$, thresholds $(\mu,\mu)$ (tube radius 1,
$W_\Gamma\subset\Lambda^\circ(sj,s+4)\subset Q_j^{+2}$) gives $\tilde Y_j\le N(F;\Lambda^\circ(sj,s+4))$; on $\{\mathrm{Crit}_\mu(F_r;Q_j^{+2})\ne\varnothing\}$, $\tilde Y_j=0$. Hence
$\tilde X_j\le N(F;\Lambda^\circ(sj,s+4))+M\,1[\sup_{Q_j^{+2}}|G_r|\ge\mu]$, and by stationarity, (s2) and (r2), $\mathbb E\tilde X_j\le(\nu+2\eta)s^m$, the same for all $j$.

*Exceptional events.*
- (E1$_1$) $\sum_{\mathcal G^{(1)}}N^\circ\ge x:=\eta s^m|J^+|/((m-1)C_m)$: Chebyshev, Proposition 4.1 (edges, $N_0=(2N+1)^m$) and (s1) give probability $\le e^{-\theta_Ex/2}$.
- (E1$_k$), $2\le k\le m-1$, same threshold $x$: Lemma 2.5(Col) on the centres ($N_0=(2N+1)^m$, $D=D_F$) gives $P_{\mathcal G}$ classes of $D_F$-separated $k$-faces, on which Proposition 4.3 gives the hypothesis of (H$_{1/k}$); by (s1′), $x\ge2P_{\mathcal G}C''_k|\mathcal G^{(k)}|$, and $x\ge P_{\mathcal G}$ for $R\ge R_0$. (H$_{1/k}$)(ii): probability $\le P_{\mathcal G}\exp(-\frac{c_F}8(x/P_{\mathcal G})^{1/k})$.
- (E2) $\sum_{J^+}\tilde X_j\ge|J^+|(\mathbb E\tilde X_0+\eta s^m)$: $\tilde X_j\in[0,M]$ has a mean independent of $j$ (stationarity of $F_r$) and is a function of $F_r$ on $Q_j^{+2}$, hence $\mathcal F(Q_j^{+2}+\bar B(0,2r))$-measurable; within a residue class mod $p$ these sets are disjoint ($sp>s+4+4r$); (Hoe) gives $\le e^{-2\eta^2s^{2m}|J^+|/(P_2M^2)}$.
- (E3) $\sum_{J^+}(S_j-M)_+\ge\eta s^m|J^+|$: (H$_{1/m}$)(i) with Corollary 4.5 (classes mod $p_1$) and $|J^+|\ge P_1/(\eta s^m)$ ($R\ge R_0$): $\le P_1\exp(-\frac{c_s}8(\eta s^m|J^+|/P_1)^{1/m})$.
- (E4) $\sum_{J^+}b_j\ge2\bar\delta|J^+|$: $\mathbb Eb_j\le\mathbb P\{\mathrm{Crit}_{4\mu}(F;Q_j^{+2})\ne\varnothing\}+\mathbb P\{\sup(|G_r|+|\nabla G_r|)\ge\mu\}\le\bar\delta$ (choice of μ, (r1)); (Hoe): $\le e^{-2\bar\delta^2|J^+|/P_2}$.
- (E5) $\#\{j\in J^+:\sup_{Q_j^{+2}}(|G_r|+|\nabla G_r|)\ge\mu\}\ge\bar\delta|J^+|$: since $|\nabla G_r|\le\sum_i|\partial_iG_r|$, this forces $\#\{j:\sup|H|\ge\mu/(m+1)\}\ge\bar\delta|J^+|/(m+1)$ for some $H\in\{G_r,\partial_iG_r\}$; (Few) with (r3) and Lemma 2.9: $\le(m+1)\exp(-\mu^2\bar\delta|J^+|/(8(m+1)^3\sigma_W^2))$.

On $\mathrm{Bad}_j\cap\{\sup(|G_r|+|\nabla G_r|)<\mu\}$, a point of $\mathrm{Crit}_{2\mu}(F)$ lies in $\mathrm{Crit}_{3\mu}(F_r)$, so $\#\mathrm{Bad}\le\sum b_j+\#\{\sup(|G_r|+|\nabla G_r|)\ge\mu\}$, and
off (E4), (E5) it is $\le3\bar\delta|J^+|$, so $M\#\mathrm{Bad}\le\eta s^m|J^+|$. Off all events, (5.1) gives
$N(F;S(R))\le(\nu+3\eta)s^m|J^+|+\eta s^m|J^+|+\eta s^m|J^+|+\eta s^m|J^+|=(\nu+6\eta)s^m|J^+|\le(\nu+7\eta)\operatorname{vol}S(R)$ for $R\ge R_0$ (Steiner). Since
$|J^+|\ge\operatorname{vol}(S)R^m/s^m$, every exceptional probability is $\le Ce^{-cR^m}$ except (E1$_k$) ($\le Ce^{-cR^{m/k}}$, $k\le m-1$) and (E3) ($\le Ce^{-cR}$). $\square$

**Remark 5.1 (where the speed $R$ comes from).** Only (E3): the $m$-dimensional cells carry tails $e^{-c\kappa^{1/m}}$ (Lemma T$_m$, Bézout $(d-1)^m$), and summing
$\asymp R^m$ of them through (H$_{1/m}$) costs $e^{-c(R^m)^{1/m}}$. Stationarity of $F$, $F_r$, $G_r$ and translation invariance of Ψ replace [KU]'s Lemma K, Lemma N and re-centring:
all one-face constants ($m_\alpha$, $m_\beta$, $m_E^2$, $\mathbb E\tilde X_j$, $m_H$) are independent of position.

**Remark 5.2.** Independence is used only for $F_r$ (events E2, E4); analyticity only for $F$ (Propositions 4.1, 4.3); the power-law remainder $G_r$ only through one-tile suprema
(r1)–(r3) and (Few). No analytic cut-off is needed.

**Remark 5.3 ($m=2$).** For $m=2$: $C_2=1$, the skeleton consists of edges, Proposition 4.3 with $k=2$ is the argument of [AU] Lemma J₀ (boxes of side $\ell\le\ell_\tau$), up to constants and open versus closed boxes, (H$_{1/2}$) is [CB] Lemma H, and
the proofs of §§5–6 become [AU] Theorems AU, AL ([CB] Theorems B, B′ for Bargmann–Fock).

## 6. Proof of Theorem L, and where the speed is lost

Fix ε>0, $\delta\in(0,1]$, $\eta=\varepsilon/8$, and $N=\max(\lceil1/\ell_\tau\rceil,\lfloor\sqrt m/\delta\rfloor+1)$, $\ell=1/N$, so $\ell\le\ell_\tau$ and $\ell\sqrt m<\delta$. Choose $s$ as in §5,
then $M\ge\max(\eta s^m,M_0(C_s,c_s^{(\delta)},\frac1{m-1},\eta s^m,P_1))$, then $\bar\delta$, μ, $r$, $p$, $R_0$ as in §5. On $\Omega_*$:
$$N^{\ge\delta}(F;S(R))\le\sum_{J^+}\tilde X_j+M\#\{\mathrm{Bad}_j\}+\sum_{J^+}(S_j^{(\delta)}-M)_++C_m\sum_{\mathcal G}N^\circ(\tau).\tag{6.1}$$
Indeed $N^{\ge\delta}(F;\operatorname{int}Q_j)\le S_j^{(\delta)}$ by Lemma 3.2(b), and on $\mathrm{Good}_j$ also $\le\tilde Y_j$, so it is $\le\tilde X_j+(S_j^{(\delta)}-M)_+$; on $\mathrm{Bad}_j$ it is
$\le M+(S_j^{(\delta)}-M)_+$; the boundary term is as in (5.1). The events (E1$_k$) ($k\le m-1$), (E2), (E4), (E5) are as in §5. (E3$^\delta$): (H$_{1/(m-1)}$)(i) with
Corollary 4.5 gives $\mathbb P\{\sum(S_j^{(\delta)}-M)_+\ge\eta s^m|J^+|\}\le P_1\exp(-\frac{c_s^{(\delta)}}8(\eta s^m|J^+|/P_1)^{1/(m-1)})$. Off all events
$N^{\ge\delta}(F;S(R))\le(\nu+7\eta)\operatorname{vol}S(R)$. The slowest events are (E3$^\delta$) and (E1$_{m-1}$), both $\le Ce^{-cR^{m/(m-1)}}$. $\square$

**Where the speed is lost.** In Theorem L the $m$-dimensional cells are not needed (a component of diameter >ℓ√m meets the skeleton), so the loss is entirely in the
$(m-1)$-faces: on a facet, Lemma T$_{m-1}$ allows $2(d-1)^{m-1}$ components for a degree-$d$ approximant, so a count κ only forces a small extremum of size
$e^{-c\kappa^{1/(m-1)}}$, and summing over $\asymp R^m$ tiles costs $e^{-c(R^m)^{1/(m-1)}}$. The detector cannot be taken of codimension $\ge2$ (where the tails would be
better): a connected set of diameter ≥δ need not meet a fixed grid of codimension ≥2 (a thin closed tube in $\mathbb R^3$ avoids every line of a lattice grid), so large components
must be caught by a codimension-one skeleton. The exponent $m/(m-1)$ is therefore the limit of this mechanism; full speed needs (OBT$_k$) for $k\le m-1$ (§7). For
$m=2$ the skeleton consists of edges with exponential moments and the speed is $R^2$ ([AU] AL).

## 7. Corollary 2S and conditional statements

**Lemma 7.1 (two-point nondegeneracy) [proved].** For $q\in\mathcal A_m$ and $x\ne y$, $(F(x),\nabla F(x),F(y),\nabla F(y))$ is a nondegenerate Gaussian vector.
*Proof.* A linear combination $L=aF(x)+b\cdot\nabla F(x)+cF(y)+d\cdot\nabla F(y)$ equals $W(\varphi)$ with $\varphi=aq(x-\cdot)+b\cdot(\nabla q)(x-\cdot)+cq(y-\cdot)+d\cdot(\nabla q)(y-\cdot)$
(Lemma 2.4(i)). By Plancherel, $\operatorname{Var}L=\int|h(\lambda)|^2|\hat q(-\lambda)|^2d\lambda$ with $h(\lambda)=a-2\pi ib\cdot\lambda+e^{-2\pi iw\cdot\lambda}(c-2\pi id\cdot\lambda)$, $w=y-x\ne0$.
If $\operatorname{Var}L=0$, $h$ vanishes on the nonempty open set $\{\hat q(-\cdot)\ne0\}$; $h$ is real-analytic, so $h\equiv0$. On the lines $\lambda=\mu-tw/|w|^2$, $\mu\perp w$, $h$ is
$p_1(t)+e^{2\pi it}p_2(t)$ with polynomials $p_1,p_2$ of degree ≤1; this vanishes identically only if $p_1=p_2=0$ (otherwise $e^{2\pi it}$ would be a rational function of $t$,
which has a limit as $t\to\infty$). Hence $a=c=0$, $b\cdot w=d\cdot w=0$ and $b\cdot\mu=d\cdot\mu=0$ for all $\mu\perp w$, so $b=d=0$. $\square$

**Proof of Corollary 2S(a) [proved].** The upper half is Theorem U. Lower half: [BMR20, Corollary 1.6] (arXiv:1811.08169v3) states: let $f$ be an a.s. $C^2$ stationary Gaussian
field on $\mathbb R^d$ with $(f(x),\nabla f(x),f(y),\nabla f(y))$ nondegenerate for $x\ne y$, assume (1.4) $|\partial^\alpha\kappa(x)|\to0$ for $|\alpha|\le2$, and let $N$ be a
super-additive topological count satisfying a law of large numbers $N(sB)/(s^d\operatorname{Vol}B)\to c_N>0$ in probability; if $\kappa(x)\le c_2e^{-\beta'|x|^\alpha}$ for $|x|\ge1$, then for
every γ>0 there is $c_4$ with $\mathbb P[N(sB)/(s^d\operatorname{Vol}B)\le c_N-\varepsilon]\le c_4\exp(-\gamma s^{d\alpha/(d+\alpha)})$, $s\ge1$. (The proof uses $\bar\kappa(r)=\sup_{|x|\ge r}|\kappa(x)|$,
so the decay is needed for $|\kappa|$, which is our hypothesis.) Checks: $F$ is $C^\infty$ and stationary (Lemma 2.3), nondegenerate (Lemma 7.1), (1.4) holds by Lemma 2.4(i). Take
$N(B)$ = the number of components of $Z(F)$ contained in $B$ (a topological count, listed as an example in [BMR20, §1.2]; super-additive for disjoint sets). Its proof uses the law of
large numbers only for cubes (translates of $rB_0$) — the law of large numbers of [BMR20, Cor. 1.6] is stated for every affine stratified set, and only its use for closed
cubes, in their proof, is verified here — and for closed cubes it holds with $c_N=\nu$ by (NS) on open cubes and
$N(F;\Lambda^\circ(x,t))\le N(F;\Lambda(x,t))\le N(F;\Lambda^\circ(x,t+1))$. Choose finitely many disjoint closed cubes $B_1,\dots,B_n\subset S$ with
$(\nu-\varepsilon/2)\sum_i\operatorname{vol}B_i\ge(\nu-\varepsilon)\operatorname{vol}S$. Super-additivity gives
$\mathbb P\{N_S(R;F)<(\nu-\varepsilon)\operatorname{vol}S(R)\}\le\sum_i\mathbb P\{N(RB_i)<(\nu-\varepsilon/2)R^m\operatorname{vol}B_i\}\le nc_4e^{-\gamma R^{m\alpha/(m+\alpha)}}$, and
$m\alpha/(m+\alpha)\ge1$ iff $\alpha\ge m/(m-1)$. For Bargmann–Fock, α=2 and the lower-tail speed is $R^{2m/(m+2)}$ ($R^{6/5}$ for $m=3$). $\square$

**Corollary 2S(b) [conditional on (LT$_m$)]:** immediate from Theorem U and (LT$_m$).

**Conditional full speed.** For $2\le k\le m$ and our ℓ:
- **(OBT$_k$)** There are $D,C,c$ such that $\mathbb P\{N^\circ(\sigma)\ge\kappa_\sigma\ \forall\sigma\in\mathcal T\}\le\prod_{\mathcal T}Ce^{-c\kappa_\sigma}$ for every finite family 𝒯 of $k$-faces of $\mathcal K_\ell$ with $D$-separated centres.
- **(MEP$_k(c_*)$)** There are $D,C,c$ such that $\mathbb P\{E_{\eta_\sigma}(u_\sigma;Q_\ell)\ge\kappa_\sigma\ \forall\sigma\in\mathcal T\}\le\prod_{\mathcal T}Ce^{-c\kappa_\sigma}$ for every such 𝒯, integers $\kappa_\sigma\ge1$ and $0<\eta_\sigma\le e^{-c_*\kappa_\sigma^{1/k}}$.

**Proposition 7.2 [proved].** If (OBT$_k$) holds for $2\le k\le m$ (resp. $2\le k\le m-1$), Theorem U (resp. Theorem L) holds with $e^{-cR^m}$.
*Proof.* With (OBT$_k$), Corollaries 4.4–4.5 hold with exponent 1 for the relevant faces (dimension 1 from Proposition 4.1), and (H$_1$) = [CB] Lemma H′ replaces (H$_{1/m}$) in (E3)
(resp. (H$_{1/(m-1)}$) in (E3$^\delta$)) and (H$_{1/k}$) in (E1$_k$); all events are then at speed $|J^+|\asymp R^m$. $\square$

**Proposition 7.3 [proved; [CB] Thm 10.2 in $k$ dimensions].** If (MEP$_k(c_*)$) holds for some $c_*>0$ and for all sufficiently small ℓ, then (OBT$_k$) holds for small ℓ.
*Proof.* Take ρ≥1 with $\log(2\rho)\ge4\cdot4^{1/k}c_*$ and ℓ with $\sqrt m\rho\ell\le\tau/4$. Repeat Step 1 of Proposition 4.3 on $\bar D^k(0,\rho\ell)$: $|u_\sigma-T_\sigma|\le C_k(d+2)^{k-1}(2\rho)^{-d}\Phi^*_{\sigma,\rho}$
on $Q_\ell$, and on $\{\Phi^*_{\sigma,\rho}\le(2\rho)^{d/2}\}$ the extremum given by (T$_k$)(ii) has $|u_\sigma|\le2C_k(d+2)^{k-1}(2\rho)^{-d/2}\le e^{-c_*\lceil\kappa_\sigma/2\rceil^{1/k}}$ for
$\kappa_\sigma\ge\kappa_0$; hence $\{N^\circ\ge\kappa_\sigma\}\subset\{\Phi^*_{\sigma,\rho}>(2\rho)^{d/2}\}\cup\{E_{\eta_\sigma}(u_\sigma;Q_\ell)\ge\lceil\kappa_\sigma/2\rceil\}$ with $\eta_\sigma=e^{-c_*\lceil\kappa_\sigma/2\rceil^{1/k}}$.
The first events have joint probability $\le\prod\exp(-(2\rho)^{d}/(8\sigma^2))\le\prod C'e^{-\kappa_\sigma}$ (Step 3(α), $(2\rho)^d\ge2^{(\kappa/4)^{1/k}}$), the second $\le\prod Ce^{-c\kappa_\sigma/2}$
by (MEP$_k$); the min trick with two factors gives (OBT$_k$). $\square$

**The missing lemma, evidence.** The weakest sufficient missing statement isolated here is (OBT$_k$) for $2\le k\le m-1$ (Theorem L) and $2\le k\le m$ (Theorem U);
(MEP$_k(c_*)$) is a stronger sufficient statement (Proposition 7.3). Neither is shown to be necessary. For Bargmann–Fock, $u_\sigma$ is the $k$-dimensional Bargmann–Fock
field (the restriction of $F$ to a $k$-plane). Hence for $m=3$ the instances of (OBT$_2$) with all faces in one plane follow from the planar joint one-box tail (OBT) of
[CB] §10 with $L=1$ (a component in $\operatorname{int}Q_\ell$ lies in a unit box), while faces in different planes need a joint version that the planar statement does not
give. Planar (OBT) is open; by [CB] Theorem 10.2 it would give the planar upper tail at speed $R^2$. *For:* the case $k=1$ holds (Proposition 4.1); for finite-range fields an
exponential one-box tail is necessary for speed $R^m$ (sheet item (3); the Cramér argument is dimension-free); the $m=1$ analogue is [BDFZ20]. *Against:* the deterministic
shortcut is false already for $k=2$ (sheet item (7), [CB] Prop. 3.1: no bound polynomial in $\log$ of the complex-to-real sup ratio), so the gain must come from probability; and
the decoupling obstacle of [CB] (O3) (truncation destroys information at scale $e^{-c\sqrt\kappa}$ unless $r$ grows with κ) persists in every dimension.

## 8. Literature

**Question.** Are Theorem U (speed $R$) or Theorem L for $m\ge3$ known, for Bargmann–Fock or any non-eigenfunction stationary field on $\mathbb R^m$?

**Searches (all third-party material kept in /tmp only).**
- arXiv API (export.arxiv.org, sorted by date): `abs:"nodal components" AND abs:concentration`; `abs:"nodal components" AND abs:"upper tail"`; `abs:"nodal components" AND abs:tail`;
  `abs:"number of nodal" AND abs:"large deviation"`; `abs:"number of nodal" AND abs:deviation`; `abs:"nodal domains" AND abs:concentration (AND abs:Gaussian)`;
  `abs:"component count" AND abs:Gaussian AND abs:tail`; `abs:"component count" AND abs:concentration`; `abs:"Bargmann-Fock" AND abs:nodal`;
  `abs:"excursion sets" AND abs:concentration (AND abs:components)`; `abs:"excursion set components" AND abs:tail`;
  `abs:"connected components" AND abs:"Gaussian field" AND abs:concentration`; `abs:"nodal set" AND abs:"exponential concentration"`;
  `abs:nodal AND abs:"higher dimensions" AND abs:Gaussian`; `abs:"Betti numbers" AND abs:Gaussian AND abs:concentration`; `abs:"nodal hypersurfaces"`;
  `abs:"number of connected components" AND abs:Gaussian AND abs:deviations`; `abs:"Nazarov-Sodin" AND abs:exponential`; `abs:"nodal components" AND abs:exponential`;
  `abs:rarefaction AND abs:"random real"`; `abs:"upper tail" AND abs:"Gaussian field" AND abs:components`; `abs:nodal AND abs:"upper tail"`;
  `abs:"nodal components" AND abs:dimension AND abs:concentration`; `abs:nodal AND abs:Kostlan AND abs:dimension`; `abs:Gaussian AND abs:components AND abs:"large deviations"`;
  `abs:persistence AND abs:"nodal components"`; `ti:nodal AND abs:concentration`; title search "covariance formula for topological events".
- OpenAlex: works citing [NS16] since 2023 filtered by "concentration", "tail", "deviation", "exponential", "dimension".
- Web searches: "upper tail number of nodal components Gaussian field dimension three exponential concentration 2025 2026"; "Bargmann-Fock field higher dimensions nodal
  components large deviations concentration arXiv"; "stretched exponential upper deviation number of connected components zero set stationary Gaussian field R^d preprint 2025";
  and two earlier general searches on nodal component concentration in higher dimensions.
- Sources read: McAuley arXiv:2601.04002v2 (full source), Beliaev–Muirhead–Rivera arXiv:1811.08169v3 (full source), and abstracts/introductions of arXiv:2303.07823,
  2205.09085, 2406.09659, 2501.10226, 2012.10302, 1901.09000, 2108.08008, 1711.05009.

**Findings.**
- *McAuley* [McA26] (v2): Theorem 2.3 (Basic + CovDecay-Int, any $d$; covers $\mathcal A_m$) gives $\operatorname{Var}\Phi(\Lambda_R)\sim\sigma^2R^d$ and CLTs — by Chebyshev only $O(R^{-m})$
  tails. Theorem 2.4 and Corollary 2.5 (super-polynomial $O(R^{-N})$) need, for component counts in $d\ge3$, Assumption ArmDecay-NonCrit, which McAuley notes holds for
  $|\ell|>\ell_c$ and "in higher dimensions it will not" cover all non-critical levels; at the nodal level ℓ=0 with $\ell_c>0$ (proved for Bargmann–Fock-type fields in $d\ge3$,
  Duminil-Copin–Rivera–Rodriguez–Vanneuville arXiv:2108.08008v3) both alternatives fail, since $\{f\ge-\epsilon\}$ and $\{f\le\epsilon\}$ percolate. So no super-polynomial bound
  is available at ℓ=0 for $m\ge3$, and none of these results is exponential.
- *Beliaev–Muirhead–Rivera* [BMR20, Cor. 1.6]: lower tail only, any dimension (used in Corollary 2S(a)); *Rivera–Vanneuville* [RV19]: planar lower tail.
- *Beliaev–McAuley–Muirhead* (arXiv:2205.09085, CLT for component counts, any $d$; arXiv:2303.07823, covariance formula and variance bounds): second-order results only;
  2303.07823 states that, apart from the planar random wave, only "weaker concentration bounds" are known for $N_\star(R)$.
- *Eigenfunction fields*: exponential concentration is known for spherical harmonics [NS09], arithmetic random waves including higher-dimensional tori [Roz], and the planar
  monochromatic wave [Pri26]; these use the eigenfunction property (no small components) and do not apply to Bargmann–Fock or $\mathcal A_m$.
- *Muirhead–Wigman* (arXiv:2406.09659): giant-component volume concentration for spherical ensembles; not component counts. *Ancona–Gass–Letendre–Stecconi*
  (arXiv:2501.10226): cumulants of nodal volumes and critical points; not component counts.
- *Rarefaction* [GW11, DL22, Anc20]: counts of the order of the maximal count, far above the mean; the low-degree mechanism of Proposition 4.3 follows [DL22, Anc20].
- *Repository*: [KU] proves the spherical (Kostlan) analogue with the same face recursion; nothing for $\mathbb R^m$, $m\ge3$.

**Verdict: NEW AS FAR AS WE CAN TELL.** No exponential or stretched-exponential upper tail for the nodal component count of any non-eigenfunction stationary field on $\mathbb R^m$,
$m\ge3$, was found; for Bargmann–Fock in $m\ge3$ the best previous two-sided bound we found is $O(R^{-m})$ (variance and Chebyshev). Corollary 2S(a) combines Theorem U with the
known lower tail [BMR20].

## 9. Proposed text for the N095 sheet

*New item after (10):*

```latex
\item[(11)] \emph{Dimensions $m\ge3$: the upper tail.} Let $m\ge2$, let $W$ be white noise on $\R^m$ and $F=q*W$, where $q$ is real, $q\not\equiv0$, and $q$
extends holomorphically to $T_\tau=\{x+iy\in\C^m:|y|<\tau\}$, $\tau>0$, with $|q(x+iy)|\le A(1+|x|)^{-\beta}$ on $T_\tau$ for some $A<\infty$ and $\beta>m$
(the Bargmann--Fock field on $\R^m$, $q=(2/\pi)^{m/4}e^{-|x|^2}$, is an example for every $\tau$ and $\beta$; so is $(1+|x|^2)^{-\gamma}$, $\gamma>m/2$, whose
covariance decays only polynomially). Let $\nu>0$ be the Nazarov--Sodin constant of $F$, $S\subset\R^m$ a bounded open convex set containing the origin, and
$N_S(R;F)$, $N^{\ge\delta}_S(R;F)$ as above. For every $\varepsilon>0$ and $\delta\in(0,1]$ there are $c>0$ and $C,R_0<\infty$ with
\[
\P\{N_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR},\qquad \P\{N^{\ge\delta}_S(R;F)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^{m/(m-1)}}
\qquad(R\ge R_0).
\]
For $m=2$ these are (5), (6) and (9). If moreover $|K(x)|\le Ce^{-b|x|^\alpha}$ with $\alpha\ge m/(m-1)$ (for example the Bargmann--Fock field), the lower tail
of \cite[Corollary~1.6]{BMR20}, at speed $R^{m\alpha/(m+\alpha)}\ge R$, gives $\P\{|N_S(R;F)-\nu\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR}$:
two-sided concentration at speed $R$ in every dimension. For general $q$ in the class the two-sided bound follows from any lower tail at speed at least $R$.
```

*Addition to "Proof in brief":*

```latex
(11): the proofs of (9) are run in $\R^m$. Tiles are unions of small cubes of a cubical complex of mesh $\ell\le\tau/(4\sqrt m)$. The components that meet the
tile boundaries are counted by a recursion over the faces of the complex, by components of $Z(F)$ restricted to $k$-dimensional faces, $1\le k\le m-1$, as in
(10). On a $k$-face the count is bounded by a $k$-dimensional version of the box-count bound (refined B\'ezout theorem) applied to the Taylor polynomial of
degree $d$ of the restriction, whose error is controlled by Cauchy estimates for the complexified field on polydiscs inside the tube; this gives joint tails
$\prod_iKe^{-\kappa n_i^{1/k}}$ for the counts $n_i$ in separated $k$-dimensional faces. Stationarity replaces the uniform kernel bounds of (10). The $m$-dimensional cells limit the speed to $R$;
for components of diameter at least $\delta$ the cells are not needed and the facets limit the speed to $R^{m/(m-1)}$.
```

*Addition to "Credit":*

```latex
(11) is new as far as we can tell: for $m\ge3$ no exponential or stretched-exponential upper tail for the nodal component count of a field that is not an
eigenfunction field was known, and the super-polynomial bounds of \cite[Corollary~2.5]{McA26} require an arm-decay hypothesis that fails at the nodal level
when the critical level is positive, as it is for the Bargmann--Fock field in dimension $m\ge3$ \cite{DRRV}; for that field the best previous two-sided bound
was polynomial (variance asymptotics \cite[Theorem~2.3]{McA26} and Chebyshev's inequality). The lower tail used for two-sided concentration is
\cite[Corollary~1.6]{BMR20}. The mechanism is that of (5), (6), (9) and (10).
```

*Changes to "Still open":* replace "dimensions $m\ge3$, other levels and long-range fields, which are not treated" by "in dimensions $m\ge3$, the upper tail at speed $R^m$
(it would follow from exponential joint tails for the component counts of $F$ restricted to separated $k$-dimensional cubes, $2\le k\le m$; for $N^{\ge\delta}$, $2\le k\le m-1$;
an $\R^m$ analogue of Lemma~U), the two-sided bound for kernels with slowly decaying covariance, other levels, and long-range
fields". *Audit record:* add "item (11): \texttt{targets/rm-upper-tail/AUDIT.md}". *Bibliography:* add
`\bibitem{DRRV} H.~Duminil-Copin, A.~Rivera, P.-F.~Rodriguez, H.~Vanneuville, \emph{Existence of an unbounded nodal hypersurface for smooth Gaussian fields in dimension $d\ge3$}, arXiv:2108.08008v3.`
*Progress label for (11):* "claimed, audit pending". *Answer box (optional addition):* "in every dimension $m\ge3$ the upper tail holds at speed $R$ for the Bargmann--Fock field and
the analytic class, so for the Bargmann--Fock field the count concentrates at speed $R$ in both directions."

## Changelog

**Version 2** (2026-12-21 06:52 PT), after the hostile audit `targets/rm-upper-tail/audit_hostile_A.md` (§3 and its Addendum); the result is VERIFIED and recorded
as N095 sheet item (12). Only these changes, in the audit's wording:
- F1: after Theorem L (§1.3), the outer-probability convention for events defined by $N^{\ge\delta}_S(R;F)$.
- F2: Remark 5.3 cites the argument of [AU] Lemma J₀ instead of [AU] Prop. J$^\tau$.
- R1: §7 (proof of Corollary 2S(a)), one clause on the scope of the law of large numbers in [BMR20, Cor. 1.6].
- R5: DRRV cited as arXiv:2108.08008v3 (§8 findings; bibitem in §9).
- Ledger row 15: Corollary 2S(b) tagged [proved], by Theorem U and sheet item (11), whose lower tail at speed $R^m$ gives (LT$_m$) for every $q\in\mathcal A_m$ (audit
  Addendum). The conditional wording of Corollary 2S(b) in the Summary, §1.3 and §7 is left as in version 1; its proviso is now met.

Item numbers in §9 are those proposed in version 1 (there "(11)" is this result, now sheet item (12)); "sheet item (11)" in row 15 is the lower-tail item.
Version 1: md5 57cfd6d779835e72c9ea87f58acbdec6, 490 lines.
