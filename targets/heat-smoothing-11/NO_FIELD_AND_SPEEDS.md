Curated by Paata Ivanisvili

# No uniform vector field for diffusions; arbitrary speeds in Gauss space and on the cube

**Final version, 31 December 2026** (integrator). Base: the audited text, md5 bcede345826e46e463d9980fb46d922f. The fixes of the hostile audit (`audit_hostile_1.md`, Fixes 5 and 6) stand at the marks [Fix …], additions of the integrator at the marks [I]. Checks: `AUDIT.md`.
Additions from the blind reports are marked [B].

(Problem N213, letter R, 30 December 2026. All statements called Theorem are proved here. Nothing here proves the linear rate on the cube.)

## 0. Notation and results

p > 2, p' = p/(p−1), κ = 1−2/p ∈ (0,1). (P_t) = e^{−tN} is a symmetric Markov semigroup (a finite reversible chain, or a diffusion with reflecting ends), E its invariant expectation (the measure may be normalised or not; all quotients below are homogeneous). φ(x) = |x|^{p−2}x. A function with the levels λ_1 < … < λ_L is a sum f = Σf_i, Nf_i = λ_if_i.
**c(L)** = the largest c such that E φ(f)Nf ≥ c·λ_1·E|f|^p for all such semigroups and all real f with at most L levels λ_1 < λ_2 < … (λ_1 > 0). A field g on ℝ^L with (1'), (2') (common order of 22:40) and constants C_1, c gives c(L) ≥ c/C_1; so c(L) → 0 excludes fields with constants independent of L.

> **Theorem 1.** For every p > 2 there are c_p, C_p > 0 with
>   c_p·(L log(eL))^{−(1−2/p)} ≤ c(L) ≤ C_p·(log(eL))^{−2} for all L ≥ 1.
> [B] The logarithm on the left side can be left out: c(L) ≥ c_pL^{−(1−2/p)}, c_p = (p−1)cos(π/p)/(9p²); Section 3b.

> **Theorem 2 (curvature ≥ 1).** For every p > 2 there is C_p, and for every D ≥ 1 there is X = X(p,D), such that the following holds for all x_1 ≥ X. Let γ_1 be the measure e^{−x²/2}dx on [0,x_1], N = −∂²+x∂ with reflecting ends. There is a finite sum f of eigenfunctions of N with eigenvalues ≥ d := Dx_1² and E φ(f)Nf ≤ (C_p/D)·d·E|f|^p.

This measure is more log-concave than the Gaussian measure: curvature ≥ 1, logarithmic Sobolev inequality and hypercontractivity with the Gaussian constants. So reversibility, positivity, hypercontractivity and curvature ≥ 1 together do not give the linear rate with any constant.

> **Theorem 3 (Gauss space, arbitrary speeds).** Let γ be the standard Gaussian measure on ℝ^n, N_j = −∂_j²+x_j∂_j, a ∈ [0,∞)^n, N_a = Σa_jN_j, d > 0. If a·α ≥ d for every α in the Hermite support of the polynomial f, then ‖e^{−tN_a}f‖_p ≤ e^{−2dt/p}‖f‖_p for t ≥ 0. Equivalently, for EVERY polynomial f ≠ 0
>   ( E φ(f)N_jf / E|f|^p )_{j=1..n} ∈ (2/p)·( conv supp f̂ + [0,∞)^n ), supp f̂ ⊂ {0,1,2,…}^n.

> **Theorem 4 (the cube).** Let c > 0, p > 2. Equivalent are:
> (i) the linear rate ‖P_tf‖_p ≤ e^{−cdt}‖f‖_p for all n, d and all f ∈ T_d({−1,1}^n);
> (ii) for all n, a ∈ [0,∞)^n and f: Σ_ia_iE φ(f)E_if ≥ c·min{a(S) : f̂(S) ≠ 0}·E|f|^p, a(S) = Σ_{i∈S}a_i (E_if = ½(f(x)−f(x^i)));
> (iii) for all n and f ≠ 0 there is a probability measure b on supp f̂ with c·b{S : i ∈ S} ≤ E φ(f)E_if/E|f|^p for i = 1,…,n.

In (iii) there is no d. For p = 2, b(S) = |f̂(S)|²/‖f‖²_2. For p > 2 the signed measure f̂(S)·(φ(f))^(S)/E|f|^p has total mass 1 and exactly the marginals on the right side; the question is whether it can be replaced by a positive measure on the same set S with marginals 1/c times larger.

> **Theorem 5 (transfer; stable semigroups on the torus).** (a) Let N_M be the generator of a symmetric Markov semigroup on a probability space M and x: M → {−1,1}, E x = 0, with spectrum in [1,∞), ρ(t) = E x·e^{−tN_M}x. Suppose that ‖e^{−tΣ_iN^{(i)}}F‖_p ≤ e^{−cdt}‖F‖_p for all n, d and all F ∈ L^p(M^n) with spectrum in [d,∞). Then ‖P_{log(1/ρ(t))}f‖_p ≤ e^{−cdt}‖f‖_p on the cube, f ∈ T_d. If 𝓔 = E xN_Mx < ∞, the cube has the linear rate with the constant c/𝓔.
> (b) For 0 < α ≤ 2 let (H_α) be: there is c = c(p,α) > 0 such that ‖e^{−tΣ|∂_j|^α}F‖_p ≤ e^{−cdt}‖F‖_p for all n, all real d > 0 and all F on 𝕋^n with Σ_j|m_j|^α ≥ d on supp F̂. Then: (H_α) for one α < 1 implies the linear rate on the cube; (H_1) implies ‖P_tf‖_p ≤ exp(−c'dt/log(e/t))‖f‖_p, 0 < t ≤ 1, on the cube; (H_α), 1 < α ≤ 2, implies exp(−c'dt^α). (H_2) is true.

> **Theorem 6 (Gauss space: the energy at time 0 controls the whole decay).** Let p ≥ 2, f ≠ 0 a polynomial on ℝ^n with complex coefficients, I_p(f) = Re E|f|^{p−2}f̄Nf/E|f|^p. Then
>   ‖P_tf‖_p ≥ exp(−p·t·I_p(f))·‖f‖_p for all t ≥ 0.
> The same holds for N_a = Σa_jN_j, a ∈ [0,∞)^n, with I_p(f) = Σa_jRe E|f|^{p−2}f̄N_jf/E|f|^p.

[B] More exactly ‖P_tf‖_p ≥ (2e^{2t}−1)^{−pI_p(f)/4}‖f‖_p; since 2e^{2t}−1 ≤ e^{4t}, this contains Theorem 6 (`blind_reconstruction_speeds_2.md`, (2.4)). No spectral condition is needed. For t → ∞ and f with levels ≥ d it contains I_p(f) ≥ d/p. For general reversible chains no such inequality holds, with any constant in place of p (Theorem 1; t → ∞).

> **(S_C) for the cube [open]:** ‖P_tf‖_p ≥ exp(−C·t·I_p(f))‖f‖_p for all n, all f: {−1,1}^n → ℝ and all t ≥ 0. **(S_C) implies the linear rate with c = 1/C** (let t → ∞ for f ∈ T_d). It has no tail space and no d. [Fix 5: C ≥ p/2 is necessary, see the end of Section 8.] For f > 0 it is true on every finite reversible chain with C = p²/(4(p−1)) (8.2).

> **Theorem 7 (the tail spaces can be removed).** Let p > 2, x_1 = ½log(p−1). If the linear rate holds on all cubes with the constant c, then ‖P_tf‖_p ≥ exp(−((t+x_1)/c)·I_p(f))·‖f‖_p for all n, all real f ≠ 0 and all t ≥ 0. Consequently the following are equivalent:
> (i) the linear rate on the cube with some c > 0;
> (ii) there is C with ‖P_1f‖_p ≥ e^{−C·I_p(f)}‖f‖_p for all n and all real f ≠ 0 on {−1,1}^n;
> (iii) there is C with ‖Π_{≤C(I+1)}f‖_2 ≥ e^{−C(I+1)}‖f‖_2, I = I_p(f), for all n and all real f ≠ 0 (Π_{≤k} = projection to the degrees ≤ k).

*Priority.* The example behind Theorems 1 and 2 (exponential growth of the measure in front of a reflecting wall) was found independently by M (first), Q, R, P, Z, T. Proofs for chains without the dependence on L: Q/COUNTEREXAMPLE_GENERAL.md, P/P4_duality_and_trees.md. Line A has c(L) ≥ c_p/L (A/FINITE_LEVELS.md). The bounds of Theorem 1, the proof of Theorem 2 and Theorems 3 to 5 are new here (P has a statement close to 5(a) for coordinates ψ(g), g Gaussian).

*Answer to question (b) of the order.* The proof in Gauss space is a second variation of a norm on entire functions; it uses values at complex points. It works for all speeds (Theorem 3), but it gives no field g: a field would give the same inequality for all diffusions, against Theorem 1. So the form of the Gaussian proof cannot be the guess for a field.

## 1. The example with constant drift
Let ℛ ≥ 6, J = [0,ℛ], X_q = L^q(J,e^{2r}dr), Nf = −f''−2f' = −e^{−2r}(e^{2r}f')', f'(0) = f'(ℛ) = 0. With f = e^{−r}F: Nf = e^{−r}(−F''+F), and f' = 0 means F' = F. Put ξ_k = πk/ℛ,
  ψ_k(r) = cos ξ_kr+ξ_k^{−1}sin ξ_kr, e_k = e^{−r}ψ_k (k ≥ 1), e_0 = 1.
Since ψ_k(0) = ψ_k'(0) = 1 and ψ_k'−ψ_k = −(ξ_k+ξ_k^{−1})sin ξ_kr vanishes at ℛ, these are the eigenfunctions, with the eigenvalues 0 and 1+ξ_k². They are complete, and eigenfunction expansions of smooth functions that satisfy the boundary conditions converge uniformly; so their span is dense in X_p. For j, k ≥ 1
  (1.1) ∫_0^ℛψ_jψ_kdr = δ_{jk}(ℛ/2)(1+ξ_k^{−2}), and |ψ_k(r)|² ≤ 1+ξ_k^{−2} for all r ∈ ℝ:
for j ≠ k because e_j, e_k are eigenfunctions of a symmetric operator, for j = k because ∫_0^ℛcos ξ_kr sin ξ_kr dr = 0.

**Lemma 1.1.** Let Ξ ≥ 10 and ℛ = e^{60Ξ/κ}. If η ∈ X_{p'}, ‖η‖_{X_{p'}} ≤ 1 and ∫_Jηe_ke^{2r}dr = 0 for all k with ξ_k ≥ Ξ, then |η| ≤ e^{−Ξ} on [0,1].

*Proof.* Let k_0 = min{k : ξ_k ≥ Ξ}. By density η = c_0+Σ_{1≤k<k_0}c_ke_k. Put B = e^rη = c_0e^r+B_1, B_1 = Σ_{1≤k<k_0}c_kψ_k. Then ∫_0^ℛ|B|^{p'}e^{(2−p')r}dr ≤ 1.
*The constant term.* |c_0| = |∫ηe^{2r}|/∫e^{2r} ≤ (∫_Je^{2r}dr)^{−1/p'} ≤ 4e^{−2ℛ/p'}. So ∫|c_0e^r|^{p'}e^{(2−p')r}dr ≤ 1 and
  (1.2) ∫_0^ℛ|B_1|^{p'}e^{(2−p')r}dr ≤ 4.
*Size of B_1 on ℝ.* Let β² = ∫_0^ℛ|B_1|²dr. The bounds (1.1) and k_0−1 < ℛΞ/π give, by the Cauchy–Schwarz inequality, |B_1(r)|² ≤ (k_0−1)Σ|c_k|²(1+ξ_k^{−2}) = (k_0−1)(2/ℛ)β² ≤ Ξβ² for all r ∈ ℝ. By (1.2) β² ≤ sup|B_1|^{2−p'}·4 ≤ 4(Ξ^{1/2}β)^{2−p'}, so β ≤ 4Ξ^{1/2} and |B_1| ≤ 4Ξ =: M on ℝ.
*Half plane.* B_1 is entire and e^{iΞz}B_1(z) is bounded for Im z ≥ 0. Hence for y > 0, with P_y(u) = y/(π(u²+y²)),
  log|B_1(x+iy)| ≤ Ξy+∫_ℝP_y(x−t)log|B_1(t)|dt.
Let |x| ≤ 2, 0 < y ≤ 1. For t outside [3,ℛ] use log|B_1(t)| ≤ log M. For t ∈ [3,ℛ] we have t²/9 ≤ (t−x)²+y² ≤ 4t², so y/(4πt²) ≤ P_y(x−t) ≤ y/π, and the mass of P_y(x−·) on [3,ℛ] is w ∈ [y/(24π),1]. There log|B_1(t)| = (1/p')log(|B_1(t)|^{p'}e^{(2−p')t})−κt, because (2−p')/p' = κ. By Jensen's inequality and (1.2) the first term contributes at most (w/p')log((1/w)(y/π)·4) ≤ log 96 < 5; the second one at most −κ(y/4π)∫_3^ℛdt/t. Together
  log|B_1(x+iy)| ≤ log M+5+|y|(Ξ−(κ/4π)log(ℛ/3)), |x| ≤ 2, 0 < |y| ≤ 1
(for y < 0 consider conj B_1(conj z)). For 0 ≤ r ≤ 1 take the mean over the circle r+e^{iθ}; the mean of |sin θ| is 2/π:
  log|B_1(r)| ≤ log(4Ξ)+5+(2/π)Ξ−(κ/2π²)log(ℛ/3) ≤ −Ξ−1,
since (κ/2π²)(60Ξ/κ−log 3) ≥ 3Ξ and log(4Ξ)+6+1.64Ξ ≤ 2.7Ξ for Ξ ≥ 10. Finally |c_0e^r| ≤ 4e·e^{−ℛ} ≤ ½e^{−Ξ} on [0,1]. So |η| ≤ |B| ≤ e^{−Ξ}. ∎

## 2. Proof of Theorem 1, upper bound
All constants C, c depend only on p. Let φ_0(r) = (1−r²)³ for r ≤ 1, φ_0 = 0 for r ≥ 1; φ_0 ∈ C², φ_0'(0) = 0. Let t_0 ∈ (0,1] be so small that t_0‖Nφ_0‖_{X_p} ≤ ½‖φ_0‖_{X_p} (t_0 depends only on p). Let Ξ ≥ Ξ_p be large and ℛ = e^{60Ξ/κ}.
(1) By Lemma 1.1 and the Hahn–Banach theorem the distance in X_p of φ_0 to span{e_k : ξ_k ≥ Ξ} is at most e^{−Ξ}∫_0^1φ_0e^{2r}dr ≤ 4e^{−Ξ}. So there is a finite real sum f_0 = Σ_{ξ_k≥Ξ}a_ke_k with ‖f_0−φ_0‖_{X_p} ≤ 5e^{−Ξ}.
(2) Let f_1 = P_{t_0}f_0. The operators P_z, |arg z| ≤ π/p, are contractions of X_p ([I] Stein's interpolation theorem between L^∞, where z > 0, and L², where |arg z| ≤ π/2; this works for every symmetric Markov semigroup), so by Cauchy's formula ‖NP_{t_0}‖_{X_p→X_p} ≤ C. Hence ‖f_1‖_{X_p} ≥ ‖P_{t_0}φ_0‖−5e^{−Ξ} ≥ ½‖φ_0‖−5e^{−Ξ} and ‖Nf_1‖_{X_p} ≤ ‖Nφ_0‖+Ce^{−Ξ}.
(3) *Only few levels.* Let f be the part of f_1 with ξ_k ≤ Ξ_2 := 2(ℛ/t_0)^{1/2}. By (1.1) |a_k| ≤ (2/ℛ)‖f_0‖_{X_p}‖e_k‖_{X_{p'}} ≤ Ce^{κℛ}, because |ψ_k|² ≤ 2 and ∫_Je^{(2−p')r}dr ≤ Ce^{(2−p')ℛ}; and ‖e_k‖_{X_p} ≤ C since p > 2. So ‖f_1−f‖_{X_p}+‖N(f_1−f)‖_{X_p} ≤ CΣ_{ξ_k>Ξ_2}e^{κℛ}(1+ξ_k²)e^{−t_0ξ_k²} ≤ e^{−ℛ} for large ℛ.
(4) Therefore ∫_Jφ(f)Nf e^{2r}dr ≤ ‖f‖^{p−1}_{X_p}‖Nf‖_{X_p} ≤ C‖f‖^p_{X_p}. All levels of f are ≥ 1+Ξ², and their number is at most 1+ℛΞ_2/π ≤ ℛ² = e^{120Ξ/κ}. Given a large L, take Ξ = κ(log L)/120: then f has at most L levels, and E φ(f)Nf ≤ CΞ^{−2}·(1+Ξ²)·E|f|^p ≤ C'(log L)^{−2}λ_1E|f|^p. For the remaining L use c(L) ≤ c(1) ≤ 1. ∎
*Finite chains.* Replace J by a grid of mesh h, with the weights he^{2r} (one half at the ends) and the conductances h^{−1}e^{2(r+h/2)} on the edges. For h → 0 the k-th eigenvalue and the normalised k-th eigenvector converge to those of N, uniformly, for each fixed k. f has finitely many levels, so its quotient and its lowest level are limits of the same numbers for the chains. ∎

## 3. Proof of Theorem 1, lower bound
Let f have L levels λ_i ≥ d := λ_1, ‖f‖_p = 1, v = φ(f), so ‖v‖_{p'} = 1, and k = E φ(f)Nf. Let h(z) = E v·P_zf = Σ_ic_ie^{−λ_iz}, an entire function.
(1) |h(z)| ≤ 1 for |arg z| ≤ π/p.
(2) *For t > 0: h(t) ≥ 1−C_pkt.* With ψ(x) = |x|^{p/2−1}x we have (φ(x)−φ(y))(x−y) ≤ 2(ψ(x)−ψ(y))² ≤ C(φ(x)−φ(y))(x−y) for real x, y. So 1−h(t) = E φ(f)(f−P_tf) ≤ 2E ψ(f)(ψ(f)−P_tψ(f)) ≤ 2tE ψ(f)Nψ(f) ≤ Ctk.
(3) *Turán's first main theorem* [Fix 6] (P. Turán, On a New Method of Analysis and Its Applications, Theorem 6.1, exponent L−1)*:* if |z_i| ≥ 1, then |Σ_{i≤L}b_i| ≤ (2e(m+L)/L)^{L−1}max_{m<l≤m+L}|Σb_iz_i^l|, m = 0,1,2,…. Let |α| ≤ π/(2p) and Q(s) = e^{ds cos α}h(se^{iα}) = Σc_ie^{−μ_is}, Re μ_i ≥ 0. With z_i = e^{μ_iτ}, b_i = c_ie^{−μ_iR}, R = (m+L)τ, the sums on the right are Q(R−lτ), 0 ≤ R−lτ < Lτ. Hence |Q(R)| ≤ (2eR/(Lτ))^{L−1}max_{[0,Lτ]}|Q|. With Lτ = 1/d (that is R = (m+L)/(Ld)) and (1): |h(Re^{iα})| ≤ (2edR)^{L−1}e^{1−dR cos α}. Choose m such that dR is between C_pL log(eL) and 2C_pL log(eL), C_p large. Then |h(Re^{iα})| ≤ e^{−dR/4} for |α| ≤ π/(2p) (cos α ≥ cos(π/4) > ½).
(4) *Harmonic measure.* In the domain {|arg z| < π/p, |z| < R} the subharmonic function log|h| is ≤ 0, and ≤ −dR/4 on the part |arg z| ≤ π/(2p) of the arc. The map (z/R)^{p/2} leads to the half disc, where the harmonic measure at x ∈ (0,1) of the arc |arg| ≤ π/4 is at least c_0x. So |h(t)| ≤ exp(−(c_0/4)dR(t/R)^{p/2}) for 0 < t < R.
(5) Let t = 1/(2C_pk) with C_p from (2), so h(t) ≥ ½. If t ≥ R, then h(R) ≥ ½, against (3). So t < R, and (4) gives dR(t/R)^{p/2} ≤ C, that is k ≥ cR^{−1}(dR)^{2/p} = c d(dR)^{−(1−2/p)} ≥ c d(L log(eL))^{−(1−2/p)}. ∎
(With the larger sector |arg z| ≤ arccos(1−2/p), in which P_z is known to be a contraction of L^p for every symmetric Markov semigroup, the exponent is 1−(2/π)arccos(1−2/p): ⅓ in place of ½ for p = 4.)

## 3b. The lower bound without the logarithm [B]
(Blind reader, `blind_reconstruction_speeds_1.md`, Section 3; read line by line by the integrator.)
**Lemma A.** Let u(r) = Σ_{i≤L}c_ie^{−m_ir}, Re m_i ≥ g > 0. Then |u(r)| ≤ 8^Le^{−gr/2}max_{[0,r]}|u|.
*Proof.* h = r/(2L), w_i = e^{−(m_i−g)h}, so |w_i| ≤ 1. Let A(z) = Π(1−w_iz) and let B be the Taylor polynomial of degree L of 1/A. Then 1−AB = Σ_{k=L+1}^{2L}b_kz^k with the value 1 at every z = 1/w_i, and Σ|b_k| ≤ 2^L·C(2L,L) ≤ 8^L. So u(r) = Σ_kb_ke^{−ghk}u(r−hk), and r/2 ≤ hk ≤ r. ∎
**Lemma B.** Let 0 < ψ < π/2, U(z) = Σ_{i≤L}c_ie^{−λ_iz} with real λ_i ≥ λ_1 > 0 and |U| ≤ 1 for |arg z| ≤ ψ. Then |U(T)| ≤ ½ for all T ≥ 9L^{1−2ψ/π}/(λ_1cos ψ).
*Proof.* Let g = λ_1cos ψ, ℛ = 4L log 8/g. By Lemma A |U| ≤ 8^{−L} on the two rays arg z = ±ψ for |z| ≥ ℛ. The harmonic measure of this part of the boundary of the sector at T is (2/π)arctan((T/ℛ)^{π/(2ψ)}) ≥ ½min(1,(T/ℛ)^{π/(2ψ)}). So log|U(T)| ≤ −(L log 8)/2·min(1,(T/ℛ)^{π/(2ψ)}), and this is ≤ −log 2 if (T/ℛ)^{π/(2ψ)} ≥ 2/(3L). ∎
**Conclusion.** Let f have L levels ≥ λ_1. For ‖g‖_{p'} ≤ 1 the function E gP_zf is bounded by ‖f‖_p for |arg z| ≤ π/p. Lemma B with ψ = π/p gives ‖P_Tf‖_p ≤ ½‖f‖_p for T = 9L^{1−2/p}/(λ_1cos(π/p)). With R(f) = |f|^{p/2}sgn f one has E φ(f)P_Tf ≥ E|f|^p−2E R(f)(1−P_T)R(f) and E R(f)(1−P_T)R(f) ≤ T(p²/(4(p−1)))E φ(f)Nf. So E φ(f)Nf ≥ ((p−1)/(p²T))E|f|^p, that is **c(L) ≥ c_pL^{−(1−2/p)}**. ∎
[I] With the sector |arg z| ≤ arccos(1−2/p) of Liskevich and Perelmuter Lemma B gives the exponent (2/π)arcsin(1−2/p) in place of 1−2/p, for p = 4: ⅓ in place of ½.

## 4. Proof of Theorem 2
**4.1 The half line.** Let m_0 = e^y on [0,∞), N_0 = −∂²−∂, f'(0) = 0, Y_q = L^q(m_0dy), ψ_ξ(y) = cos ξy+(2ξ)^{−1}sin ξy. For a ∈ C_c^∞((0,∞)) let F_a = ∫aψ_ξdξ, f_a = e^{−y/2}F_a. F_a decreases faster than every power, f_a ∈ Y_q for 2 ≤ q < ∞, and N_0f_a = f_{(1/4+ξ²)a}.
> **Lemma 4.1.** For every open interval I ⊂ (0,∞) the set {f_a : a ∈ C_c^∞(I)} is dense in Y_p, p > 2.

*Proof.* Let η ∈ Y_{p'} annihilate it, B = e^{y/2}η. Then ∫_0^∞|B|^{p'}e^{(1−p'/2)y}dy < ∞. By Hölder's inequality ∫|B|e^{sy}dy < ∞ for s < κ/2. So b(ξ) = ∫_0^∞B(y)e^{−iξy}dy is analytic for Im ξ < κ/2, and e(ξ) = ∫_0^∞Bψ_ξdy for |Im ξ| < κ/2. By Fubini ∫a(ξ)e(ξ)dξ = 0 for all a ∈ C_c^∞(I), so e = 0 on I, hence everywhere in the strip. As 2iξψ_ξ = (iξ+½)e^{iξy}+(iξ−½)e^{−iξy}, this means (ξ−i/2)b(−ξ)+(ξ+i/2)b(ξ) = 0. So the function which is b(ξ) for Im ξ < κ/2 and −b(−ξ)(ξ−i/2)/(ξ+i/2) for Im ξ > −κ/2 is well defined and entire (the pole −i/2 is outside, because κ < 1). It is bounded by ‖B‖_1: for Im ξ ≤ 0 clear, for Im ξ ≥ 0 because |ξ−i/2| ≤ |ξ+i/2|. So it is constant, and 0 by the Riemann–Lebesgue lemma. Hence B = 0. ∎

**4.2 Scaling.** On [0,x_1] put y = x_1(x_1−x), ε = x_1^{−2}. Then −∂_x²+x∂_x = x_1²N_ε, N_ε = −∂_y²−(1−εy)∂_y on [0,1/ε] with reflecting ends, and the measure becomes m_εdy, m_ε = e^{y−εy²/2} (up to a constant). On [0,1/ε]: m_ε ≥ e^{y/2}. With F = m_ε^{1/2}f, N_ε is unitarily equivalent to H_ε = −∂²+V_ε in L²(0,1/ε), V_ε = ¼(1−εy)²−ε/2, F'(0) = ½F(0), F'(1/ε) = 0, with the quadratic form q_ε(F) = ∫_0^{1/ε}(|F'|²+V_ε|F|²)dy+½|F(0)|². For ε = 0 this is H_0 = −∂²+¼ on (0,∞), F'(0) = ½F(0), unitarily equivalent to N_0. We extend (H_ε+1)^{−1} by 0 to L²(0,∞).
*(H_ε+1)^{−1} → (H_0+1)^{−1} strongly.* Let u_ε = (H_ε+1)^{−1}G. Then q_ε(u_ε)+‖u_ε‖² = ⟨G,u_ε⟩, V_ε ≥ −ε/2, so u_ε is bounded in H¹(0,1/ε). For a sequence ε → 0 it converges weakly, locally in H¹, to some u ∈ H¹(0,∞), and testing with functions from C_c^∞([0,∞)) shows u = (H_0+1)^{−1}G. Moreover q_ε(u_ε)+‖u_ε‖² = ⟨G,u_ε⟩ → ⟨G,u⟩ = q_0(u)+‖u‖², and both terms are weakly lower semicontinuous; so ‖u_ε‖ → ‖u‖, and the convergence is strong. By the Stone–Weierstrass theorem h(H_ε) → h(H_0) strongly for every h ∈ C_c(ℝ) (with h(H_ε) := 0 on L²(1/ε,∞)).

**4.3 The functions.** Fix D ≥ 1. Let φ_0, t_0 be as in Section 2, for N_0 and Y_p. By Lemma 4.1 there is a real a ∈ C_c^∞ with ¼+ξ² > D+1 on supp a and ‖f_a−φ_0‖_{Y_p} ≤ δ. As in Section 2, for small δ = δ(p): ‖P_{t_0}f_a‖_{Y_p} ≥ ¼‖φ_0‖ and ‖N_0P_{t_0}f_a‖_{Y_p} ≤ 2‖N_0φ_0‖. Choose h ∈ C_c^∞((D,∞)) with h(λ) = e^{−t_0λ} for λ = ¼+ξ², ξ ∈ supp a, and let f_ε = m_ε^{−1/2}F_ε, F_ε = h(H_ε)(1_{[0,1/ε]}F_a). So f_ε is a finite sum of eigenfunctions of N_ε with eigenvalues ≥ D.
F_ε → h(H_0)F_a = e^{−t_0H_0}F_a =: F_0 in L². By the spectral theorem ⟨H_εF_ε,F_ε⟩ is bounded, so F_ε is bounded in H¹(0,1/ε). Hence sup|F_ε| ≤ C, and F_ε → F_0 locally uniformly. Since m_ε^{1−p/2} ≤ e^{−(p−2)y/4} on [0,1/ε], dominated convergence gives
  ∫|f_ε|^pm_εdy = ∫|F_ε|^pm_ε^{1−p/2}dy → ∫|F_0|^pm_0^{1−p/2}dy = ‖P_{t_0}f_a‖^p_{Y_p}.
The same holds for N_εf_ε (function λh(λ) in place of h), with the limit ‖N_0P_{t_0}f_a‖_{Y_p}. So for small ε, ∫φ(f_ε)N_εf_ε m_εdy ≤ ‖f_ε‖^{p−1}‖N_εf_ε‖ ≤ C_p‖f_ε‖^p with C_p = 16‖N_0φ_0‖/‖φ_0‖, independent of D. In the variable x: N = x_1²N_ε, the eigenvalues of f are ≥ Dx_1² = d, and E φ(f)Nf ≤ C_px_1²E|f|^p = (C_p/D)dE|f|^p. ∎

*Remark (rate) [heuristic + numerical].* By the argument of Lemma 1.1, √D may be as large as c·log x_1. So in the class of all diffusions with curvature ≥ 1 the rate is at most C_pd/(log d)². *Numerics* (code/drift2.py, scan.py; birth–death chains with constant drift, p = 4, minimum over the drift): E φ(f)Nf/(dE|f|^p) = .660, .573, .491, .427, .356 for L = 15, 29, 57, 113, 225 levels; this is 1/(1.08+.058(log L)²) up to 3 percent. [Fix 8, added 31 December 2026: these values are not the minimum over the drift. They occur for drifts q between 2.1 and 2.3 if 30 percent of the modes are removed. The lowest values found, with the drift and the number of removed modes varied, are .618, .521, .447, .386 for L = 7, 15, 29, 57; this is 1/(1.30+.082(log L)²) up to 2 percent. See the note of 19:18 PT in AUDIT.md.]

## 5. Proof of Theorem 3
The case a = (1,…,1) is the theorem of paper/heat-smoothing-gauss-space. *(The proof there also works coordinate by coordinate for general a; the following derivation from the statement is shorter.)*
(1) *a_j = m_j positive integers.* Let f = Σ_αc_αΠ_jH_{α_j}(x_j). Let y^{(j)}_{l,i} (1 ≤ j ≤ n, 1 ≤ l ≤ M, 1 ≤ i ≤ m_j) be independent standard Gaussian variables, ξ^{(j)}_l = Π_{i≤m_j}y^{(j)}_{l,i}: independent, mean 0, variance 1, all moments finite. Replace H_k(x_j) by E^{(j)}_k = k!M^{−k/2}Σ_{l_1<…<l_k}ξ^{(j)}_{l_1}⋯ξ^{(j)}_{l_k}; f becomes a polynomial f_M in the variables y. Every monomial of f_M is a product of Σ_jα_jm_j = a·α DIFFERENT variables y, so its Hermite degree is a·α ≥ d and e^{−tN_y}f_M = (e^{−tN_a}f)_M. Since Σ_kE^{(j)}_ks^k/k! = Π_l(1+sM^{−1/2}ξ^{(j)}_l), Newton's identities, the central limit theorem and the uniform bounds for all moments give ‖g_M‖_p → ‖g‖_p (M → ∞) for every polynomial g. So ‖e^{−tN_y}f_M‖_p ≤ e^{−2dt/p}‖f_M‖_p gives the claim.
(2) *Rational a:* a = m/K, use (1) with Kd and t/K. *Real a ≥ 0:* take rational a^{(i)} → a, a^{(i)}_j ≥ a_j, a^{(i)}_j > 0; then a^{(i)}·α ≥ d on supp f̂, and let i → ∞.
(3) *The polytope.* The derivative at t = 0 gives Σ_ja_jE φ(f)N_jf ≥ (2/p)min_{α∈supp f̂}a·α·E|f|^p for every f and all a ∈ [0,∞)^n, and conversely this inequality for e^{−tN_a}f in place of f gives the bound for the norms by integration. If the vector were not in the closed convex set (2/p)(conv supp f̂+[0,∞)^n), a linear functional a would separate it; a ≥ 0, because the set contains the directions of [0,∞)^n; this contradicts the inequality. The converse is clear. ∎
*Torus.* In the same way: if Σa_jm_j² ≥ d on supp F̂, F on 𝕋^n, p ≥ 2, then ‖e^{tΣa_j∂_j²}F‖_p ≤ e^{−dt/(p−1)}‖F‖_p: for a_j = k_j² apply the case a = (1,…,1) to F(k_1θ_1,…,k_nθ_n), then use scaling and limits.

## 6. Proof of Theorem 4
(i) ⟺ (inequality E φ(f)Nf ≥ cdE|f|^p on T_d), by differentiation and integration. *(i) ⟹ (ii):* let a_i = m_i ∈ {1,2,…}, y_{i,l} (1 ≤ l ≤ m_i) independent signs, x_i = Π_ly_{i,l}, G(y) = f(x(y)). The x_i are independent signs, so all moments of f and G agree. Each x^S is a Walsh function of degree a(S) in y. So G ∈ T_{d'}, d' = min a(S), and N_yG = (Σa_iE_if)(x(y)). (i) for G is (ii). Rational and real a ≥ 0 as in Section 5. *(ii) ⟹ (i):* a = (1,…,1). *(ii) ⟺ (iii):* (ii) for all a ≥ 0 says that the vector (E φ(f)E_if/E|f|^p)_i belongs to c(conv{1_S : S ∈ supp f̂}+[0,∞)^n), by separation as in Section 5(3). This is (iii). ∎

## 7. Proof of Theorem 5
(a) Let F(ω) = f(x(ω_1),…,x(ω_n)), f ∈ T_d. ‖F‖_{L^p(M^n)} = ‖f‖_p, because the x(ω_i) are independent signs. For |S| ≥ d the function Πx(ω_i), i ∈ S, has spectrum in [|S|,∞), so F has spectrum in [d,∞). Given x(ω_i) = ε_i, the conditional expectation of (e^{−tN_M}x)(ω_i) is ρ(t)ε_i (it is a function of ε_i with mean E e^{−tN_M}x = 0 and E x e^{−tN_M}x = ρ(t)). So the conditional expectation of e^{−tΣN^{(i)}}F is f̂-multiplication with ρ(t)^{|S|}, i.e. (P_{log(1/ρ(t))}f)(ε), and its L^p norm is at most ‖e^{−tΣN^{(i)}}F‖_p ≤ e^{−cdt}‖f‖_p. If 𝓔 < ∞, then log(1/ρ(t)) = 𝓔t+o(t); replace t by t/m, iterate m times (P_s maps T_d into itself) and let m → ∞: ‖P_{𝓔t}f‖_p ≤ e^{−cdt}‖f‖_p.
(b) M = 𝕋, x(θ) = sgn cos θ = Σ_{k odd}γ_ke^{ikθ}, |γ_k| = 2/(π|k|). For N_M = |∂|^α the spectrum of x is in [1,∞), and F = f(x(θ_1),…) has Σ|m_j|^α ≥ d on its support. 𝓔 = (8/π²)Σ_{k=1,3,5,…}k^{α−2} < ∞ for α < 1. For α ≥ 1: 1−ρ(t) = (8/π²)Σ_{k odd}k^{−2}(1−e^{−tk^α}), which is ≤ Ct log(e/t) for α = 1 and ≤ C_αt^{1/α} for α > 1, 0 < t ≤ t_1. Given a small time s for the cube choose t with log(1/ρ(t)) ≤ s, t ≥ cs/log(e/s) or t ≥ cs^α. For larger s ≤ 1 use P_s = P_{s−s_1}P_{s_1}. (H_2) is Section 5, end (a = (1,…,1)), with c = 1/(p−1); α = 2 gives again Meyer's exponent t². ∎
[B] Constants (`blind_reconstruction_speeds_2.md`, Section 4): (H_α) with c gives the linear rate with c(1−α)/4 for α < 1, and (H_1) with c gives exp(−(c/36)dt/log(e/t)), 0 < t ≤ 1. Only integers d are needed.

*Remarks.* (1) For a local generator (a diffusion) every {−1,1}-valued x that is not constant has 𝓔 = ∞. So the theorem in Gauss space, with any speeds, gives only exponents worse than linear on the cube. What is missing is a theorem for one semigroup with JUMPS that has functions x: M → {−1,1} of finite energy, for example (H_α), α < 1. (2) (H_1) is a statement on n-harmonic functions in the polydisc: F ↦ F(re^{iθ}). It would give one logarithm on the cube for all p > 2; for p > 4 the known rate is d/(log d)² (Cortooms).

## 8. The energy at time 0
**8.1 Proof of Theorem 6.** For p = 2 the inequality holds with the constant 1 (Jensen's inequality for the spectral measure). Let p > 2, r = p'. Notation of paper/heat-smoothing-gauss-space: for τ > 0, A = ½(e^{2τ}+1), B = ½(e^{2τ}−1), w_τ is the Gaussian law on ℂ^n = {y+iη} with variances A for y_j and B for η_j; 𝒩_τ(K) = (∫|K|^rw_τ)^{1/r} for entire K, 𝒩*_τ(f) = sup{|E fK| : 𝒩_τ(K) ≤ 1}. Used from there [Fix 6] ((Conv) = Theorem 1.4, (Low) = Lemma 3.3 of the paper): (Conv) g(τ) = log 𝒩*_τ(f) is convex on (0,∞); (Low) 𝒩_τ(P_{pτ/2}G) ≤ ‖G‖_{L^r(γ)}. ((Low) is stated for polynomials G; for G of polynomial growth approximate G in L^r(γ) by polynomials: then P_{pτ/2}G_j → P_{pτ/2}G locally uniformly on ℂ^n, and use Fatou's lemma.)
*(1) 𝒩*_τ(f) ≤ ‖P_{τ/2}f‖_p.* Let K be a polynomial and s = τ/2. By Mehler's formula for negative times e^{sN}K(x) = E_gK(e^sx+i(e^{2s}−1)^{1/2}g), g standard Gaussian. By convexity ‖e^{sN}K‖^r_{L^r(γ)} ≤ ∫|K|^rdν, where ν has the variances A' = e^τ, B' = e^τ−1. Since A−A' = B−B' = ½(e^τ−1)², w_τ is the convolution of ν with a Gaussian measure on ℂ^n that is invariant under rotations of ℝ^{2n}; |K|^r is subharmonic, so ∫|K|^rdν ≤ ∫|K|^rw_τ. Hence |E fK| = |E(P_{τ/2}f)(e^{(τ/2)N}K)| ≤ ‖P_{τ/2}f‖_p𝒩_τ(K). *Entire K with 𝒩_τ(K) < ∞:* put K̃(x) = E_gK(e^{τ/2}x+i(e^τ−1)^{1/2}g), which converges for almost every x by the same estimate. The identity E fK(σ·) = E(P_{τ/2}f)·(K(σ·))~ holds for small σ > 0 by the Taylor series of K, both sides are analytic in σ ∈ (0,1) and continuous at σ = 1 (majorants from the growth bound |K(ζ)|^r ≤ C sup_{|ξ−ζ|≤1}w_τ(ξ)^{−1} and A' < A, B' < B, r > 1); so it holds for σ = 1.
*(2) The start.* Let G = |f|^{p−2}f̄, K = P_{pτ/2}G; this is an entire function, and 𝒩_τ(K) ≤ ‖G‖_r = (E|f|^p)^{1/r}. So
  g(τ) ≥ log|E G·P_{pτ/2}f|−(1/r)log E|f|^p = log‖f‖_p−(p/2)τI_p(f)+o(τ), τ → 0.
Since 𝒩*_τ(f) ≤ ‖f‖_p, g(0+) = log‖f‖_p, and the right derivative of the convex function g at 0 is at least −(p/2)I_p(f). Therefore g(τ) ≥ log‖f‖_p−(p/2)τI_p(f) for ALL τ > 0. With (1) and t = τ/2 this is the claim. General speeds: apply it to the polynomials f_M of Section 5(1) and let M → ∞; then rational and real speeds. ∎

**8.2 Positive functions on a reversible chain.** Let N have the rates c(x,y), π(x)c(x,y) symmetric, F > 0, Φ = F^{p/2}, 𝓔 = ⟨Φ,NΦ⟩/‖Φ‖²_2. Then ‖P_tF‖_p ≥ e^{−t𝓔}‖F‖_p, and 𝓔 ≤ (p²/(4(p−1)))I_p(F).
*Proof.* Let Q be the probability with density F^p/E F^p, and let X̃ be the chain with the rates c(x,y)Φ(y)/Φ(x), which is reversible with respect to Q. By the Gibbs variational principle log P_tF(x) ≥ E_x log F(X̃_t)−(relative entropy of X̃ on [0,t] with respect to X, start x). Take the mean over Q: the relative entropy is tE_QΣ_yc(x,y)(ρ log ρ−ρ+1), ρ = Φ(y)/Φ(x); the term with ρ log ρ has the mean 0 by antisymmetry, and E_QΣ_yc(x,y)(1−ρ) = 𝓔. So E_Q log(P_tF/F) ≥ −t𝓔, and by Jensen's inequality log(E(P_tF)^p/E F^p) = log E_Q(P_tF/F)^p ≥ −pt𝓔. ∎

**8.3 Proof of Theorem 7.** *First statement.* Let f be not constant (otherwise it is trivial), I = I_p(f) > 0, and suppose that ‖P_tf‖_p ≤ exp(−(t+x_1)I/c−2δ)‖f‖_p with some t ≥ 0, δ > 0. Let g = f^{⊗m} on {−1,1}^{nm}; then I_p(g) = mI, and P_tg = (P_tf)^{⊗m}. Choose ε > 0 with (t+x_1)εI/c ≤ δ and k_0 = (1+ε)mI/c. For the projection Π_k to the degree k we have ‖Π_kh‖_p ≤ (p−1)^{k/2}‖Π_kh‖_2 ≤ e^{kx_1}‖h‖_p. So for k < k_0
  ‖Π_kg‖_p = e^{kt}‖Π_kP_tg‖_p ≤ e^{k_0(t+x_1)}‖P_tg‖_p ≤ e^{−δm}‖g‖_p.
Let h = g−Σ_{k<k_0}Π_kg, a function with all degrees ≥ k_0 and ‖h−g‖_p ≤ (nm+1)e^{−δm}‖g‖_p. [Fix 6] (h is in T_d with the integer d = ⌈k_0⌉, and h ≠ 0 because ‖h−g‖_p < ‖g‖_p for large m.) As ‖N‖_{p→p} ≤ nm and ‖φ(h)−φ(g)‖_{p'} ≤ (p−1)(‖h‖_p+‖g‖_p)^{p−2}‖h−g‖_p, I_p(h) = I_p(g)+o(1) = mI+o(1) for m → ∞. But the linear rate gives I_p(h) ≥ ck_0 = (1+ε)mI. Contradiction. ∎
*(i) ⟹ (ii):* t = 1. *(ii) ⟹ (i):* for f ∈ T_d, ‖P_1f‖_p ≤ e^{−c_1d}‖f‖_p ([I] Meyer; Mendel and Naor, Publ. Math. IHÉS 119 (2014), formula (105), with c_1 = 2(p−1)(e²−1)/(p((p−1)e²−1)) ≥ 1.7/p), so I_p(f) ≥ c_1d/C. *(i) ⟹ (iii):* the first statement with t = 1+x_1 and hypercontractivity give ‖P_1f‖_2 ≥ ‖P_{1+x_1}f‖_p ≥ e^{−C'I}‖f‖_p ≥ e^{−C'I}‖f‖_2, and ‖P_1f‖_2² ≤ ‖Π_{≤k}f‖_2²+e^{−2k}‖f‖_2²; take k = C'I+1. *(iii) ⟹ (i):* for 0 ≠ f ∈ T_d the left side in (iii) is 0 unless C(I+1) ≥ d. So I ≥ d/(2C) for d ≥ 2C, and for d < 2C use the known case d = 1 of the linear rate (I ≥ c_p for E f = 0). ∎

*Remarks.* (1) In (iii) the polynomial of degree ≤ C(I+1) that is correlated with f is known for f > 0 (a constant: ‖f‖_1 ≥ e^{−C_pI}‖f‖_p, from Ent(|f|^p) ≤ (p²/(2(p−1)))I·E|f|^p), for characters, and for all f in the limit of Gauss space (Theorem 6). (2) *Test polynomials of product type are not enough.* Let f̃(β) = E f(x)Π(1+β_ix_i) be the multi-affine extension. One might hope for a point β with Σβ_i² ≤ C(I+1) and |f̃(β)| ≥ e^{−C(I+1)}‖f‖_2; this would imply (i), because |f̃(β)|² ≤ 2(eB/d)^d‖f‖_2² for f ∈ T_d and B = Σβ_i² ≤ d/2. But it is false: for f = n^{−1}ΣG_{ij}x_iy_j with a typical matrix G of signs, ‖f‖_2 = 1 and I_p(f) = 2 (f is homogeneous of degree 2), while |f̃(β,γ)| ≤ n^{−1}‖G‖|β||γ| ≤ C'/√n for |β|², |γ|² ≤ C.

*Numerics for (S_C)* (code/energy_controls.py, p = 4, maximum of log(‖f‖_p/‖P_tf‖_p)/(tI_p(f)) over real f and t ∈ {.01,…,5}, local optimisation): 1.000, 1.000, 1.133, 1.133, 1.178, 1.168, 1.204 for n = 1, …, 7; the maximum over t is attained at the largest or second largest t.
[Fix 5; the values for Gauss space printed in the audited text were too small.] *The constant.* p cannot be replaced by a number smaller than p/2 in Theorem 6: as the rate 2d/p is best possible (Theorem 1.1(c) of the paper), for every eps > 0 there are d and real f with levels >= d and I_p(f) <= (2/p+eps)d; let t -> oo. In the same way C >= p/2 is necessary in (S_C), because on the cube no rate larger than (2/p+o(1))d is possible (Cortooms, Theorem 5). So the values up to 1.204 for n <= 7 say nothing about large n. In Gauss space the best constant is between p/2 and p. (`audit_hostile_1.md`, Section 3.6, has a proof that p-1 is enough. It has one reader only and is not used.)
