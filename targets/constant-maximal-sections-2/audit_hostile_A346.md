Curated by Paata Ivanisvili

# N110: hostile audit of constructor_A3.md, constructor_A4.md, constructor_A6.md (targets/constant-maximal-sections-2)

Started Tue 29 Dec 2026, 23:56 PT; finished Wed 30 Dec 2026, 00:07 PT. Texts: constructor_A3.md md5 a09c1a7cd0bf846654cacefb6615484b, constructor_A4.md md5 83907b55e319df23c18fc583b6ba56be,
constructor_A6.md md5 38f46b38718af48e11700efa056fdfc8 (checked). constructor_A2.md ([A2], md5 ef82d5b1...) is used as already audited. No blind files were read.

## 1. Verdicts
| claim | verdict |
|---|---|
| A3: Prop. 12, Lemma 13, Theorem 9 | VALID (given [A2]) |
| A3: Theorem 10, Corollary 11 | VALID (given [A2]) |
| A4: Lemma 17, Lemma 18, Theorem 14 | VALID; the derivative count of Lemma 18 should be written out (issue 3) |
| A4: Theorem 15 | VALID for every convex body; it can be sharpened to c_2 - c_1 <= (1-cos(pi/N)) c_2 in every dimension (issue 1) |
| A4: Theorem 16 | VALID (given A3 Theorem 10 and the known case c_1 = c_2) |
| A6: Theorems 29, 30, 31 | VALID (given [A2] and Lemma 18); one remark is wrong for 3 <= d <= 6 (issue 2), the choice of c in Theorem 31 to be written (issue 4) |
No fatal issue.

## 2. Order of the constants
- Prop. 12: (t,rho) -> kappa_0 = min(1,rho-t), delta = min(1,t)/2, c_1, N_3 (Lemma 3 of [A2] with t_1 = t) -> B_0 = 1+|S|delta^{-2}/c_1 -> N_4(B_0,kappa_0,d) -> B(t,rho,d).
- Theorem 9: rho -> t = rho/2 -> B -> C (bounds of M_phi(t), |grad phi|) -> c (Lemma 13) -> n_1 = (2/rho) log(C/c) -> n_0 > n_1. No dependence on the plane E.
- Theorem 10: rho -> n_0(rho,d) -> eps by contradiction. Cor. 11: N_0 = max(121, 4 n_0), then eps smaller (translation by the centroid).
- Theorem 14: d, alpha, eta -> l, phi, v (Lemma 17) -> delta (depends on phi, eta, alpha, W). Theorem 16: rho, A -> N_1 by contradiction.
- Theorem 29: d -> c_1, N_3 (t_1 = 1) -> B -> m -> T = T_m -> C_d >= 2T+1+const. Theorem 31: A, d -> C_d, Lemma 18 (k=0) -> c(A,d).

## 3. Step table
| step | what I checked | result |
|---|---|---|
| Prop. 12 | good radius t' in [t,t+kappa_0/2] below rho; Lemma 3 of [A2] with t_1 = t; V = c on {d(g)<rho}; upper bound of c by (1.4) at g = 1 | OK |
| Lemma 13 | gamma_k = c\|S\|(k(k+d-2)/(d-1) - P_k'(0)^2), P_k'(0)^2 ~ k^{4-d}; gamma_1 = 0; gamma_k > 0 for odd k >= 3 by [A2] Lemma 4; gamma_k -> infinity | OK |
| Theorem 9 | t(R_beta z) <= t(z)+\|Im beta\|; Fourier modes phi^(j), j not in nZ vanish; \|grad(phi-phi^(0))\| <= C e^{-n rho/4}; phi^(0) even in the mirror u^perp for all u in E | OK |
| Theorem 10 | [A2] Section 5 without the last two sentences of Claim 2 does not use Lemma V; symmetry survives normalization and limits (n_i bounded or -> infinity) | OK |
| Cor. 11 | index of the rotation subgroup, finite subgroups of SO(3), centroid shift changes f by a linear function | OK |
| Lemma 17 | covariance P_l'(<theta,theta'>); v_l = \|S\|(P_l'(1)-P_l'(0)^2) ~ l^2; s^2 <= C l^{6-d}; chi-square tail; net of C l^{d-1} points; degree of V_phi <= 2l | OK; for d = 3 osc V/mean falls about like l^{-1/2} numerically (l = 11, 31, 101) |
| Lemma 18 | C^3 dependence of M_K on f (own count: k+10 derivatives suffice); D^2 E_0 = V via [A2] Lemma 7(c),(d) and density of polynomials | OK; numerically (P-M)/delta^2 - V/2 = O(delta^2) for an odd cubic (even in delta by symmetry) |
| Theorem 14 | Minkowski problem with density 1+delta w, w = (Delta+n)phi odd, orthogonal to linear functions; h = 1+delta phi+O(delta^2) in every C^j; P_K = kappa_{d-1} exactly; c_1 = c_2 - delta^2 v/2; delta after phi | OK |
| Theorem 15 | flux identity (3.1) for non-smooth K; beta <= pi/N for N >= 2 | OK; checked numerically on C_N-symmetric random polytopes (N = 2,...,7) |
| Theorem 16 | width bounded below by P = kappa_{d-1}; centroid fixed by the rotation; limit is the unit ball; log-convexity of M_f; A3 Theorem 10 at rho/2 | OK |
| Theorem 29 | Lemmas 2, 3 of [A2] do not use V = const; extension of V_p - c, bound eta e^{2L t}; c <= \|S\| M_p(T)^2 | OK |
| Theorems 30, 31 | quadratic form estimate; f_e from (4.1) of [A2]; parity: d_u f_o even, d_u f_e odd on C_u, so V_f = V_{f_o}+V_{f_e} | OK |

## 4. The points that decide the validity (own derivations)
**4.1 Theorem 15, for every convex body.** Let E be the plane, S_E its unit circle, x_E, nu_E the components in E. For u in S_E the field u is constant, so its flux
through the boundary of K n {<x,u> > 0} is 0: int_{dK n {<x,u>>0}} <u,nu> dH^{d-1} = A_K(u), and on {<x,u><0} it is -A_K(u). (dK is Lipschitz, nu exists a.e.; u^perp contains
E^perp, hence the centroid, which gamma fixes, so both parts have interior points.) Since 4|v_E| = int_{S_E} |<v,u>| du for every v, and 4 x_E/|x_E| = int_{S_E} sgn<x,u> u du,
int_{dK} <x_E/|x_E|,nu> = (1/2) int_{S_E} A_K, and int_{dK} |nu_E| = (1/4) int_{S_E} int |<nu,u>| dS_K du = (1/2) int_{S_E} P_K (Cauchy). Subtract: (3.1). If beta is the angle of x_E and
nu_E, then gamma^{+-1}x in K gives cos(beta -+ 2pi/N) <= cos beta, so sin(beta - pi/N) <= 0 and 0 <= beta <= pi/N. Hence
(1/2) int_{S_E}(P_K - A_K) <= (1 - cos(pi/N)) int_{dK}|nu_E| = (1 - cos(pi/N)) (1/2) int_{S_E} P_K, i.e. int_{S_E} A_K >= cos(pi/N) int_{S_E} P_K.
Only P_K and M_K on S_E are used, not the surface area; this gives issue 1. The rate N^{-2} cannot be improved in this inequality: for the prism over a regular N-gon
int A_K / int P_K = cos(pi/N) log(sec(pi/N)+tan(pi/N))/sin(pi/N) = 1 - pi^2/(6N^2) + O(N^{-4}).

**4.2 Lemma 18, number of derivatives.** Let m = k+10, f small in C^m. f -> H_f(g,x,lambda) = h_K(gx + lambda g e_d) is affine and continuous into C^m(SO(d) x S x [-r,r]). The map
(Phi,sigma) -> Phi(.,sigma(.)) is C^3 from C^{q+3} x C^q to C^q. So: (1) lambda_f solving d_lambda H_f = s, |s| <= s_0, lies in C^{m-4} and depends C^3 on f (implicit function theorem; at f = 0
the derivative is multiplication by (1+lambda^2)^{-3/2}); (2) h_{g,s} = H_f(.,lambda_f) - s lambda_f lies in C^{m-4} and A(g,s) = V(h_{g,s}) (two x-derivatives, integration over S) in C^{m-6};
(3) the zero s_*(g) of d_s A(g,.) near 0 (at f = 0: d_s^2 A = -n kappa_n) lies in C^{m-10}, and M_K = A(g,s_*(g)) in C^{m-10} = C^k, C^3 in f; P_K is a polynomial in f. With
[A2] Lemma 7(c),(d) for tau p, p a polynomial, tau -> 0: E_0 = 0, DE_0 = 0, D^2E_0[p,p] = V_p, and polynomials are dense. Taylor's formula gives the lemma, also for k = 0 (Theorem 31).

**4.3 Theorem 9.** Prop. 12 bounds N_phi(rho/2) by B(rho/2,rho,d): otherwise Lemmas 2, 3 of [A2] give g with d(g) < rho and |V_phi(g)| > |S|delta^{-2} M_phi(rho/2)^2 >= c = V_phi(g). So, after
normalization sup|phi| = 1, |grad phi| <= C(rho,d), |phi| >= 1/2 on a cap of fixed radius, and V_phi = c >= c_0(rho,d) > 0 by Lemma 13. On the other hand for u in E the rotation average
phi^(0) is even in the mirror u^perp, so V_phi(u) <= int_{C_u}(d_u(phi-phi^(0)))^2 <= C e^{-n rho/2}. So n <= n_1(rho,d).

**4.4 Theorem 29.** The bound c_1 B M_p(T)^2 <= |V_p(g)| <= c + osc V_p e^{2L(T+1/2)}, c <= |S|M_p(T)^2, c_1 B = c_1 + 2|S| gives osc V_p >= |S|e^{-(2T+1)L} if N_p(T) >= m; else [A2] Lemma 5.

## 5. Issues (replacement text, complete)
**Issue 1 (strengthening; recommended). A4, Theorem 15.** The old constant $|S^{d-1}|/(\pi\kappa_{d-1})$ is $4/\pi>1$ for $d=3$ and grows like $\sqrt d$; it is not needed.
Section 0, replace Theorem 15 by:
> **Theorem 15 (axis of order $N$).** Let $d\ge3$, let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation of order $N\ge2$ in a plane $E$ (see [A3]), and let $S_E=\{u\in E:|u|=1\}$. Then
> $$\int_{S_E}A_K(u)\,du\ \ge\ \cos\frac\pi N\int_{S_E}P_K(u)\,du .$$
> In particular, if $M_K=c_1$ and $P_K=c_2$ on $S_E$, then $c_2-c_1\le\big(1-\cos\frac\pi N\big)c_2\le\frac{\pi^2}{2N^2}\,c_2$, in every dimension.

Section 3, replace the paragraph after the proof of $\beta\le\pi/N$ ("So the right side of (3.1) ... $\square$") by:
> So the right side of (3.1) is at most $(1-\cos\frac\pi N)\int_{\partial K}|\nu_E|\,d\mathcal H^{d-1}$, and $\int_{\partial K}|\nu_E|\,d\mathcal H^{d-1}=\int f\,dS_K=\frac12\int_{S_E}P_K(u)\,du$. This is the first claim. If $P_K=c_2$ and $M_K=c_1$ on $S_E$, then $A_K\le c_1$ there, and $\pi(c_2-c_1)\le\frac12\int_{S_E}(P_K-A_K)\,du\le(1-\cos\frac\pi N)\,\pi c_2$. $\square$

Status line (b) and Section 6 (b): replace the inequality by $c_2-c_1\le(1-\cos\frac\pi N)\,c_2$. Theorem 16 and its proof need no change.

**Issue 2 (to be fixed; remark only). A6, Remark 1, last sentence.** With the normalization of Theorem 29 (relative to $(\sup|p|)^2$) Lemma 17 of [A4] shows a loss only for $d\ge7$, because $\operatorname{osc}V_p\le CL^{(6-d)/2}\log L$ there. Replace the sentence by:
> By Lemma 17 of [A4] there are $p\in H_L$ with $\operatorname{osc}V_p\le CL^{-(d-2)/2}(\log L)\,v$, where $v\ge cL^2$ is the mean size of $V_p$ and the mean of $p^2$ is about $1$. So relative to the natural size $L^2(\sup|p|)^2$ a power of $L$ is always lost; relative to $(\sup|p|)^2$, as in Theorem 29, this gives a loss for $d\ge7$. [heuristic]

**Issue 3 (to be written out). A4, proof of Lemma 18.** Replace the two sentences from "All steps are compositions" to "$k+12$ is enough: ... to $C^k$." by:
> Let $m=k+10$ and let $f$ be small in $C^m$. The map $f\mapsto H_f(g,x,\lambda)$ is affine and continuous into $C^m(SO(d)\times S\times[-r,r])$, and for compact $X$ the map $(\Phi,\sigma)\mapsto\Phi(\cdot,\sigma(\cdot))$ is of class $C^3$ from $C^{q+3}(X\times[-r,r])\times C^q(X;(-r,r))$ to $C^q(X)$. (1) By the implicit function theorem the solution $\lambda_f(g,x,s)$ of $\partial_\lambda H_f=s$, $|s|\le s_0$, lies in $C^{m-4}$ and depends on $f$ in the class $C^3$ (at $f=0$ the derivative is multiplication by $(1+\lambda^2)^{-3/2}$). (2) So $h_{g,s}=H_f(\cdot,\lambda_f)-s\lambda_f\in C^{m-4}$ and $\mathcal A(g,s)=\mathsf V(h_{g,s})\in C^{m-6}$ depend on $f$ in the class $C^3$. (3) At $f=0$ we have $\partial_s^2\mathcal A(g,0)=-n\kappa_n\ne0$; so the zero $s_*(g)$ of $\partial_s\mathcal A(g,\cdot)$ near $0$, and $M_K(ge_d)=\mathcal A(g,s_*(g))$, lie in $C^{m-10}=C^k$ and depend on $f$ in the class $C^3$. $P_K$ is a polynomial in $f$ with values in $C^{m-2}$. So $f\mapsto\mathcal E_f$ is three times continuously differentiable from a neighbourhood of $0$ in $C^{k+10}(S^{d-1})$, hence also in $C^{k+12}(S^{d-1})$, to $C^k$.

**Issue 4 (to be written out). A6, proof of Theorem 31.** The phrases "$s$ is small", "for small $s$" need a choice of $c$. Insert at the beginning of the proof:
> Note that $A\ge1$, because $\|f\|_{C^{12}}\ge\sup|f|$. We choose $c=c(A,d)\le1$ so small that $s\le c$ implies $As\le\epsilon$ ($\epsilon$ from Lemma 18 of [A4] for $k=0$) and $CA^2s\le\frac12$, and that $CA^4c\le\frac1{32}$. Since $e^{-C_dL}\le1$, the hypothesis $s\le ce^{-C_dL}$ gives all conditions "for small $s$" below and also $CA^4s\le\frac1{32}e^{-C_dL}$.

**Issue 5 (cosmetic). A3.** The letter $\gamma$ is used for the constants of Lemma 13 and for the rotations $\gamma_n,\gamma_i$. In Lemma 13 and its proof write $\mu_k,\mu$ for $\gamma_k,\gamma$.

**Issue 6 (cosmetic). A4, Section 3.** After "with arc length on $S_E$" add: "For $u\in S_E$ the hyperplane $u^\perp$ contains $E^\perp$, hence the centroid of $K$, which is fixed by $\gamma$."

The proposed texts for the sheet (A3 Section 6, A4 Section 6, A6 Section 4) are correct; in A4 Section 6 (b) use $c_2-c_1\le(1-\cos\frac\pi N)c_2$ (issue 1).

## 6. What was not checked
The lemmas of [A2] themselves (audited before; I only checked that they are applied within their hypotheses), and the known case $c_1=c_2$ (used in Theorem 16). Numerical checks (small, one core)
are in `n110_A346_audit_code/`: `check31b.py` (identity (3.1) on random $C_N$-symmetric polytopes in $\mathbb R^3$, $N=2,\dots,7$: agreement to 6 digits for $N\ge3$; $\int A_K\ge\cos\frac\pi N\int P_K$ holds),
`check_second_order.py` (Lemma 18 for an odd cubic; Lemma 17 for random $\varphi\in H_l$, $d=3$).

## 7. Does this answer the question of the sheet?
No. Bonnesen's question ($M_K\equiv c_1<c_2\equiv P_K$ for a non-ball, $d\ge3$) stays open. New are: local rigidity for every radius of analyticity $\rho>0$, but only for bodies with a
rotational symmetry of order $\ge n_0(\rho,d)$ (Theorems 9, 10, Corollary 11); for every convex body with a rotational symmetry of order $N$, $c_1\ge\cos\frac\pi N\,c_2$ (Theorem 15, sharpened), and for large $N$
no counterexample in a class of real-analytic bodies of bounded size, also far from the ball (Theorem 16); bodies with $P_K\equiv c_2$ whose $M_K$ is constant in all directions up to an arbitrarily small fraction of
$c_2-c_1$ (Theorem 14), so no proof can rest on an inequality of the type osc $M_K\ge\kappa(c_2-\min M_K)$, not even in $C^\alpha$, $\alpha<\frac{d-2}2$; and the lower bounds of Theorems 29-31 for the
approximation of solutions by polynomials of every degree. Still open: Lemma V for smooth functions and for real-analytic functions with small $\rho$ and no symmetry; bodies with few symmetries.

## 8. Novelty and credit
A short search (30 December 2026) found no result on $N$-fold symmetry, on a quantitative gap $c_2-c_1$, or on stability for the pair $(M_K,P_K)$; the survey of Ryabogin, Yaskin and Zvavitch reports only
the case of equal constants, and Nazarov, Ryabogin and Zvavitch construct bodies with constant $M_K$ alone. Theorem 15 is a quantitative form of the mirror argument on the sheet (Part B (i)); its ingredients (Cauchy's formula, the
divergence theorem) are classical. Lemma 17 uses the standard random spherical harmonics; Lemma 18 and Theorem 29 rest on [A2]. The results are new as far as I can tell.
