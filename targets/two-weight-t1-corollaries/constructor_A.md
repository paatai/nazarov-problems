Curated by Paata Ivanisvili

# Two-weight T1 theorems for elliptic kernels on the line, for doubling measures, and for non-degenerate kernels; two negative remarks (N017)

Problem N017 (sources: Nazarov–Treil–Volberg, Math. Res. Lett. 15 (2008), §0; Nazarov–Reznikov–Treil–Volberg, J. Anal. Math. 121 (2013), §1.1), the case p = 2. Written Monday 21 December 2026, 21:45–21:55 PT.

**Status: Theorems A, B, C: PROVED CONDITIONALLY on one theorem of an unrefereed preprint, Theorem 3.1 of arXiv:2612.32079v1 (Li, Shen, Volberg, Wick), quoted as (H) in Section 1. Theorems D1, D2: PROVED (unconditional). (Hostile audit and blind reconstruction not yet done.)**
What is proved: from (H), for p = 2, characterizations of two-weight boundedness, uniform over smooth truncations, by the one-tailed A_2 conditions and tests: (A) for all non-degenerate smooth kernels, all n, arbitrary measures, with tests on polynomials times indicators of cubes; (B) for all non-degenerate smooth kernels on the line, arbitrary measures, with tests on indicators of intervals; (C) for all smooth kernels and doubling measures, all n, with A_2 and tests on indicators (sufficiency; equivalence for Stein elliptic kernels). Unconditionally: (D1) A_2 is not necessary if the kernel has a zero direction; (D2) without A_2 the tests do not suffice for general kernels.
What is not claimed: (H) itself; indicator tests for n ≥ 2, arbitrary measures and kernels other than the vector of Riesz transforms; p ≠ 2; sharp truncations; a counterexample to "A_2 and tests suffice".

**Credit.** (H), and with it the essential difficulty, is due to Li, Shen, Volberg and Wick. The proof of Proposition 6.1 is the argument of their Section 10 for n = 1, which they use for the Hilbert transform; the observation here is that it needs only the size of the kernel. Theorem C was announced in 2023 and withdrawn to a weaker statement in 2024 by Alexis, Sawyer and Uriarte-Tuero (Section 12).

---

## 1. Claims

> **Notation.** σ, w: positive locally finite Borel measures on R^n (common atoms allowed). Cubes Q are closed, sides parallel to the axes, side ℓ(Q), centre c_Q, λQ concentric with side λℓ(Q). |·| Euclidean norm.
> A = sup_Qw(Q)∫_{Q^c}(ℓ(Q)+|y−c_Q|)^{−2n}dσ(y), A* = sup_Qσ(Q)∫_{Q^c}(ℓ(Q)+|x−c_Q|)^{−2n}dw(x), 𝒜_2 = A^{1/2}+(A*)^{1/2}; A_2 = sup_Qσ(Q)w(Q)|Q|^{−2}.
> 𝒦(C_0), for fixed n, m: kernels k: {x ≠ y} → R^m whose partial derivatives in x up to order n+1 and in y up to order n+1 exist and are continuous, |D_x^jk(x,y)|+|D_y^jk(x,y)| ≤ C_0|x−y|^{−n−j}, 0 ≤ j ≤ n+1. *Non-degenerate* (c_0): |k(x,y)| ≥ c_0|x−y|^{−n}. *Stein elliptic* (c_0): there is a unit vector e with |k(x,x+re)| ≥ c_0r^{−n} for all x ∈ R^n, r > 0.
> χ ∈ C^∞([0,∞)) nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞); τ = (a,b), 0 < a < b < ∞; k_τ(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y), k_τ(x,x) = 0; T_τf(x) = ∫k_τ(x,y)f(y)dσ(y), T^t_τg(y) = ∫k_τ(x,y)g(x)dw(x). N = sup_τ‖T_τ‖_{L²(σ)→L²(w;R^m)}.
> 𝒯 = sup_{τ,Q}‖1_QT_τ1_Q‖_{L²(w)}σ(Q)^{−1/2}, 𝒯^t = sup_{τ,Q}‖1_QT^t_τ1_Q‖_{L²(σ)}w(Q)^{−1/2}; B_d(τ) = sup_{Q,p}‖T_τ(p1_Q)‖_{L²(w)}/‖p1_Q‖_{L²(σ)}, B^t_d(τ) = sup_{Q,p}‖T^t_τ(p1_Q)‖_{L²(σ)}/‖p1_Q‖_{L²(w)} over cubes and real polynomials of degree ≤ d (nonzero denominators); B_d = sup_τB_d(τ), B_d^t = sup_τB_d^t(τ).
> σ is *doubling* if σ ≠ 0 and σ(2Q) ≤ C_dσ(Q) for all Q. X ∼ Y: C^{−1}X ≤ Y ≤ CX in [0,∞].
>
> **(H)** [J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1, Theorem 3.1, case d = n, t ≡ 0.] *Let κ be a real measurable kernel supported on a ≤ |x−y| ≤ b, 0 < a < b < ∞, |κ(x,y)| ≤ C_0|x−y|^{−n}, |κ(x,y)−κ(x′,y)| ≤ C_0|x−x′||x−y|^{−n−1} for x ≠ y, |x−x′| ≤ |x−y|/2, and the same in the second variable. Suppose that for each cube J of side s, x_0 ∈ J and y with R = dist(y,J) ≥ C_0s there is a real polynomial q of degree ≤ n with q(x_0) = κ(x_0,y), sup_{x∈J}|κ(x,y)−q(x)| ≤ C_0s^{n+1}R^{−2n−1}, and the same for κ(y,x) as a function of x. Let Tf(x) = ∫κ(x,y)f(y)dσ(y), T*g(y) = ∫κ(x,y)g(x)dw(x), and let B_T, B_{T*} be the suprema of ‖T(p1_Q)‖_{L²(w)}/‖p1_Q‖_{L²(σ)} and ‖T*(p1_Q)‖_{L²(σ)}/‖p1_Q‖_{L²(w)} over all cubes and all real polynomials of degree ≤ n (nonzero denominators). If 𝒜_2+B_T+B_{T*} < ∞, then ‖T‖_{L²(σ)→L²(w)} ≤ C(n,C_0)(𝒜_2+B_T+B_{T*}).*
>
> **Theorem A** (conditional on (H)). k ∈ 𝒦(C_0) non-degenerate (c_0) ⇒ N ∼ 𝒜_2+B_n+B_n^t, constant depending on n, m, C_0, c_0, χ. This covers k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n}, Ω ∈ C^{n+1}(S^{n−1};R^m) without zeros, e.g. the Beurling–Ahlfors kernel −1/(π(x−y)²), n = m = 2.
> **Theorem B** (conditional on (H)). n = 1, k ∈ 𝒦(C_0) non-degenerate (c_0) ⇒ N ∼ 𝒜_2+𝒯+𝒯^t, constant depending on m, C_0, c_0, χ.
> **Theorem C** (conditional on (H)). σ, w doubling (C_d), k ∈ 𝒦(C_0) ⇒ N ≤ C(A_2^{1/2}+𝒯+𝒯^t), C = C(n,m,C_0,C_d,χ). If k is Stein elliptic (c_0), then N ∼ A_2^{1/2}+𝒯+𝒯^t, constant depending on n, m, C_0, c_0, C_d, χ.
> **Theorem D1.** n ≥ 2, Ω: S^{n−1} → R^m Lipschitz, Ω(θ_0) = 0, k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n} ⇒ there are σ, w with densities bounded on bounded sets, N < ∞, A_2 = ∞, 𝒜_2 = ∞. (Every single Riesz transform; every scalar Lipschitz Ω with ∫_{S^{n−1}}Ω = 0.)
> **Theorem D2.** For n ≥ 1, M ≥ 1, d ≥ 0 there are a real k ∈ C^∞(R^n×R^n), supported in {½ ≤ |x−y| ≤ 4}, |∂_x^α∂_y^βk| ≤ C for |α|+|β| ≤ M, bounded on L²(dx), and σ, w with densities bounded on bounded sets, such that B_d+B_d^t < ∞ (so 𝒯+𝒯^t < ∞) and N = ∞.

## 2. Claim ledger

| Claim | Tag | Where |
|---|---|---|
| Theorem A | [conditional on (H)] | §§3–5 |
| Theorem B | [conditional on (H)] | §§3, 4, 6 |
| Theorem C | [conditional on (H)] | §§3, 4, 7 |
| Prop. 5.1: 𝒜_2 ≤ C N for non-degenerate kernels | [proved] | §5 |
| Prop. 6.1: B_1 ≤ C(𝒜_2+𝒯) for n = 1, every k with |k| ≤ C_0|x−y|^{−1} | [proved] | §6 |
| Prop. 7.3: B_n(τ) ≤ C_ε(𝒜_2+𝒯)+ε‖T_τ‖ for doubling measures | [proved] | §7 |
| Theorem D1 | [proved] | §8 |
| Theorem D2 | [proved] | §9 |
| (H) | [not proved here]; its proof (about 25 pages, Sections 2–5 of the preprint) was re-derived once by me on 21 December 2026 without finding a gap; it needs its own audit | — |

---

## 3. Facts on measures (no kernel)

For a cube Q let M(Q) = (w×σ){(x,y) ∈ Q×Q: x ≠ y}.

**Lemma 3.1.** M(Q) ≤ C(n) A ℓ(Q)^{2n}, and M(Q) ≤ C(n)A*ℓ(Q)^{2n}.
*Proof.* Choose a closed cube Q′ ⊃ Q, ℓ(Q′) = 2ℓ(Q) =: L, such that no face of a dyadic subcube of Q′ has positive (σ+w)-measure. This is possible: for each i only countably many hyperplanes {x_i = c} have positive measure, and the i-th coordinate of the corner of Q′ can be chosen in an interval of length ℓ(Q) outside a countable set. Let x ≠ y in Q, neither on a face (this excludes a null set). Let P be the smallest dyadic subcube of Q′ containing both, x ∈ P_1, y ∈ P_2, P_1 ≠ P_2 children of P. Since P_1∩P_2 is a null set and ℓ(P_1)+|y−c_{P_1}| ≤ C(n)ℓ(P) for y ∈ P,
 w(P_1)σ(P_2) ≤ C(n)ℓ(P)^{2n}w(P_1)∫_{P_1^c}(ℓ(P_1)+|y−c_{P_1}|)^{−2n}dσ(y) ≤ C(n)Aℓ(P)^{2n}.
Q′ has 2^{jn} dyadic subcubes of side 2^{−j}L, each with fewer than 4^n pairs of children. So M(Q) ≤ Σ_{j≥0}4^n2^{jn}C(n)A(2^{−j}L)^{2n} ≤ C(n)Aℓ(Q)^{2n}. Exchanging σ and w gives the second bound. ∎

**Lemma 3.2 (one scale).** For ρ > 0 and Borel f, g ≥ 0: ρ^{−n}∬_{0<|x−y|≤ρ}f(y)g(x)dσ(y)dw(x) ≤ C(n)𝒜_2‖f‖_{L²(σ)}‖g‖_{L²(w)}. Consequently, if 𝒜_2 < ∞ and |k(x,y)| ≤ C_0|x−y|^{−n}, then ‖T_τ‖ < ∞ for every fixed τ.
*Proof.* Let I run through a partition of R^n into half-open cubes of side ρ and let I′ be the closed cube of side 3ρ concentric with I. For x ∈ I, |x−y| ≤ ρ we have y ∈ I′. By Cauchy–Schwarz with respect to w×σ on {x ∈ I, y ∈ I′, x ≠ y} the contribution of I is ≤ ρ^{−n}M(I′)^{1/2}‖g1_I‖‖f1_{I′}‖ ≤ C(n)𝒜_2‖g1_I‖‖f1_{I′}‖. Sum over I. For the second statement, |k_τ(x,y)| ≤ C_0Σ_{i=0}^{i_0}(2^ia)^{−n}1_{0<|x−y|≤2^{i+1}a} with 2^{i_0}a ≥ b. ∎

**Lemma 3.3 (Hardy operator, n = 1).** Let n = 1, z ∈ R, L_z(x,y) = max(|x−z|,|y−z|)^{−1} for x ≠ y and L_z(x,x) = 0. Then ∬L_z(x,y)f(y)g(x)dσ(y)dw(x) ≤ C𝒜_2‖f‖_{L²(σ)}‖g‖_{L²(w)} for f, g ≥ 0, C absolute.
*Proof.* Let z = 0. D_j = [−2^{j−1},2^{j−1}], E_j = {2^{j−1} < |x| ≤ 2^j}, j ∈ Z.
(1) *x ∈ E_i, y ∈ E_j, |i−j| ≤ 1, x ≠ y.* Let l = max(i,j). Then x, y ∈ [−2^l,2^l], L_0 ≤ 2^{1−l}, so by Cauchy–Schwarz and Lemma 3.1 the contribution is ≤ 2^{1−l}M([−2^l,2^l])^{1/2}‖f1_{E_j}‖‖g1_{E_i}‖ ≤ C𝒜_2‖f1_{E_j}‖‖g1_{E_i}‖. The sum over |i−j| ≤ 1 is ≤ C𝒜_2‖f‖‖g‖.
(2) *x ∈ E_j and (y ∈ E_i with i ≤ j−2, or y = 0).* Then y ∈ D_j and L_0(x,y) = 1/|x| ≤ 2^{1−j}. The contribution is ≤ Σ_j2^{1−j}w(E_j)^{1/2}‖g1_{E_j}‖∫_{D_j}f dσ ≤ 2(Σ_jv_j(∫_{D_j}f dσ)²)^{1/2}‖g‖, v_j = 4^{−j}w(E_j). Let u_j = σ(D_j). The condition A* for the interval D_i (ℓ = 2^i) and 2^i+|x| ≤ 2^{j+1} on E_j ⊂ D_i^c (j ≥ i) give u_iΣ_{j≥i}v_j ≤ 4A*. We claim
 (3.1) Σ_{j≤m}v_ju_j² ≤ 16A*u_m for all m.
It suffices to sum over −K ≤ j ≤ m, u_j > 0. Let G_i = {j: −K ≤ j ≤ m, 2^{−i−1}u_m < u_j ≤ 2^{−i}u_m}, i ≥ 0, and let j_i be the least element of G_i ≠ ∅. Then Σ_{G_i}v_ju_j² ≤ 4^{−i}u_m²Σ_{j≥j_i}v_j ≤ 4^{−i}u_m²·4A*/u_{j_i} ≤ 8·2^{−i}A*u_m. Sum over i. This proves (3.1). Let Mf = sup_j1_{D_j}u_j^{−1}∫_{D_j}f dσ (u_j > 0; finitely many j first). For λ > 0 let D_{j(λ)} be the largest D_j with average > λ; it is {Mf > λ}, so the sum of v_ju_j² over the j with average > λ is ≤ 16A*σ{Mf > λ}. Integrating against 2λdλ, Σ_jv_j(∫_{D_j}f dσ)² ≤ 16A*‖Mf‖²_{L²(σ)} ≤ 64A*‖f‖²_{L²(σ)}, since λσ{Mf > λ} ≤ ∫_{Mf>λ}f dσ gives ‖Mf‖ ≤ 2‖f‖ (Doob). So the contribution is ≤ 16(A*)^{1/2}‖f‖‖g‖.
(3) *y ∈ E_j and (x ∈ E_i with i ≤ j−2, or x = 0).* This is (2) with (σ,f) and (w,g) exchanged; it uses A instead of A*.
Every pair x ≠ y belongs to one of the three cases. ∎

---

## 4. Use of (H)

**Lemma 4.1 (conditional on (H)).** Let k ∈ 𝒦(C_0). For every τ, ‖T_τ‖_{L²(σ)→L²(w;R^m)} ≤ C_H(𝒜_2+B_n(τ)+B_n^t(τ)), C_H = C_H(n,m,C_0,χ).
*Proof.* Let κ = k_{τ,i} be the i-th component of k_τ. It is supported in {a ≤ |x−y| ≤ b}. For j ≥ 1, D_x^j[χ(|x−y|/a)] vanishes unless a ≤ |x−y| ≤ 2a and is bounded by C(χ,n,j)|x−y|^{−j}, and D_x^j[χ(b/|x−y|)] vanishes unless b/2 ≤ |x−y| ≤ b and has the same bound. So by the product rule |D_x^jκ|+|D_y^jκ| ≤ C_1|x−y|^{−n−j}, 0 ≤ j ≤ n+1, C_1 = C_1(n,C_0,χ). *Difference estimate:* if |x−x′| ≤ |x−y|/2, the segment [x,x′] has distance ≥ |x−y|/2 from y, so |κ(x,y)−κ(x′,y)| ≤ 2^{n+1}C_1|x−x′||x−y|^{−n−1}. *Polynomial approximation:* let J be a cube of side s, x_0 ∈ J, R = dist(y,J) > 0, and q the Taylor polynomial of degree n of κ(·,y) at x_0. For x ∈ J the segment [x_0,x] lies in J, so |κ(x,y)−q(x)| ≤ C(n)|x−x_0|^{n+1}sup_J|D_x^{n+1}κ(·,y)| ≤ C(n)C_1s^{n+1}R^{−2n−1}, and q(x_0) = κ(x_0,y). The same arguments apply to the second variable. So the hypotheses of (H) hold with a constant C_0′ = C_0′(n,C_0,χ). Componentwise |T_{τ,i}(p1_Q)| ≤ |T_τ(p1_Q)| and |T^*_{τ,i}(p1_Q)| ≤ |T^t_τ(p1_Q)|, so B_T ≤ B_n(τ) and B_{T*} ≤ B_n^t(τ) for T = T_{τ,i}. If 𝒜_2+B_n(τ)+B_n^t(τ) = ∞ there is nothing to prove; otherwise (H) bounds each ‖T_{τ,i}‖, and ‖T_τ‖ ≤ Σ_i‖T_{τ,i}‖. ∎

**Trivial bounds.** T_τ^t g = (T^*_τ(ge_1),…,T^*_τ(ge_m)), where T^*_τ: L²(w;R^m) → L²(σ) is the adjoint. So ‖T_τ^t‖ ≤ √m‖T_τ‖, and
 (4.1) 𝒯 ≤ B_0 ≤ B_n ≤ N, 𝒯^t ≤ B_0^t ≤ B_n^t ≤ √mN.
(p1_Q ∈ L²(σ)∩L²(w) because the measures are locally finite.)

---

## 5. Theorem A

**Proposition 5.1.** Let k ∈ 𝒦(C_0) be non-degenerate with constant c_0. Then 𝒜_2 ≤ C N, C = C(n,m,C_0,c_0).
*Proof.* Let N < ∞ and Λ = max(√n, 2^{n+1}√nC_0/c_0).
*Step 1.* Let σ(Q) > 0, |x−c_Q| ≥ Λℓ(Q), y ∈ Q. Then |y−c_Q| ≤ ½√nℓ(Q) ≤ ½|x−c_Q|, every point of [c_Q,y] has distance ≥ ½|x−c_Q| from x, and
 |k(x,y)−k(x,c_Q)| ≤ ½√nℓ(Q)C_02^{n+1}|x−c_Q|^{−n−1} ≤ 2^n√nC_0Λ^{−1}|x−c_Q|^{−n} ≤ ½c_0|x−c_Q|^{−n}.
So |∫_Qk(x,y)dσ(y)| ≥ ½c_0|x−c_Q|^{−n}σ(Q). For L > Λℓ(Q) let X_L = {Λℓ(Q) ≤ |x−c_Q| ≤ L}. On X_L×Q, ½Λℓ(Q) ≤ |x−y| ≤ 2L. For τ = (a,b) with a ≤ ¼Λℓ(Q), b ≥ 4L, k_τ = k on X_L×Q. Hence N²σ(Q) ≥ ‖T_τ1_Q‖²_{L²(w)} ≥ ¼c_0²σ(Q)²∫_{X_L}|x−c_Q|^{−2n}dw. Let L → ∞:
 (5.1) σ(Q)∫_{|x−c_Q|≥Λℓ(Q)}|x−c_Q|^{−2n}dw(x) ≤ 4c_0^{−2}N² for every cube Q.
*Step 2: M(Q′) ≤ C N²ℓ(Q′)^{2n} for every cube Q′.* Let L′ = ℓ(Q′), ℓ_j = 2^{−j}L′, Λ′ = Λ+2√n. For x ≠ y in Q′ let j be the least integer ≥ 0 with Λ′ℓ_j ≤ |x−y|. As |x−y| ≤ √nL′ < Λ′L′, j ≥ 1 and |x−y| < 2Λ′ℓ_j. Let J_1 ∋ x, J_2 ∋ y be closed dyadic subcubes of Q′ of side ℓ_j. For x′ ∈ J_1: |x′−c_{J_2}| ≥ |x−y|−√nℓ_j−½√nℓ_j ≥ Λℓ_j and |x′−c_{J_2}| ≤ 2Λ′ℓ_j+2√nℓ_j =: C′ℓ_j. So (5.1) for J_2 gives σ(J_2)w(J_1) ≤ (C′ℓ_j)^{2n}σ(J_2)∫_{J_1}|x′−c_{J_2}|^{−2n}dw(x′) ≤ CN²ℓ_j^{2n}. For given j there are at most C2^{jn} such pairs (J_1,J_2). Hence M(Q′) ≤ Σ_{j≥1}C2^{jn}N²(2^{−j}L′)^{2n} ≤ CN²L′^{2n}.
*Step 3.* Let Q be a cube, Q′ = (2Λ+1)Q. If x ∉ Q, then either |x−c_Q| ≥ Λℓ(Q) or x ∈ Q′∖Q. So σ(Q)∫_{Q^c}(ℓ(Q)+|x−c_Q|)^{−2n}dw ≤ 4c_0^{−2}N²+ℓ(Q)^{−2n}σ(Q)w(Q′∖Q) ≤ 4c_0^{−2}N²+ℓ(Q)^{−2n}M(Q′) ≤ CN². So A* ≤ CN².
*Step 4: A.* The same argument for the transposed operator: for |y−c_Q| ≥ Λℓ(Q), |∫_Qk(x,y)dw(x)| ≥ ½c_0|y−c_Q|^{−n}w(Q), by the bound for D_xk; and ‖T^t_τ‖ ≤ √mN. So w(Q)∫_{|y−c_Q|≥Λℓ(Q)}|y−c_Q|^{−2n}dσ ≤ 4mc_0^{−2}N², and with Step 2, A ≤ CN². ∎

*Proof of Theorem A.* "≥": (4.1) and Proposition 5.1. "≤": Lemma 4.1, supremum over τ. For k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n}: the function Ω(z/|z|)|z|^{−n} is C^{n+1} on R^n∖{0} and homogeneous of degree −n, so k ∈ 𝒦(C_0) with C_0 = C(n)‖Ω‖_{C^{n+1}}; c_0 = min|Ω| > 0 by compactness. The kernel −1/(πz²), z ∈ C = R², has modulus 1/(π|z|²). ∎

---

## 6. Theorem B

**Proposition 6.1.** Let n = 1 and let k: {x ≠ y} → R^m be measurable with |k(x,y)| ≤ C_0|x−y|^{−1}. Then B_1(τ) ≤ C(𝒜_2+𝒯) for every τ, C = C(C_0).
*Proof.* Let I = [α,β], let p be a real polynomial of degree ≤ 1 with ‖p1_I‖_{L²(σ)} > 0, and let 𝒵 = {α,β}, together with the zero z_0 of p if p is not constant. So 𝒵 has at most three points. Let s(x) = dist(x,𝒵), θ = 1/100, and split T_τ(p1_I)(x) = F_far(x)+F_near(x), where F_far is the integral over {y ∈ I: y ≠ x, |x−y| ≥ θs(x)} and F_near that over {y ∈ I: 0 < |x−y| < θs(x)}.
*Far part.* Let z ∈ 𝒵 be a point nearest to x. If |x−y| ≥ θs(x), then |x−z| = s(x) ≤ θ^{−1}|x−y|, |y−z| ≤ (1+θ^{−1})|x−y|, so |k_τ(x,y)| ≤ C_0|x−y|^{−1} ≤ C_0(1+θ^{−1})Σ_{z∈𝒵}L_z(x,y). By Lemma 3.3 ‖F_far‖_{L²(w)} ≤ C𝒜_2‖p1_I‖_{L²(σ)}.
*Near part.* If x ∉ I and y ∈ I, an end point of I lies between x and y, so |x−y| ≥ s(x), and F_near(x) = 0. If s(x) = 0, F_near(x) = 0. Let x ∈ I, s(x) > 0. For l ∈ Z let h_l = θ2^l, and let J_0 run through a partition of R into half-open intervals of length h_l; E = E(l,J_0) = {x ∈ I∩J_0: 2^l ≤ s(x) < 2^{l+1}}. These sets (for all l, J_0) are disjoint and cover {x ∈ I: s(x) > 0}. Suppose E ≠ ∅ and let J be the closed interval concentric with J_0 of length 8h_l. Fix x ∈ E.
 (a) If |x−y| < θs(x) < 2h_l, then y ∈ J.
 (b) For y ∈ J, |x−y| ≤ 4.5h_l ≤ 4.5θs(x) ≤ s(x)/20. So dist(y,𝒵) ≥ (19/20)s(x) > 0: J contains no point of 𝒵. As J is connected, contains x ∈ I and no end point of I, J ⊂ I.
 (c) sup_J|p| ≤ 2inf_J|p|, and |p(y)−p(x)| ≤ |p(x)||x−y|/|J| for y ∈ J. This is trivial if p is constant. Otherwise |p(y)|/|p(x)| = |y−z_0|/|x−z_0| ∈ [19/20,21/20] by (b), since s(x) ≤ |x−z_0|; and |p(y)−p(x)| = |p(x)||x−y|/|x−z_0| ≤ |p(x)||x−y|/2^l, where 2^{−l} = 8θ/|J| ≤ 1/|J|.
By (a) and J ⊂ I, on E
 F_near(x) = ∫_Jk_τ(x,y)p(y)dσ(y)−∫_{y∈J, y≠x, |x−y|≥θs(x)}k_τ(x,y)p(y)dσ(y)
 = p(x)T_τ1_J(x)+∫_Jk_τ(x,y)(p(y)−p(x))dσ(y)−∫_{y∈J, y≠x, |x−y|≥θs(x)}k_τ(x,y)p(y)dσ(y) =: F_1+F_2−F_3.
 ‖F_1‖_{L²(w|_E)} ≤ sup_J|p|‖1_JT_τ1_J‖_{L²(w)} ≤ 2inf_J|p|𝒯σ(J)^{1/2} ≤ 2𝒯‖p1_J‖_{L²(σ)}.
 |F_2(x)| ≤ C_0sup_J|p||J|^{−1}σ(J∖{x}), and ∫_Jσ(J∖{x})²dw(x) ≤ σ(J)M(J) ≤ C𝒜_2²|J|²σ(J) (Lemma 3.1). So ‖F_2‖_{L²(w|_E)} ≤ C𝒜_2sup_J|p|σ(J)^{1/2} ≤ C𝒜_2‖p1_J‖_{L²(σ)}.
 In F_3, |k_τ(x,y)| ≤ C_0/(θs(x)) ≤ C_0/h_l = 8C_0/|J|, and x, y ∈ J; so ‖F_3‖_{L²(w|_E)} ≤ 8C_0|J|^{−1}M(J)^{1/2}‖p1_J‖_{L²(σ)} ≤ C𝒜_2‖p1_J‖_{L²(σ)}.
*Overlap of the intervals J.* If y ∈ J = J(l,J_0) and x ∈ E(l,J_0), then |s(y)−s(x)| ≤ |x−y| ≤ s(x)/20, so 2^{l−1} < s(y) < 2^{l+2}; for given y at most three l are possible. For given l the intervals J have length 8h_l and centres in a progression of step h_l, so at most nine contain y. Hence Σ1_J ≤ 27·1_I and
 ‖F_near‖²_{L²(w)} = Σ_{l,J_0}‖F_near‖²_{L²(w|_E)} ≤ C(𝒜_2+𝒯)²Σ_J∫_J|p|²dσ ≤ 27C(𝒜_2+𝒯)²‖p1_I‖²_{L²(σ)}. ∎

*Proof of Theorem B.* "≥": (4.1) and Proposition 5.1 with n = 1. "≤": Proposition 6.1 bounds B_1(τ). Apply it also to k′(x,y) = k(y,x) with σ and w exchanged: its operator is T_τ^t, its indicator test constant is 𝒯^t, and 𝒜_2 is symmetric; so B_1^t(τ) ≤ C(𝒜_2+𝒯^t). Lemma 4.1 with n = 1 gives ‖T_τ‖ ≤ C(𝒜_2+𝒯+𝒯^t) for all τ. ∎

---

## 7. Theorem C

**Lemma 7.1 (doubling measures).** Let σ be doubling with constant C_d. All constants below depend only on n and C_d.
(a) σ(Q) > 0 for every cube; if Q ⊂ λQ′, λ ≥ 1, then σ(Q) ≤ C_d^{⌈log_2λ⌉}σ(Q′).
(b) There are η ∈ (0,1], C with σ(Q′) ≤ C(ℓ(Q′)/ℓ(Q))^ησ(Q) whenever Q′ ⊂ Q.
(c) There are η_1 > 0, C with σ{y ∈ Q: dist(y,∂Q) ≤ δℓ(Q)} ≤ Cδ^{η_1}σ(Q) for all cubes Q and 0 < δ ≤ ½. In particular σ(∂Q) = 0.
(d) For real polynomials p of degree ≤ n and cubes Q: (sup_Q|p|)²σ(Q) ≤ C∫_Q|p|²dσ, and |∇p| ≤ C(n)ℓ(Q)^{−1}sup_Q|p| on Q.
*Proof.* (a) If σ(Q) = 0, then σ(2^jQ) = 0 for all j and σ = 0. The second statement is iteration of the definition. (b) Let Q″ = Q′+2ℓ(Q′)e_1. Q′ and Q″ are disjoint, Q′∪Q″ ⊂ 5Q′ and Q′ ⊂ 5Q″, so σ(5Q′) ≥ σ(Q′)+σ(Q″) ≥ (1+C_d^{−3})σ(Q′), i.e. σ(Q′) ≤ κσ(5Q′), κ < 1. If Q′ ⊂ Q and 5^jℓ(Q′) ≤ ℓ(Q), then 5^jQ′ ⊂ 2Q and σ(Q′) ≤ κ^jC_dσ(Q). Take the largest such j. (c) Let Q = ∏[α_i,α_i+ℓ], ε > 0, ℓ′ = ℓ+ε, Q_ε = ∏[α_i,α_i+ℓ′), and Z_j = {y ∈ Q_ε: y_1−α_1 < 3^{−j}ℓ′}, j ≥ 0. Partition Z_j into half-open cubes P of side 3^{−j}ℓ′. The closed cube ⅓P̄ is contained in P and disjoint from Z_{j+1} (its points have y_1−α_1 ≥ 3^{−j−1}ℓ′), and σ(⅓P̄) ≥ C_d^{−2}σ(P). So σ(Z_{j+1}∩P) ≤ (1−C_d^{−2})σ(P), σ(Z_{j+1}) ≤ (1−C_d^{−2})σ(Z_j), and σ(Z_j) ≤ (1−C_d^{−2})^jσ(Q_ε). For given δ let j ≥ 0 be the largest integer with 3^{−j} > δ. Then {y ∈ Q: y_1−α_1 ≤ δℓ} ⊂ Z_j; let ε → 0: its measure is ≤ (1−C_d^{−2})^jσ(Q) ≤ Cδ^{η_1}σ(Q). Treat the other 2n−1 faces in the same way (reflect and permute the coordinates; the constant C_d does not change). (d) The gradient bound is the equivalence of norms on the finite-dimensional space of polynomials on the unit cube, rescaled. Let |p(x_0)| = sup_Q|p| = P_0, x_0 ∈ Q. There is c = c(n) such that |p| ≥ P_0/2 on Q∩B(x_0,cℓ(Q)), and this set contains a cube Q′ of side c′(n)ℓ(Q). By (a) σ(Q) ≤ Cσ(Q′), so ∫_Q|p|²dσ ≥ ¼P_0²σ(Q′) ≥ C^{−1}P_0²σ(Q). ∎

**Lemma 7.2.** If σ, w are doubling, then 𝒜_2 ≤ C A_2^{1/2}, C = C(n,C_d).
*Proof.* For x ∈ 2^{j+1}Q∖2^jQ, j ≥ 0, |x−c_Q| ≥ 2^{j−1}ℓ(Q), and (2^{j−1}ℓ(Q))^{−2n} = 4^{2n}|2^{j+1}Q|^{−2}. By Lemma 7.1(b)
 σ(Q)∫_{Q^c}(ℓ(Q)+|x−c_Q|)^{−2n}dw ≤ Σ_{j≥0}4^{2n}σ(Q)w(2^{j+1}Q)|2^{j+1}Q|^{−2} ≤ CΣ_{j≥0}2^{−(j+1)η}σ(2^{j+1}Q)w(2^{j+1}Q)|2^{j+1}Q|^{−2} ≤ CA_2.
For A use Lemma 7.1(b) for w. ∎

**Proposition 7.3.** Let σ, w be doubling, k ∈ 𝒦(C_0), A_2 < ∞. For every ε ∈ (0,1) there is C_ε = C(ε,n,C_0,C_d) with B_n(τ) ≤ C_ε(𝒜_2+𝒯)+ε‖T_τ‖ and B_n^t(τ) ≤ C_ε(𝒜_2+𝒯^t)+ε‖T_τ^t‖ for all τ.
*Proof.* By symmetry it is enough to treat B_n(τ). *Step 1.* For every cube R and 0 < δ ≤ ½
 (7.1) ‖T_τ1_R‖_{L²(w)} ≤ [𝒯+C_δ𝒜_2+Cδ^{η_1/2}‖T_τ‖]σ(R)^{1/2}.
Indeed ‖1_RT_τ1_R‖ ≤ 𝒯σ(R)^{1/2}. Let R_δ = {y ∈ R: dist(y,∂R) > δℓ(R)}. By Lemma 7.1(c) ‖T_τ1_{R∖R_δ}‖ ≤ ‖T_τ‖(Cδ^{η_1}σ(R))^{1/2}. For x ∉ R, y ∈ R_δ the segment [x,y] meets ∂R, so |x−y| > δℓ(R); and |x−y| ≥ δ(1+2√n)^{−1}(ℓ(R)+|x−c_R|): if |x−c_R| ≤ 2√nℓ(R) this follows from |x−y| > δℓ(R); otherwise |x−y| ≥ |x−c_R|−½√nℓ(R) ≥ ¾|x−c_R| ≥ ½(ℓ(R)+|x−c_R|). So |T_τ1_{R_δ}(x)| ≤ C_δσ(R)(ℓ(R)+|x−c_R|)^{−n} for x ∉ R, and ‖1_{R^c}T_τ1_{R_δ}‖²_{L²(w)} ≤ C_δA*σ(R).
*Step 2.* Let Q be a cube, p a real polynomial of degree ≤ n, P_0 = sup_Q|p| > 0, j ≥ 1. Divide Q into 2^{jn} closed cubes Q_i of side 2^{−j}ℓ(Q) with disjoint interiors and centres c_i; Σ_i1_{Q_i} = 1_Q σ-a.e. by Lemma 7.1(c). By Lemma 7.1(d) |p−p(c_i)| ≤ C2^{−j}P_0 on Q_i. So with (7.1) and Cauchy–Schwarz (Σ_iσ(Q_i)^{1/2} ≤ 2^{jn/2}σ(Q)^{1/2})
 ‖T_τ(p1_Q)‖_{L²(w)} ≤ P_0Σ_i‖T_τ1_{Q_i}‖+‖T_τ‖C2^{−j}P_0σ(Q)^{1/2} ≤ P_0σ(Q)^{1/2}{2^{jn/2}(𝒯+C_δ𝒜_2)+C(2^{jn/2}δ^{η_1/2}+2^{−j})‖T_τ‖},
and P_0σ(Q)^{1/2} ≤ C‖p1_Q‖_{L²(σ)} by Lemma 7.1(d). *Choice of the parameters:* first j, depending on ε, n, C_d, so that the term with 2^{−j} is ≤ ½ε‖T_τ‖‖p1_Q‖; then δ, depending on j, ε, n, C_d, so that the term with 2^{jn/2}δ^{η_1/2} is ≤ ½ε‖T_τ‖‖p1_Q‖. ∎

*Proof of Theorem C.* *Sufficiency.* Let A_2+𝒯+𝒯^t < ∞. By Lemma 7.2 𝒜_2 < ∞, and by Lemma 3.2 ‖T_τ‖ < ∞ for each τ. Lemma 4.1, Proposition 7.3 and ‖T_τ^t‖ ≤ √m‖T_τ‖ give ‖T_τ‖ ≤ C_H(1+2C_ε)(𝒜_2+𝒯+𝒯^t)+C_H(1+√m)ε‖T_τ‖. With ε = (2C_H(1+√m))^{−1} the last term is absorbed: ‖T_τ‖ ≤ C(𝒜_2+𝒯+𝒯^t) ≤ C(A_2^{1/2}+𝒯+𝒯^t), C independent of τ.
*Necessity for Stein elliptic k.* 𝒯+𝒯^t ≤ (1+√m)N by (4.1). Let Q be a cube, ℓ = ℓ(Q), Λ = max(2√n,2^{n+2}√nC_0/c_0), Q′ = Q−Λℓe. Then c_Q = c_{Q′}+Λℓe and |k(c_{Q′},c_Q)| ≥ c_0(Λℓ)^{−n}. For x ∈ Q′, y ∈ Q, moving first x to c_{Q′} and then y to c_Q along segments of length ≤ ½√nℓ, on which the distance of the two arguments is ≥ Λℓ−√nℓ ≥ ½Λℓ,
 |k(x,y)−k(c_{Q′},c_Q)| ≤ 2·½√nℓ·C_0(½Λℓ)^{−n−1} = 2^{n+1}√nC_0Λ^{−1}(Λℓ)^{−n} ≤ ½c_0(Λℓ)^{−n}.
So |∫_Qk(x,y)dσ(y)| ≥ ½c_0(Λℓ)^{−n}σ(Q) for x ∈ Q′. Choose τ with a small and b large, so that k_τ = k on Q′×Q. Then N²σ(Q) ≥ ‖T_τ1_Q‖²_{L²(w)} ≥ ¼c_0²(Λℓ)^{−2n}σ(Q)²w(Q′), i.e. σ(Q)w(Q′) ≤ 4c_0^{−2}Λ^{2n}N²|Q|². Since Q ⊂ (2Λ+2)Q′, w(Q) ≤ Cw(Q′) by Lemma 7.1(a). So A_2 ≤ CN². ∎

(Examples of Stein elliptic kernels: a single Riesz transform, e = e_j; iterated Riesz transforms; the Beurling–Ahlfors transform.)

---

## 8. Theorem D1

*Proof.* Let |Ω| ≤ Ω_0 and let Ω have the Lipschitz constant Ω_1. For j ≥ 1 let t_j = 2^{−j}, P_j = 2^{j+3}e_1, ρ_j = 2^{−j−3}t_j^{n+1}, B_j = B(P_j,ρ_j), B′_j = B(P_j+t_jθ_0,ρ_j), and
 σ = Σ_j|B_j|^{−1}1_{B_j}dx, w = Σ_j|B′_j|^{−1}1_{B′_j}dx.
Each bounded set meets finitely many of these balls, so the densities are bounded on bounded sets. All balls have mass 1.
*N < ∞.* Let x ∈ B′_j, y ∈ B_j, v = x−y = t_jθ_0+u, |u| ≤ 2ρ_j ≤ t_j/4. Then |v| ≥ ¾t_j and |v/|v|−θ_0| ≤ 2|u|/t_j ≤ 4ρ_j/t_j. So |k(x,y)| ≤ Ω_1(4ρ_j/t_j)(¾t_j)^{−n} ≤ Cρ_jt_j^{−n−1} ≤ C2^{−j}. Let x ∈ B′_i, y ∈ B_j, i ≠ j. Then |P_i−P_j| ≥ 2^{max(i,j)+2} ≥ 8 and |x−y| ≥ |P_i−P_j|−1 ≥ ½|P_i−P_j|, so |k(x,y)| ≤ Ω_02^n|P_i−P_j|^{−n} ≤ C2^{−n max(i,j)}. As |k_τ| ≤ |k|, the squared Hilbert–Schmidt norm of T_τ is ≤ CΣ_j4^{−j}+CΣ_{i≠j}4^{−n max(i,j)} < ∞, uniformly in τ.
*A_2 = ∞.* The cube of side 4t_j centred at P_j contains B_j∪B′_j, so A_2 ≥ (4t_j)^{−2n} for all j.
*𝒜_2 = ∞.* Let Q be the cube of side 2ρ_j centred at P_j. It contains B_j, and it is disjoint from B′_j, since √nρ_j+ρ_j ≤ (1+√n)2^{−4−n}t_j < t_j. For x ∈ B′_j, ℓ(Q)+|x−c_Q| ≤ 2ρ_j+t_j+ρ_j ≤ 2t_j. So A* ≥ (2t_j)^{−2n} for all j.
*The two special cases.* For k(x,y) = (x_j−y_j)|x−y|^{−n−1}, Ω(θ) = θ_j vanishes at θ_0 ⊥ e_j (n ≥ 2). A continuous real function with mean 0 on the connected set S^{n−1}, n ≥ 2, has a zero. ∎

---

## 9. Theorem D2

*Step 1: signs.* **Lemma 9.1.** For all integers q ≥ 2, D ≥ 0 there is ζ ∈ {−1,1}^q such that for every set 𝒥 ⊂ {1,…,q} of consecutive integers and every real polynomial P of one variable of degree ≤ D: |Σ_{j∈𝒥}ζ_jP(j)|² ≤ 4(D+1)log(4(D+1)q)Σ_{j∈𝒥}P(j)².
*Proof.* Let ζ be uniformly random. For fixed 𝒥 the restrictions of these polynomials to 𝒥 form a space V_𝒥 ⊂ R^𝒥 of dimension ≤ D+1; choose an orthonormal basis b_1, b_2, …. By Hoeffding's inequality P(|⟨ζ,b_i⟩| > t) ≤ 2e^{−t²/2}. There are at most q² sets 𝒥, so with t² = 2log(4(D+1)q²) the probability that |⟨ζ,b_i⟩| > t for some 𝒥, i is at most q²(D+1)·2e^{−t²/2} = ½. For a ζ outside this event the projection of ζ onto V_𝒥 has squared norm ≤ (D+1)t² ≤ 4(D+1)log(4(D+1)q). ∎

*Step 2: one block.* Let φ ∈ C_c^∞(R^n), 0 ≤ φ ≤ 1, φ = 1 for |z| ≤ ¼, φ = 0 for |z| ≥ ½. Let e = (1,…,1)/√n and for q ≥ 2 let y_j = (j/q)e, x_i = (2+i/q)e, 1 ≤ i, j ≤ q,
 k_q(x,y) = q^{−M}Σ_{i,j}ε_iη_jφ(q(x−x_i))φ(q(y−y_j)), ε, η ∈ {−1,1}^q to be chosen.
The functions φ(q(·−y_j)) have disjoint supports up to null sets, so |∂_x^α∂_y^βk_q| ≤ Cq^{−M+|α|+|β|} ≤ C for |α|+|β| ≤ M, C = C(φ,M). On the support of k_q, |x−y| ∈ [1,3]: |x_i−y_j| = 2+(i−j)/q ∈ [1+1/q,3−1/q], and x, y move by at most 1/(2q). Let ρ = 1/(16√nq), 𝒟 = [−ρ,ρ)^n, B_j = y_j+𝒟, B′_i = x_i+𝒟 (so φ(q(·−y_j)) = 1 on B_j), and
 σ_q = q^{M−1}Σ_j|B_j|^{−1}1_{B_j}dx, w_q = q^{M−1}Σ_i|B′_i|^{−1}1_{B′_i}dx.
Let H_τ(r) = χ(r/a)χ(b/r), and T_{q,τ}f(x) = ∫H_τ(|x−y|)k_q(x,y)f(y)dσ_q(y). For x ∈ B′_i
 (9.1) T_{q,τ}f(x) = q^{−1}ε_iΣ_jη_jav_{B_j}[H_τ(|x−·|)f], ‖f‖²_{L²(σ_q)} = q^{M−1}Σ_jav_{B_j}[f²], w_q(R^n) = q^M (av = average with respect to dx).
*Norm without truncation:* if a ≤ ¼, b ≥ 8, then H_τ = 1 on [½,4]. For f = Σ_jη_j1_{B_j}: |T_{q,τ}f| = 1 on ∪B′_i, so ‖T_{q,τ}f‖² = q^M = ‖f‖². So ‖T_{q,τ}‖ ≥ 1.
*Tests.* **Claim:** ε and η can be chosen such that for all τ, all cubes Q and all real polynomials p on R^n of degree ≤ d
 (9.2) ‖T_{q,τ}(p1_Q)‖_{L²(w_q)} ≤ ϑ_q‖p1_Q‖_{L²(σ_q)}, ϑ_q = C(n,d,χ)q^{−1/3}(log q)^{1/2},
and the same for the transposed operator.
Let m = ⌈q^{1/3}⌉ and let η, ε be sign vectors from Lemma 9.1 with D = m+d. Fix τ, Q, p and x ∈ B′_i. *Uniform smoothness of H_τ:* on [½,4] we have |H_τ|+|H_τ′|+|H_τ″| ≤ C(χ) for all τ, because H_τ = 0 there if a ≥ 4 or b ≤ ½; otherwise χ(r/a) is 1 there if a ≤ ¼ and has derivatives bounded by C(χ) if ¼ < a < 4; and χ(b/r) is 1 there if b ≥ 8 and has bounded derivatives if ½ < b < 8. Split the indices j with B_j∩Q ≠ ∅ into 𝒥 = {j: B_j ⊂ Q} and 𝒥′ = {j: B_j∩Q ≠ ∅, B_j ⊄ Q}.
 (i) |𝒥′| ≤ 2n. If j ∈ 𝒥′, B_j is convex and meets Q and its complement, so its closure meets one of the 2n hyperplanes {z_l = c} containing the faces of Q; then |j/(q√n)−c| ≤ ρ. Two different j, j′ for the same hyperplane would give |j−j′| ≤ 2ρq√n = 1/8. By (9.1)-type averages |Σ_{𝒥′}η_jav_{B_j}[H_τ(|x−·|)p1_Q]| ≤ Σ_{𝒥′}av_{B_j}[|p|1_Q] ≤ (2n)^{1/2}(Σ_{𝒥′}av_{B_j}[p²1_Q])^{1/2}.
 (ii) 𝒥 consists of consecutive integers: B_j ⊂ Q iff y_j belongs to the convex set {z: z+𝒟 ⊂ Q}, and the y_j are ordered on a line. For j ∈ 𝒥, av_{B_j}[H_τ(|x−·|)p] = av_{z∈𝒟}[h_z(j/q)p((j/q)e+z)], h_z(s) = H_τ(|x−se−z|), 0 ≤ s ≤ 1. Here |x−se−z| ∈ [½,4] (it differs from 2+i/q−s ∈ [1,3] by at most 2√nρ ≤ 1/8), so h_z ∈ C²([0,1]) with |h_z| ≤ 1, |h_z″| ≤ C(χ). Let 𝔅_mh(s) = Σ_{l=0}^mh(l/m)\binom{m}{l}s^l(1−s)^{m−l} be the Bernstein polynomial; it is linear in h, |𝔅_mh| ≤ sup|h|, and |𝔅_mh−h| ≤ ‖h″‖_∞/(8m) (Taylor's formula and the variance s(1−s)/m ≤ 1/(4m) of the binomial distribution divided by m). Then P(j) = av_{z∈𝒟}[𝔅_mh_z(j/q)p((j/q)e+z)] is a polynomial in j of degree ≤ m+d, |P(j)|² ≤ av_{B_j}[p²], and |av_{B_j}[H_τ(|x−·|)p]−P(j)| ≤ Cm^{−1}av_{B_j}[|p|]. By Lemma 9.1 and Cauchy–Schwarz
 |Σ_{j∈𝒥}η_jav_{B_j}[H_τ(|x−·|)p]| ≤ [(4(m+d+1)log(4(m+d+1)q))^{1/2}+Cm^{−1}q^{1/2}](Σ_{j∈𝒥}av_{B_j}[p²])^{1/2} ≤ C(n,d,χ)q^{1/6}(log q)^{1/2}(Σ_{j∈𝒥}av_{B_j}[p²])^{1/2}.
By (9.1), |T_{q,τ}(p1_Q)(x)| ≤ Cq^{−1}q^{1/6}(log q)^{1/2}(Σ_jav_{B_j}[p²1_Q])^{1/2} on ∪B′_i, and ‖T_{q,τ}(p1_Q)‖²_{L²(w_q)} ≤ q^M·C²q^{−2+1/3}log q·q^{−(M−1)}‖p1_Q‖²_{L²(σ_q)} = C²q^{−2/3}log q‖p1_Q‖²_{L²(σ_q)}. This is (9.2). The transposed operator has for y ∈ B_j the form q^{−1}η_jΣ_iε_iav_{B′_i}[H_τ(|·−y|)g], and the same argument applies with x_i = (2+i/q)e instead of y_j and ε instead of η.
*Boundedness on L²(dx):* |k_q| ≤ q^{−M} ≤ 1, and the supports in x and in y have measure ≤ C(n)q·q^{−n} ≤ C(n). So the Hilbert–Schmidt norm on L²(dx) is ≤ C(n).

*Step 3: superposition.* Let λ_l = l and choose q_l ≥ 2 with lϑ_{q_l} ≤ 1, l = 1, 2, …. Let P_l = 20l e_1 and
 k(x,y) = Σ_lk_{q_l}(x−P_l,y−P_l), σ = Σ_lλ_lσ_{q_l}(·−P_l), w = Σ_lλ_lw_{q_l}(·−P_l).
The l-th term of k lives on (P_l+B(0,4))×(P_l+B(0,4)), and these balls are pairwise disjoint. So k ∈ C^∞, supp k ⊂ {1 ≤ |x−y| ≤ 3}, the derivative bounds hold with the same constant, and ∫k(x,y)f(y)dy is an orthogonal sum of operators with norms ≤ C(n) on L²(dx). The densities of σ, w are bounded on bounded sets. Let T_τ be the operator with kernel k_τ and σ. On the l-th block (translated back) T_τf = λ_lT_{q_l,τ}f_l, f_l(y) = f(y+P_l), and the norms in L²(w), L²(σ) carry the factor λ_l^{1/2}. Hence
 ‖T_τf‖²_{L²(w)} = Σ_lλ_l³‖T_{q_l,τ}f_l‖²_{L²(w_{q_l})}, ‖f‖²_{L²(σ)} = Σ_lλ_l‖f_l‖²_{L²(σ_{q_l})}.
*N = ∞:* for a ≤ ¼, b ≥ 8 the l-th block gives ‖T_τ‖ ≥ λ_l‖T_{q_l,τ}‖ ≥ l for every l. *Tests:* if f = p1_Q, then f_l = p(·+P_l)1_{Q−P_l}, again a polynomial of degree ≤ d times the indicator of a cube, so by (9.2) ‖T_τ(p1_Q)‖² ≤ Σ_lλ_l³ϑ_{q_l}²‖f_l‖² ≤ Σ_lλ_l‖f_l‖² = ‖p1_Q‖²_{L²(σ)}. So B_d ≤ 1, and in the same way B_d^t ≤ 1. ∎

*Remark.* In this example 𝒜_2 = ∞, as (H) requires for d ≥ n, M ≥ n+1: a cube Q_l that contains the l-th block of σ and not that of w has σ(Q_l) = λ_lq_l^M, and w has the mass λ_lq_l^M at distance ≤ C. So A* ≥ cλ_l²q_l^{2M}.

---

## 10. Edge cases and sanity checks
- *Common atoms:* all statements in Section 3 are about pairs x ≠ y; k_τ(x,x) = 0.
- *Order of the choices.* A: Λ, then nothing is absorbed. B: θ = 1/100 is fixed; nothing is absorbed. C: C_H from (H); ε; j; δ; the absorption uses ‖T_τ‖ < ∞ for each fixed τ (Lemma 3.2).
- *σ = 0 or w = 0:* all quantities are 0.
- *Two atoms (check of B):* σ = δ_0, w = δ_t, t > 0. Then N = sup_τ|k_τ(t,0)| = |k(t,0)| ∼ 1/t; 𝒜_2 ∼ 1/t (intervals shrinking to one of the atoms); and the test on the interval [0,t] gives 𝒯 = |k(t,0)|. All quantities are comparable, as Theorem B requires.
- *Numerics* (`code_A/`, not used in the proof). `check_signs.py`: test ratios of the block of Step 2 (atomic version) for d = 0, 1, 2, q = 25–200 and seven truncations, some of which cut through the support: they decrease like the bound (maximum times q^{1/3}(log q)^{−1/2} between 0.48 and 0.80). `check_line.py`: random search for large values of B_1/(𝒜_2+𝒯) (Proposition 6.1) and of N/(𝒜_2+𝒯+𝒯^t) (Theorem B, with atomic measures, untruncated) for 1/(x−y), for (1+0.9 sin(6 log|x−y|))/(x−y) and for a non-odd elliptic kernel, 3, 5, 8 atoms per measure: no growth with the number of atoms; the largest values found were 0.49, 0.64, 0.62 for the first ratio and 0.36, 0.43, 0.41 for the second.

## 11. Match with the sheet
*Verbatim:* "For such operators no 'real variable' necessary and sufficient condition is known"; "find a necessary and sufficient condition on the weights u and v such that a Calderón–Zygmund operator T: L^p(u) → L^p(v) is bounded". *Restatement:* characterize, by conditions of Muckenhoupt/Sawyer type, the pairs of measures for which T(·σ): L^p(σ) → L^p(ω) is bounded, for the Hilbert transform, the Riesz transforms, or a general CZO; and find an analogue of the Cotlar–Sadosky criterion.
*Answered (conditionally on (H)), p = 2:* non-degenerate smooth kernels on the line (tests on intervals); non-degenerate smooth kernels in R^n, e.g. Beurling–Ahlfors (tests on polynomials times indicators); smooth Stein elliptic kernels and doubling measures (tests on cubes). D1 and D2 show that for a general kernel neither "A_2 and tests" (A_2 is not necessary) nor "tests" (not sufficient) can be a characterization, so the restatement should be about non-degenerate kernels.
*Open:* p ≠ 2; indicator tests for non-degenerate kernels in R^n, n ≥ 2, and arbitrary measures (for the vector of Riesz transforms this is Theorem 1.1 of arXiv:2612.32079); degenerate kernels and arbitrary measures (e.g. one Riesz transform); the Cotlar–Sadosky analogue; and (H) needs an independent check.

## 12. Literature, novelty and credit
- (H): Li–Shen–Volberg–Wick, arXiv:2612.32079v1 (19 December 2026). The paper states Theorem 3.1 as a tool for the Riesz transforms; it does not state A, B or C.
- *Before B:* E. T. Sawyer, C.-Y. Shen, I. Uriarte-Tuero, arXiv:1607.06071v3, Theorem 5: T1 theorem on the line for kernels that are elliptic *and gradient elliptic*. Page 4: without gradient ellipticity "either the T1 theorem fails, or its proof requires a completely new idea"; their flattened Hilbert transform is covered by Theorem B, if its kernel satisfies the bounds for the second derivatives (it is smooth; they require standard estimates).
- *Before C:* M. Alexis, E. T. Sawyer, I. Uriarte-Tuero, J. Funct. Anal. 285 (2023), no. 11, 110139 (cited on the sheet), announced the T1 theorem for smooth CZOs and doubling measures; *Corrigendum*, J. Funct. Anal. 287 (2024), no. 8, 110531 (bibliographic data only seen), and arXiv:2111.06277v5 (read): the weak-type (2,2) inequality is now a hypothesis (Corollary 4). v5, Introduction: the T1 conjecture "has only been shown to hold for the Hilbert transform … and certain perturbations"; "there is no known counterexample". M. Alexis, J. L. Luna-Garcia, E. T. Sawyer, arXiv:2309.03743v2 (October 2024), Section 5: the T1 theorem for doubling measures "is conjectured to hold [for] the larger class of Stein elliptic Calderón–Zygmund operators". For the vector Riesz transforms and doubling measures it was known (Lacey–Wick, arXiv:1312.6163).
- The step from indicators to polynomials for doubling measures (Proposition 7.3) is in the spirit of E. T. Sawyer, *T1 testing implies Tp polynomial testing*, arXiv:1907.10734; proved here directly.
- *D1, D2:* elementary; not found stated. D2 is not in conflict with the conjecture quoted above, because 𝒜_2 = ∞ in the example.
Searches (21 December 2026): arXiv abs:"two weight" AND abs:elliptic (6), abs:"two weight" AND cat:math.CA (241; the 40 newest), abs:"T1 theorem" AND abs:"two weight" since 2024 (2), the 2024–2026 papers of the authors above; web (1 query). Verdict: A, B, C: NEW AS FAR AS WE CAN TELL, short corollaries of (H); D1, D2: elementary remarks.

## 13. Where an auditor should attack
1. The quotation of (H): in particular that no hypothesis of the preprint is lost in the special case d = n, t ≡ 0, and that its tests are over all cubes and all polynomials of degree ≤ n.
2. Lemma 4.1: constants uniform in τ (a, b arbitrary, also b < 4a).
3. Proposition 6.1: (b), (c), and that F_near vanishes outside I; the use of the *local* test ‖1_JT_τ1_J‖ only.
4. Lemma 3.3 when σ({z}) > 0 or w({z}) > 0.
5. Proposition 5.1, Step 2 (covering of the off-diagonal set by separated pairs of dyadic cubes).
6. Proposition 7.3: the order j, then δ, and that ‖T_τ‖ < ∞.
7. Theorem D2: (9.2) for truncations that cut through the support of k, and |𝒥′| ≤ 2n.

## 14. Proposed sheet text (LaTeX)

```latex
\item \emph{$p=2$, arbitrary measures (December 2026, unrefereed).} Li, Shen, Volberg and Wick \cite{LSVW} prove the two-weight $T1$ theorem for the vector of Riesz
transforms and arbitrary Radon measures (tests on indicators of cubes). Their Theorem~3.1 bounds every operator with a smooth kernel by the one-tailed $A_2$ constants and
tests on $p\mathbf 1_Q$, $\deg p\le n$. \emph{Corollaries (this project, conditional on that theorem):} (a) for kernels with $|k(x,y)|\ge c|x-y|^{-n}$ (e.g.\ Beurling--Ahlfors)
these conditions are necessary and sufficient; (b) for $n=1$ and all such kernels tests on indicators of intervals are enough; (c) for doubling measures, all smooth kernels
and all $n$, the classical $A_2$ condition and tests on indicators of cubes are sufficient, and necessary for Stein elliptic kernels.
\item \emph{Correction.} The $T1$ theorem for general smooth operators and doubling weights announced in \cite{AST23} was weakened by a corrigendum
(J.~Funct.\ Anal.\ \textbf{287} (2024), 110531): the weak-type inequality is an additional hypothesis there. Corollary (c) gives the original statement, conditionally.
\item \emph{Limits.} If a homogeneous kernel vanishes in some direction (e.g.\ one Riesz transform, $n\ge2$), the $A_2$ condition is not necessary; and there are smooth kernels,
bounded on $L^2(dx)$, for which all tests on $p\mathbf 1_Q$, $\deg p\le d$, are bounded but the operator is not. So a characterization by $A_2$ and tests can only be expected for
non-degenerate kernels.
\item \emph{Open.} $p\ne2$; indicator tests for non-degenerate kernels other than the Riesz vector in $\mathbb R^n$, $n\ge2$; degenerate kernels; a Cotlar--Sadosky criterion.
```
Bibliography: [LSVW] J. Li, C.-Y. Shen, A. Volberg, B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (2026), preprint.

## 15. Errata after the audit (22 December 2026)
No statement and no argument of Sections 1–10 changes. Corrections of wording and credits (hostile audit A, Sections 6, 8 and 12; blind reconstruction A, Section 10):
- E1. Sections 2, 11, 13: the proof of (H) has now been re-derived by two readers of this project (`catalog/recheck/sweep2_A.md`, block N017; `catalog/recheck/second_check_N017.md`, complete check of the whole preprint); no gap was found. The source is still an unrefereed preprint, so A, B, C remain conditional on (H).
- E2. Section 1, (H): the proof in the preprint uses only dyadic cubes with null boundary, so tests on closed cubes suffice. For d = n, t ≡ 0 the space 𝒫(Q) of the preprint is the space of all real polynomials of degree ≤ n, and its 𝒜_2 is the quantity of Section 1.
- E3. Sections 12, 14 (corrigendum): the version of 2022/2023 (arXiv:2111.06277v4, Theorem 1; J. Funct. Anal. 285 (2023), 110139) is Theorem C for smooth kernels. An error was found in its Lemma 4. In the corrected version (arXiv:2111.06277v5, Theorem 2, Corollary 4, Remark 8; corrigendum J. Funct. Anal. 287 (2024), 110531) one of the two cube tests is replaced by tests on all measurable subsets of cubes, or by the weak-type (2,2) inequality. Theorem C (p = 2) was also stated in arXiv:2308.15739v1–v2 (Theorem 1) and restricted to the vector of Riesz transforms from v3 on.
- E4. Section 8 (D1): known in substance. E. T. Sawyer, C.-Y. Shen, I. Uriarte-Tuero, arXiv:1310.4484v3, Remark 1: σ, w on the x-axis of the plane, second Riesz transform zero.
- E5. Section 7 (Prop. 7.3) and the necessity of A_2 for Stein elliptic kernels are known in substance: E. T. Sawyer, arXiv:1907.10734v2, Theorem 3; arXiv:2111.06277v4, Lemma 10 (independent of the erroneous Lemma 4). For n = 1 the reduction to indicators with the normalization sup_Q|p|·σ(Q)^{1/2} is Lemma 2 of arXiv:1907.10734; Prop. 6.1 has the stronger normalization ‖p1_Q‖_{L²(σ)}, which (H) needs.
- E6. Section 14, item *Limits*: "for arbitrary measures … can only be expected for non-degenerate kernels" (for doubling measures one elliptic direction is enough, by C).
- E7. Section 12: two manuscripts cited in the preprint as submitted (two-weight Cauchy integrals on Lipschitz graphs; rank-one Dunkl–Riesz transforms) are not public; an overlap with special cases of B cannot be excluded.
- E8. Section 9: a simpler example, with one kernel and one pair of measures for all d and all orders of smoothness, is in Section 7 of `blind_reconstruction_A.md`.
- E9. In Theorem A the term 𝒜_2 is redundant: Step 1 of the proof of Prop. 5.1 uses N only through the full test on 1_Q, so 𝒜_2 ≤ C(B_0+B_0^t) and N ∼ B_n+B_n^t (remark of the auditor, hostile audit A, Section 5; not yet checked by a second reader).
