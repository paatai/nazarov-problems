# Hostile audit of constructor A — bonnesen-constant-sections (N110)

Curated by Paata Ivanisvili

Object audited: `constructor_A.md` (first pass), its code `code_A/`, and the corresponding ledger entries A1–A11 of `NOTE.md`.
Scratch code and outputs: `code_hostile_A/` (single-threaded, `nice -n 10`; nothing was written to `code_A/`).

## Verdicts at a glance

| Item | Claim(s) | Verdict |
|---|---|---|
| 1 | Theorem 1 ($M_K\equiv P_K$ pointwise ⟹ ball, $d\ge3$, no regularity) | **VALID** (but novelty claim wrong, see S1) |
| 2 | Theorem 2, Cor. 2.1 (mirror hyperplane / bodies of revolution), Fact F1, Cor. 2.2 (point groups) | **VALID** |
| 3 | Prop. 2.3 (non-ball constant-brightness bodies of revolution); Prop. 2.4 spot-checked | **VALID** |
| 4 | §4: Lemmas 4.1–4.3, Prop. 4.4, Thm 4.5, Lemma 4.6, Cor. 4.7; numerics | **VALID WITH FIXES** (m1) |
| 5 | §5: (B1)–(B5), Theorem 5.1 | **VALID** |
| 6 | Theorem 6.1 (finite-dimensional local theorem) | **VALID** (m3 is a simplification) |
| 7 | §8.1 (families) | **VALID WITH FIXES** (m2) |
| 7 | Lemma 7.1 (tensor Funk identity), equation (E), mean formula §7(ii) | **VALID** |
| 7 | Theorem 7.2 | correctly labelled "[conditional; proofs below are sketches]"; not audited further |
| 8 | Novelty | T1: **KNOWN in substance** (overclaimed). T2/Cor. 2.1–2.2: NEW AS FAR AS WE CAN TELL, folklore-level. Defect formula, T6, Thm 5.1, Thm 6.1, §8.1: NEW AS FAR AS WE CAN TELL |

## Issues, ranked

**Fatal.** None found.

**Serious.**
- **S1 (novelty of Theorem 1 is wrong).** `constructor_A.md` §0 row T1 and §9, and `NOTE.md` F2 (lines 49–50) and ledger A1 (lines 97–98),
  call the pointwise statement "NEW AS FAR AS WE CAN TELL". It is known in substance. It reduces to the known equal-constant case in two
  lines through the classical inclusion of the cross-section body in the projection body:
  - Let $CK$ be the cross-section body ($\rho_{CK}=M_K$) and $\Pi K$ the projection body ($h_{\Pi K}=P_K$). Then $CK\subseteq\Pi K$: if $S$ is a
    maximal section orthogonal to $u$, then $P_K(v)\ge\mathrm{vol}_{d-1}(S|v^\perp)=|\langle u,v\rangle|M_K(u)\ge\langle M_K(u)u,v\rangle$ for all $v$.
    This is due to Petty (Ph.D. thesis, 1952, p. 60) and H. Martini (Arch. Math. 52 (1989) 402–406); see Gardner, *Geometric Tomography*,
    §8.3 (Thm 8.3.3 in the numbering cited by Makai–Martini, Canad. Math. Bull. 39 (1996) 448–459).
  - Hence, always, $M_K=\rho_{CK}\le\rho_{\Pi K}\le h_{\Pi K}=P_K$. If $M_K\equiv P_K$, then $\rho_{\Pi K}\equiv h_{\Pi K}$, so $\Pi K$ is a centred ball:
    a.e. $\nabla h_{\Pi K}(u)=h_{\Pi K}(u)u$, which is the same Lipschitz argument as Step 6. So $P_K\equiv c$, hence $M_K\equiv c$. This is the
    case $c_1=c_2$, settled by Nazarov's argument (RYZ12, Question 10).
  - Second route: the same chain gives $\rho_{CK}=\rho_{\Pi K}$, i.e. $CK=\Pi K$. For $n\ge3$ Martini characterizes the directions with
    $\rho_{CK}(u)=\rho_{\Pi K}(u)$ and concludes that $CK=\Pi K$ iff $K$ is an ellipsoid (Arch. Math. 52 (1989), as reported in
    Gardner–Giannopoulos, Indiana Univ. Math. J. 48 (1999), §2; we did not see Martini's paper itself). An ellipsoid whose projection body
    is a ball is a ball.
  - **Required change:** relabel T1/A1 as "KNOWN (pointwise ⟺ constant case via $CK\subseteq\Pi K$; also a corollary of Martini's
    $CK=\Pi K$ theorem)", and add these citations. The written proof is correct and self-contained. It has expository value as a
    regularity-free written proof of the $c_1=c_2$ case, which RYZ12 only attributes to a communication from Nazarov. The constructor's
    §9 source list cites Gardner Ch. 8 notes but missed the cross-section-body literature (§8.3; Makai–Martini; Gardner–Giannopoulos).

**Minor** (each fix fully specified).
- **m1 (§4, $C^3$ remainders).** The §4 header says the general-$C^3$ remainder estimates are "routine but not needed for any [proved] claim
  except as stated". But Prop. 4.4, Thm 4.5, Cor. 4.7 and §8.1 are tagged [proved] in the $C^3$ setting. Lemmas 4.2–4.3 also use two
  bounds that are asserted, not proved: $\|\rho-h\|_{C^1}\lesssim\varepsilon^2$ (Lemma 4.2, and $a_1=Qf+O(\varepsilon^2)$) and
  $\|\rho-1\|_{C^2}\lesssim\varepsilon$ (Lemma 4.3, $\partial_t^2A=-2\pi+O(\varepsilon)$). Fix: insert the following argument.
  - For $f\in C^3$, $X=\nabla H$ ($H$ the 1-homogeneous extension of $h$), $X(v)=h(v)v+\nabla f(v)$, is $C^2$ with $\|X-\mathrm{id}\|_{C^2}\lesssim\varepsilon$.
  - So $\omega=X/|X|$ is a $C^2$ self-map of $S^2$ with $\|\omega-\mathrm{id}\|_{C^2}\lesssim\varepsilon$. For small $\varepsilon$ it is a $C^2$ diffeomorphism with
    $\|\omega^{-1}-\mathrm{id}\|_{C^2}\lesssim\varepsilon$.
  - Then $\rho=|X|\circ\omega^{-1}$. Since $|X|=\sqrt{h^2+|\nabla f|^2}=h+O(\varepsilon^2)$ in $C^2$ and
    $\|f\circ\omega^{-1}-f\|_{C^1}\lesssim\|f\|_{C^2}\|\omega^{-1}-\mathrm{id}\|_{C^1}\lesssim\varepsilon^2$, this gives
    $\|\rho-1\|_{C^2}\lesssim\varepsilon$ and $\|\rho-h\|_{C^1}\lesssim\varepsilon^2$.
  - All remaining expansions in Lemmas 4.2–4.3 are then Taylor expansions with these explicit bounds, uniform in $u$. Replace the header
    sentence by this paragraph.
  - Nit: in the proof of Lemma 4.3, "direction $\theta+\frac tsu+O(t^2)$" should read $O(t^2/s^2)$ (harmless, $s\approx1$).
- **m2 (§8.1).**
  - (a) The sentence "With Lemma V the polynomial hypothesis can be dropped" needs Lemma V for $C^3$ functions, as Thm 7.2(a) assumes:
    for a family that is smooth into $C^3$, the coefficient $\varphi_j$ is only $C^3$, while Lemma V is stated for $C^\infty$. Alternatively,
    require the family to be smooth into $C^\infty(S^2)$.
  - (b) The order-$\varepsilon^{2j}$ step needs only $f_\varepsilon=\varepsilon^j\varphi_j+O(\varepsilon^{j+1})$ in $C^3$ and Prop. 4.4 (remainder $O(\varepsilon^{3j})$,
    $3j\ge2j+1$). The added claim $\|f_{\varepsilon,e}\|=O(\varepsilon^{2j})$ is unnecessary. It is true at the level of Taylor coefficients, from
    the $P$-equation at orders $<2j$, but should be dropped or justified.
  - (c) State the result as the non-existence statement it is: no smooth family of non-ball solutions through the ball has a spherical
    polynomial as its first non-zero normalized Taylor coefficient.
  - (d) The tag "[proved, modulo the routine $C^3$ remainder bound]" becomes [proved] once m1 is inserted.
- **m3 (Thm 6.1 step (4); Thm 7.2 (T3)).** In fact $B(f_o,f_e)\equiv0$ identically. On $C_u$, $\partial_uf_o$ is even and $\partial_uf_e$ is odd
  under $\theta\mapsto-\theta$, so both terms of $B$ vanish. Hence $V_f=V_{f_o}+V_{f_e}$ exactly, and the bound on the cross term is
  superfluous. Harmless; simplifies (4).
- **m4 (`NOTE.md` §5, lines 89–91).** "$L^2$-coercive estimate … false heuristically and numerically" overstates the evidence. The evidence
  is a local-minimizer search on truncations up to degree 15 plus a heuristic. Rephrase as "numerically and heuristically expected to fail".
- **m5 (presentation of Theorem 2).** Theorem 2 is the standard observation "mirror ⟹ section through the mirror = projection" combined
  with the known $c_1=c_2$ case. Call it a corollary/observation and say so in the novelty column. The constructor's §9 already writes
  "elementary; possibly known to experts".

## 1. Theorem 1 — VALID

- **Step 1 (full shadows).** Correct. $S|u^\perp\subseteq K|u^\perp$ are compact with equal $(d-1)$-volume. A point $y$ of the convex body
  $K|u^\perp$ outside the closed set $S|u^\perp$ has a neighbourhood meeting $K|u^\perp$ in positive measure and missing $S|u^\perp$.
- **Step 2.** Correct for **every** $t\in T(u)$: $h_S(v)=h_{S|u^\perp}(v)=h_{K|u^\perp}(v)=h_K(v)$ for $v\perp u$, and compactness gives a point of
  $S\cap F(v)$. Non-singleton $T(u)$ causes no problem. Step 4 fixes regular $v,w$ first, then $u\perp v,w$, and uses any $t\in T(u)\ne\emptyset$
  (existence of the maximum is shown correctly in §1).
- **Step 3.** Correct. $F(v)$ is a singleton iff $h_K$ is differentiable at $v$ (Schneider, Cor. 1.7.3, 2nd ed.), and then
  $F(v)=\{\nabla h_K(v)\}$. Convex functions are differentiable a.e. The non-differentiability set of a 1-homogeneous function is a cone, so
  its trace on $S^{d-1}$ is $\sigma$-null (polar coordinates).
- **Step 4.** Correct. $\langle x(v)-x(w),u\rangle=0$ for all unit $u\in\{v,w\}^\perp$ gives $x(v)-x(w)\in\{v,w\}^{\perp\perp}=\mathrm{span}\{v,w\}$.
- **Step 5 (algebra).** Re-derived: subtracting gives $(\lambda_2-\lambda_1)v+\mu_2v_2-\mu_1v_1=\alpha v_1+\beta v_2$, so $\lambda_1=\lambda_2$,
  $\mu_1=-\alpha$, $\mu_2=\beta$, and $x(v)=x(v_1)-\alpha v_1+\lambda_1v=a+\lambda_1v$. $G'$ has full measure because a great circle is null on
  $S^{d-1}$ for $d\ge3$. Independent $v_1,v_2\in G$ exist because $G$ has full measure.
- **Step 6.** Correct. $h'=h_K-\langle a,\cdot\rangle$ is Lipschitz on $S^{d-1}$, and its tangential gradient vanishes on $G'$. A Lipschitz function
  on a connected manifold with a.e.-zero gradient is constant (its weak gradient is the a.e. gradient). So $h'\equiv r$, with $r>0$ because
  $K$ has interior points.
- Remark (i) ($d=2$, constant width) is correct.

## 2. Theorem 2, Corollaries 2.1–2.2, Fact F1 — VALID

- **Mirror argument.** Correct. For $x\in K$, the midpoint of $x$ and $\sigma x$ is $x|u_0^\perp$ and lies in $K$. So $K|u_0^\perp=K\cap u_0^\perp$ and
  $P_K(u_0)=A_K(u_0,0)\le M_K(u_0)\le P_K(u_0)$; the last inequality always holds, since sections project injectively. Then $c_1=c_2$ and
  Theorem 1 applies.
- **Bodies of revolution have mirrors ($d\ge3$).** Correct. $SO(d-1)$ acts transitively on the spheres of $\mathbb R^{d-1}$ ($d-1\ge2$). So each
  slice orthogonal to the axis is a union of spheres centred on the axis, hence $O(d-1)$-invariant, and every hyperplane through the axis is
  a mirror.
- **F1 (central symmetry + constant $M_K$ ⟹ ball), exact hypotheses.** Correct with hypotheses: $K$ a convex body (no regularity), centrally
  symmetric about $c$, and $M_K$ constant.
  - Put $c=0$. Then $0\in\mathrm{int}\,K$ and $\rho_K$ is even, continuous and positive.
  - $A_K(u,\cdot)$ is even, and $A^{1/(d-1)}$ is concave on $[-h_K(u),h_K(u)]$ (Brunn). An even concave function attains its maximum at 0, so
    $M_K(u)=A_K(u,0)=\frac1{d-1}R[\rho_K^{d-1}](u)$.
  - Funk's theorem (injectivity of $R$ on even continuous functions, $d\ge3$) gives $\rho_K\equiv$ const. The statement is true in $d=2$ as
    well.
- **Cor. 2.2.** Correct.
  - The symmetry group fixes the centroid, so it is a closed subgroup of $O(3)$.
  - **Infinite case:** its identity component is $SO(2)$ about an axis or $SO(3)$. In both cases $K$ is a body of revolution, which has
    mirrors.
  - **Finite case:** finite subgroups of $O(3)$ are (i) chiral, (ii) $G^+\times\{\pm I\}$ (these contain $-I$), or (iii)
    $G^+\cup(-1)(H\setminus G^+)$ for index-2 pairs $(H,G^+)$ in $SO(3)$:
    - $(C_{2n},C_n)$ gives $C_{nh}$ ($n$ odd, mirror $\sigma_h$) or $S_{2n}$ ($n$ even);
    - $(D_n,C_n)$ gives $C_{nv}$ (mirrors);
    - $(D_{2n},D_n)$ gives $D_{nh}$ or $D_{nd}$ (mirrors);
    - $(O,T)$ gives $T_d$ (mirrors).
  - So the only finite groups with neither mirror nor inversion are the chiral groups and the $S_{4m}$, as claimed.
  - Brute-force check (`code_hostile_A/misc_checks.out`): $S_{2n}=\langle\mathrm{rot}(\pi/n)\sigma_h\rangle$ contains $-I$ exactly for odd $n$ and
    never contains a mirror ($n\le8$).

## 3. Proposition 2.3 — VALID

- $\mu=(1+g)\sigma$ is positive ($\sup|\gamma|<1$) and not concentrated on a great subsphere.
- Centroid condition: only the $e_1$-component of $\int v\,g\,d\sigma$ survives, by symmetry. It equals
  $\omega_{d-2}\int_{-1}^1s\gamma(s)(1-s^2)^{(d-3)/2}ds$, which is $0$ by hypothesis.
- Minkowski existence and uniqueness (Schneider, Thms 8.2.2 and 8.1.1) apply.
- Cauchy's formula gives $P_K=\frac12\int|\langle u,v\rangle|d\mu=\kappa_{d-1}$, since $g$ is odd and the kernel even.
- $K$ is not a ball, because $S_K\ne r^{d-1}\sigma$.
- Rotation invariance follows from uniqueness up to translation plus equivariance of the Steiner point under rigid motions.
- Example $\eta P_3$, $d=3$: $|P_3|\le1$ and $P_3\perp P_1$. Correct.
- Prop. 2.4 (profile formulas): the closed form of $k(p,\alpha)$ and the checks at $\alpha=0,\pi/2$ were verified; standard.

## 4. Section 4 — VALID WITH FIXES (m1)

- **Lemma 4.1.** Exact. $h|_{C_u}$ is the support function of $K|u^\perp$, the planar area is $\frac12\int(p^2-p'^2)$, and $\partial_\tau h=\partial_\tau f$.
- **Lemma 4.2.** Correct, given $\|\rho-h\|_{C^1}\lesssim\varepsilon^2$ (m1). Expansion: $|X|=h+|\nabla f|^2/2h+O(\varepsilon^4)$ and
  $\omega(v)-v=\nabla f/h+O(\varepsilon^2)$, so $\rho=h-\frac12|\nabla f|^2+O(\varepsilon^3)$.
- **Lemma 4.3.** Correct, given $\|\rho-1\|_{C^2}\lesssim\varepsilon$ (m1).
  - Derivative: $\partial_tA_K(u,0)=\int R_0\,\partial_tR_t|_0=\int\partial_u\rho$.
  - Uniqueness of the maximizer: the section at height $t$ lies in a disc of radius $\sqrt{(1+\varepsilon)^2-t^2}$, and
    $A_K(u,0)\ge\pi(1-\varepsilon)^2$. Comparing, $A_K(u,t)<A_K(u,0)$ for $|t|\ge\frac12$ once $\varepsilon<1/16$. On $|t|<\frac12$, the concavity
    $\partial_t^2A\le-2\pi+O(\varepsilon)$ gives a unique critical point.
  - $t^*=a_1/2\pi+O(\varepsilon^2)$ and $M_K-A_K(u,0)=a_1^2/4\pi+O(\varepsilon^3)$, uniformly in $u$.
- **Prop. 4.4.** Algebra correct: on $C_u$, $|\nabla f|^2=(\partial_\tau f)^2+(\partial_uf)^2$.
- **Thm 4.5.** Correct.
  - $R$ has multipliers $2\pi P_k(0)$, which are nonzero on even $k$ with $|P_k(0)|\asymp k^{-1/2}$. So $R$ is bijective on $C^\infty_{\rm even}$.
  - The $\varphi$-part of (ii) is even in $u$ (it depends only on $C_u=C_{-u}$).
  - $V_\varphi=V_{\varphi_{\rm odd}}$ when $\varphi_{\rm even}$ is constant.
- **Lemma 4.6.** Correct. $V_\varphi(u)=0$ iff $\partial_u\varphi$ is constant on $C_u$, and $\langle x(\theta),u\rangle=\partial_u\varphi(\theta)$ on $C_u$. The algebra of
  Step 5 extends by continuity of $x$ (since $\varphi\in C^1$) to all $v$. The tangential part then gives $\nabla(\varphi-\langle a,\cdot\rangle)=0$.
- **Cor. 4.7.** Correct.
- **Numerics.**
  - Reran `code_A/defect_check.py`, `multipliers.py`, `topdegree_check.py`, `vformula_check.py` (outputs `code_hostile_A/rerun_*.out`).
    The outputs are identical to the constructor's. Examples: for $u_0$, diff/ε = 0.5523, 0.5738, 0.5855, 0.5916; $t^*/\varepsilon=0.61571$ vs
    $Qf/2\pi=0.61713$; $\beta_3=9\pi/4$.
  - **Independent implementation** `code_hostile_A/indep_defect.py`. It uses a different method: boundary points as $\nabla H(e+\lambda u)$ with
    Newton in $\lambda$ for $\langle\nabla H,u\rangle=t$, spectral line integrals for the area, bounded Brent in $t$, and $P_K$ from
    $\frac12\int(p^2-p'^2)$ with FFT derivatives.
  - Sanity check (translated ball): $|M-\pi|,|P-\pi|\le1.4\times10^{-15}$.
  - Three test functions, including $f=\langle v,a\rangle_+^{3.5}$, which is $C^3$ but not $C^4$: $(P-M)/\varepsilon^2-\frac12V_f=O(\varepsilon)$ with
    $\mathrm{diff}/\varepsilon^3$ converging. For example: 3.20, 3.49, 3.64, 3.72; and −0.688, −0.692, −0.694, −0.695 for the $C^3$ test.
    $t^*/\varepsilon\to Qf/2\pi$ in every case.
  - This supports Prop. 4.4 at the $C^3$ regularity at which it is stated.

## 5. Section 5 — VALID

- **(B1).** Correct.
- **(B2).** Correct.
  - $\partial_i\Phi\,\partial_jX$ has degree $k+l-2$. $R$ acts degree by degree. Multiplying by $u_iu_j$ raises the degree by at most 2.
  - $\int_{C_u}\partial_u\varphi=\sum_iu_iR[\partial_i\Phi]$ has degree $\le k$, so the product of the two means has degree $\le k+l$.
- **(B3).** Correct.
  - $H_{k+l}$ has multiplicity one in $H_k\otimes H_l$. The $SO(3)$ irreducibles are of real type, so real and complex equivariant bilinear
    maps both form a 1-dimensional space.
  - At $(w^k,w^l)$: for $\theta\in C_u$, $u\cdot\nabla w^k(\theta)=k\,w(\theta)^{k-1}w(u)$, and $\int_{C_u}w^m=2\pi P_m(0)w(u)^m$. This gives
    $B(w^k,w^l)=\beta_{k,l}w^{k+l}$, entirely in $H_{k+l}$.
  - Independent check (`code_hostile_A/indep_topdegree.out`, random non-zonal-axis harmonics, addition-theorem projections): the ratios
    equal $\beta_{k,l}$ to 10 digits for $(3,3),(3,5),(5,5),(5,7),(2,4)$, and the components above degree $k+l$ are $\lesssim5\times10^{-15}$.
- **(B4).** Correct. $x_1^2+x_2^2+x_3^2$ is a non-degenerate quadratic form in 3 variables, hence irreducible, hence prime in
  $\mathbb C[x]$. Harmonic polynomials are orthogonal to $|x|^2\mathcal P_{L-2}$ for the (Hermitian) Fischer product.
- **(B5).** Correct. $P_{4j}(0)=\binom{4j}{2j}16^{-j}$, $P_{2j}(0)^2=\binom{2j}{j}^216^{-j}$, and Vandermonde gives $\binom{4j}{2j}>\binom{2j}{j}^2$ for $j\ge1$.
  Asymptotically $\beta_L\sim2\sqrt\pi L^{3/2}$.
- **Theorem 5.1.** Correct. Pairs $(k,l)\ne(L,L)$ reach degree $<2L$, and $B(\varphi_1,\cdot)=0$. Independent check: for
  $\varphi=\varphi_1+\varphi_3+\varphi_5+\varphi_7$, $\mathrm{proj}_{14}V=\beta_7\mathrm{proj}_{14}(\varphi_7^2)$ to $2.8\times10^{-14}$. For $(2,3)$ and $(1,5)$,
  $B$ vanishes identically, as parity and (B1) predict.

## 6. Theorem 6.1 — VALID

- **(1) Normalization.** Correct.
- **(2) Smoothness and uniform cubic remainder.** Correct.
  - For $\|f\|<\delta_0$ the boundary point on the ray from $tu$ in direction $\theta$ solves a transversal equation, so the implicit function
    theorem gives smoothness of $A_{K_f}(u,t)$ in $(f,u,t)$.
  - $\partial_t^2A\le-\pi$, so $t^*(f,u)$ is smooth by the implicit function theorem.
  - $M_{K_f}(u)=A(u,t^*)$ is smooth. The cubic Taylor remainder is uniform on the compact set $\{\|f\|\le\delta_0/2\}\times S^2$ of the
    finite-dimensional space.
- **(3) Even part.** Correct. $R$ is invertible on the even degrees $2..L$, and the quadratic terms are bounded by $C\|f\|^2$.
- **(4) Odd part.** Correct. In fact $B(f_o,f_e)\equiv0$ (m3).
- **(5) $\kappa_L>0$.** Correct. $\mathrm{osc}\,V_g$ is continuous on the unit sphere of $\mathcal O_L$ and positive by Thm 5.1. Numerically
  $\kappa_3\approx2.83$ (mean of $V_g$ is $1.875$ for $\|g\|=1$; `indep_topdegree.out`).
- **(6) Closing inequality.** Correct.
- The non-uniformity of $\varepsilon_L$ in $L$ is stated honestly. The statement is for $d=3$ only.

## 7. Section 8.1, Lemma 7.1, equation (E)

- **§8.1: VALID WITH FIXES (m2).**
- **Lemma 7.1: VALID.**
  - The distributional identity $\nabla^2|\ell|=2\delta(\ell)\nabla\ell\otimes\nabla\ell-|\ell|g$ was re-derived: $\nabla\ell=u-\ell\theta$, $\nabla^2\ell=-\ell g$, and
    $|\nabla\ell|=1$ on $C_u$.
  - So are the double integration by parts and $\operatorname{div}\operatorname{div}(\nabla\varphi\otimes\nabla\varphi)$, and the $Q$-formula.
  - The constructor checked only odd $\varphi$. I checked mixed parity: components in $H_1,\dots,H_5$, 5 random $u$, relative error
    $2.4\times10^{-14}$ (`misc_checks.out`).
- **(E): VALID.**
  - For odd $\varphi$, $G_\varphi=(\Delta\varphi)^2+\langle\nabla\varphi,\nabla\Delta\varphi\rangle+\frac12(\Delta+2)|\nabla\varphi|^2$ and $(Q\varphi)^2$ are both even.
  - $C$ has non-zero multipliers on even degrees with polynomial decay, so $C^{-1}$ maps $C^\infty_{\rm even}$ to itself. $C1=\pi$ gives the
    constant $c/\pi$.
- **Mean formula §7(ii): VALID.** Independently, $\int V$ matches the formula to $1.4\times10^{-15}$.
- **Theorem 7.2.** Labelled "[conditional; proofs below are sketches …]". Not audited beyond this, as instructed.

## 8. Novelty

**Searches.**
- Local sources: NRZ13 (`data/src/P073`), ANRY23 (`data/pdf/P137.txt`, all of §6–§7, and a grep for projection/brightness/maximal),
  `catalog/papers/P073.md`, `catalog/openness/D_convex.md`.
- Literature: NRZ14 (JAMS 27 (2014), arXiv:1201.0393, abstract and citing works); RYZ12 (Question 10); Gardner, *Geometric Tomography*,
  Update v3.0 (Sept. 2026, Problem 8.9: "Parts (ii) and (iii) appear to be open"; no special cases recorded); Makai–Martini
  (Canad. Math. Bull. 39 (1996)); Gardner–Giannopoulos (Indiana Univ. Math. J. 48 (1999)).
- OpenAlex citing works of NRZ13 (8), ANRY23 (2), NRZ14 (13), RYZ12 (5); arXiv:2407.12310, arXiv:2605.00299, arXiv:2608.29505; general web
  searches on maximal sections, constant brightness and cross-section bodies.

**Findings.**

| Result | Assessment |
|---|---|
| T1 (pointwise) | **KNOWN in substance** (S1): pointwise ⟺ constant case via $CK\subseteq\Pi K$ (Petty 1952; Martini 1989); also a corollary of Martini's "$CK=\Pi K$ iff ellipsoid" ($n\ge3$). The proof in §2 is a correct, elementary, self-contained alternative |
| Theorem 2 / Cor. 2.1 | NEW AS FAR AS WE CAN TELL as an application to (Q): not stated in NRZ13, NRZ14, ANRY23, RYZ12 or Gardner's 2026 update, which lists Bonnesen's problem as open with no special cases. The ingredient (mirror ⟹ the section through the mirror equals the projection) is standard and is an instance of the equality case $\rho_{CK}(u)=\rho_{\Pi K}(u)$ studied by Martini. Depth: a two-line corollary of the known $c_1=c_2$ case; plausibly folklore |
| Cor. 2.2 (symmetry of a counterexample) | NEW AS FAR AS WE CAN TELL; immediate from Thm 2, F1 and the point-group classification |
| P3, P4 | KNOWN (as the constructor says) |
| P5: exact $P_K$ formula | KNOWN (area of a planar body from its support function; equivalent to Cauchy's formula) |
| P5: $P_K-M_K=\frac12V_f+O(\varepsilon^3)$ | NEW AS FAR AS WE CAN TELL (second-order expansions of $M_K$ near the ball are standard technique, as in the NRZ14 perturbation scheme; the defect identity and $V_f$ were not found) |
| T6 / Lemma 4.6 | NEW AS FAR AS WE CAN TELL; Lemma 4.6 is an infinitesimal analogue of Blaschke's planar-shadow-boundary characterization |
| Thm 5.1, Thm 6.1, §8.1 | NEW AS FAR AS WE CAN TELL. ANRY23 §7 states (Q) is open even near the ball, and no citing work addresses (Q). Thm 6.1 appears to be the first rigidity result for (Q) near the ball, but only for bodies with finitely many harmonics and $\varepsilon_L$ depending on $L$ |
| Lemma 7.1 | NEW AS FAR AS WE CAN TELL in this application; a tensor version of $R=C(\Delta+2)$ is plausibly known in tensor tomography but was not found |

## 9. Files in `code_hostile_A/`

| File | Content |
|---|---|
| `rerun_defect_check.out`, `rerun_multipliers.out`, `rerun_topdegree.out`, `rerun_vformula.out` | reruns of the constructor's scripts; identical to `code_A` outputs |
| `indep_defect.py` / `.out` | independent geometric computation of $M_K$, $P_K$, $t^*$; Prop. 4.4 for three test functions, including a $C^3$-only one |
| `indep_topdegree.py` / `.out` | independent checks of (B2)–(B5), Thm 5.1, the mean formula and $\kappa_3$ |
| `misc_checks.py` / `.out` | Lemma 7.1 for mixed-parity $\varphi$; brute-force inversion and mirror content of $S_{2n}$ |
