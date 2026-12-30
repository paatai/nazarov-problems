Curated by Paata Ivanisvili

# Blind reconstruction A (N149): one critical point of any order, regular polygons, zeros of any multiplicity at ±2

Started 2026-12-29, 11:22 AM PT. Sources used: `blind_statements_A.md`, the sheet N149, papers I and II (`paper/jacobi-higher-order-szego`, `paper/jacobi-higher-order-szego-2`), standard literature. Not opened: `constructor_A.md`, `audit_*`, `catalog/recheck/sweep_2026_12_29_older/`. No hint was used. (For completeness: at the start, before I had read the rules closely, I also displayed the file `MAIN_READY.txt` of this folder. It contains only a one-line list of the names of the claims, nothing about proofs.)

## Status

| Claim | Status |
|---|---|
| Proposition (coercivity), circle | **PROVED** (own proof complete): Sections 1–5 |
| Proposition, line | **PROVED** (own proof complete): Sections 1, 4, 6, 7 |
| Theorem A | **PROVED**: Section 5 |
| Theorem B | **PROVED**: Section 8 |
| Corollary | **PROVED**: Section 5; for even m the weight is not ≥ 0 outside [−2,2], see the remark there |
| Theorem C | **PROVED**: Section 9 |

No claim is false. No hint was used. The proofs use the facts (F1)–(F4) of Section 0, which are quoted from papers I and II and from the literature, and standard theorems (Rakhmanov, Wiener's lemma, Montel, the Herglotz representation, Gagliardo–Nirenberg with proof). The computations in Section 10 are checks only. Section 12 contains a by-product that was not asked for (an exact local condition for *every* weight on the circle, with proof); it needs its own audit and literature search.

First complete version: 2026-12-29, 1:50 PM PT. All steps were re-read once after the first writing.

## Idea of the proof

1. *Abstract coercivity theorem* (Section 1). Let E(u) = ∫𝓛(u, …, u^{(M)})dx be homogeneous under u ↦ λ^ν u(λx), nonnegative on compactly supported functions, and *rigid*: if E(v_j) → 0, then v_j can only have the local weak limit 0. Then E(u) ≥ c∫(|u^{(M)}|² + |u|^p)dx. Proof: the one-sided value functions V_± (infimum of the energy over all continuations to the right or left) turn the density into a nonnegative, additive one. The line is cut into cells of scale-invariant size 1. In a cell with small modified energy V_+ + V_− is almost critical along the trajectory; since it is homogeneous, it is almost 0. So u, restricted to the cell, extends to a compactly supported function on the line with almost no energy, and rigidity gives a contradiction.
2. *Scaling limit* (Sections 2 and 7). The symbols of the homogeneous parts of H vanish at the critical tuples to the order that scaling predicts. On the circle this follows from H ≤ ∫W|𝔟|²dm, on the line from the circle by the Miura transformation. The scaling limit E is nonnegative and is bounded from below by scattering data.
3. *Rigidity* (Sections 3 and 7). If |a| = 1 almost everywhere (and there are no bound states), then the two half-line Schur functions (Weyl functions) at every point of the cell are determined, and the potential is 0 in the cell. Nothing is assumed about the potential outside the cell.
4. *From E to H* (Section 4). A small sequence is a sum of slow waves and a rest. H minus the limit energy is small relative to the two-sided quantity (Gagliardo–Nirenberg; every additional derivative gains a factor δ_0).
5. Theorems A, B and the Corollary follow by truncation (Sections 5 and 8). Theorem C: a slowly varying q acts at the interior zero as a gauge potential, so the k-th *covariant* derivative of the amplitude counts, not the k-th derivative (Section 9).

## 0. Conventions and quoted facts

**Conventions.** ℓ^p = ℓ^p(ℤ), (Sx)_n = x_{n+1}, 𝕋 = ℝ/2πℤ, dm = dφ/2π, z = e^{iθ} on the circle. x̂(φ) = Σ_n x_n e^{iφn}, so x_n = ∫x̂(φ)e^{−iφn}dm and S has the symbol e^{−iφ}. The wave e^{−iθn} has the *frequency* θ. For u on ℝ: û(ξ) = ∫u(x)e^{iξx}dx. C, c > 0 are constants that may change; what they depend on is said when it matters. "Smooth" is C^∞.

**Forms.** Let s ≥ 2. We use two types of forms of degree s.

* Type (C) (circle): s = 2j, complex sequences, T(x) = Σ_{n∈ℤ}Σ_{l∈F} c_l Π_{i≤j} x̄_{n+l_i} Π_{i>j} x_{n+l_i}, F ⊂ ℤ^s finite. Signs: ε_i = −1 for i ≤ j, ε_i = +1 for i > j.
* Type (R) (line): real sequences, T(x) = Σ_nΣ_{l∈F}(c_l + (−1)^n c'_l) Π_i x_{n+l_i}. Signs: all ε_i = +1.

For a function y write y^{♯} = ȳ in the places with ε_i = −1 and y^{♯} = y in the others. With x^♯_n = ∫x̂^♯(φ)e^{−iε_iφn}dm we get T(x) = ∫σ(φ_1, …, φ_s)Π_i x̂^♯(φ_i), the integral with respect to normalized Haar measure over the *resonance set* {Σε_iφ_i ≡ 0 mod 2π}, for type (R) plus a second integral over {Σφ_i ≡ π}, with the *symbol* σ = Σ_l c_l e^{−iΣε_iφ_il_i} (with c'_l on the second set). We always choose the symbol symmetric (under permutations of the first j and of the last j variables for (C), under all permutations for (R)). By Hölder's inequality |T(x)| ≤ C Π‖x‖_{r_i} for the multilinear form, if Σ1/r_i ≥ 1.

**Quoted facts.** "II" is paper II, "sheet" is the sheet N149.

**(F1)** [II, Section "Local terms", formula eq:Hint, and Step 1 in the proof of lem:frozen] Let W ≥ 0 be a trigonometric polynomial, W ≢ 0, deg W ≤ L. For finitely supported α with |α_n| < 1 let M_n(z) be the matrix (1−|α_n|²)^{−1/2}·[[z, α_n],[ᾱ_n z, 1]], T the product of the M_n in the order of increasing n over an interval that contains the support, and (𝔟, 𝔞)^T = T·(0,1)^T. Then |𝔞|² − |𝔟|² = 1 for |z| = 1, and
H_W(α) = −∫W log(1−|f|²)dm = ∫W log|𝔞|²dm = ∫W log(1+|𝔟|²)dm ≥ 0,
where f is the Schur function of α. Moreover H_W(α) = Σ_n h(α_n, …, α_{n+L}) with a function h that is real-analytic for |α_i| < 1. The Taylor series gives H_W = Σ_{j≥1}H_{2j}, where H_{2j} is a form of type (C) of degree 2j, H_2(α) = ∫W|α̂|²dm, and for each J
|H_W(α) − Σ_{j≤J}H_{2j}(α)| ≤ C_J‖α‖_{2J+2}^{2J+2} if ‖α‖_∞ ≤ ½.

**(F2)** [II, lem:trunc] Let w, α belong to a probability measure on the circle with infinite support, α_n → 0, W as in (F1), n_0 ≥ 0, α^{(R)} = α·1_{[n_0,R)}. Then ∫W log w dm > −∞ if and only if sup_R H_W(α^{(R)}) < ∞.

**(F3)** [II, Section 5, lem:HA and the text after it] Let A ≥ 0 be a polynomial, A ≢ 0. For finitely supported real x with x_{2n} > −2 let J_x be the two-sided Jacobi matrix with p_n = 1 + x_{2n}/2, q_n = x_{2n+1}, and H_A(x) = Σ_k t_k(J_x). Then (a) H_A(x) ≥ 0; (b) if p_n → 1, q_n → 0, |dj_j| ≤ 1 for j ≥ 2n_0 and x^{(n)} = dj·1_{[2n_0,2n)}, then Λ_A(J) < ∞ if and only if sup_n H_A(x^{(n)}) < ∞; (c) if J ∈ 𝒥, Λ_A(J) < ∞ and 0 ≤ Ã ≤ CA near [−2,2], Ã a polynomial, Ã ≥ 0 on ℝ, then Λ_Ã(J) < ∞; (d) if J ∈ 𝒥 and Λ_A(J) < ∞, then p_n → 1, q_n → 0. The Taylor series at 0 is H_A = Σ_{s≥2}H_s with forms H_s of type (R), H_2(x) = ½∫A(2cos φ)|x̂|²dm, and |H_A(x) − Σ_{s≤J}H_s(x)| ≤ C_J‖x‖_{J+1}^{J+1} if ‖x‖_∞ ≤ 1. For a half-line matrix J that differs from the free one in finitely many coefficients Λ_A(J) = Σ_k t_k(J) [NPVY, formula (10), quoted in II].

**(F4)** [II, lem:ger] Γ is the map given by the Geronimus relations. Let W_A(θ) = 4sin²θ·A(2cos θ). For real α ∈ ℓ² with small ‖α‖_∞: H_A(Γ(α)) = ½H_{W_A}(α). For real α = (α_n)_{n≥0}, |α_n| < 1: Λ_A(J(α)) < ∞ if and only if ∫W_A log w dθ > −∞; the proof of the second statement uses only that A ≥ 0 on [−2,2] and that Λ_A(J(α)) is given by the integral alone.

## 1. An abstract coercivity theorem

### 1.1 Setting

Let V be a finite-dimensional real Euclidean space, M ≥ 1 and ν ≥ 1 integers,
D = 2ν + 2M, κ = D − 1, p = D/ν > 2.
For an interval I let H^M(I) = H^M(I; V), and let H^M_c be the set of the u ∈ H^M(ℝ; V) with compact support. For u ∈ H^M(I) the *jet* z_u(x) = (u(x), u'(x), …, u^{(M−1)}(x)) ∈ V^M is a continuous function of x. Let

𝓛(u)(x) = Q(u^{(M)}(x)) + L_1(z_u(x)),

where Q is a positive definite quadratic form on V and L_1 is a real polynomial on V^M all of whose monomials have the weight D, if the components of z_i are given the weight ν + i. For an interval I

E(u; I) = ∫_I 𝓛(u)dx, N(u; I) = ∫_I(|u^{(M)}|² + |u|^p)dx, E(u) = E(u; ℝ), N(u) = N(u; ℝ).

A monomial of degree at most 2 in the components of the z_i, i ≤ M − 1, has weight at most 2(ν+M−1) < D. So L_1 has only monomials of degree ≥ 3. For u ∈ H^M(ℝ) the functions u^{(i)}, i ≤ M − 1, are in L² ∩ L^∞, with norms at most C‖u‖_{H^M}. Hence E and N are finite and continuous on H^M(ℝ).

*Scaling.* For λ > 0 let u_λ(x) = λ^ν u(λx) and Λ_λ(z_0, …, z_{M−1}) = (λ^ν z_0, λ^{ν+1}z_1, …, λ^{ν+M−1}z_{M−1}). Then z_{u_λ}(x) = Λ_λ z_u(λx) and 𝓛(u_λ)(x) = λ^D 𝓛(u)(λx), and |u_λ|^p, |u_λ^{(M)}|² scale in the same way. So for every interval I
(1.1) E(u_λ; λ^{−1}I) = λ^κ E(u; I), N(u_λ; λ^{−1}I) = λ^κ N(u; I).

**Theorem 1.** Assume
(P) E(u) ≥ 0 for all u ∈ H^M_c;
(R) if v_j ∈ H^M_c, E(v_j) → 0, and the restrictions v_j|_{[0,1]} converge weakly in H^M(0,1) to a function u, then u = 0.
Then there is c > 0 with E(u) ≥ cN(u) for all u ∈ H^M(ℝ; V).

### 1.2 Value functions

Fix η_0, …, η_{M−1} ∈ C_c^∞(−¼, ¼) with η_i^{(l)}(0) = δ_{il} (for example x^i/i! times a cut-off that is 1 near 0). For z ∈ V^M let w_z = Σ z_iη_i; this function has the jet z at 0. Put

V_+(z) = inf{E(u; [0,∞)) : u ∈ H^M_c, z_u(0) = z}, V_−(z) = inf{E(u; (−∞,0]) : u ∈ H^M_c, z_u(0) = z}.

(V1) *V_± are finite and bounded on bounded sets.* With u = w_z we get V_+(z) ≤ E(w_z; [0,∞)). If u is as in the definition of V_+, let ũ = w_z on (−∞,0] and ũ = u on [0,∞). The jets agree at 0, so ũ ∈ H^M_c, and (P) gives E(u; [0,∞)) ≥ −E(w_z; (−∞,0]). So V_+(z) ≥ −E(w_z; (−∞,0]). The same for V_−.

(V2) *P_0(z) := V_+(z) + V_−(z) ≥ 0.* Glue nearly optimal functions for V_+ and V_− at 0 and use (P). In the same way V_±(0) = 0: V_+(0) ≤ 0 by u = 0, and a function with jet 0 at 0, restricted to [0,∞) and continued by 0, is in H^M_c, so its energy is ≥ 0.

(V3) *V_±(Λ_λ z) = λ^κ V_±(z)*, by (1.1) with I = [0,∞) or (−∞,0]. With |z|_h = max_i|z_i|^{1/(ν+i)} we have |Λ_λ z|_h = λ|z|_h; so (V1) and (V3) give |V_±(z)| ≤ C|z|_h^κ. In particular V_±(z) → 0 as z → 0.

For a compact interval [a,b] and u ∈ H^M([a,b]) let

e^+(u; [a,b]) = E(u; [a,b]) + V_+(z_u(b)) − V_+(z_u(a)), e^−(u; [a,b]) = E(u; [a,b]) + V_−(z_u(a)) − V_−(z_u(b)).

(V4) *e^± ≥ 0.* Continue u to the right of b by a function that is nearly optimal for V_+(z_u(b)) (translated by b). This is a continuation of the jet z_u(a) to the right of a, so V_+(z_u(a)) ≤ E(u; [a,b]) + V_+(z_u(b)). The same for e^−, to the left.

(V5) *Additivity and monotonicity.* If a < b < d, then e^±(u; [a,d]) = e^±(u; [a,b]) + e^±(u; [b,d]). With (V4): e^±(u; I') ≤ e^±(u; I) for I' ⊂ I.

(V6) *Scaling:* e^±(u_λ; λ^{−1}I) = λ^κ e^±(u; I), by (1.1) and (V3). (All these quantities are also invariant under translations.)

### 1.3 Proof of Theorem 1

Since H^M_c is dense in H^M(ℝ) and E, N are continuous there, it is enough to consider u ∈ H^M_c. Assume that no c > 0 exists. Then for every j ∈ ℕ there is U_j ∈ H^M_c, U_j ≠ 0, with E(U_j) < N(U_j)/j.

**Step 1 (cells).** Let U = U_j and a_0 = inf supp U. If a_{i−1} is defined and U is not 0 almost everywhere on [a_{i−1},∞), let a_i > a_{i−1} be the smallest number with
(a_i − a_{i−1})^κ N(U; [a_{i−1}, a_i]) = 1.
It exists: s ↦ (s − a_{i−1})^κ N(U; [a_{i−1}, s]) is continuous, 0 at s = a_{i−1}, nondecreasing, and tends to ∞. The construction stops after finitely many steps: otherwise Σ_i(a_i − a_{i−1})^{−κ} = Σ_i N(U; [a_{i−1}, a_i]) ≤ N(U) < ∞, so a_i − a_{i−1} → ∞, and a_i passes the right end of supp U. Let a_n be the last point. So U = 0 on (−∞, a_0] and on [a_n, ∞), and the jets of U at a_0 and a_n are 0. With the cells I_i = [a_{i−1}, a_i], (V5) and V_±(0) = 0 we get
Σ_i N(U; I_i) = N(U), Σ_i e^+(U; I_i) = E(U; [a_0,a_n]) = E(U), Σ_i e^−(U; I_i) = E(U).
Hence Σ_i(e^+ + e^−)(U; I_i) = 2E(U) ≤ (2/j)Σ_i N(U; I_i), and there is a cell I = [a, a+ℓ] with (e^+ + e^−)(U; I) ≤ (2/j)N(U; I) = (2/j)ℓ^{−κ}. Let u_j(x) = ℓ^ν U(a + ℓx) for 0 ≤ x ≤ 1. By (1.1) and (V6)

(1.2) N(u_j; [0,1]) = 1, e^+(u_j; [0,1]) ≤ ε_j, e^−(u_j; [0,1]) ≤ ε_j, ε_j := 2/j.

(1.2) gives ‖u_j^{(M)}‖_{L²(0,1)} ≤ 1 and ‖u_j‖_{L²(0,1)} ≤ ‖u_j‖_{L^p(0,1)} ≤ 1, so ‖u_j‖_{H^M(0,1)} ≤ C, and the jets of u_j are bounded on [0,1], uniformly in j.

**Step 2 (V_+ + V_− is almost 0 along u_j).** Let z_j = z_{u_j}(½) and z^0_j = z_{u_j}(0), z^1_j = z_{u_j}(1). We show
(1.3) 0 ≤ P_0(z_j) ≤ Cε_j^{1/2}.

By (V5) e^+(u_j; [½,1]) ≤ ε_j and e^−(u_j; [0,½]) ≤ ε_j, that is E(u_j; [½,1]) + V_+(z^1_j) ≤ V_+(z_j) + ε_j and E(u_j; [0,½]) + V_−(z^0_j) ≤ V_−(z_j) + ε_j. The sum is
(1.4) E(u_j; [0,1]) + V_+(z^1_j) + V_−(z^0_j) ≤ P_0(z_j) + 2ε_j.

Let φ(x) = Σ_i y_iη_i(x − ½) with y ∈ V^M, |y| ≤ 1. So φ ∈ C_c^∞(0,1) has the jet y at ½. Since the jets of u_j and the L² norm of u_j^{(M)} are bounded, Taylor's formula for the polynomial 𝓛 gives
(1.5) |E(u_j ± φ; [0,1]) − E(u_j; [0,1]) ∓ λ_j(φ)| ≤ C|y|²,
where λ_j(φ) is the derivative of E(·; [0,1]) at u_j in the direction φ, and C does not depend on j. The jets of u_j − φ at 0 and 1 are those of u_j. So (V4) for u_j − φ and (1.2) for u_j give
E(u_j − φ; [0,1]) ≥ V_+(z^0_j) − V_+(z^1_j) = E(u_j; [0,1]) − e^+(u_j; [0,1]) ≥ E(u_j; [0,1]) − ε_j,
and with (1.5) λ_j(φ) ≤ ε_j + C|y|². Hence
(1.6) E(u_j + φ; [0,1]) ≤ E(u_j; [0,1]) + ε_j + 2C|y|².

Now u_j + φ on [½,1], followed by a continuation of the jet z^1_j to the right, is a continuation of the jet z_j + y; and the same to the left. So V_+(z_j + y) ≤ E(u_j + φ; [½,1]) + V_+(z^1_j) and V_−(z_j + y) ≤ E(u_j + φ; [0,½]) + V_−(z^0_j). We add these inequalities and use (1.6) and (1.4):
(1.7) P_0(z_j + y) ≤ P_0(z_j) + 3ε_j + 2C|y|² (|y| ≤ 1).

Choose y = Λ_λz_j − z_j with λ = 1 + ε_j^{1/2}. Since z_j is bounded, |y| ≤ Cε_j^{1/2}, and |y| ≤ 1 for large j. By (V3) and (1.7) λ^κP_0(z_j) ≤ P_0(z_j) + C'ε_j. As P_0(z_j) ≥ 0 and λ^κ ≥ 1 + κε_j^{1/2}, we get κε_j^{1/2}P_0(z_j) ≤ C'ε_j. This is (1.3).

**Step 3 (a function with almost no energy).** Let v_j = u_j on [0,1]; to the right of 1 let v_j be a continuation of the jet z^1_j with energy at most V_+(z^1_j) + ε_j, and to the left of 0 a continuation of the jet z^0_j with energy at most V_−(z^0_j) + ε_j. Then v_j ∈ H^M_c, and by (1.4) and (1.3)
E(v_j) ≤ E(u_j; [0,1]) + V_+(z^1_j) + V_−(z^0_j) + 2ε_j ≤ P_0(z_j) + 4ε_j → 0.
Pass to a subsequence for which v_j|_{[0,1]} = u_j converges weakly in H^M(0,1). By (R) the limit is 0.

**Step 4 (contradiction).** The embedding of H^M(0,1) into C^{M−1}([0,1]) is compact, so the jets of u_j tend to 0 uniformly on [0,1]. Hence ∫_0^1L_1(z_{u_j})dx → 0, ∫_0^1|u_j|^pdx → 0, and V_+(z^0_j), V_+(z^1_j) → 0 by (V3). By (1.2) E(u_j; [0,1]) ≤ V_+(z^0_j) − V_+(z^1_j) + ε_j. So limsup ∫_0^1Q(u_j^{(M)})dx ≤ 0, and since Q is positive definite, ∫_0^1|u_j^{(M)}|²dx → 0. So N(u_j; [0,1]) → 0, in contradiction to (1.2). ∎

*Example.* M = 1, ν = 1, V = ℂ, 𝓛 = |u'|²+|u|⁴ (one critical point with m = 1): V_±(z) = ⅔|z|³, attained in the limit by the solutions of u' = ∓|u|u, and e^±(u; I) = ∫_I|u' ± |u|u|²dx. For larger M the value functions are not explicit here, but only (V1)–(V6) are needed. (For the discrete functional on the circle they are explicit, see Section 12.)

*Remark.* The only properties of the energy that are used are locality, homogeneity, E ≥ 0, and (R). In (R) nothing is assumed about the v_j outside [0,1], where they may be large; this is why the criterion |a| → 1, which is formulated with scattering data at each point (Sections 3 and 7), is the right tool.

## 2. The circle: waves with slowly varying amplitudes

Fix N ≥ 1, m ≥ 1, θ_0 ∈ ℝ and put
W(θ) = (1 − cos N(θ−θ_0))^m, ω = e^{iNθ_0}, θ_k = θ_0 + 2πk/N (k ∈ ℤ_N), Θ = {θ_k}, w_0 = (N²/2)^m.
Then W = 2^{−m}|z^N − ω|^{2m}, the zeros of W are the points of Θ, and W(θ_k + x) = w_0x^{2m} + O(x^{2m+2}). For ζ = (ζ_k)_{k∈ℤ_N} ∈ C_c^∞(ℝ; ℂ^N) and t > 0 let
(2.1) α^t_n = t Σ_k ζ_k(tn)e^{−iθ_kn}.
Let 𝔞_t, 𝔟_t belong to α^t as in (F1). We consider t ≤ t_0, where t_0 ≤ 1 is so small that ‖α^t‖_∞ ≤ ½.

**Lemma 2.1.** For every integer r ≥ 0 there is C with ∫|z^N − ω|^{2r}|𝔟_t|²dm ≤ Ct^{2r+1} for 0 < t ≤ t_0. The same C can be used for all sζ, 0 ≤ s ≤ 1, in place of ζ. In particular 0 ≤ H_W(α^t) ≤ Ct^{2m+1}.

*Proof.* Put D_n = diag(z^n, 1). Then D_nM_nD_{n+1}^{−1} = (1−|α_n|²)^{−1/2}[[1, α_nz^n],[ᾱ_nz^{−n}, 1]] for |z| = 1. Multiplying out the product we get, up to a factor z^{n_1} of modulus 1,
𝔟_t = ρ Σ_{j odd} Σ_{n_1<n_2<…<n_j} α_{n_1}ᾱ_{n_2}α_{n_3}⋯α_{n_j} z^{n_1−n_2+n_3−…+n_j}, ρ = Π(1−|α_n|²)^{−1/2},
because an entry (1,2) of the product arises from an odd number of off-diagonal entries which alternate, beginning and ending with an α. Since −log(1−y) ≤ 2y for 0 ≤ y ≤ ½, ρ ≤ exp(Σ|α^t_n|²) ≤ C (there are at most C/t non-zero terms of size at most Ct²).

Let 𝒯_j(l) be the set of the n_1 < … < n_j with n_1 − n_2 + … + n_j = l. As j is odd, n ↦ n + N(1,…,1) maps 𝒯_j(l) onto 𝒯_j(l+N). Insert (2.1). The coefficient of z^l in 𝔟_t is ρΣ_jc_l^{(j)} with
c^{(j)}_l = t^j Σ_{k_1,…,k_j} Σ_{n∈𝒯_j(l)} e^{−i(θ_{k_1}n_1−θ_{k_2}n_2+…+θ_{k_j}n_j)} g_k(tn), g_k(y) = ζ_{k_1}(y_1)·conj ζ_{k_2}(y_2)⋯ζ_{k_j}(y_j).
If all n_i are increased by N, the exponential is multiplied by e^{−iN(θ_{k_1}−θ_{k_2}+…+θ_{k_j})} = e^{−iNθ_0} = ω̄, because Nθ_k ≡ Nθ_0 and the alternating sum has an odd number of terms. Hence
c^{(j)}_{l−N} − ωc^{(j)}_l = −t^j Σ_kΣ_{n∈𝒯_j(l−N)} e^{−i(…)}[g_k(tn + tN(1,…,1)) − g_k(tn)].
The left side is the contribution of degree j to the coefficient of z^l in (z^N − ω)𝔟_t (without the factor ρ). Repeating this r times we see that the coefficient of z^l in (z^N − ω)^r𝔟_t is ρΣ_j(±1)t^jΣ_kΣ_{n∈𝒯_j(l−rN)}e^{−i(…)}(Δ^rg_k)(tn), where Δg(y) = g(y + tN(1,…,1)) − g(y).

Let supp ζ_k ⊂ [−X, X] and B = max(1, max_{k,i≤r}‖ζ_k^{(i)}‖_∞). By the mean value theorem |Δ^rg_k| ≤ (tN)^r sup|((1,…,1)·∇)^rg_k| ≤ (tN)^r j^r B^j. Only n with all tn_i ∈ [−X−rN, X] count. Such an n ∈ 𝒯_j(l−rN) is determined by n_2 < … < n_j, so their number is at most binom(C/t, j−1) ≤ (C/t)^{j−1}/(j−1)!. Therefore the coefficient of z^l is at most
C Σ_j t^j N^j (tN)^r j^r B^j (C/t)^{j−1}/(j−1)! ≤ C't^{r+1}.
It is 0 unless |l| ≤ C/t, because the alternating sum lies between n_1 and n_j. By Parseval ∫|z^N−ω|^{2r}|𝔟_t|²dm ≤ C t^{2r+2}·t^{−1}. The constants are monotone in B, so they can be used for sζ as well. Finally H_W(α^t) = ∫W log(1+|𝔟_t|²)dm ≤ 2^{−m}∫|z^N−ω|^{2m}|𝔟_t|²dm. ∎

**Symbols near critical tuples.** Let T be a form of degree s with symbol σ. A *critical tuple* is a point θ_𝐤 = (θ_{k_1}, …, θ_{k_s}) of the resonance set with all coordinates in Θ. Near it we use the coordinates ξ ∈ Π = {ξ ∈ ℝ^s : Σε_iξ_i = 0}, φ = θ_𝐤 + ξ, and we write σ_{𝐤,d}(ξ) for the homogeneous part of degree d of the Taylor series of σ(θ_𝐤 + ξ), ξ ∈ Π. Let
(2.2) 𝔅_{𝐤,d}(ζ) = (2π)^{1−s}∫_Π σ_{𝐤,d}(ξ)Π_i ζ̂^♯_{k_i}(ξ_i)dξ (dξ = dξ_1⋯dξ_{s−1}).
If σ_{𝐤,d}(ξ) = Σ_{|γ|=d}k_γΠ(−iε_iξ_i)^{γ_i} on Π, then, since ζ^♯(x) = (2π)^{−1}∫ζ̂^♯(ξ)e^{−iε_iξx}dξ,
(2.3) 𝔅_{𝐤,d}(ζ) = ∫_ℝ Σ_{|γ|=d}k_γ Π_i ∂^{γ_i}ζ^♯_{k_i}(x)dx.

**Lemma 2.2 (two facts about forms).**
(a) *Let T be a form of degree s of type (C). For ζ ∈ C_c^∞(ℝ;ℂ^N) and α^t as in (2.1), for every d_0*
T(α^t) = Σ_{d=0}^{d_0} t^{s−1+d} Σ_𝐤𝔅_{𝐤,d}(ζ) + O(t^{s+d_0}) (t → 0), *the inner sum over the critical tuples.*
(b) *Fix d. If Σ_𝐤𝔅_{𝐤,d}(ζ) = 0 for all ζ ∈ C_c^∞(ℝ;ℂ^N), then σ_{𝐤,d} = 0 for every critical tuple.*
*The same holds for type (R) with Θ = {0,π}, real ζ = (ζ_0, ζ_π) ∈ C_c^∞(ℝ;ℝ²) and the sequences tζ_0(tn) + (−1)^ntζ_π(tn); the critical tuples are then all 𝐤 ∈ {0,π}^s, and θ_𝐤 lies in {Σφ_i ≡ 0} or in {Σφ_i ≡ π}.*

*Proof.* (a) T(α^t) is the sum over all 𝐤 ∈ (ℤ_N)^s of t^sΣ_n e^{−iη_𝐤n}G^t_𝐤(tn), where η_𝐤 = Σε_iθ_{k_i} and G^t_𝐤(x) = Σ_{l∈F}c_l e^{−iΣε_iθ_{k_i}l_i}Π_iζ^♯_{k_i}(x + tl_i) is smooth in (t,x), with supports in a fixed compact set. By Poisson's formula Σ_ne^{−iηn}G^t(tn) is O(t^K) for every K if η ∉ 2πℤ, and t^{−1}∫G^t dx + O(t^K) if η ∈ 2πℤ. In the second case we expand G^t in powers of t: the coefficient of t^d is Σ_{|γ|=d}Σ_lc_le^{−iΣε_iθ_{k_i}l_i}Π_i(l_i^{γ_i}/γ_i!)∂^{γ_i}ζ^♯_{k_i}(x). On the other hand σ(θ_𝐤+ξ) = Σ_lc_le^{−iΣε_i(θ_{k_i}+ξ_i)l_i}, whose part of degree d is Σ_{|γ|=d}Σ_lc_le^{−iΣε_iθ_{k_i}l_i}Π(−iε_iξ_il_i)^{γ_i}/γ_i!. Compare with (2.3). For type (R) the terms with c'_l are treated in the same way, with the additional factor (−1)^n = e^{−iπn}.

(b) Let 𝔗(ζ^1, …, ζ^s) be the multilinear form with 𝔗(ζ,…,ζ) = Σ_𝐤𝔅_{𝐤,d}(ζ) which one gets from (2.2) by using ζ^i in the i-th factor; for type (C) it is antilinear in the first j and linear in the other arguments. Since σ is symmetric, 𝔗 is symmetric in the first j and in the last j arguments. Insert ζ = Σ_ic_iζ^i with c_i ∈ ℂ. The coefficient of c̄_1⋯c̄_jc_{j+1}⋯c_{2j} in this polynomial, which vanishes identically, is (j!)²𝔗(ζ^1,…,ζ^s). So 𝔗 = 0. (Type (R): real c_i, factor s!, and by linearity 𝔗 = 0 also for complex-valued functions.) Now fix a critical tuple 𝐤 and ξ^0 ∈ Π, and let ζ^i have only the component with the index k_i, equal to χ(δx)e^{−iξ^0_ix}, where 0 ≤ χ ∈ C_c^∞(ℝ), χ ≢ 0, δ > 0. Only the tuple 𝐤 contributes to 𝔗, and by (2.3)
0 = ∫Σ_γk_γΠ_i∂^{γ_i}(χ(δx)e^{−iξ_i^0x})^♯dx = σ_{𝐤,d}(ξ^0)∫χ(δx)^sdx + O(1) (δ → 0),
because Σε_iξ^0_i = 0, and every derivative that falls on χ(δx) gives a factor δ, while the support has length O(1/δ). As ∫χ(δx)^sdx = c/δ, σ_{𝐤,d}(ξ^0) = 0. ∎

**Lemma 2.3 (orders of vanishing, limit energy).** *Let 1 ≤ j ≤ m. The symbol of H_{2j} vanishes at every critical tuple at least to the order 2m+2−2j. For ζ ∈ C_c^∞(ℝ;ℂ^N) the limit*
(2.4) E(ζ) := lim_{t→0}t^{−(2m+1)}H_W(α^t) = Σ_{j=1}^{m+1}Σ_𝐤𝔅^{(2j)}_{𝐤,2m+2−2j}(ζ) ≥ 0
*exists. Here 𝔅^{(2j)} belongs to H_{2j}. The part with j = 1 is w_0Σ_k‖ζ_k^{(m)}‖²_{L²(ℝ)}.*

*Proof.* By Lemma 2.1 and (F1), uniformly for 0 ≤ s ≤ 1,
Σ_{j=1}^m s^{2j}H_{2j}(α^t) = H_W(sα^t) + O(‖α^t‖_{2m+2}^{2m+2}) = O(t^{2m+1}),
since Σ_n|α^t_n|^{2m+2} ≤ Ct^{2m+2}·t^{−1}. A polynomial in s² of degree m that is at most Ct^{2m+1} on [0,1] has coefficients O(t^{2m+1}). So H_{2j}(α^t) = O(t^{2m+1}) for j ≤ m and all ζ. In the expansion of Lemma 2.2(a) with s = 2j the coefficients of t^{2j−1+d} with 2j−1+d < 2m+1 must vanish, that is Σ_𝐤𝔅^{(2j)}_{𝐤,d}(ζ) = 0 for d < 2m+2−2j and all ζ. By Lemma 2.2(b) the first statement follows. Now Lemma 2.2(a) gives H_{2j}(α^t) = t^{2m+1}Σ_𝐤𝔅^{(2j)}_{𝐤,2m+2−2j}(ζ) + O(t^{2m+2}) for 1 ≤ j ≤ m+1, and the terms of degree at least 2m+4 are O(‖α^t‖_{2m+4}^{2m+4}) = O(t^{2m+3}). This is (2.4); E ≥ 0 because H_W ≥ 0. The symbol of H_2 on {φ_1 ≡ φ_2} is W(φ_1), and its part of degree 2m at θ_k is w_0ξ^{2m}. ∎

**Lemma 2.4 (reduction of exponents).** *Let s ≥ 2, d ≥ 1, Π = {ξ ∈ ℝ^s : Σε_iξ_i = 0}. On Π every monomial ξ^γ with |γ| = d is a linear combination of monomials ξ^{γ'} with |γ'| = d and γ'_i ≤ ⌈d/2⌉ for all i.*

*Proof.* Let γ_1 = max γ_i ≥ ⌈d/2⌉ + 1. Replace one factor ξ_1 by −ε_1Σ_{i≥2}ε_iξ_i. In the new monomials the first exponent is γ_1 − 1, and the others are at most d − γ_1 + 1 ≤ d − ⌈d/2⌉ ≤ ⌈d/2⌉. Repeat this until the first exponent is ⌈d/2⌉. ∎

**Corollary 2.5.** *The functional E in (2.4) has the form of Section 1.1 with V = ℂ^N, ν = 1, M = m, so D = 2m+2, κ = 2m+1, p = 2m+2, and Q(y) = w_0|y|²; it satisfies (P).*

*Proof.* By (2.3) the part with j ≥ 2 of E is ∫L_1dx with a polynomial L_1 in the derivatives of the ζ_k and of their conjugates, whose monomials have 2j factors and 2m+2−2j derivatives, that is weight 2m+2. By Lemma 2.4 we may assume that no factor has more than ⌈(2m+2−2j)/2⌉ = m+1−j ≤ m−1 derivatives. (𝔅 depends only on σ_{𝐤,d} on Π.) As E is real, we may replace L_1 by its real part. So E, first defined on C_c^∞, extends to H^m_c by the formula of Section 1.1. For v ∈ H_c^m the convolutions v^ε with a mollifier are in C_c^∞, they have supports in a fixed compact set, and v^ε → v in H^m. So E(v) = lim E(v^ε) ≥ 0. ∎

**The Zakharov–Shabat system.** For q ∈ L¹(ℝ;ℂ) with compact support and ξ ∈ ℝ let Y = (b_x, a_x)^T be the solution of
(2.5) b_x' = −q(x)e^{iξx}a_x, a_x' = −q̄(x)e^{−iξx}b_x, (b_x, a_x) = (0,1) for large x.
(Here ' = d/dx.) Then |a_x|² − |b_x|² = 1, and a(ξ;q) := a_x for x near −∞. So |a(ξ;q)| ≥ 1. If q_j → q in L¹ with supports in a fixed compact set, then a(ξ;q_j) → a(ξ;q) locally uniformly in ξ.

**Lemma 2.6.** *For ζ ∈ C_c^∞(ℝ;ℂ^N)*
E(ζ) = (w_0/2π)Σ_k∫_ℝξ^{2m}log|a(ξ;ζ_k)|²dξ, *and for ζ ∈ H_c^m(ℝ;ℂ^N)* E(ζ) ≥ (w_0/2π)Σ_k∫_ℝξ^{2m}log|a(ξ;ζ_k)|²dξ.

*Proof.* (i) *|𝔞_t(e^{i(θ_k+tξ)})| → |a(ξ;ζ_k)| as t → 0, uniformly for |ξ| ≤ X.* With the matrices D_n of Lemma 2.1 and z = e^{i(θ_k+tξ)}, D_nM_nD_{n+1}^{−1} = (1+O(t²))(I + tA_n), where A_n has the off-diagonal entries e_n and ē_n, e_n = Σ_jζ_j(tn)e^{i(θ_k−θ_j)n}e^{iξtn}. Let Ā_n be the matrix with ζ_k(tn)e^{iξtn} in place of e_n, and let B_n be the matrix with the off-diagonal entries f_n, f̄_n, f_n = Σ_{j≠k}ζ_j(tn)e^{iξtn}e^{i(θ_k−θ_j)n}/(1 − e^{i(θ_k−θ_j)}). Then B_n = O(1) and B_n − B_{n+1} = A_n − Ā_n + O(t). So with G_n = I + tB_n
G_n^{−1}(I + tA_n)G_{n+1} = I + tA_n − tB_n + tB_{n+1} + O(t²) = I + tĀ_n + O(t²).
As G_n = I outside the support of α^t, the product of the D_nM_nD_{n+1}^{−1} is equal to Π(I + tĀ_n + O(t²)). It has O(1/t) factors different from I, and as t → 0 it converges to the value at −∞ of the solution matrix of Y' = −[[0, ζ_ke^{iξx}],[ζ̄_ke^{−iξx}, 0]]Y, Y = I for large x (Euler's method, with an additional error O(t²) in each of O(1/t) steps), uniformly for |ξ| ≤ X. The entry (2,2) gives the claim.

(ii) Let R_X = {θ : dist(θ, Θ) ≤ tX}. On R_X we have, with θ = θ_k + tξ, W(θ) = t^{2m}(w_0ξ^{2m} + O(t²)) and dm = t dξ/2π. So (i) gives
t^{−(2m+1)}∫_{R_X}W log|𝔞_t|²dm → (w_0/2π)Σ_k∫_{|ξ|≤X}ξ^{2m}log|a(ξ;ζ_k)|²dξ.
Outside R_X we have |z^N − ω| = 2|sin(N(θ−θ_0)/2)| ≥ c·tX. So by Lemma 2.1 with r = m+1
∫_{𝕋∖R_X}W log(1+|𝔟_t|²)dm ≤ 2^{−m}∫_{𝕋∖R_X}|z^N−ω|^{2m}|𝔟_t|²dm ≤ C(tX)^{−2}∫|z^N−ω|^{2m+2}|𝔟_t|²dm ≤ CX^{−2}t^{2m+1}.
Let t → 0 and then X → ∞. This proves the first formula.

(iii) For ζ ∈ H^m_c let ζ^ε be mollified functions. Then E(ζ^ε) → E(ζ) and a(ξ;ζ_k^ε) → a(ξ;ζ_k) for all ξ, and Fatou's lemma gives the inequality. ∎

## 3. The circle: rigidity and coercivity of the limit energy

**Half-line Schur functions.** Let q ∈ C_c(ℝ;ℂ), let (b_x, a_x) be as in (2.5), and let (c_x, d_x) be the solution of
c_x' = q̄(x)e^{−iξx}d_x, d_x' = q(x)e^{iξx}c_x, (c_x, d_x) = (0,1) for x near −∞.
By (2.5) (c_xb_x + d_xa_x)' = 0. At −∞ this is a(ξ;q). So for all x
(3.1) a(ξ;q) = c_xb_x + d_xa_x.
Put B = e^{−iξx}b_x and C = e^{iξx}c_x. Then B' = −iξB − qa_x, a_x' = −q̄B, and C' = iξC + q̄d_x, d_x' = qC. These systems have solutions that are entire in ξ. Put
f(x,ξ) = B/a_x, g(x,ξ) = C/d_x.

(S1) *For Im ξ ≥ 0 we have a_x ≠ 0, d_x ≠ 0, |f| < 1, |g| < 1, and f(x,·), g(x,·) are analytic in Im ξ > 0 and continuous in Im ξ ≥ 0. Moreover*
(3.2) f' = −iξf − q + q̄f², g' = iξg + q̄ − qg².
Proof. As long as a_x ≠ 0, (3.2) follows from the systems. It gives (|f|²)' = 2(Im ξ)|f|² − 2Re(qf̄)(1−|f|²). For large x, f = 0. Go to the left as long as a_x ≠ 0 and |f| < 1: there (1−|f|²)' ≤ 2|q|(1−|f|²), so 1−|f(x)|² ≥ exp(−2∫|q|) > 0, and a_x' = −q̄fa_x gives |a_x| ≥ exp(−∫|q|) > 0. So this never stops. For g go from −∞ to the right in the same way: (|g|²)' = −2(Im ξ)|g|² + 2Re(q̄ḡ)(1−|g|²) and d_x' = qgd_x.

(S2) *For real ξ* |a(ξ;q)|² − 1 = |f + ḡ|²/((1−|f|²)(1−|g|²)) ≥ |f + ḡ|². Proof. For real ξ we have |a_x|² − |b_x|² = 1 and |d_x|² − |c_x|² = 1, that is |a_x|²(1−|f|²) = 1 = |d_x|²(1−|g|²). By (3.1) a = a_xd_x(1+fg), and |1+fg|² − (1−|f|²)(1−|g|²) = |f|² + |g|² + 2Re(fg) = |f+ḡ|².

**Lemma 3.1.** *Let q_j ∈ C_c(ℝ;ℂ), let q_j → q uniformly on [0,1], and let ∫_ℝξ^{2m}log|a(ξ;q_j)|²dξ → 0. Then q = 0 on [0,1].*

*Proof.* Let f_j, g_j belong to q_j. The functions log|a(·;q_j)|² ≥ 0 tend to 0 in L¹_loc(ℝ∖{0}); after passing to a subsequence |a(ξ;q_j)| → 1 for almost all ξ, and by (S2) f_j(x,ξ) + conj g_j(x,ξ) → 0 for almost all ξ ∈ ℝ, for every x.

Fix x ∈ [0,1]. By Montel's theorem a subsequence of f_j(x,·), g_j(x,·) converges locally uniformly in Im ξ > 0 to functions f, g with |f|, |g| ≤ 1. The boundary functions f_j(x,·)|_ℝ converge weakly-* in L^∞(ℝ) along a further subsequence, and by Poisson's formula the limit is the boundary function of f; the same for g. So f + ḡ = 0 almost everywhere on ℝ. Hence f and −ḡ have the same Poisson integrals, that is f(ξ) = −conj g(ξ) for Im ξ > 0. So f is analytic and antianalytic, and it is a constant.

Take first x = 0 and a subsequence as above; f_j(0,ξ) → c_0 for Im ξ > 0. For fixed ξ with Im ξ > 0 the functions f_j(·,ξ) solve (3.2) with q_j on [0,1], they are bounded by 1, and q_j → q uniformly on [0,1]. By Gronwall's inequality f_j(x,ξ) converges, uniformly for x ∈ [0,1], to the solution f(x,ξ) of f' = −iξf − q + q̄f² with f(0,ξ) = c_0. For every x ∈ [0,1] the previous paragraph, applied to subsequences of this subsequence, shows that ξ ↦ f(x,ξ) is a constant c(x). So c' = −iξc − q + q̄c² on [0,1] for all ξ with Im ξ > 0. Two different values of ξ give c(x) = 0 for all x, and then q = 0 on [0,1]. ∎

**Proposition 3.2.** *There is c_1 > 0 with E(ζ) ≥ c_1∫_ℝ(|ζ^{(m)}|² + |ζ|^{2m+2})dx for all ζ ∈ H^m(ℝ;ℂ^N), where E is the limit energy (2.4).*

*Proof.* We check the assumptions of Theorem 1. The structure and (P) are Corollary 2.5. For (R) let v_j ∈ H_c^m(ℝ;ℂ^N), E(v_j) → 0 and v_j|_{[0,1]} → u weakly in H^m(0,1). Since m ≥ 1, v_j → u uniformly on [0,1]. By Lemma 2.6 ∫ξ^{2m}log|a(ξ;v_{j,k})|²dξ → 0 for every component k. By Lemma 3.1 u_k = 0 for every k. ∎

## 4. From the limit energy to sequences

This section treats the circle and the line together.

| | sequences, forms | Θ | V | ν | M | D = 2ν+2M | p = D/ν |
|---|---|---|---|---|---|---|---|
| circle | complex, type (C) | {θ_k : k ∈ ℤ_N} | ℂ^N | 1 | m | 2m+2 | 2m+2 |
| line | real, type (R) | {0, π} | ℝ² | 2 | 2m | 4m+4 | 2m+2 |

**Assumptions.** H is a functional on finitely supported sequences x (complex, respectively real) with ‖x‖_∞ ≤ ½, and

(H1) H(x) = Σ_{s=2}^pH_s(x) + R(x), H_s a form of degree s (for the circle H_s = 0 for odd s), |R(x)| ≤ C‖x‖_{p+1}^{p+1};
(H2) H_2(x) = ∫ϖ|x̂|²dm, where ϖ ≥ 0 is a smooth function on 𝕋 (even in the case of the line) whose zeros are the points of Θ, and ϖ(θ+ξ) = w_θξ^{2M} + O(|ξ|^{2M+1}), w_θ > 0, for θ ∈ Θ;
(H3) for 3 ≤ s ≤ p the symbol of H_s vanishes at every critical tuple at least to the order D − νs;
(H4) there is c_1 > 0 with E(ζ) ≥ c_1∫_ℝ(|ζ^{(M)}|²+|ζ|^p)dx for all ζ = (ζ_θ)_{θ∈Θ} ∈ H^M(ℝ;V), where E(ζ) = Σ_θw_θ‖ζ_θ^{(M)}‖_2² + Σ_{s=3}^pE_s(ζ), E_s(ζ) = Σ_𝐤𝔅^{(s)}_{𝐤,D−νs}(ζ).

By (2.3) and Lemma 2.4 each E_s, 3 ≤ s ≤ p, is an integral of a polynomial in the derivatives of the components of ζ, with s factors, D − νs derivatives, and at most ⌈(D−νs)/2⌉ ≤ M−1 derivatives at each factor. (Circle: s ≥ 4 is even and D−s ≤ 2m−2. Line: s ≥ 3 and D−2s ≤ 4m−2.) So E is as in Section 1.1.

**The set Θ is closed under resonances:** if s−1 of the coordinates of a point of the resonance set are in Θ, so is the last one. Circle: Θ = θ_0 + (2π/N)ℤ, and there are as many signs + as −, so the last coordinate is θ_0 + (2π/N)·(integer) modulo 2π. Line: {0,π} is a subgroup of 𝕋, and the sum of all coordinates is in {0,π}.

**Splitting.** Let χ ∈ C_c^∞(ℝ) be even, 0 ≤ χ ≤ 1, χ = 1 on [−1,1], χ = 0 outside [−2,2]. For small δ_0 > 0 let β_θ (θ ∈ Θ) and v be the sequences with
β̂_θ(φ) = χ((φ−θ)/δ_0)x̂(φ), v = x − Σ_θβ_θ.
β̂_θ is supported in |φ−θ| ≤ 2δ_0; these arcs are disjoint for small δ_0. v̂ = 0 for dist(φ,Θ) ≤ δ_0. The kernels of these multipliers have ℓ¹ norms bounded uniformly in δ_0. So ‖β_θ‖_r, ‖v‖_r ≤ C‖x‖_r for 1 ≤ r ≤ ∞. Let ζ_θ ∈ L²(ℝ) be the band-limited function with ζ̂_θ(ξ) = β̂_θ(θ+ξ) for |ξ| ≤ 2δ_0 and ζ̂_θ(ξ) = 0 for other ξ. Then β_θ(n) = e^{−iθn}ζ_θ(n). For real x and Θ = {0,π} the β_θ, v and ζ_θ are real. Let ∂^iβ_θ be the sequence with the Fourier transform (φ−θ)^iβ̂_θ(φ); so |∂^iβ_θ(n)| = |ζ_θ^{(i)}(n)|. Put
𝒩 = Σ_θ∫_ℝ(|ζ_θ^{(M)}|² + |ζ_θ|^p)dx, 𝒟(x) = 𝒩 + ‖v‖_2².

**Proposition 4.1.** *Under (H1)–(H4) there are δ_0, δ > 0 and 0 < c < C with c𝒟(x) ≤ H(x) ≤ C𝒟(x) for all finitely supported x with ‖x‖_∞ ≤ δ.*

**Corollary 4.2.** *Let b be a polynomial that has zeros of order exactly M at the points e^{−iθ}, θ ∈ Θ, and no other zeros on |z| = 1. Then there are δ, c, C > 0 with*
c(‖b(S)x‖_2² + ‖x‖_p^p) ≤ H(x) ≤ C(‖b(S)x‖_2² + ‖x‖_p^p) *for all finitely supported x with ‖x‖_∞ ≤ δ.*

*Proof of the corollary.* ‖b(S)x‖_2² = ∫|b(e^{−iφ})|²|x̂|²dm. At every φ the numbers β̂_θ(φ), v̂(φ) are nonnegative multiples of x̂(φ) with the sum x̂(φ), and at most two of them are not 0. So
(4.1) Σ|β̂_θ|² + |v̂|² ≤ |x̂|² ≤ 2(Σ|β̂_θ|² + |v̂|²).
|b(e^{−iφ})|² is comparable to |φ−θ|^{2M} on the support of β̂_θ and has a positive lower bound on that of v̂. Hence ‖b(S)x‖_2² is comparable to Σ‖ζ_θ^{(M)}‖_2² + ‖v‖_2². By (4.2) below ‖ζ_θ‖_{L^p} ≤ C‖β_θ‖_p ≤ C‖x‖_p, and ‖x‖_p ≤ Σ‖β_θ‖_p + ‖v‖_p with ‖β_θ‖_p ≤ C‖ζ_θ‖_{L^p} and ‖v‖_p^p ≤ ‖v‖_∞^{p−2}‖v‖_2² ≤ C‖v‖_2². So 𝒟(x) and ‖b(S)x‖_2² + ‖x‖_p^p are comparable. ∎

**Three inequalities.** Put 1/p_i = (ν+i)/D for 0 ≤ i ≤ M. So p_0 = p, p_M = 2, and p_i > 2 for i < M. The constants C below do not depend on δ_0 ∈ (0, δ_*], where δ_* is a fixed small number.

(4.2) *For 1 ≤ r ≤ ∞ and i ≥ 0 the norms ‖ζ_θ^{(i)}‖_{L^r(ℝ)} and ‖∂^iβ_θ‖_{ℓ^r} are comparable.* Proof: let K be a Schwartz function with K̂ = 1 on [−2δ_*, 2δ_*] and support of K̂ in (−π, π). Every u ∈ L²(ℝ) with supp û ⊂ [−2δ_*,2δ_*] satisfies u = u*K and u(x) = Σ_nu(n)K(x−n) (both sides have the same Fourier transform: that of the right side is K̂(ξ)Σ_nu(n)e^{iξn} = K̂(ξ)Σ_lû(ξ+2πl)). Now sup_xΣ_n|K(x−n)| < ∞, ∫|K| < ∞, and Schur's test gives both inequalities.

(4.3) *‖ζ^{(i)}‖_{L^{p_i}} ≤ C‖ζ‖_{L^p}^{1−i/M}‖ζ^{(M)}‖_{L²}^{i/M} for ζ ∈ H^M(ℝ), 0 ≤ i ≤ M; so ‖ζ_θ^{(i)}‖_{L^{p_i}} ≤ C𝒩^{1/p_i}.* This is an inequality of Gagliardo and Nirenberg. Proof: let N_i = ‖ζ^{(i)}‖_{L^{p_i}}, finite because ζ^{(i)} ∈ L²∩L^∞ for i < M. For 1 ≤ i ≤ M−1 let u = ζ^{(i−1)} and r = p_i > 2. The function y ↦ |y|^{r−2}ȳ is in C¹ with derivative at most (r−1)|y|^{r−2}, and integration by parts and Hölder's inequality give
∫|u'|^r = −∫u·(|u'|^{r−2}ū')'dx ≤ (r−1)∫|u||u'|^{r−2}|u''| ≤ (r−1)‖u‖_{p_{i−1}}‖u'‖_r^{r−2}‖u''‖_{p_{i+1}},
because 1/p_{i−1} + 1/p_{i+1} = 2/r. So N_i² ≤ C_1N_{i−1}N_{i+1} with C_1 ≥ 1. If ζ ≠ 0, all N_i > 0, and log N_i − ½i(M−i)log C_1 is a convex function of i ∈ {0,…,M}, so N_i ≤ C N_0^{1−i/M}N_M^{i/M}. For the last statement note (1−i/M)/p + (i/M)/2 = 1/p_i, since 1/2 − ν/D = M/D.

(4.4) *‖∂^{i+1}β_θ‖_r ≤ Cδ_0‖∂^iβ_θ‖_r for i ≥ 0, 1 ≤ r ≤ ∞.* Proof: on the support of β̂_θ the multiplier φ−θ is equal to (φ−θ)χ((φ−θ)/(2δ_0)). The kernel of the latter is e^{−iθn}δ_0²k(δ_0n) with a Schwartz function k, and its ℓ¹ norm is at most Cδ_0.

**Proof of Proposition 4.1.** Let ‖x‖_∞ ≤ δ. C does not depend on δ_0 and δ; C(δ_0) may depend on δ_0. We write 𝒟 = 𝒟(x).

*Degree 2.* By (4.1), (H2) and Plancherel's theorem
H_2(x) ≥ Σ_θ∫ϖ|β̂_θ|²dm + ∫ϖ|v̂|²dm ≥ (1−Cδ_0)Σ_θw_θ‖ζ_θ^{(M)}‖_2² + c(δ_0)‖v‖_2², c(δ_0) > 0,
because ϖ(θ+ξ) ≥ (1−Cδ_0)w_θξ^{2M} for |ξ| ≤ 2δ_0, and ϖ has a positive lower bound on {dist(φ,Θ) ≥ δ_0}. Also H_2(x) ≤ C𝒟.

*Remainder.* |R(x)| ≤ C‖x‖_{p+1}^{p+1} ≤ Cδ‖x‖_p^p ≤ Cδ𝒟, as in the proof of Corollary 4.2.

*Degree 3 ≤ s ≤ p.* We show
(4.5) |H_s(x) − E_s(ζ)| ≤ Cδ_0𝒩 + C(δ_0)δ𝒟.
Insert x = Σβ_θ + v in H_s and expand.

(a) Terms with at least two factors v. Two of them are estimated in ℓ², all other factors in ℓ^∞. The term is at most C‖v‖_2²δ^{s−2} ≤ Cδ𝒟.

(b) Terms with exactly one factor v and factors β_{θ_1}, …, β_{θ_{s−1}}. Write β_{θ_i} = β_i^{lo} + β_i^{hi}, where the Fourier transform of β_i^{lo} is χ(4s(φ−θ_i)/δ_0)β̂_{θ_i}. So β_i^{lo} has frequencies with |φ−θ_i| ≤ δ_0/(2s) only, and β_i^{hi} has only frequencies with |φ−θ_i| ≥ δ_0/(4s). If all s−1 factors are of the type lo, then on the resonance set the frequency of v differs by at most (s−1)δ_0/(2s) < δ_0 from the last coordinate of a resonant tuple whose other coordinates are θ_1, …, θ_{s−1}. This coordinate is in Θ, and v̂ = 0 at distance ≤ δ_0 from Θ. So the term is 0. All other terms have a factor β_i^{hi}, with ‖β_i^{hi}‖_2 ≤ C(δ_0)‖∂^Mβ_{θ_i}‖_2, and are at most C(δ_0)‖v‖_2‖∂^Mβ_{θ_i}‖_2δ^{s−2} ≤ C(δ_0)δ𝒟.

(c) Terms with factors β_{θ_1}, …, β_{θ_s} only. If (θ_1,…,θ_s) is not in the resonance set, the term is 0 for small δ_0, because all frequencies are within 2δ_0 of the θ_i. Let it be a critical tuple 𝐤. Only the values of the symbol σ near θ_𝐤 matter. With d = D − νs ≥ 0, (H3) and Taylor's formula
σ(θ_𝐤+ξ) = σ_{𝐤,d}(ξ) + Σ_{|γ|=d+1}ξ^γσ_γ(ξ), ξ ∈ Π near 0,
with smooth functions σ_γ; we multiply them by a fixed cut-off function that is 1 near 0. By Lemma 2.4 we may assume γ_i ≤ ⌈(d+1)/2⌉ ≤ M. (Circle: s ≥ 4, d+1 ≤ 2m−1. Line: s ≥ 3, d+1 ≤ 4m−1.) The term with σ_{𝐤,d} is ∫_Πσ_{𝐤,d}(ξ)Πζ̂^♯_{θ_i}(ξ_i)dξ/(2π)^{s−1} = 𝔅_{𝐤,d}(ζ), since for frequencies this close to θ_𝐤 the resonance condition is Σε_iξ_i = 0. (For band-limited ζ ∈ L² the formulas (2.2) and (2.3) agree, by approximation with band-limited Schwartz functions.) The sum over all critical 𝐤 is E_s(ζ).

A term with ξ^γσ_γ is a form with a smooth symbol, applied to ∂^{γ_1}β_{θ_1}, …, ∂^{γ_s}β_{θ_s}. The Fourier coefficients of a smooth function on the resonance set (a coset of a torus) are summable. So by Hölder's inequality the term is at most CΠ_i‖∂^{γ_i}β_{θ_i}‖_{r_i} whenever Σ1/r_i = 1. Choose i_0 with γ_{i_0} ≥ 1, r_{i_0} = p_{γ_{i_0}−1} and r_i = p_{γ_i} for i ≠ i_0. Then Σ1/r_i = (νs + d + 1 − 1)/D = 1. By (4.4), (4.2) and (4.3) the term is at most
Cδ_0‖∂^{γ_{i_0}−1}β_{θ_{i_0}}‖_{r_{i_0}}Π_{i≠i_0}‖∂^{γ_i}β_{θ_i}‖_{r_i} ≤ Cδ_0Π_i𝒩^{1/r_i} = Cδ_0𝒩.
This proves (4.5).

*Conclusion.* Adding up, with (H4) (|ζ|^p and Σ_θ|ζ_θ|^p are comparable),
H(x) ≥ E(ζ) + c(δ_0)‖v‖_2² − Cδ_0𝒩 − C(δ_0)δ𝒟 ≥ (c' − Cδ_0)𝒩 + c(δ_0)‖v‖_2² − C(δ_0)δ𝒟, c' > 0.
First fix δ_0 with Cδ_0 ≤ c'/2, and then δ so small that C(δ_0)δ ≤ ½min(c'/2, c(δ_0)). This is the lower bound. For the upper bound we need in addition |E_s(ζ)| ≤ C𝒩. By (H4) and the remark after it E_s is an integral of products of s factors ζ^{(γ_i)}_{θ_i} with γ_i ≤ M−1 and Σ(ν+γ_i) = D, so this follows from Hölder's inequality with the exponents p_{γ_i} and (4.3). ∎

## 5. Results on the circle

**Proposition (circle).** *Let N, m ≥ 1, θ_0 ∈ ℝ, W = (1−cos N(θ−θ_0))^m. There are δ, c, C > 0 with cN_m(α) ≤ H_W(α) ≤ CN_m(α), N_m(α) = ‖(S^N − e^{−iNθ_0})^mα‖_2² + ‖α‖_{2m+2}^{2m+2}, for all finitely supported complex α with ‖α‖_∞ ≤ δ.*

*Proof.* We check (H1)–(H4) for H = H_W, with the first line of the table in Section 4. (H1) is (F1) with J = m+1; the remainder is at most C‖α‖_{2m+4}^{2m+4} ≤ C‖α‖_{2m+3}^{2m+3}. (H2): H_2 = ∫W|α̂|²dm, w_θ = w_0. (H3) is Lemma 2.3 (s = 2j, 2 ≤ j ≤ m+1; for j = m+1 nothing is claimed). The functional E in (H4) is the limit energy (2.4), so (H4) is Proposition 3.2. Corollary 4.2 with M = m, p = 2m+2 and b(z) = (z^N − e^{−iNθ_0})^m, whose zeros e^{−iθ_k} have order m, is the assertion. ∎

**Theorem A.** *Let w be the density of the absolutely continuous part of a probability measure on the circle with infinite support and α its Verblunsky coefficients. Then ∫(1−cos N(θ−θ_0))^m log w dθ/2π > −∞ if and only if (S^N − e^{−iNθ_0})^mα ∈ ℓ² and α ∈ ℓ^{2m+2}.*

*Proof.* Let W be the weight. (Since log⁺w ≤ w, the integral is well defined in [−∞,∞).) Let δ be as in the Proposition. For a sequence α = (α_n)_{n≥0} with |α_n| ≤ δ for n ≥ n_0 put α^{(R)} = α·1_{[n_0,R)}.

"⟹": W > 0 almost everywhere, so w > 0 almost everywhere, and α_n → 0 by Rakhmanov's theorem [B. Simon, *Orthogonal Polynomials on the Unit Circle*, Part 2, Chapter 9; quoted in II]. Choose n_0 as above. By (F2) sup_RH_W(α^{(R)}) < ∞, and by the Proposition sup_RN_m(α^{(R)}) < ∞. So Σ_{n_0≤n<R}|α_n|^{2m+2} is bounded, and Σ|((S^N−e^{−iNθ_0})^mα)_n|², summed over n_0 ≤ n < R − Nm, is bounded, because for these n the entry depends only on α_n, …, α_{n+Nm}, on which α and α^{(R)} agree. Let R → ∞.

"⟸": α ∈ ℓ^{2m+2} implies α_n → 0; choose n_0 as above. An entry of (S^N−e^{−iNθ_0})^mα^{(R)} with the index n is the entry for α if [n, n+Nm] ⊂ [n_0,R), it is 0 if the two intervals are disjoint, and in the remaining at most 2Nm cases it is at most 2^mδ. So sup_RN_m(α^{(R)}) < ∞. By the Proposition sup_RH_W(α^{(R)}) < ∞, and (F2) gives the claim. ∎

**Corollary.** *Let m, N ≥ 1 and A = (4−x²)^{m−1}U_N(x)^{2m}A_*(x) with a polynomial A_* > 0 on [−2,2], and let α_n → 0 be real, |α_n| < 1. Then Λ_A(J(α)) < ∞ if and only if (S^{2N}−1)^mα ∈ ℓ² and α ∈ ℓ^{2m+2}.*

*Proof.* By the Geronimus relations the coefficients of J(α) satisfy p_n → 1, q_n → 0, so the essential spectrum of J(α) is [−2,2]; and its spectral measure is carried by [−2,2]. So the spectrum is [−2,2], and Λ_A(J(α)) is given by the integral in its definition, without a sum over eigenvalues. By (F4) it is finite if and only if ∫W_A log w dθ > −∞, W_A = 4sin²θ·A(2cos θ). With U_N(2cos θ) = sin Nθ/sin θ
W_A(θ) = 4sin²θ·(4sin²θ)^{m−1}·(sin Nθ/sin θ)^{2m}A_*(2cos θ) = 4^m(sin Nθ)^{2m}A_*(2cos θ) = 2^m(1−cos 2Nθ)^mA_*(2cos θ).
A_*(2cos θ) is between two positive constants, and log⁺w is integrable; so ∫W_A log w and ∫(1−cos 2Nθ)^m log w are finite or −∞ together. Now apply Theorem A with 2N in place of N and θ_0 = 0. ∎

*Remark (reading of the Corollary).* For even m the polynomial A = (4−x²)^{m−1}U_N^{2m} is not ≥ 0 on ℝ (it changes its sign at ±2, and a factor that is positive on [−2,2] does not change this). So for even m it is not an admissible weight in the sense of the sheet. For J(α) this does not matter, because there is no spectrum outside [−2,2] and only A on [−2,2] enters. The statement should say this.

## 6. The line: a lower bound for H_A by scattering data

Let A ≥ 0 be a polynomial, A ≢ 0, and F_A(y) = |∫_{±2}^yA(t)(t²−4)^{1/2}dt| for ±y > 2, F_A = 0 on [−2,2]; F_A is increasing on [2,∞) and decreasing on (−∞,−2]. Let x be finitely supported and real, x_{2n} > −2. For 0 < φ < π let û = û(φ) be the solution of J_xû = 2cos φ·û with û_n = e^{−inφ} for large n, and let û_n = 𝔞(φ)e^{−inφ} + 𝔟(φ)e^{inφ} for n → −∞ (n to the left of the support of the perturbation). The Wronskian p_{n+1}(û_n·conj û_{n+1} − û_{n+1}·conj û_n) does not depend on n; so |𝔞|² − |𝔟|² = 1. Let E_+ = max(2, sup spec J_x), E_− = min(−2, inf spec J_x).

**Lemma 6.1.** H_A(x) ≥ (1/2π)∫_{−2}^2 log|𝔞|²·A(y)(4−y²)^{1/2}dy + F_A(E_+) + F_A(E_−), *where* y = 2cos φ.

*Proof.* For large K let J^K be the half-line matrix whose coefficients are those of J_x, translated by K: p_n(J^K) = p_{n−K}(J_x), q_n(J^K) = q_{n−K}(J_x) (n ≥ 1, n ≥ 0). It differs from the free matrix in finitely many places, all far from 0. The terms t_k are local, vanish where the coefficients are those of the free matrix, and are the same functions of the coefficients in the half-line and in the two-sided case except for k near 0. So by (F3) Λ_A(J^K) = Σ_kt_k(J^K) = H_A(x) for all large K.

We compute Λ_A(J^K) = Σ_{E∈X_K}F_A(E) + (1/2π)∫_{−2}^2log((4−y²)^{1/2}/(2πσ_K'(y)))A(y)(4−y²)^{1/2}dy, where X_K is the set of the eigenvalues of J^K outside [−2,2] and σ_K the spectral measure of e_0. Let u be the solution of p_{n+1}u_{n+1} + q_nu_n + p_nu_{n−1} = yu_n, n ≥ 0, p_0 := 1, that is e^{−inφ} for large n. For Im y > 0, y = z + 1/z with |z| < 1, the ℓ² solution is u_n = z^n for large n; then (J^K − y)u = −u_{−1}e_0, so ⟨(J^K−y)^{−1}e_0,e_0⟩ = −u_0/u_{−1}. For Im y ↓ 0 and y ∈ (−2,2) we have z → e^{−iφ}, 0 < φ < π, because Im(z+1/z) = (|z|−1/|z|)sin(arg z). So σ_K'(y) = π^{−1}Im(−u_0ū_{−1})/|u_{−1}|². The Wronskian, computed for large n and at n = −1, is 2i sin φ = u_{−1}ū_0 − u_0ū_{−1}; hence Im(−u_0ū_{−1}) = sin φ and
(4−y²)^{1/2}/(2πσ_K'(y)) = |u_{−1}(φ)|².
(Here u_{−1} ≠ 0 for 0 < φ < π.) We have u_n = e^{−iKφ}û_{n−K}, and −1−K is to the left of the perturbation; so |u_{−1}| = |𝔞||1 + r e^{−2i(K+1)φ}| with r = 𝔟/𝔞. Therefore
H_A(x) = Σ_{E∈X_K}F_A(E) + (1/2π)∫_{−2}^2(log|𝔞|² + 2log|1+re^{−2i(K+1)φ}|)A(4−y²)^{1/2}dy.

The functions sin φ·𝔞 and sin φ·𝔟 are trigonometric polynomials. So |𝔞| ≤ C/sin φ, and log|𝔞|² ≥ 0 is integrable. Let ε > 0. On [ε,π−ε] we have |r| ≤ 1−η with η > 0, and 2log|1+re^{−2i(K+1)φ}| = 2ReΣ_{l≥1}(−1)^{l+1}r^le^{−2il(K+1)φ}/l, a uniformly convergent series; by the Riemann–Lebesgue lemma the integral over this interval tends to 0 as K → ∞. For all φ we have 1−|r| ≥ ½(1−|r|²) = ½|𝔞|^{−2} ≥ c sin²φ, so |log|1+re^{−2i(K+1)φ}|| ≤ C(1+|log sin φ|), and the integrals over the rest are at most C∫_0^ε(1+|log sin φ|)sin²φ dφ, uniformly in K. So the second logarithm contributes o(1) as K → ∞.

If E_+ > 2, let η > 0 be small and let ψ be a finitely supported sequence with ⟨J_xψ,ψ⟩ ≥ (E_+−η)‖ψ‖². Translated by K it is a sequence on {0,1,…}, so sup spec J^K ≥ E_+−η, and X_K contains a point ≥ E_+−η. In the same way at E_−. Hence liminf_K Σ_{X_K}F_A ≥ F_A(E_+−η) + F_A(E_−+η), and η → 0 gives the claim. ∎

(In fact H_A(x) = (1/2π)∫log|𝔞|²A(4−y²)^{1/2}dy + Σ_jF_A(E_j) with all eigenvalues of J_x outside [−2,2]; this is the formula of the sheet, "Expansion". I checked it numerically, see Section 10. Only the lower bound is needed.)

## 7. The line: scaling limit, rigidity, Proposition

In this section m ≥ 1, A = A_m = (4−y²)^{2m}, ν = 2, M = 2m, D = 4m+4, κ = 4m+3, p = 2m+2, Θ = {0,π}. For u = (u_+, u_−) ∈ C_c^∞(ℝ;ℝ²) and small t > 0 let
(7.1) x^t_j = t²(u_+(tj) + (−1)^ju_−(tj)).

### 7.1 Orders of vanishing

**Lemma 7.1.** *For 2 ≤ s ≤ 2m+2 the symbol of the form H_s of H_A vanishes at every critical tuple 𝐤 ∈ {0,π}^s at least to the order D − 2s.*

*Proof.* Let o_s be the smallest order of the symbol of H_s at the 2^s critical tuples (∞ if the Taylor series is 0 at all of them), and let w = min_{2≤s≤p}(2s + o_s). Suppose that w < D. For u as above let
E_0(u) = Σ_{s: 2s+o_s=w}Σ_𝐤𝔅^{(s)}_{𝐤,o_s}(u).

*Step 1. If u^t ∈ C_c^∞(ℝ;ℝ²) depends smoothly on (t,x) ∈ [0,t_0]×ℝ, with supports in a fixed compact set, and x^t_j = t²(u^t_+(tj) + (−1)^ju^t_−(tj)), then H_A(x^t) = t^{w−1}(E_0(u^0) + O(t)).* Indeed, Lemma 2.2(a) for type (R), applied to ζ = tu^t (its proof works for functions that depend smoothly on t), gives H_s(x^t) = t^{s+s−1+o_s}(Σ_𝐤𝔅^{(s)}_{𝐤,o_s}(u^0) + O(t)), because all terms of smaller order in t vanish. The terms of degree s > p are O(Σ_j|x^t_j|^{p+1}) = O(t^{2(p+1)−1}) = O(t^{4m+5}), and w − 1 < 4m+3.

*Step 2.* Let ζ_0, ζ_1 ∈ C_c^∞(ℝ;ℝ) and α^t_n = t(ζ_0(tn) + (−1)^nζ_1(tn)). We have W_A = 4sin²θ(4sin²θ)^{2m} = 2^{2m+1}(1−cos 2θ)^{2m+1}. By Lemma 2.1 with N = 2, θ_0 = 0 and 2m+1 in place of m, 0 ≤ H_{W_A}(α^t) ≤ Ct^{2(2m+1)+1} = Ct^{4m+3}. By (F4) H_A(Γ(α^t)) = ½H_{W_A}(α^t) = O(t^{4m+3}).

By the Geronimus relations Γ(α)_{2n} = 2[(1−α_{2n−3})(1−α_{2n−2}²)(1+α_{2n−1})]^{1/2} − 2 and Γ(α)_{2n+1} = (1−α_{2n−1})α_{2n} − (1+α_{2n−1})α_{2n−2}. Insert α^t. For even j we get Γ(α^t)_j = G_e(t,tj), for odd j Γ(α^t)_j = G_o(t,tj), with functions G_e, G_o that are smooth in (t,x), t small, with compact support in x. Here α^t at j−1, j−3 is t(ζ_0∓ζ_1), at j−2 it is t(ζ_0±ζ_1), with the upper sign for even and the lower sign for odd j. The linear part of Γ(α)_j is α_{j−1} − α_{j−3}, and the quadratic part is −α_{j−2}² − ¼(α_{j−1}+α_{j−3})² for even and −α_{j−2}(α_{j−1}+α_{j−3}) for odd j [II, eq:G12]. Hence
G_e = t²[2(ζ_0'−ζ_1') − (ζ_0+ζ_1)² − (ζ_0−ζ_1)²] + O(t³) = t²[2ζ_0' − 2ζ_1' − 2ζ_0² − 2ζ_1²] + O(t³),
G_o = t²[2(ζ_0'+ζ_1') − 2(ζ_0−ζ_1)(ζ_0+ζ_1)] + O(t³) = t²[2ζ_0' + 2ζ_1' − 2ζ_0² + 2ζ_1²] + O(t³).
So Γ(α^t)_j = t²(u^t_+(tj) + (−1)^ju^t_−(tj)) with u^t_± = (G_e ± G_o)/(2t²), which is smooth up to t = 0, and
(7.2) u^0 = 𝓜(ζ) := (2(ζ_0'−ζ_0²), −2(ζ_1'+ζ_1²)).
Step 1 gives t^{w−1}(E_0(𝓜(ζ)) + O(t)) = O(t^{4m+3}). Since w − 1 < 4m+3, E_0(𝓜(ζ)) = 0 for all ζ_0, ζ_1 ∈ C_c^∞(ℝ;ℝ).

*Step 3. E_0 = 0.* By (2.3) E_0(u) = ∫Λ_0(u,u',…)dx with a real polynomial Λ_0 without terms of degree ≤ 1. Let G = (G_+,G_−) be its Euler–Lagrange expression, a pair of polynomials in the derivatives of u without constant terms; so (d/dε)E_0(u+εh)|_{ε=0} = ∫(G_+(u)h_+ + G_−(u)h_−)dx for h ∈ C_c^∞. Fix ζ and put G_± = G_±(𝓜(ζ)) ∈ C_c^∞(ℝ). Differentiating E_0(𝓜(ζ+εη)) = 0 at ε = 0, for η = (η_0,0) and for η = (0,η_1), we get
∫G_+·2(η_0'−2ζ_0η_0)dx = 0, −∫G_−·2(η_1'+2ζ_1η_1)dx = 0 for all η_0, η_1 ∈ C_c^∞(ℝ;ℝ),
that is G_+' + 2ζ_0G_+ = 0 and G_−' − 2ζ_1G_− = 0. Solutions of these linear equations with compact support are 0. So G_±(𝓜(ζ)) = 0 for all ζ. The derivatives of 𝓜(ζ) at x = 0 up to any given order can be prescribed arbitrarily: put ζ_0(0) = ζ_1(0) = 0, determine ζ_0^{(i+1)}(0) and ζ_1^{(i+1)}(0) successively from (7.2) differentiated i times, and take functions in C_c^∞ with these derivatives at 0. Hence G_± = 0 as polynomials, and E_0(u) = ∫_0^1(d/dτ)E_0(τu)dτ = 0 for all u.

*Step 4.* The sums Σ_𝐤𝔅^{(s)}_{𝐤,o_s}(u) in E_0 are homogeneous of the different degrees s in u. So each of them vanishes identically, and Lemma 2.2(b) for type (R) gives σ^{(s)}_{𝐤,o_s} = 0 for all 𝐤. This contradicts the definition of o_s. So w ≥ D. ∎

### 7.2 The limit energy

By Lemma 7.1, Lemma 2.2(a) (with ζ = tu) and the estimate of the terms of degree > p in Step 1 above, the limit
(7.3) E(u) := lim_{t→0}t^{−(4m+3)}H_A(x^t) = Σ_{s=2}^{2m+2}Σ_𝐤𝔅^{(s)}_{𝐤,D−2s}(u) ≥ 0
exists for u ∈ C_c^∞(ℝ;ℝ²), where x^t is (7.1); E ≥ 0 by (F3)(a). For s = 2 the symbol is ½A(2cos φ) = ½(4sin²φ)^{2m}, whose leading part at 0 and at π is ½4^{2m}ξ^{4m}; so this part of E is ½4^{2m}∫(|u_+^{(2m)}|²+|u_−^{(2m)}|²)dx. For s ≥ 3 we use (2.3) and Lemma 2.4: the monomials have s factors and D−2s derivatives, weight D, and at most ⌈(D−2s)/2⌉ = 2m+2−s ≤ 2m−1 derivatives at each factor. As in Corollary 2.5 it follows that E has the form of Section 1.1 with V = ℝ², ν = 2, M = 2m, that it extends to H_c^{2m}(ℝ;ℝ²), and that (P) holds.

**Scattering data.** For V ∈ C_c(ℝ;ℝ) and k > 0 let ψ be the solution of −ψ''+Vψ = k²ψ with ψ = e^{−ikx} for large x, and ψ = a(k;V)e^{−ikx} + b(k;V)e^{ikx} for x near −∞. The Wronskian gives |a|² − |b|² = 1. Let κ_0(V) ≥ 0 be defined by −κ_0(V)² = min(0, inf spec(−d²/dx²+V)).

**Lemma 7.2.** *There is c > 0 with*
E(u) ≥ cΣ_±(∫_0^∞k^{4m+2}log|a(k;V_±)|²dk + κ_0(V_±)^{4m+3}), V_± = −½u_±, *for all u ∈ H^{2m}_c(ℝ;ℝ²).*

*Proof.* (i) *Reduction.* The map x_j ↦ (−1)^jx_j replaces q_n by −q_n. With U = diag((−1)^n) we have −UJ_xU^{−1} = J_{x'} for x'_j = (−1)^jx_j. So the spectrum of J_{x'} is the reflection of that of J_x. As A is even, the right side of Lemma 6.1, computed near y = −2 for x, is that near y = 2 for x', and u_+, u_− are exchanged. So it is enough to consider the contributions near y = 2 in Lemma 6.1 for u ∈ C_c^∞, and to show that their liminf, divided by t^{4m+3}, is at least c(∫_0^∞k^{4m+2}log|a(k;V_+)|²dk + κ_0(V_+)^{4m+3}).

(ii) *The integral.* Let 0 < k_1 < k_2 < ∞ and φ = 2tk, k_1 ≤ k ≤ k_2. Let û be as in Section 6 for J_{x^t}, X_n = 2tn, and ϑ_n = (û_{n+1}−û_n)/(2t). With p_n = 1+½x_{2n}, q_n = x_{2n+1} the equation is
û_{n+1} − 2û_n + û_{n−1} = (2cos φ−2)û_n − q_nû_n − ½x_{2n+2}û_{n+1} − ½x_{2n}û_{n−1}.
Now 2cos φ−2 = −4t²k²+O(t⁴), x_{2n} = t²(u_++u_−)(X_n), x_{2n+2} = t²(u_++u_−)(X_n)+O(t³), q_n = t²(u_+−u_−)(X_n)+O(t³), and û_{n±1} = û_n+O(t)(|ϑ_n|+|ϑ_{n−1}|). So
ϑ_n − ϑ_{n−1} = 2t(−k²−½u_+(X_n))û_n + O(t²)(|û_n|+|ϑ_n|+|ϑ_{n−1}|), û_{n+1} − û_n = 2tϑ_n.
This is Euler's method with step 2t for ψ' = ϑ, ϑ' = −k²ψ−½u_+ψ, that is −ψ''+V_+ψ = k²ψ. For large n û_n = e^{−ikX_n} and ϑ_n = −ike^{−ikX_n}+O(t). So û_n and ϑ_n converge to ψ(X_n), ψ'(X_n), uniformly for X_n in compact sets and k ∈ [k_1,k_2]. To the left of the support 𝔞 is determined by û_n = 𝔞e^{−inφ}+𝔟e^{inφ} and the corresponding formula for ϑ_n; the determinant of this system tends to 2ik ≠ 0. Hence 𝔞(2tk) → a(k;V_+) uniformly on [k_1,k_2]. With y = 2cos φ, A(y)(4−y²)^{1/2}|dy| = (4sin²φ)^{2m+1}dφ = (1+o(1))(16t²k²)^{2m+1}·2t dk, so
liminf t^{−(4m+3)}(1/2π)∫_{y near 2}log|𝔞|²A(4−y²)^{1/2}dy ≥ c∫_{k_1}^{k_2}k^{4m+2}log|a(k;V_+)|²dk.
Let k_1 → 0, k_2 → ∞.

(iii) *The eigenvalue.* Let κ_0 = κ_0(V_+) > 0 and 0 < η < κ_0². There is a real f ∈ C_c^∞(ℝ) with ∫f² = 1 and ∫(f'²+V_+f²)dx ≤ −κ_0²+η. Let ψ_n = f(2tn). Then ‖ψ‖² = (2t)^{−1}(1+o(1)), and
⟨J_{x^t}ψ,ψ⟩ − 2‖ψ‖² = −Σ(ψ_{n+1}−ψ_n)² + Σq_nψ_n² + Σx_{2n+2}ψ_nψ_{n+1} = (2t)^{−1}(−4t²∫f'² + 2t²∫u_+f² + o(t²)) = (2t)^{−1}4t²(−∫(f'²+V_+f²) + o(1)).
So E_+ − 2 ≥ 4t²(κ_0²−2η) for small t. For s > 0 we have F_A(2+s) = ∫_2^{2+s}(y²−4)^{2m+1/2}dy ≥ ∫_0^s(4r)^{2m+1/2}dr = cs^{2m+3/2}. Hence liminf t^{−(4m+3)}F_A(E_+) ≥ cκ_0^{4m+3}. This proves the lemma for u ∈ C_c^∞.

(iv) *General u ∈ H^{2m}_c.* Let u^ε be mollified functions. Then E(u^ε) → E(u), and the V^ε_± converge uniformly to V_±, with supports in a fixed compact set. So a(k;V^ε_±) → a(k;V_±) for every k > 0 and κ_0(V_±^ε) → κ_0(V_±). Use Fatou's lemma. ∎

### 7.3 Rigidity for Schrödinger operators

**Weyl functions.** Let V ∈ C_c(ℝ;ℝ), H_V = −d²/dx²+V on L²(ℝ), κ_0 = κ_0(V). For z ∈ ℂ∖[−κ_0²,∞) let ψ_±(·,z) be the solutions of −ψ''+Vψ = zψ that are in L² near ±∞, and
m_+(x,z) = ψ_+'(x,z)/ψ_+(x,z), m_−(x,z) = −ψ_−'(x,z)/ψ_−(x,z), g(x,z) = −1/(m_+(x,z)+m_−(x,z)).
g(x,z) is the diagonal of the Green function, g(x,z) = ∫dμ_x(E)/(E−z) with a positive measure μ_x on [−κ_0²,∞). So g(x,·) is analytic outside [−κ_0²,∞), Im g > 0 for Im z > 0, and g(x,z) > 0 for real z < −κ_0².

(W1) *For k > 0 the boundary value g(x,k²+i0) exists, is continuous in k, and |Re g| ≤ (|a(k;V)|²−1)^{1/2}Im g.* Proof. In the limit ψ_+ = e^{ikx} for large x and ψ_− = e^{−ikx} near −∞. The conjugate of ψ_+ is the function ψ in the definition of a(k;V); so ψ_+ = āe^{ikx}+b̄e^{−ikx} near −∞, and the Wronskian W(ψ_−,ψ_+) = ψ_−ψ_+'−ψ_−'ψ_+ is 2ikā; it is also ψ_−ψ_+S with S = m_++m_−. The Wronskians of ψ_± and their conjugates give Im m_± = k/|ψ_±|² > 0. Hence
|a|² = |ψ_−ψ_+|²|S|²/(4k²) = |S|²/(4 Im m_+ Im m_−) ≥ |S|²/(Im S)²,
that is (Re S)² ≤ (|a|²−1)(Im S)². As g = −S̄/|S|², the claim follows.

(W2) *Let |V| ≤ C_V on [0,1], and let I_0 ⊂ (0,1) be a compact interval with distance d_0 to {0,1}. Choose smooth χ_1, χ_2 with χ_1²+χ_2² = 1, supp χ_1 ⊂ (0,1), χ_1 = 1 in a neighbourhood of I_0, and C_χ = max(χ_1'²+χ_2'²). If K² ≥ C_V+C_χ+κ_0²+1, then for x ∈ I_0*
1 ≤ −m_±(x,−K²) ≤ 1/d_0 + (C_V+K²)d_0.
Proof for m_+. Let q_x(φ) = ∫_x^∞(|φ'|²+(V+K²)|φ|²)dy for φ ∈ H^1(x,∞). If φ(x) = 0, then φ, continued by 0, is in H^1(ℝ) and q_x(φ) ≥ (K²−κ_0²)‖φ‖². So ψ_+(x,−K²) ≠ 0; otherwise φ = ψ_+ would give q_x(φ) = 0. Let φ_0 = ψ_+/ψ_+(x). For φ = φ_0+h with h(x) = 0 integration by parts gives q_x(φ) = q_x(φ_0)+q_x(h) ≥ q_x(φ_0) = −φ_0'(x) = −m_+(x,−K²). So −m_+ is the minimum of q_x(φ) over φ with φ(x) = 1. The tent function φ(y) = max(0, 1−(y−x)/d_0) is supported in [0,1] and gives the upper bound. For the lower bound let φ(x) = 1. Since |φ'|² = |(χ_1φ)'|²+|(χ_2φ)'|²−(χ_1'²+χ_2'²)|φ|², and since χ_2φ vanishes near x and is in H^1(ℝ) after continuation by 0,
q_x(φ) ≥ ∫_x^∞(|(χ_1φ)'|²+(K²−C_V−C_χ)|χ_1φ|²)dy + (K²−κ_0²−C_χ)∫|χ_2φ|²dy ≥ ∫_x^∞(|(χ_1φ)'|²+|χ_1φ|²)dy ≥ |(χ_1φ)(x)|² = 1.
(We used |h(x)|² = −2Re∫_x^∞h̄h'dy ≤ ∫(|h|²+|h'|²).) The proof for m_− is the same.

(W3) *m_+' = V−z−m_+², m_−' = −(V−z)+m_−²* (derivatives in x). This is clear from the definition.

**Lemma 7.3.** *Let V_j ∈ C_c(ℝ;ℝ), let V_j → V uniformly on [0,1], ∫_0^∞k^{4m+2}log|a(k;V_j)|²dk → 0 and κ_0(V_j) → 0. Then V = 0 on [0,1].*

*Proof.* Let I_0 ⊂ (0,1) be a compact interval. We write g_j, m_±^{(j)}, κ_j for V_j. After passing to a subsequence |a(k;V_j)| → 1 for almost all k > 0. Let x ∈ I_0. The function log g_j(x,·) is analytic in Im z > 0 with imaginary part in (0,π). So it has the representation
log g_j(x,z) = c_j(x)+∫_ℝ(1/(E−z)−E/(1+E²))ξ_j(x,E)dE, ξ_j(x,E) = π^{−1}arg g_j(x,E+i0) ∈ [0,1], c_j(x) ∈ ℝ.
For E < −κ_j² we have g_j(x,E) > 0, so ξ_j(x,E) = 0, and the formula holds also for z = −K² < −κ_j². For E = k² > 0 (W1) gives |ξ_j(x,E)−½| ≤ π^{−1}arctan((|a(k;V_j)|²−1)^{1/2}) → 0 for almost all E > 0. Hence for K_1, K_2 > sup κ_j, by dominated convergence and since κ_j → 0,
log(g_j(x,−K_1²)/g_j(x,−K_2²)) = ∫_{−κ_j²}^∞(1/(E+K_1²)−1/(E+K_2²))ξ_j(x,E)dE → ½∫_0^∞(1/(E+K_1²)−1/(E+K_2²))dE = log(K_2/K_1).

Fix K_1 ≠ K_2 so large that (W2) applies with K = K_1, K_2 to all V_j. By (W2) and (W3) the functions m_±^{(j)}(·,−K_i²) are bounded on I_0 together with their first derivatives. So along a subsequence they converge uniformly on I_0 to functions m_{±,i} that satisfy (W3) with V and z = −K_i². Let s_i = −(m_{+,i}+m_{−,i}) ≥ 2 and r_i = m_{+,i}−m_{−,i}. Since s_i is the limit of 1/g_j(·,−K_i²), s_1/s_2 = K_1/K_2. So s_i = K_i·c with one positive function c on I_0. By (W3)
s_i' = −(m_{−,i}²−m_{+,i}²) = (m_{+,i}−m_{−,i})(m_{+,i}+m_{−,i}) = −r_is_i, r_i' = 2(V+K_i²)−m_{+,i}²−m_{−,i}² = 2V+2K_i²−½(s_i²+r_i²).
So r_i = −c'/c =: r does not depend on i, and r' = 2V+2K_i²−½K_i²c²−½r² for i = 1,2. Subtracting we get c² = 4. So c is constant, r = 0, and then V = 0 on I_0. As I_0 was arbitrary and V is continuous, V = 0 on [0,1]. ∎

### 7.4 Coercivity on the line

**Proposition 7.4.** *There is c_1 > 0 with E(u) ≥ c_1∫_ℝ(|u^{(2m)}|²+|u|^{2m+2})dx for all u ∈ H^{2m}(ℝ;ℝ²), where E is the limit energy (7.3).*

*Proof.* We check the assumptions of Theorem 1 (V = ℝ², ν = 2, M = 2m, p = 2m+2). The structure and (P) were shown in Section 7.2. For (R) let v_j ∈ H_c^{2m}(ℝ;ℝ²), E(v_j) → 0 and v_j|_{[0,1]} → u weakly in H^{2m}(0,1), hence uniformly on [0,1]. Let V_{j,±} = −½v_{j,±}. By Lemma 7.2 ∫_0^∞k^{4m+2}log|a(k;V_{j,±})|²dk → 0 and κ_0(V_{j,±}) → 0. By Lemma 7.3 −½u_± = 0 on [0,1]. ∎

**Proposition (line).** *Let m ≥ 1 and A_m = (4−y²)^{2m}. There are δ, c, C > 0 such that cN_m(x) ≤ H_{A_m}(x) ≤ CN_m(x), N_m(x) = ‖(S²−1)^{2m}x‖_2²+‖x‖_{2m+2}^{2m+2}, for all finitely supported real x with ‖x‖_∞ ≤ δ.*

*Proof.* We check (H1)–(H4) of Section 4 for H = H_{A_m}, with the second line of the table. (H1) is (F3) with J = p = 2m+2. (H2): ϖ = ½A_m(2cos φ) = ½(4sin²φ)^{2m}, w_θ = ½4^{2m} for θ = 0, π. (H3) is Lemma 7.1. The functional in (H4) is (7.3), and (H4) is Proposition 7.4. Corollary 4.2 with M = 2m, p = 2m+2, b(z) = (z²−1)^{2m}, whose zeros ±1 have order 2m, is the assertion. ∎

## 8. Theorem B

**Theorem B.** *Let k ≥ 1 and let the polynomial A ≥ 0 have in [−2,2] exactly the zeros 2 and −2, both of multiplicity 2k. Then for every J ∈ 𝒥: Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ^{2k+2}. Equivalently p_n−1, q_n ∈ ℓ^{2k+2}, and the 2k-th differences of (p_n) and of (q_n) are in ℓ².*

*Proof.* Put A_k = (4−y²)^{2k}. *Step 0: A = A_k may be assumed.* A = A_kA_* with a polynomial A_* that has no zero in [−2,2] and is ≥ 0 on (−2,2); so it is positive on [−2,2], and A and A_k are comparable in a neighbourhood of [−2,2]. By (F3)(c) Λ_A(J) < ∞ if and only if Λ_{A_k}(J) < ∞. For (r2): A(2cos φ) = |b(e^{iφ})|² with b(z) = (z²−1)^{2k}b_*(z), where b_* is a real polynomial without zeros on |z| = 1 (up to a power of z, which is irrelevant). By Wiener's lemma 1/b_* has on |z| = 1 an absolutely convergent Laurent series, so b_*(S) has a bounded inverse given by the same convolution on ℓ^∞ and on ℓ². Since dj is bounded, b(S)dj ∈ ℓ² if and only if (S²−1)^{2k}dj ∈ ℓ²(ℤ). With dj_{2n} = 2(p_n−1), dj_{2n+1} = q_n this says that the 2k-th differences of p_n and of q_n are in ℓ²; the extension by 0 to j ≤ 0 adds finitely many entries.

Let δ be as in the Proposition (line) with m = k.

"⟹": By (F3)(d) p_n → 1 and q_n → 0. Choose n_0 with |dj_j| ≤ δ for j ≥ 2n_0 (and δ ≤ 1). By (F3)(b) sup_nH_{A_k}(x^{(n)}) < ∞, x^{(n)} = dj·1_{[2n_0,2n)}, so sup_nN_k(x^{(n)}) < ∞ by the Proposition. Hence Σ_{2n_0≤j<2n}|dj_j|^{2k+2} is bounded, and Σ|((S²−1)^{2k}dj)_j|² over 2n_0 ≤ j < 2n−4k is bounded, because these entries are the same for dj and x^{(n)}. Let n → ∞.

"⟸": dj ∈ ℓ^{2k+2} implies p_n → 1, q_n → 0. Choose n_0 as before. Apart from at most 8k entries, which are at most 2^{2k}δ, the entries of (S²−1)^{2k}x^{(n)} are 0 or those of (S²−1)^{2k}dj. So N_k(x^{(n)}) is bounded, H_{A_k}(x^{(n)}) is bounded by the Proposition, and Λ_{A_k}(J) < ∞ by (F3)(b). ∎

*Remark.* No assumption on the eigenvalues of J outside [−2,2] is needed. Matrices with infinitely many eigenvalues that accumulate at ±2 are included; their contribution is contained in H_A.

## 9. Theorem C

**Theorem C.** *Let k ≥ 2 and A = (x(4−x²))^{2k}. There is J ∈ 𝒥 with (r2) and dj ∈ ℓ^{2k+2}, but Λ_A(J) = ∞.*

*Mechanism.* Near the energy 0 the wave ψ_n = i^nA_n+(−i)^nB_n satisfies a Zakharov–Shabat system, in which the part of q that alternates in sign, (−1)^ng, is the potential. A slowly varying part f of q is an additional "gauge potential". It can be removed by the phase e^{iF}, F' = f, so the effective potential is g·e^{−iF}, and its k-th derivative contains g·f^{(k−1)}. For k ≥ 2 this is not controlled by the 2k-th derivative and the (2k+2)-norm of f.

Here A(2cos φ) = (2cos φ·4sin²φ)^{2k} = |b(e^{iφ})|² with b(z) = ((z²+1)(z²−1)²)^k. Put N_b(x) = ‖b(S)x‖_2²+‖x‖_{2k+2}^{2k+2}. For f, g ∈ C_c^∞(ℝ;ℝ) and t > 0 let x^t be the sequence with
(9.1) x^t_{2n} = 0, x^t_{2n+1} = t(f(tn)+(−1)^ng(tn)), that is p_n = 1, q_n = t(f(tn)+(−1)^ng(tn)).
Let F(X) = ∫_{−∞}^Xf and Q = (i/2)g·e^{−iF} ∈ C_c^∞(ℝ;ℂ).

**Lemma 9.1.** (a) limsup_{t→0}t^{−(2k+1)}N_b(x^t) ≤ C(‖g^{(k)}‖_2²+‖f‖_{2k+2}^{2k+2}+‖g‖_{2k+2}^{2k+2}).
(b) liminf_{t→0}t^{−(2k+1)}H_A(x^t) ≥ c‖(g·e^{−iF})^{(k)}‖_2², *with C, c > 0 that depend only on k.*

*Proof.* (a) Let T be the shift in n. Then b(S)x^t has the entries 0 for even indices and ((T+1)^k(T−1)^{2k}q)_n for the index 2n+1. The part tf(tn) of q gives at most 2^kt·t^{2k}‖f^{(2k)}‖_∞ at each of O(1/t) places, so the square of the ℓ² norm is O(t^{4k+1}) = o(t^{2k+1}). We have (T+1)^k[(−1)^nh_n] = (−1)^n((1−T)^kh)_n. So the part with g gives at most 4^k‖t(T−1)^kg(t·)‖_2 for the ℓ² norm, and t²Σ_n|((T−1)^kg(t·))_n|² = t^{2+2k−1}(‖g^{(k)}‖_2²+o(1)). Finally ‖x^t‖_{2k+2}^{2k+2} = t^{2k+2}Σ_n|f(tn)+(−1)^ng(tn)|^{2k+2} ≤ C t^{2k+1}(‖f‖_{2k+2}^{2k+2}+‖g‖_{2k+2}^{2k+2}+o(1)).

(b) We use Lemma 6.1 and keep only the integral over |y| ≤ tX, X > 0 fixed. Let y = tε, |ε| ≤ X, and let ψ solve ψ_{n+1}+q_nψ_n+ψ_{n−1} = yψ_n. Define A_n, B_n by i^nA_n = ½(ψ_n−iψ_{n+1}), (−i)^nB_n = ½(ψ_n+iψ_{n+1}). Then ψ_n = i^nA_n+(−i)^nB_n = i^nA_{n−1}+(−i)^nB_{n−1}, and from ψ_{n+1} = (y−q_n)ψ_n−ψ_{n−1} one finds
A_n = A_{n−1}−(i/2)(y−q_n)(A_{n−1}+(−1)^nB_{n−1}), B_n = B_{n−1}+(i/2)(y−q_n)((−1)^nA_{n−1}+B_{n−1}).
Here y−q_n = t(ε−f(tn)−(−1)^ng(tn)). So with Y_n = (A_n,B_n)^T we have Y_n = (I+tE_n+t(−1)^nE'_n)Y_{n−1}, where E_n, E'_n are values at tn of smooth matrix functions and
E = (i/2)[[−(ε−f), g],[−g, ε−f]].
As in the proof of Lemma 2.6(i) the oscillating part can be removed: with G_n = I+½t(−1)^nE'_n one has G_n^{−1}(I+tE_n+t(−1)^nE'_n)G_{n−1} = I+tE_n+O(t²), because ½(−1)^nE'_n−½(−1)^{n−1}E'_{n−1} = (−1)^nE'_n+O(t). (Outside the supports of f and g, E' is not 0, but there G_n = I+O(t), which does not change the limits.) So, as t → 0, A_n and B_n converge, uniformly for tn in compact sets and |ε| ≤ X, to the solution of
A' = −(i/2)(ε−f)A+(i/2)gB, B' = (i/2)(ε−f)B−(i/2)gA
with the corresponding data at the right end. Put A = e^{−i(εX_1−F)/2}𝒜, B = e^{i(εX_1−F)/2}ℬ, where X_1 is the variable. Then
𝒜' = Qe^{iεX_1}ℬ, ℬ' = Q̄e^{−iεX_1}𝒜, Q = (i/2)ge^{−iF}.
The solution û of Section 6 is e^{−inφ} for large n, φ = π/2−arcsin(tε/2). There (−i)^nB_n = ½e^{−inφ}(1+ie^{−iφ}) = e^{−inφ}(1+O(t)) and A_n = O(t). To the left of the support û_n = 𝔞e^{−inφ}+𝔟e^{inφ}, so |B_n| = |𝔞|+O(t). Hence |𝔞(φ)| → |a(ε;−Q)| = |a(ε;Q)| uniformly for |ε| ≤ X, with a(ε;Q) as in (2.5). (The system (2.5) has the opposite sign of q; the substitution b_x → −b_x changes q into −q and leaves a_x unchanged.) With A(y) = (4tε)^{2k}(1+O(t²)) and (4−y²)^{1/2} = 2+O(t²) Lemma 6.1 gives
liminf t^{−(2k+1)}H_A(x^t) ≥ (4^{2k}/π)∫_{−X}^Xε^{2k}log|a(ε;Q)|²dε.
Let X → ∞. By Lemma 2.6 for N = 1 and m = k (one component, w_0 = 2^{−k}) the integral over ℝ is 2^{k+1}π times the limit energy of Q, and by Proposition 3.2 this is at least c‖Q^{(k)}‖_2² = (c/4)‖(ge^{−iF})^{(k)}‖_2². ∎

*Proof of Theorem C.* **Step 1: finite sequences with a large quotient.** Fix a real g ∈ C_c^∞(ℝ), g ≢ 0, and a real χ_0 ∈ C_c^∞(ℝ), 0 ≤ χ_0 ≤ 1, χ_0 = 1 in a neighbourhood of supp g. For μ ≥ 1 let f_μ(X) = χ_0(X)cos μX and F_μ(X) = ∫_{−∞}^Xf_μ. Then ‖f_μ‖_{2k+2} ≤ C uniformly in μ. We claim
(9.2) ‖(ge^{−iF_μ})^{(k)}‖_2 → ∞ as μ → ∞.
On supp g we have F_μ' = cos μX, so |F_μ^{(i)}| ≤ μ^{i−1} for i ≥ 1, and F_μ^{(k)} = ±μ^{k−1}τ(μX) with τ = cos or τ = sin. By the formula for higher derivatives of a composition, (e^{−iF_μ})^{(l)} is e^{−iF_μ} times −iF_μ^{(l)} plus a linear combination of products F_μ^{(i_1)}⋯F_μ^{(i_r)} with r ≥ 2 and i_1+…+i_r = l; these products are at most μ^{l−r} ≤ μ^{l−2}. So for 1 ≤ l ≤ k the function (e^{−iF_μ})^{(l)} is at most Cμ^{l−1} on supp g, and by Leibniz' formula
|(ge^{−iF_μ})^{(k)}| ≥ μ^{k−1}|g(X)τ(μX)| − Cμ^{k−2}(1_{supp g}) (here k ≥ 2 is used: the terms g^{(k−l)}(e^{−iF_μ})^{(l)} with 1 ≤ l < k are at most Cμ^{k−2}, and the term with l = 0 is at most C ≤ Cμ^{k−2}).
Since ‖gτ(μ·)‖_2² → ½‖g‖_2² > 0, (9.2) follows.

By Lemma 9.1 and (9.2) we find for every K ≥ 1 a number μ, and then t_0 > 0, such that for 0 < t < t_0 the sequence x^t formed with f_μ and g satisfies H_A(x^t) ≥ K·N_b(x^t); moreover N_b(x^t) > 0, and N_b(x^t) → 0, ‖x^t‖_∞ → 0 as t → 0. So for i = 1, 2, … there are finitely supported real x^{(i)} with
‖x^{(i)}‖_∞ ≤ 2^{−i}, 0 < N_b(x^{(i)}) ≤ 2^{−i}, H_A(x^{(i)}) ≥ 2^iN_b(x^{(i)}).

**Step 2: the matrix J.** Let r_i be the smallest integer ≥ 2^{−i}/N_b(x^{(i)}). Then 2^{−i} ≤ r_iN_b(x^{(i)}) ≤ 2^{1−i}. Let dj be a sequence on {j ≥ 1}, equal to 0 for j < L_0, which consists of r_1 translates of x^{(1)}, then r_2 translates of x^{(2)}, and so on, by even numbers, such that consecutive blocks are separated by more than L_0 zeros, where L_0 is larger than deg b and than the range of the local terms t_k of H_A (measured in the index j). Let J be the matrix with 2(p_n−1) = dj_{2n}, q_n = dj_{2n+1}. Then dj_j → 0, so J−J_0 is compact and J ∈ 𝒥. Since the blocks are separated, ‖b(S)dj‖_2²+‖dj‖_{2k+2}^{2k+2} = Σ_ir_iN_b(x^{(i)}) ≤ Σ2^{1−i} < ∞. So (r2) holds and dj ∈ ℓ^{2k+2}.

On the other hand let x^{(n)} be the truncations in (F3)(b), with n_0 = 1 (|dj_j| ≤ ½ for all j). If 2n lies in the gap behind the last translate of x^{(i)}, then x^{(n)} is a finite sum of blocks that are separated by more than the range of the local terms, and H_A is invariant under translations by even numbers; so H_A(x^{(n)}) = Σ_{i'≤i}r_{i'}H_A(x^{(i')}) ≥ Σ_{i'≤i}2^{i'}r_{i'}N_b(x^{(i')}) ≥ i. So sup_nH_A(x^{(n)}) = ∞, and Λ_A(J) = ∞ by (F3)(b). ∎

*Remarks.* 1. For k = 1 the statement is false (sheet, Theorem 2): then all zeros are double. In the argument above ‖(ge^{−iF})'‖_2 is bounded by ‖g'‖_2+‖fg‖_2 ≤ ‖g'‖_2+‖f‖_4‖g‖_4, in accordance with this. 2. The matrix J in the proof has p_n = 1 for all n, so already for discrete Schrödinger operators (r2) and dj ∈ ℓ^{2k+2} are not sufficient.

## 10. Numerical checks

None of the proofs depends on a computation. The programs are in `code_blind_A/`, their outputs in the files `*_output.txt` there.

* `test_circle_basic.py`: the exact local formula for H_W (Taylor coefficients of log(1+ᾱ_nzf_{n+1})) agrees with ∫W log|𝔞|²dm to 12 digits for seven weights. The quotient of t^{−(2m+1)}H_W(α^t) and of the limit in Lemma 2.6 tends to 1 (also for N = 2, 3, so the waves at different critical points decouple). The homogeneous parts H_{2j}(α^t)t^{−(2m+1)} converge (Lemma 2.3).
* `coercivity_nls.py`: minimum of (2π)^{−1}∫ξ^{2m}log|a|²dξ divided by ∫(|u^{(m)}|²+|u|^{2m+2}), over periodic trigonometric polynomials u, from random starts: 1.000 for m = 1, 2, 3, about 0.89 for m = 4.
* `coercivity_discrete.py`: minimum of H_W/N_m over all periodic α with ‖α‖_∞ ≤ 0.1 or 0.3 for (m,N) = (1,1), (2,1), (3,1), (2,2), (3,2), (2,3) and periods 12, 24, 36: between 0.7·2^{−m} and 2^{−m}, without a trend when the period grows.
* `line_lib.py`, `test_line_basic.py`: the local formula for H_A agrees with the sum rule (integral of log|𝔞| plus ΣF_A(E_j)) to 9 digits for random matrices with eigenvalues outside [−2,2]. t^{−(4k+3)}H_A(x^t) and its homogeneous parts converge.
* `coercivity_kdv.py`, `coercivity_kdv_more.py`: minimum of the KdV energy of order 2k divided by ∫(|V^{(2k)}|²+|V|^{2k+2}): 0.1802 for k = 1 and 0.0122 for k = 2 (18 modes), stable when the number of modes grows. (So the constants in the Proposition are small for larger k, but positive.)
* `coercivity_discrete_line.py`: minimum of H_{A_m}/N_m over all periodic x with ‖x‖_∞ ≤ 0.2 or 0.4: at least 0.112 for m = 1 (periods up to 56) and at least 0.023 for m = 2 (periods up to 60).
* `test_theoremC.py`: with p = 1 and q as in (9.1) the quotient H_A/N_b stays bounded for k = 1 when μ grows, and grows for k = 2 and k = 3 (from 1.4 to 3.8, respectively from 1.4 to 12.1, when μ goes from 16 to 32).
* `value_function.py`, `value_function_sequences.py`: checks of Section 12. For four weights, among them (1−cos θ)²(1+cos θ) and one with generic angles, e_W ≥ 0, e_W = 0 on the minimizing continuation, and e_W/|a_L−Ψ_W|² is between 0.14 and 1.06. For the weight (1−cos θ)²(1+cos θ) and Lukic's sequence α_n = c(1+(−1)^n)(n+1)^{−1/4} the numbers n·e_W tend to positive constants, so the sum diverges, as it must. (A test for the critical points ±π/4 with multiplicities 3, 3 was inconclusive: e_W is there too small for the precision of the solver.)

## 11. Remarks and corrections of the statements

1. *Corollary.* For even m the polynomial A = (4−x²)^{m−1}U_N^{2m} is negative on both sides outside [−2,2] near ±2, so it is not one of the weights A ≥ 0 of the sheet. The Corollary is correct if Λ_A(J(α)) is understood as the integral over [−2,2] (there is no other spectrum). A sentence about this should be added.
2. *Theorem B.* "(r2)" uses a real polynomial b with |b|² = A(2cos φ) on the circle. Only its zeros on |z| = 1 matter; see Step 0 of the proof.
3. *Proposition.* Correct as stated. In fact more is proved: the two-sided estimate holds for every functional with (H1)–(H4), and δ, c, C depend only on the weight.
4. *Theorem C.* Correct as stated; the example can be taken with p_n = 1 for all n. For k = 1 the statement would be false.
5. *Why equal multiplicities and regular polygons (heuristic remark).* Two properties are used: Θ is closed under the resonances, and there is one scaling for all critical points. If one of them fails, waves at critical frequencies produce terms at frequencies where W does not vanish to the right order, and the method gives nothing. This agrees with the known failure of the original conjecture and with Theorem C, where the scalings at 0 and at ±2 are different.
6. *What is not effective.* Theorem 1 is proved by contradiction, so c is not explicit.

## 12. By-product (not requested): an exact local condition for every weight on the circle

The value functions of Section 1 can be computed on the circle, for every weight. This gives a condition without any assumption on the critical points and their multiplicities. It is not used above. I have not searched the literature for it, and it has not been checked by anybody else.

Let W ≥ 0 be a trigonometric polynomial, W ≢ 0, of degree at most L, L ≥ 1. By the theorem of Fejér and Riesz W = |D|² on |z| = 1 with a polynomial D of degree ≤ L without zeros in |z| < 1. For a Schur function f let F(f) = −∫W log(1−|f|²)dm ∈ [0,∞]. If a_0, a_1, … are its Schur parameters, |a_i| < 1, and f_1 is the Schur function with the parameters a_1, a_2, …, then [II, eq:step]
(12.1) F(f) = h(a_0, …, a_L) + F(f_1).

**Lemma 12.1.** *For a polynomial B of degree ≤ L−1 let A_B be the polynomial of degree ≤ L without zeros in |z| < 1 for which A_B(0) > 0 and |A_B|² = W+|B|² on |z| = 1, and let f_B = B/A_B.*
(a) *f_B is a Schur function. If f is a Schur function with the same first L Schur parameters, then F(f) ≥ F(f_B)+∫W|f−f_B|²dm.*
(b) *B ↦ (first L Schur parameters of f_B) is a homeomorphism of ℂ^L onto 𝔻^L.*

*Proof.* (a) |f_B| ≤ 1 on |z| = 1 and A_B is outer, so f_B is a Schur function; 1−|f_B|² = W/|A_B|² > 0 almost everywhere, so its Schur parameters are in 𝔻. The function −log(1−|w|²) on 𝔻 has a Hessian with the eigenvalues 2/(1−|w|²) and 2(1+|w|²)/(1−|w|²)², both ≥ 2. Hence −log(1−|w'|²) ≥ −log(1−|w|²)+2Re(w̄(w'−w))/(1−|w|²)+|w'−w|². Take w = f_B, w' = f, multiply by W and use W/(1−|f_B|²) = |A_B|²:
F(f) ≥ F(f_B)+2Re∫B̄A_B(f−f_B)dm+∫W|f−f_B|²dm.
The first L Taylor coefficients of f and f_B agree, and B̄ has only frequencies ≥ −(L−1). So B̄A_B(f−f_B) has only positive frequencies, and the integral in the middle is 0.
(b) A_B, and so the map, is continuous in B. It is injective: if f_B and f_{B'} have the same first L parameters, then (a), used twice, gives f_B = f_{B'}; then |A_B|² = W/(1−|f_B|²) = |A_{B'}|², A_B = A_{B'}, B = B'. It is proper: F(f_B) = ∫W log(1+|B|²/W)dm → ∞ as the coefficients of B tend to ∞, while by (a) F(f_B) is at most F of the Schur function with the parameters (a_0,…,a_{L−1},0,0,…), which is bounded if (a_0,…,a_{L−1}) stays in a compact subset of 𝔻^L. By Brouwer's theorem on the invariance of domain the image is open; as the map is proper, it is closed; so it is 𝔻^L, and the inverse is continuous. ∎

For z ∈ 𝔻^L let f^z be the function f_B with the first L Schur parameters z, 𝒱(z) = F(f^z), and let Ψ_W(z) be the next Schur parameter (with the index L) of f^z. These functions are continuous, 𝒱(0) = 0 and Ψ_W(0) = 0. Let
e_W(a_0,…,a_L) = h(a_0,…,a_L)+𝒱(a_1,…,a_L)−𝒱(a_0,…,a_{L−1}).

**Lemma 12.2.** *There are δ, c, C > 0 with c|a_L−Ψ_W(a_0,…,a_{L−1})|² ≤ e_W(a_0,…,a_L) ≤ C|a_L−Ψ_W(a_0,…,a_{L−1})|² if all |a_i| ≤ δ.*

*Proof.* Let f̃ be the Schur function with the first parameter a_0 and f̃_1 = f^{(a_1,…,a_L)}, and f* = f^{(a_0,…,a_{L−1})}. By (12.1) e_W = F(f̃)−F(f*). Both functions have the first L parameters a_0,…,a_{L−1}. Their Taylor coefficients of order L differ by σ = Π_{i<L}(1−|a_i|²)·(a_L−Ψ_W(a_0,…,a_{L−1})). *Lower bound:* f̃−f* = z^Lg with g(0) = σ, so by Lemma 12.1(a) e_W ≥ ∫|Dg|²dm ≥ |D(0)|²|σ|². *Upper bound:* by (12.1) and Lemma 12.1(a) for f̃_1, f̃ minimizes F among all Schur functions with the first L+1 parameters a_0,…,a_L. So e_W ≤ F(f)−F(f*) for f = f*+σz^LD²/D(0)², if this is a Schur function. Write f* = B/A; for small δ |A|² = W+|B|² ≤ C_1. So 1−|f*|² ≥ W/C_1, while |f−f*| = |σ|W/|D(0)|² on |z| = 1. Hence for |σ| ≤ σ_0 we have 1−|w|² ≥ W/(2C_1) for all w on the segment from f*(z) to f(z). So f is a Schur function, and by Taylor's formula and the bound 4/(1−|w|²)² for the Hessian W·(−log(1−|f|²)+log(1−|f*|²)−2Re(f̄*(f−f*))/(1−|f*|²)) ≤ C W·W^{−2}|σ|²W² ≤ C|σ|². The linear term has the integral 0, as in Lemma 12.1. So e_W ≤ C|σ|². ∎

**Theorem D.** *Let W ≥ 0, W ≢ 0, be any trigonometric polynomial of degree ≤ L, and let w, α belong to a probability measure on the circle with infinite support. Then ∫W log w dm > −∞ if and only if α_n → 0 and*
Σ_n|α_{n+L}−Ψ_W(α_n,…,α_{n+L−1})|² < ∞.

*Proof.* In both cases α_n → 0 (Rakhmanov). Let |α_n| ≤ δ for n ≥ n_0. Σ_{n_0≤n<R}e_W(α_n,…,α_{n+L}) = Σ_{n_0≤n<R}h(α_n,…,α_{n+L})+𝒱(α_R,…,α_{R+L−1})−𝒱(α_{n_0},…,α_{n_0+L−1}), and the sum of the h differs from H_W(α·1_{[n_0,R)}) by a bounded number of bounded terms. So the partial sums of Σe_W, whose terms are ≥ 0, are bounded if and only if sup_RH_W(α·1_{[n_0,R)}) < ∞. Use (F2) and Lemma 12.2. ∎

*Example.* W = 1−cos θ, L = 1: B = b, A_B = α_0+α_1z with 2α_0α_1 = −1, and one finds Ψ_W(a) = a/(1+|a|). The condition is α_{n+1}−α_n/(1+|α_n|) ∈ ℓ², which is equivalent to (S−1)α ∈ ℓ², α ∈ ℓ⁴. If all zeros of D are on |z| = 1 (as for the products in Simon's conjecture), then the linear part of a_L−Ψ_W(a_0,…,a_{L−1}) at 0 is Σ_id_ia_{L−i}/d_0, D = Σd_iz^i, that is, Π_k(S−e^{−iθ_k})^{m_k}α up to a constant; the nonlinear part replaces the ℓ^p conditions and the interaction terms. How to read off ℓ^p conditions for general W is a different question; for one critical point and for regular polygons with equal multiplicities Theorem A does this.

*Line.* In the same way the value function 𝒱_A (infimum of the sum of the t_k over all finitely supported continuations with |x_j| ≤ 1 to the right) gives for every polynomial A ≥ 0 a local function e_A ≥ 0 of boundedly many neighbouring coefficients with: Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0 and Σe_A < ∞. Here 𝒱_A is finite because H_A ≥ 0, and it tends to 0 at 0. I have not computed the minimizers on the line.

