Curated by Paata Ivanisvili

# Hostile audit of n213_VG_audit_version (N213, heat smoothing): (1) GAUSS_constructor_A.md, (2) constructor_V.md

**Verdict. (1): the main theorem is VALID, the text VALID WITH FIXES. (2): all statements VALID as they are stated (S4 is conditional), two remarks to be corrected.** No gap in a proof, no wrong statement found.

Read: (1) md5 444873e83ee7b5fcb810672bbffde553, (2) md5 7354d26472efda7d115a691f856b3675. Started 30 December 2026, 11:57 PT, finished 30 December 2026, 12:21 PT. No blind reconstruction was read. The steps that text (1) quotes from [W] (Lemma 4, the ∂̄-estimate, Section 6.3) I derived myself, without reading [W].

| Statement | Verdict |
|---|---|
| (1) **Theorem G** (a), (b): rate 2d/p, all p ≥ 2, n, d, finite combinations | **VALID** |
| (1) **Theorem G′**: σ ↦ log N*_σ(f) convex | **VALID** |
| (1) Lemmas 1–5, identities (5.1), (5.2) | VALID |
| (1) Corollary on vector values | VALID (issue 3 cosmetic: complex Gaussians) |
| (1) Sharpness of 2/p | VALID WITH FIXES: the quoted theorem does it, already for n = 1; the passage to L^p was missing (issues 1, 2) |
| (1) Proposed text for the sheet ("every f") | VALID WITH FIXES (needs issue 1); the sheet has its own text, item (xii) |
| (2) S1, four-point inequality (Lemma 3, B ≠ B′ and B = B′) | VALID |
| (2) S2, 𝒮(g) ≥ 0 for all flip generators, with Lemmas 1, 2, 4 | VALID |
| (2) S3, **Theorem A**: t ↦ log‖R_t : L^q → L²(F)‖ convex, all F ≥ 0, q > 2 | **VALID**, unconditional |
| (2) S4, Theorem B under (POS_λ) | VALID as a conditional theorem; (POS_λ) is not proved and is false for fixed λ and large n according to the text |
| (2) S5, Proposition C | VALID, given the theorem of Heilman and Ivanisvili for exponents < 2 |

Text (1) proves the analogue of the conjecture in Gauss space for p ≥ 2 completely, with the best constant. Text (2) proves nothing about the conjecture on the cube; it says so.

**Relation to the branch** (commit ca58843e7, read at the end of this audit). Theorem G is already item (xii) of the sheet, and paper/heat-smoothing-gauss-space is final. I compared only the statement of its Theorem 1.1, Sections 4.1–4.2 and the credits: issues 1–4 below are already right there. They concern the frozen text only. For the sheet two short additions remain, see Section 5.

## 1. The attacks asked for (text 1)

| Attack | Result |
|---|---|
| Existence of K_0 | On B_R the unit ball {N_{σ,R} ≤ 1} is a normal family, closed under locally uniform limits (Fatou), and ℓ_R sees only \|x\| < R/2. So a maximizer exists. Correct. |
| Uniqueness of K_0 | Not used. The bound sup_I m_R → 0 is for all maximizers. |
| Regularity of K_0 at ∂B_R | Not used: K_0 is only holomorphic in B_R; the ∂̄-problem is solved on B_{R′}, R′ < R, and a cut-off at distance ½ to 1 from ∂B_R costs C√m_R. |
| Second derivative in σ with K_0 frozen | N* is never differentiated. One uses K_z = K_0+zK_1 at the time σ_0+Re z and circle means; log\|ℓ_R(K_z)\| is harmonic near 0. Only the density ν_σ on a bounded set is differentiated. Correct. |
| Zeros of K_0, Lemma 4 | \|1+ζ\|^{2s}−1−2sRe ζ = O(\|ζ\|²) for all ζ, because 1 < 2s < 2. So only ∫\|K_1\|²\|K_0\|^{2s−2}dν < ∞ is needed. Correct. |
| Zeros of K_0, Lemma 5 | With \|K_0\|²+ε the extra curvature is (1−s)ε\|∂_jK_0\|²/(\|K_0\|²+ε)²; tested with h = χK_0 it gives δ_j(ε) → 0, dominated by \|∂_jK_0\|²\|K_0\|^{2s−2} ∈ L¹_loc. Its sign is good in the lower bound for the curvature. Correct. |
| σ → 0 | Only two one-sided facts are used: ϕ ≤ 0 and ϕ(σ) ≥ −(p/2)kσ−Cσ². No derivative of ϕ at 0 is assumed. Correct. |
| σ → ∞ | \|∫KH_αdγ\| = e^{−2\|α\|σ}\|∫K·conj(H_α)dν_σ\|, exact. Correct. |
| Entire functions or polynomials | N* is a supremum over entire functions. The lower bound in 6.2 uses K(rζ), r < 1, and no density of polynomials. Correct. |
| Infinite combinations | Missing in the text; true, proof in issue 1. |
| Is 2/p best possible? | Yes. Cortooms, Theorem 5 (read completely): his example lives on the Gaussian line, F_d = F_0−e^{−βx²/2}P, ratio 2/p+O((log(d+1)/d)^{1/2}). |

## 2. The deciding steps of text (1), own derivation

**(a) Logic.** ϕ = log N*_σ(f), ‖f‖_p = 1, k = Re∫|f|^{p−2}f̄Nf. Lemma 1: ϕ ≤ 0. Lemma 2: ϕ ≥ −(p/2)kσ−Cσ² near 0. Lemma 3: ϕ ≤ C−dσ. Convexity on (0,∞) gives ϕ(σ) ≥ −(p/2)kσ for all σ, hence d ≤ (p/2)k. Nothing else is used.

**(b) The constant a = p/2 in Lemma 2.** In J′ the coefficient of U = |K|² is s−a(2s−1), and it vanishes exactly for a = p/2. Test with Φ = e^{λx}, λ real: ‖e^{−aσN}Φ‖_{L^{p′}(ν_σ)} ≤ ‖Φ‖_{p′} means 1+(p/2)(e^{2σ}−1) ≤ e^{2aσ}; for a = p/2 this is Bernoulli's inequality with equality to first order at σ = 0. So a cannot be smaller, and this is where 2/p comes from.

**(c) Lemma 5.** Weight φ = (1−s)log(|K_0|²+ε)+ψ, φ_{jk̄} ≥ c_0δ_{jk}, u the minimal solution of ∂̄u = α = K_0∂̄ψ_τ. For smooth β in Dom ∂̄* the Morrey–Kohn–Hörmander formula gives ‖∂̄β‖²+‖∂̄*β‖² ≥ Σ‖∂̄_kβ_j‖²+c_0‖β‖², and the graph norm density gives ‖u‖² ≤ sup_β{2Re⟨α,β⟩−c_0‖β‖²−Σ_j‖∂̄_jβ_j‖²}. Since ∂̄_jα_j = c_0qK_0 with a constant q, β = α/c_0+β′ turns the bracket into ‖α‖²/c_0−nq²‖K_0‖²+ΣQ_j(β′_j). The supremum of Q_j is q²⟨T*h,(T*T+c_0)^{−1}T*h⟩ up to O(√m), T = ∂̄_j, h = χK_0, and [T,T*] = φ_{jj̄}, Th = O(√m) give ‖T*h‖² = c_0‖h‖²+O(m)+o(1); by Jensen it is ≤ q²/2+O(√m). So ‖u‖² ≤ ‖α‖²/c_0−(n/2)q²+C√m, and by (5.1) this is exactly what Λ ≤ C√m needs. The constant depends on n, s, I only. Two facts make it work: 1−s > 0, that is p′ < 2 (for p′ > 2 the sign of the extra curvature is wrong; this agrees with the counterexamples for exponents < 2), and the vanishing of h on the zeros of K_0. For s = 1 on ℂⁿ there is equality (ψ_τK_0 has Landau levels 0, 1, 2, and level 2 contributes (n/2)q²).

**(d) From circle means to convexity.** If a continuous function g satisfies limsup_{r→0} r^{−2}(mean of g(σ_0+r cos θ)−g(σ_0)) > 0 at every interior point, it is convex: otherwise g−L has an interior maximum for some affine L. This is applied to ϕ_R+B_Rσ² with B_R → 0.

**(e) Consistency.** The lifting torus → Gauss space of the sheet, with b → p′/2, turns the constant 2/p into (p′/2)(2/p) = 1/(p−1) on the torus, the constant of [W] in flat space.

**(f) Numerics** (n213_VG_audit_hostile_code/). `line_test.py`: Cortooms' functions, p = 2.5, 3, 4, 6, 10, d up to 200: ratio always > 2/p, tending to 2/p (p = 4: 1.41, .88, .77, .61, .547, .526 for d = 1, 2, 5, 20, 80, 200). `convexity_test.py`: log N*_σ(f) computed for n = 1 and four pairs (p,f): slopes increase from about −(p/2)k to −d. `cube_test.py`: Lemma 3 of text (2) in 1500 and Theorem A in 500 random cases, no violation.
`radial_family_test.py`: near-extremal functions in every dimension, f = Δ^jg_a/g_1 (g_a the density of N(0,a I_n), d = 2j, exact flow e^{−tN}f = e^{−dt}f_{a_t}), n = 1, 2, 10, 50, 200, 1000, d = 2, …, 800, p = 2.5, 4, 10: (k/d)/(2/p) ≥ 1.022 in all cases, tending to 1 for fixed n (p = 4, n = 2: .860, .682, .591, .539, .519 for d = 2, 10, 40, 200, 800; bound .5). `dimension_test.py`: (A) a second check of the sharpness, independent of Cortooms' functions, with the functions f = g_a^{(d)}/g_1 on the line from item (xii) of the sheet: p = 4: .749, .630, .560, .527, .516 for d = 5, 20, 100, 400, 1500; p = 2.5: .8188 (bound .8) and p = 6: .3475 (bound .3333) at d = 1500; (B), (C) descent over radial functions in ℝⁿ and complex polynomials on ℝ², p = 4: no value below .76. The minima in (B), (C) are only upper estimates of the true minimum in a window of degrees.

## 3. Text (2), what was recomputed

- Lemma 1: compactness of {D ≥ 0, ‖ρ_D‖_{q/2} ≤ 1}; the one-sided derivative also at points with ρ_D = 0 (q > 2); (q/2−1)r = q/2.
- Lemma 2: T*v = ΛG; a_1, a_2; (log‖·‖)″ = ‖a_1‖²+⟨a_2,v⟩−2⟨a_1,v⟩² = 2‖A‖²−2⟨A,v⟩²−‖Z‖²+⟨𝒩g,𝒩G⟩−2⟨h,𝒩G⟩, A = 𝒩_vv+Z; (1.1) is used for u = 𝒩g−h of both signs and comes from the vector-valued maximum; h gives (1/q)𝒮(g).
- Lemma 3: 4t = (g^q/2)[α(ρ)β(ρ′)+α(ρ′)β(ρ)]; in the sum over an orbit the coefficients of PQ, PQ^m, P^mQ^m are 2c_1, 2c_2, 2c_3; c_j(1) = 0 and c_j′ has the sign of κ−1. Correct for all m > 1.
- Theorem A: w > 0, ker(M_w−S) is spanned by one positive function; 𝒩+εN, ε → 0; continuity at t = 0 because Θ_r(𝖡) > 0.
- Theorem B: (i) ½−1/q = 1/p; (ii) needs λ ≥ 1; F(ζ) = P_ζM_fP_ζ is divisible by ζ^d; (iii) f²g = |f|^{(p+2)/2}; x^{1+s}y^{1−s}+x^{1−s}y^{1+s} ≥ 2xy.
- Proposition C: Θ_r(|φ⟩⟨φ|) = ‖φ‖²_{q′} by Hölder, q′/(2−q′) = r.

## 4. Corrections, with the exact places

**Issue 1** (to be fixed). Text (1), Section 1, line 22. Theorem G is stated for finite combinations, but the text for the sheet says "every f", and the sharpness needs functions that are not polynomials.

Old: `(b) follows from (a) by (d/dt)‖f_t‖_p^p = −p Re∫|f_t|^{p−2}f̄_tNf_t. For p = 2 use orthogonality. From now on p > 2.`

New: `(b) follows from (a) by (d/dt)‖f_t‖_p^p = −p Re∫|f_t|^{p−2}f̄_tNf_t. For p = 2 use orthogonality. From now on p > 2.
**Extension to L^p(γ).** (b) holds for every f ∈ L^p(γ) that is orthogonal to all polynomials of degree < d, and (a) for every such f in the domain of N in L^p(γ). *Proof.* Let Q_d be the orthogonal projection onto the polynomials of degree < d. It is bounded on L^p(γ), because all H_α are in L^{p′}(γ). Polynomials are dense in L^p(γ); if g_j are polynomials with g_j → f, then f_j = g_j−Q_dg_j → f−Q_df = f, and (b) holds for f_j. It passes to the limit, because e^{−tN} is a contraction on L^p(γ). If f is in the domain of N, then ‖e^{−tN}f‖_p^p has at t = 0+ the derivative −p Re∫|f|^{p−2}f̄Nf dγ, and (b) gives (a). ∎ The same holds for values in a Hilbert space.`

**Issue 2** (to be fixed). Text (1), Section 1, Sharpness, line 18. The quoted theorem was not checked in the text. I read it with its proof: it is on the Gaussian line. The remark on d = 1 avoids a wrong reading of "best constant".

Old: `> **Sharpness.** 2/p is best possible (all n and d together): the upper bound 2/p for the constant in Gauss space is [Cor26, Theorem 5] (quoted here from the hostile audit of [W], issue 1; not rechecked). So the best constant in Gauss space is exactly 2/p.`

New: `> **Sharpness.** 2/p is best possible as a constant for all d, already for n = 1. By the proof of [Cor26, Theorem 5] there is for every d ≥ 1 a real function F_d ≠ 0 on the line, in the domain of N in L^p(γ) and orthogonal to all polynomials of degree < d, with ∫|F_d|^{p−2}F_dNF_d dγ ≤ (2/p+C_p(log(d+1)/d)^{1/2})·d·∫|F_d|^p dγ. By the extension to L^p(γ) below, no constant > 2/p is possible in (a) or (b). For a fixed d the best rate can be larger than 2d/p: for d = 1 and real f the rate (2p−2)/(p²−2p+2) is known (Heilman, Mossel and Oleszkiewicz).`

**Issue 3** (cosmetic). Text (1), Section 8, remark 4, line 103. For complex coefficients v_i and real g_i the law depends on v.

Old: `A separable Hilbert space is a subspace of L^p(μ), μ Gaussian: v ↦ Σ_iv_ig_i, E|Σv_ig_i|^p = c_p|v|^p.`

New: `A separable Hilbert space is a subspace of L^p(μ), μ Gaussian: v ↦ Σ_iv_ig_i, E|Σv_ig_i|^p = c_p|v|^p (with complex Gaussian g_i if the scalars are complex).`

**Issue 4** (to be fixed (credit)). Text (1), Section 12, line 115. The case n = 1 is known without the sharp constant.

Old: `No source for the constant 2/p as a lower bound was found in the project files; no new search was made.`

New: `For n = 1 the linear rate is known for all 1 < p < ∞, with a constant that is not specified, and in all dimensions for analytic polynomials (Eskenazis and Ivanisvili, Sharp growth of the Ornstein–Uhlenbeck operator on Gaussian tail spaces, arXiv:2011.01359, Corollary 2). For d = 1 see Heilman, Mossel and Oleszkiewicz. For 1 < p < 2 the linear rate is false in high dimension (Heilman and Ivanisvili, arXiv:2612.36345). No source for the linear rate in all dimensions for p > 2 was found.`

**Issue 5** (cosmetic). Text (2), Section 2, after Lemma 3, line 54. For B = B′ the term is positive unless g = g∘s_B.

Old: `(Equality for all pairs holds for product functions g(x) = Πg_i(x_i) and B, B' single coordinates.)`

New: `(For product functions g(x) = Πg_i(x_i) and two different single coordinates B, B' there is equality.)`

**Issue 6** (to be fixed (remark only)). Text (2), Section 4, Remark 1, line 83. Lemma 2 allows every 𝒩_v, but step (ii) needs the decay on the left.

Old: `On the left any self-adjoint 𝒩_v is allowed.`

New: `On the left any self-adjoint 𝒩_v ≥ N that commutes with N is allowed; then ⟨NR,R⟩ is replaced by ⟨𝒩_vR,R⟩. (Lemma 2 alone needs no condition on 𝒩_v.)`

**For the record.** Text (1) is complete only together with [W]: Lemma 4 and the steps [W, 5.4], [W, 5.5], [W, 6.3] are used for the measures ν_σ and are not written out there.

## 5. What is known, what is new, what stays open

*Known:* the rate cd for n = 1, all 1 < p < ∞, constant not specified, and for analytic polynomials in all dimensions (Eskenazis, Ivanisvili, arXiv:2011.01359); d = 1 (Cattiaux; Cattiaux, Guillin, Roberto; Heilman, Mossel, Oleszkiewicz, for real f with the constant (2p−2)/(p²−2p+2) ≥ 2/p); d/(log d)² for all d and p ≥ 2 on the cube, hence in Gauss space, and the upper bound 2/p (Cortooms, arXiv:2612.03357); false for 1 < p < 2 in high dimension (Heilman, Ivanisvili, arXiv:2612.36345). *New, as far as a short search shows:* the linear rate in all dimensions for p > 2, the constant 2/p, Theorem G′, and Theorem A of text (2). For the method the sheet credits Berndtsson and Berndtsson–Păun; this is right. Theorem G′ is not a special case of their theorems, which need a weight that is plurisubharmonic in all variables together: for −log ν_σ the Levi form in the direction of the parameter, after subtraction of the mixed terms, is −(n/8)(1+2τ)²q² < 0, q = 1/(τ(1+τ)) (checked by computer algebra). The gain (n/2)q² in Lemma 5 compensates exactly this.

*Sheet, item (xii), two optional additions* (file of md5 26c45d11…, each old text occurs once):

Line 249. The item is stated for polynomials, but both known proofs of the optimality use functions that are not polynomials. Old: `The constant $\frac2p$ is best possible for all $d$ together, already for $m=1$` New: `By approximation the first inequality holds for all $f\in L^p$ of the Gaussian measure that are orthogonal to all polynomials of degree less than $d$. The constant $\frac2p$ is best possible for all $d$ together, already for $m=1$`

Line 251. For complex f_j real Gaussian g_j are not enough (compare f_1 = 1, f_2 = i with f_1 = f_2 = 1). Old: `where the $g_j$ are independent Gaussian variables` New: `where the $g_j$ are independent standard complex Gaussian variables`

*Text (2) and the sheet.* No statement of text (2) is on the sheet. Its function m is not the function M_f of item (xiii), and the counterexample there does not apply to it: for f = x_1⋯x_n we have S_σ = e^{−2nσ}P_{2(λ−1)σ}, so m(σ) = −nσ for every λ ≥ 1. Worth keeping: Theorem A (unconditional) and Lemma 3. Theorem B should be quoted only together with the remark that (POS_λ) fails for fixed λ and large n.

*Open:* the conjecture on the cube for p > 2. Theorem G does not imply it, and text (2) needs (POS_λ).

*Not checked:* the numerical statements on (POS_λ) in Section 6 of text (2); the construction in Remark 8.1 of text (1) (not used; its arithmetic (2/p′)/(p−1) = 2/p is right); [W] itself; the final paper apart from the places named above.

DONE
