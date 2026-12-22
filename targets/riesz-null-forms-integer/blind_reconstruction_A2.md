Curated by Paata Ivanisvili

# Blind reconstruction A2 — target `riesz-null-forms-integer`, Theorems 4, 5, 6

## 0. Verdict

| Claim | Verdict | Level | Black box used |
|---|---|---|---|
| Theorem 4 (i), (ii) | **VALID**, own complete proof (Sections 1–3) | 1 | none |
| Theorem 5 (i) | **VALID** | 1 | Theorem 3 of the statements A (allowed) |
| Theorem 5 (ii) | **VALID**, own complete proof (Section 4) | 1 | none |
| Theorem 6 | **VALID**: own strict certificates with 27, 19 and 6 terms, exact integer arithmetic (Sections 5, 6); the consequences are deduced from Theorem 5 (ii), so they do not need the black box either | 1 | none |

Read from the repository: `blind_statements_A2.md` only. The hints file was not opened. No corrections to the statements are needed.

**Idea.** Pair a kernel B with a symmetric function Φ of the triangle. By symmetry the pairing sees only the cyclic sum of B, so by (A1) it equals c_B times the pairing with T_s, which is ψ̂_1(0) = 0. In the harmonic analysis of ℝ×S^{d−1} (logarithm of the ratio of two sides, angle) B has a positive spectral measure, T_s is the point (l,τ) = (1,0), and the pairing is the integral of ψ̂ ≥ 0 against this measure. So the measure lives on the zero set of ψ̂. For Theorem 5 the same argument is applied to Φ pulled back by an average over a "j-dimensional" symmetric measure on pairs of vectors. For products of powers ψ̂_l(τ) is a quotient of Gamma functions; if the exponents a_j are integers, it is a positive factor times a polynomial in (l,τ²), and a certificate is a finite list of integers.

## 1. The invariant integral

*Conventions.* The set 𝒯 is the same for all d ≥ 2: all (P,Q,R) ∈ (0,∞)³ for which √P, √Q, √R satisfy the three (non-strict) triangle inequalities. So "kernel of order s", (A1), (A2) and the bound C(Mμ)^{−s} do not involve d. Let 𝓑_s be the space of kernels B of order s with ‖B‖ := sup_𝒯|B|(Mμ)^s < ∞. (A2) implies B ∈ 𝓑_s, since M^{−s−1}μ^{1−s} = (Mμ)^{−s}μ/M. We have T_s(P,Q,R) = (P+Q−R)/(2(PQ)^{(s+1)/2}), |T_s| ≤ (PQ)^{−s/2} and √(PQ) ≥ Mμ/2, so T_s ∈ 𝓑_s; and

(1.1) p_s(P,Q,R) = T_s(P,Q,R)+T_s(P,R,Q)+T_s(Q,R,P).

For B ∈ 𝓑_s put b(t,ξ) = B(e^t,e^{−t},2cosh t−2ξ), (t,ξ) ∈ ℝ×[−1,1]∖{(0,1)}. This is a continuous function, even in t, and by homogeneity

(1.2) B(|u|²,|v|²,|u−v|²) = (|u||v|)^{−s} b(log(|u|/|v|), û·v̂) for vectors u ≠ v, both ≠ 0, û = u/|u|.

The function of T_s is b = ξ. Conversely every continuous b, even in t, gives a kernel of order s. Let D(t,ξ) = (2cosh t−2ξ)^{1/2}. With C = C(s),

(1.3) C^{−1}(1+D^{−s}) ≤ (Mμ)^{−s} ≤ C(1+D^{−s}) at the point (e^t,e^{−t},D²).

*Proof of (1.3).* The sides are e^{t/2}, e^{−t/2}, D. If |t| ≥ 1, then (1−1/e)e^{|t|/2} ≤ D ≤ 2e^{|t|/2}, so M ∈ [e^{|t|/2},2e^{|t|/2}], μ ∈ [(1−1/e)e^{−|t|/2},e^{−|t|/2}], and all three quantities lie between positive constants. If |t| ≤ 1, then 1 ≤ M ≤ 4 and e^{−1/2}min(1,D) ≤ μ ≤ min(1,D). ∎

So B ∈ 𝓑_s means |b| ≤ C(1+D^{−s}). Let 𝓜_d = ℝ×S^{d−1}, dm = dt dσ(ω), and fix e ∈ S^{d−1}.

**Lemma 1.** Let f : 𝒯 → ℂ be a Borel function, homogeneous of degree −d, and J_d(f) = ∫_{𝓜_d} f(e^t,e^{−t},2cosh t−2ω·e) dm. If J_d(|f|) < ∞, then the same is true for the functions which arise from f by permutations of the three variables, and J_d has the same value for all of them.

*Proof.* With v = e^{−t}ω we have dv = e^{−dt}dt dσ(ω) and f(1,|v|²,|e−v|²) = e^{dt}f(e^t,e^{−t},2cosh t−2ω·e). So J_d(f) = ∫_{ℝ^d}f(1,|v|²,|e−v|²)dv. The substitution v → e−v exchanges the last two variables. The inversion v = w/|w|² has |v|² = |w|^{−2}, |e−v|² = |e−w|²|w|^{−2}, dv = |w|^{−2d}dw, so J_d(f) = ∫f(|w|²,1,|e−w|²)dw: this exchanges the first two variables. ∎

Let δ = d−s, let Φ = Σx_aS_a be a function as in the definition of a dual certificate, and ψ(t,ξ) = Φ(e^t,e^{−t},2cosh t−2ξ).

**Lemma 2.** (a) ∫_{𝓜_d}(Mμ)^{−s}|ψ| dm < ∞ (arguments (e^t,e^{−t},2cosh t−2ω·e)). In particular ψ(t,ω·e) ∈ L¹(𝓜_d), and ψ̂_l is continuous, real, and even: ψ̂_l(τ) = ∫ψ(t,ω·e)P_l(ω·e)cos(τt)dm.
(b) If B ∈ 𝓑_s and B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = c·p_s, then J_d(BΦ) = c·ψ̂_1(0).

*Proof.* (a) ψ is a combination of terms e^{−(α−β)t}D^{−2γ}, {α,β,γ} = {a₁,a₂,a₃}. For |t| ≥ 1 we have D ≥ (1−1/e)e^{|t|/2}, so the term is at most Ce^{−(δ−2β)|t|} for t > 0 and Ce^{−(δ−2α)|t|} for t < 0, and (Mμ)^{−s} is bounded. For |t| ≤ 1 we have D² ≥ t²+|ω−e|², and the product is at most CD^{−s−2γ} with s+2γ < s+δ = d; this is integrable, because 𝓜_d has dimension d. Finally ψ is even in t, since Φ is symmetric.
(b) BΦ is homogeneous of degree −d. By Lemma 1 and the symmetry of Φ, 3J_d(BΦ) = J_d([B(P,Q,R)+B(P,R,Q)+B(Q,R,P)]Φ) = c·J_d(p_sΦ), and by (1.1) this is 3c·J_d(T_sΦ). The function of T_s is ξ = P_1(ξ), so J_d(T_sΦ) = ψ̂_1(0). ∎

## 2. The uniqueness lemma

Let (Pos_d) be the condition: ∬B_x(y,z)ρ(y)ρ(z)dydz ≥ 0 for all real ρ ∈ C_c^∞(ℝ^d∖{x}). By translation invariance it does not depend on x. (For B ∈ 𝓑_s the integral converges absolutely: on the support of ρ⊗ρ we have (Mμ)^{−s} ≤ C(1+|y−z|^{−s}), and s < d.) Let B^{(l,τ)} be the kernel of order s with the function cos(τt)P_l(ξ), P_l belonging to ℝ^d. By (1.3), ‖B^{(l,τ)}‖ ≤ C. B^{(1,0)} = T_s.

**Lemma 3.** Let 1 < s < d, let (X,λ) be a σ-finite measure space, F : X → 𝒯 and g : X → ℝ measurable with ∫_X(Mμ)^{−s}(F(x))|g(x)|dλ(x) < ∞. For B ∈ 𝓑_s put Λ(B) = ∫_XB(F(x))g(x)dλ(x), and Λ_l(τ) = Λ(B^{(l,τ)}). Suppose that Λ_l(τ) ≥ 0 for all l, τ. Let B ∈ 𝓑_s satisfy (Pos_d) and Λ(B) = 0.
(a) If B has a representation as in (A3) with functions b_l ≥ 0, then b_l(τ)Λ_l(τ) = 0 for every l and almost every τ.
(b) If Λ_l(τ) > 0 for all (l,τ) ≠ (1,0), then B = cT_s with a constant c.

*Proof. Step 1: regularization.* Let p = (t,ω), p' = (t',ω') ∈ 𝓜_d. For a function f(t,ξ), even in t, write f(p,p') = f(t−t',ω·ω'). Such kernels are symmetric and invariant under G = ℝ×O(d) and under t → −t; conversely, a kernel on 𝓜_d with these invariances is of this form. In particular the composition of two such kernels is again of this form, hence symmetric; so any two of them commute. Let dist(p,p')² = |t−t'|²+|ω−ω'|²; this is a metric, dist ≤ D(p,p'), and D ≤ 2dist if dist ≤ 1. Let θ : [0,∞) → [0,1] be continuous, θ = 1 on [0,½], θ = 0 on [1,∞), and χ_η = c_ηθ(D/η), 0 < η ≤ ¼, where c_η ≤ Cη^{−d} is such that ∫χ_η(p,p')dm(p') = 1. Then χ_η(p,p') = 0 if dist(p,p') > η. Put

 b_η(p,p'') = ∬χ_η(p,p₁)b(p₁,p₂)χ_η(p₂,p'')dm(p₁)dm(p₂).

It is of the form b_η(t−t'',ω·ω'') with a continuous function b_η(t,ξ), even in t. We claim

(2.1) |b_η| ≤ C(1+D^{−s}) with C independent of η, and b_η → b as η → 0 at every (t,ξ) ≠ (0,1).

We have |b(p₁,p₂)| ≤ C(1+dist(p₁,p₂)^{−s}). If dist(p,p'') ≥ 4η, then dist(p₁,p₂) ≥ ½dist(p,p'') whenever the integrand does not vanish. If dist(p,p'') < 4η, then ∫χ_η(p,p₁)dist(p₁,p₂)^{−s}dm(p₁) ≤ Cη^{−d}·Cη^{d−s} ≤ C'dist(p,p'')^{−s} for every p₂, because 𝓜_d has dimension d > s. So |b_η| ≤ C(1+dist^{−s}) ≤ C'(1+D^{−s}). The convergence follows from the continuity of b.

*Step 2: positivity.* For real φ ∈ C_c(𝓜_d) we have ∬b(p₁,p₂)φ(p₁)φ(p₂)dm dm ≥ 0. For φ ∈ C_c^∞ this is (Pos_d) with ρ(x+u) = |u|^{s−d}φ(log|u|,û), by (1.2) and du = e^{dt}dt dσ; in general approximate φ uniformly with supports in a fixed compact set (b is locally integrable). With φ = Σ_jc_jχ_η(p_j,·) we get Σ_{j,k}c_jc_kb_η(p_j,p_k) ≥ 0 for real c_j, and, b_η being real and symmetric, also Σc_jc̄_kb_η(p_j,p_k) ≥ 0 for complex c_j. So b_η defines a continuous positive definite function on G, bi-invariant under the stabilizer O(d−1) of e. By Bochner's theorem for this Gelfand pair (spherical functions e^{iτt}P_l(ω·e); for d ≥ 3 one may as well take SO(d), SO(d−1), because the double cosets are the same; for d = 2 this is Bochner's theorem on the abelian group ℝ×SO(2) for functions even in the angle),

(2.2) b_η(t,ξ) = Σ_{l≥0}∫_ℝcos(τt)P_l(ξ)dβ_l^η(τ), β_l^η ≥ 0, Σ_lβ_l^η(ℝ) = b_η(0,1) < ∞,

with unique even measures β_l^η.

*Step 3: change of η.* Let χ̂_{η,l}(τ) = ∫χ_η(t,ω·e)P_l(ω·e)cos(τt)dm. It is real, |χ̂_{η,l}| ≤ 1, and χ̂_{η,l}(τ) → 1 as η → 0. By the Funk–Hecke formula

(2.3) ∫χ_η(p,p')e^{−iτt'}Y(ω')dm(p') = χ̂_{η,l}(τ)e^{−iτt}Y(ω) for every spherical harmonic Y of degree l.

So, by the addition theorem Σ_mY_{lm}(ω)Y_{lm}(ω') = (dim_l/|S^{d−1}|)P_l(ω·ω'), dim_l = number of the Y_{lm}, regularizing b_η with χ_{η'} multiplies β_l^η by χ̂_{η',l}². As χ_η and χ_{η'} commute, the result is the same as regularizing b_{η'} with χ_η. By uniqueness

(2.4) χ̂_{η',l}²β_l^η = χ̂_{η,l}²β_l^{η'}.

*Step 4.* Let B^η ∈ 𝓑_s be the kernel with the function b_η. By (2.1), (1.3) we have sup_η‖B^η‖ < ∞ and B^η → B pointwise, so Λ(B^η) → Λ(B) = 0 by dominated convergence. In the same way Λ_l(τ) is continuous in τ and bounded, and by (2.2) and Fubini's theorem Λ(B^η) = Σ_l∫Λ_ldβ_l^η. Fix η'. By (2.4), since Λ_l ≥ 0 and χ̂² ≤ 1,

 Σ_l∫Λ_lχ̂_{η,l}²dβ_l^{η'} = Σ_l∫Λ_lχ̂_{η',l}²dβ_l^η ≤ Λ(B^η) → 0 (η → 0),

and Fatou's lemma gives Σ_l∫Λ_ldβ_l^{η'} = 0 for every η'.

*(b)* Now β_l^{η'} has no mass outside (l,τ) = (1,0), so b_{η'}(t,ξ) = c(η')ξ. With η' → 0 we get b(t,ξ) = cξ for (t,ξ) ≠ (0,1), that is B = cT_s.

*(a)* For ρ(x+u) = |u|^{s−d}φ(log|u|,û) the inner integral in (A3) is ∫e^{−iτt}Y_{lm}(ω)φ(t,ω)dm. For φ = Σ_jc_jχ_η(p_j,·) it equals χ̂_{η,l}(τ)Σ_jc_je^{−iτt_j}Y_{lm}(ω_j) by (2.3). With the addition theorem (A3) becomes

 Σ_{j,k}c_jc_kb_η(p_j,p_k) = Σ_{j,k}c_jc_kΣ_l(dim_l/|S^{d−1}|)∫b_l(τ)χ̂_{η,l}(τ)²cos(τ(t_j−t_k))P_l(ω_j·ω_k)dτ.

One point gives that the total mass is finite, two points give (2.2) with dβ_l^η = (dim_l/|S^{d−1}|)b_lχ̂_{η,l}²dτ. By Step 4, b_lχ̂_{η,l}²Λ_l = 0 a.e. for every η; let η → 0. ∎

## 3. Proof of Theorem 4

Let Φ be a dual certificate for (s,d). In Lemma 3 take X = 𝓜_d, dλ = dm, F(t,ω) = (e^t,e^{−t},2cosh t−2ω·e) and g(t,ω) = ψ(t,ω·e); the integrability condition is Lemma 2(a). Then Λ(B) = J_d(BΦ) and Λ_l(τ) = ψ̂_l(τ) ≥ 0. If B ∈ 𝓑_s has (A1), then Λ(B) = c_Bψ̂_1(0) = 0 by Lemma 2(b).

*(i)* Suppose that B has (A1), (A2) and a representation as in (A3) with b_l ≥ 0 and b_l(τ) > 0 for τ ≠ 0. Then B ∈ 𝓑_s, and (Pos_d) holds. By Lemma 3(a), b_lψ̂_l = 0 a.e. for every l. But for some l and τ₀ ≠ 0 we have ψ̂_l(τ₀) > 0, so ψ̂_l > 0 in a neighbourhood of τ₀, where b_l > 0: a contradiction. If (s,d) were positive, (A3) would give such a kernel, since b_l(τ) ≥ c_lτ²(1+|τ|)^{−N_l}. ∎

*(ii)* B ∈ 𝓑_s satisfies (Pos_d) and Λ(B) = 0; the certificate is strict. By Lemma 3(b), B = cT_s, and (A1) gives cp_s = c_Bp_s. Since p_s(1,1,1) = 3/2, c = c_B. ∎

## 4. Averaging; proof of Theorem 5

**Theorem 5 (i).** Suppose that (s,d) is positive. If (s,d) = (s₀,d₀), there is nothing to prove. If s = s₀ and d > d₀, then (s₀,d₀) is positive by Theorem 3(i) of the statements A (s₀ < d₀ < d). If s ≥ s₀+1 and d−s ≥ d₀−s₀, put j = s−s₀. Then 1 ≤ j ≤ d−d₀, d₀ < d and s−j = s₀ > 1, so (s₀,d₀) is positive by Theorem 3(ii). This is the contraposition of (i). ∎

**Lemma 4 (restriction).** Let 2 ≤ d' < d, s < d', and let B ∈ 𝓑_s satisfy (Pos_d). Then B satisfies (Pos_{d'}).

*Proof.* Let x = 0, ρ ∈ C_c^∞(ℝ^{d'}∖{0}) real, χ ∈ C_c^∞(ℝ^{d−d'}) real, ∫χ = 1, and apply (Pos_d) to ρ(y')ε^{−(d−d')}χ(y''/ε). After the substitution y'' = εa, z'' = εb this says

 ∬∬B(|y'|²+ε²|a|²,|z'|²+ε²|b|²,|y'−z'|²+ε²|a−b|²)ρ(y')ρ(z')χ(a)χ(b) da db dy' dz' ≥ 0.

On the support |B| ≤ C(1+|y'−z'|^{−s}) uniformly in ε ≤ 1, and this is integrable, since s < d'. Let ε → 0. ∎

*The averaging measure.* Let j ≥ 1 be real and k ≥ 1 an integer, with j = k or 1 < j < k. On ℝ^k×ℝ^k let

 dG_j(a,b) = Gr(a,b)^{(j−k)/2}da db, Gr(a,b) = |a|²|b|²−(a·b)²

(Lebesgue measure for j = k). It has the following properties.

(4.1) G_j is invariant under (a,b) → (b,a), (−a,b), (−a,b−a), because Gr and Lebesgue measure are. Also dG_j(λa,λ'b) = (λλ')^jdG_j(a,b) for λ,λ' > 0.

(4.2) ∬f(|a|,|b|)dG_j = C_{jk}∫_0^∞∫_0^∞f(r,q)r^{j−1}q^{j−1}dr dq for f ≥ 0 and for absolutely integrable f, with 0 < C_{jk} < ∞. (C_{11} = 4. For k ≥ 2 use polar coordinates; the angular integral has the density (1−ξ²)^{(j−k)/2}(1−ξ²)^{(k−3)/2} = (1−ξ²)^{(j−3)/2}, integrable because j > 1.)

(4.3) Let σ > j and |F(a)| ≤ C(1+|a|²)^{−σ/2} (F Borel, complex). Then ∬F(a)\overline{F(b)}dG_j converges absolutely and is ≥ 0. Absolute convergence follows from (4.2). For j = k the integral is |∫F|². For 1 < j < k expand (1−ξ²)^{−(k−j)/2} = Σ_{i≥0}c_iξ^{2i}, c_i ≥ 0: so dG_j = Σ_ic_i|a|^{j−k}|b|^{j−k}(â·b̂)^{2i}da db. All terms are ≥ 0, so one may integrate term by term, and (â·b̂)^{2i} is a sum of products g(a)g(b) of monomials in â, b̂ with positive coefficients.

For B ∈ 𝓑_s, s > j, define

 𝓐B(P,Q,R) = ∬B(P+|a|², Q+|b|², R+|a−b|²)dG_j(a,b), (P,Q,R) ∈ 𝒯.

(If P, Q, R are the squared distances of 0, u, v, then the new arguments are those of (0,0), (u,a), (v,b); so they lie in 𝒯.)

**Lemma 5.** Let s₀ = s−j > 0.
(a) ∬(Mμ)^{−s}(P+|a|²,Q+|b|²,R+|a−b|²)dG_j(a,b) ≤ C(Mμ)^{−s₀}(P,Q,R). So 𝓐B is well defined, and 𝓐B ∈ 𝓑_{s₀}.
(b) 𝓐T_s = κT_{s₀} with κ > 0. If the cyclic sum B(P,Q,R)+B(P,R,Q)+B(Q,R,P) is c·p_s, then the cyclic sum of 𝓐B is cκ·p_{s₀}.
(c) Let d = d₀+k, d₀ ≥ 2, and let B^{(l,τ)} be formed with the polynomials P_l of ℝ^d. Then 𝓐B^{(l,τ)} has the function cos(τt)q_{l,τ}(ξ), where q_{l,τ} = Σ_{i≥0}c_i(l,τ)P_i^{(d₀)}, c_i(l,τ) ≥ 0, Σ_ic_i(l,τ) < ∞, and c_l(l,τ) > 0.

*Proof.* (a) Let M', μ' belong to the new triangle and M, μ to (P,Q,R). The sum of the squares of the new sides is at least M²+|a|²+|b|², so M'² ≥ (M²+|a|²+|b|²)/3. And μ'^{−s} ≤ (μ²+|a|²)^{−s/2}+(μ²+|b|²)^{−s/2}+(μ²+|a−b|²)^{−s/2}. By (4.1) (use (a,b) → (b,a) for the second term, (a,b) → (−b,a−b) for the third one; the lower bound for M' keeps its form up to a constant) all three terms are bounded by

 C∬(M²+|a|²+|b|²)^{−s/2}(μ²+|a|²)^{−s/2}dG_j = C'∫∫(M²+r²+q²)^{−s/2}(μ²+r²)^{−s/2}r^{j−1}q^{j−1}dq dr ≤ C''∫(M²+r²)^{(j−s)/2}(μ²+r²)^{−s/2}r^{j−1}dr ≤ C'''M^{j−s}μ^{j−s}.

The same majorant with constants in place of M, μ shows that 𝓐B is continuous (dominated convergence, locally uniformly on 𝒯). Homogeneity: by (4.1) 𝓐B(λ²P,λ²Q,λ²R) = λ^{2j−2s}𝓐B(P,Q,R). Symmetry in P, Q: (a,b) → (b,a).

(b) As |a|²+|b|²−|a−b|² = 2a·b, T_s at the new arguments is (½(P+Q−R)+a·b)((P+|a|²)(Q+|b|²))^{−(s+1)/2}. The part with a·b is absolutely integrable by (4.2) and changes sign under (a,b) → (−a,b), so it contributes 0. By (4.2) the rest gives ½(P+Q−R)(PQ)^{(j−s−1)/2}κ, κ = C_{jk}(∫_0^∞(1+r²)^{−(s+1)/2}r^{j−1}dr)². Next, (a,b) → (−a,b−a) and (a,b) → (−b,a−b) preserve G_j, so

 𝓐B(P,R,Q) = ∬B(P+|a|²,R+|a−b|²,Q+|b|²)dG_j, 𝓐B(Q,R,P) = ∬B(Q+|b|²,R+|a−b|²,P+|a|²)dG_j.

So the cyclic sum of 𝓐B is the average of the cyclic sum of B, that is c∬p_s(P+|a|²,Q+|b|²,R+|a−b|²)dG_j. The same for B = T_s shows that the last integral is κp_{s₀}.

(c) Let E(u,v) = |u|^{−s−iτ}|v|^{−s+iτ}P_l(û·v̂) for u,v ∈ ℝ^d∖{0}; then B^{(l,τ)}(|u|²,|v|²,|u−v|²) = Re E(u,v). Let Ẽ(u',v') = ∬E((u',a),(v',b))dG_j(a,b), u',v' ∈ ℝ^{d₀}∖{0}. By (4.2) this converges absolutely, and it is continuous. By (4.1) Ẽ(λu',λ'v') = λ^{−s₀−iτ}λ'^{−s₀+iτ}Ẽ(u',v'), and Ẽ is O(d₀)-invariant. So Ẽ(u',v') = |u'|^{−s₀−iτ}|v'|^{−s₀+iτ}q(û'·v̂') with a continuous q on [−1,1]; q is real because Ẽ(v',u') = \overline{Ẽ(u',v')}. Taking real parts, 𝓐B^{(l,τ)} has the function cos(τt)q(ξ). By the addition theorem E(u,v) = (|S^{d−1}|/dim_l)Σ_mf_m(u)\overline{f_m(v)} with f_m(u) = |u|^{−s−iτ}Y_{lm}(û). So by (4.3) q(ω·ω') is a positive semi-definite kernel on S^{d₀−1}, and by Schoenberg's theorem q = Σ_ic_iP_i^{(d₀)}, c_i ≥ 0, Σc_i = q(1).

To see c_l > 0, let Y' be a real spherical harmonic of degree l on S^{d₀−1} with ‖Y'‖₂ = 1, and H' the homogeneous harmonic polynomial on ℝ^{d₀} which extends it. By the addition theorem on S^{d₀−1}, c_l is a positive multiple of

 ∬q(ω·ω')Y'(ω)Y'(ω')dσ(ω)dσ(ω') = (|S^{d−1}|/dim_l)Σ_m∬F_m(a)\overline{F_m(b)}dG_j(a,b), F_m(a) = ∫_{S^{d₀−1}}f_m((ω,a))Y'(ω)dσ(ω).

All terms are ≥ 0 by (4.3). H'(u'), as a function of u = (u',a) ∈ ℝ^d, is again a homogeneous harmonic polynomial of degree l, so we may take Y_{l1}(û) = c'H'(u')|u|^{−l}, c' ≠ 0. Then F_1(a) = c'(1+|a|²)^{−(s+l+iτ)/2}, and by (4.2) the first term is c'²C_{jk}|I|² with I = ∫_0^∞(1+r²)^{−(s+l+iτ)/2}r^{j−1}dr = Γ(j/2)Γ((s₀+l+iτ)/2)/(2Γ((s+l+iτ)/2)) ≠ 0. ∎

**Proof of Theorem 5 (ii).** Let Φ₀ be a strict dual certificate for (s₀,d₀), ψ₀(t,ξ) = Φ₀(e^t,e^{−t},2cosh t−2ξ), with transforms ψ̂_{0,l}. Let B ∈ 𝓑_s satisfy (A1) and (Pos_d).

*Case s = s₀, d ≥ d₀.* Since s < d₀, B satisfies (Pos_{d₀}) by Lemma 4, and B = c_BT_s by Theorem 4(ii) for (s₀,d₀).

*Case s ≥ s₀+1, d−s ≥ d₀−s₀.* Put j = s−s₀ ≥ 1 and k = d−d₀ ≥ j. If j = 1, we may replace d by d₀+1, by Lemma 4 (s = s₀+1 < d₀+1); so j = k or 1 < j < k. Let

 Λ(B') = J_{d₀}(𝓐B'·Φ₀) = ∫_{𝓜_{d₀}}∬B'(e^t+|a|²,e^{−t}+|b|²,2cosh t−2ω·e+|a−b|²)dG_j(a,b)ψ₀(t,ω·e)dm, B' ∈ 𝓑_s.

This has the form required in Lemma 3, with X = 𝓜_{d₀}×ℝ^k×ℝ^k, dλ = dm dG_j and g = ψ₀(t,ω·e): the integrability condition holds, since the integral of (Mμ)^{−s}|ψ₀| is at most C∫_{𝓜_{d₀}}(Mμ)^{−s₀}|ψ₀|dm < ∞ by Lemma 5(a) and Lemma 2(a). By Lemma 5(c)

 Λ_l(τ) = ∫ψ₀(t,ω·e)cos(τt)q_{l,τ}(ω·e)dm = Σ_ic_i(l,τ)ψ̂_{0,i}(τ) ≥ c_l(l,τ)ψ̂_{0,l}(τ),

which is ≥ 0 for all (l,τ), and > 0 for (l,τ) ≠ (1,0). By (A1), Lemma 5(b) and Lemma 2(b), Λ(B) = c_Bκψ̂_{0,1}(0) = 0. Now Lemma 3(b), applied in ℝ^d, gives B = cT_s, and c = c_B as in Section 3. ∎

**Corollary.** If (s₀,d₀) has a strict dual certificate and (s,d) is as in Theorem 5, then (s,d) is not positive. *Proof without the black box:* a kernel B with (A1), (A2), (A3) lies in 𝓑_s and satisfies (Pos_d), so B = c_BT_s by Theorem 5(ii). But T_s violates (A2): at (P,Q,R) = (1,h²,(1−h)²), h → 0, we have |T_s| = h^{−s}, M = 1, μ = h, and h^{−s} ≤ Ch^{1−s} is false for small h. ∎

## 5. The transforms of S_a

**Lemma 6.** Let α,β,γ ∈ (0,δ/2), α+β+γ = δ = d−s. For all l ≥ 0, τ ∈ ℝ

 ∫_{𝓜_d}e^{−αt}e^{βt}(2cosh t−2ω·e)^{−γ}P_l(ω·e)e^{−iτt}dm = π^{d/2}·(Γ(d/2−γ)/Γ(γ))·Γ((l+δ)/2−β+iτ/2)Γ((l+δ)/2−α−iτ/2) / [Γ((l+s)/2+β−iτ/2)Γ((l+s)/2+α+iτ/2)].

*Proof.* With v = e^{−t}ω the left side is I = ∫_{ℝ^d}|v|^{−A}P_l(v̂·e)|e−v|^{−2γ}dv, A = s+2β−iτ. It converges absolutely, since s+2β < d, 2γ < d and s+2β+2γ = d+δ−2α > d. H(v) = |v|^lP_l(v̂·e) is a homogeneous harmonic polynomial, H(e) = 1. Insert |v|^{−A−l} = Γ((A+l)/2)^{−1}∫_0^∞x^{(A+l)/2−1}e^{−x|v|²}dx and |e−v|^{−2γ} = Γ(γ)^{−1}∫_0^∞y^{γ−1}e^{−y|e−v|²}dy. Since x|v|²+y|e−v|² = (x+y)|v−ye/(x+y)|²+xy/(x+y), the mean value property of H gives (Fubini's theorem applies, since |H(v)| ≤ |v|^l)

 Γ((A+l)/2)Γ(γ)I = π^{d/2}∫_0^∞∫_0^∞x^{(A+l)/2−1}y^{γ−1}(x+y)^{−d/2}(y/(x+y))^le^{−xy/(x+y)}dx dy.

Put x = S/θ, y = S/(1−θ), S > 0, 0 < θ < 1; then xy/(x+y) = S, y/(x+y) = θ, x+y = S/(θ(1−θ)), dx dy = Sθ^{−2}(1−θ)^{−2}dS dθ, and the double integral is

 ∫_0^∞S^{(A+l+2γ−d)/2−1}e^{−S}dS·∫_0^1θ^{(d+l−A)/2−1}(1−θ)^{d/2−γ−1}dθ = Γ((A+l+2γ−d)/2)Γ((d+l−A)/2)Γ(d/2−γ)/Γ((2d+l−A−2γ)/2).

Finally A+2γ−d = δ−2α−iτ, d−A = δ−2β+iτ, 2d−A−2γ = s+2α+iτ. ∎

**Lemma 7 (integer exponents).** Let s, d be integers, m the largest integer < δ/2, ϑ = δ−2m ∈ {1,2}, and a = (a₁,a₂,a₃) ∈ ℤ³ with 1 ≤ a_i ≤ m, a₁+a₂+a₃ = δ. Put

 Π_{αβ}(l,X) = ∏_{i=0}^{m−β−1}(l+ϑ+2i+X)(l+s+2β+2i−X) · ∏_{i=0}^{m−α−1}(l+ϑ+2i−X)(l+s+2α+2i+X),

 g_γ = 2^{m−γ}∏_{i=0}^{m−γ−1}(d−2m+2i)(γ+i), H_a(l,t) = Σ g_γ Re Π_{αβ}(l,i√t),

the sum over the distinct permutations (α,β,γ) of a. Then H_a ∈ ℤ[l,t], of degree ≤ 2(3m−δ) in (l,√t), H_a(1,0) > 0, and the transform of S_a is 𝒫_l(τ)H_a(l,τ²) with the factor

 𝒫_l(τ) = π^{d/2}2^{2δ−6m}(Γ(d/2−m)/Γ(m))·|Γ((l+ϑ+iτ)/2)/Γ((l+s)/2+m+iτ/2)|² > 0, which does not depend on a.

*Proof.* Use Γ(z+n) = Γ(z)z(z+1)…(z+n−1) in Lemma 6, four times to pass to the arguments (l+ϑ±iτ)/2 = (l+δ)/2−m±iτ/2 and (l+s)/2+m±iτ/2, and twice for Γ(d/2−γ)/Γ(γ) = (Γ(d/2−m)/Γ(m))∏_{i<m−γ}(d/2−m+i)(γ+i). There are 2(2m−α−β) = 2(2m−δ+γ) linear factors with the factor ½ in the first product and m−γ in the second one; 2^{−2(2m−δ+γ)−(m−γ)} = 2^{2δ−6m}2^{m−γ}. The permutations (α,β,γ), (β,α,γ) give complex conjugate values, so the sum is the sum of the real parts. For l = 1, t = 0 all factors are positive. ∎

## 6. The certificates; proof of Theorem 6

For the three pairs let Φ = Σ_a(w_a/n_a)S_a, n_a = H_a(1,0) > 0 (an explicit positive integer, Lemma 7), with the integers w_a of the following lists (format a: w_a; also in `code_blind_A2/certificates.json`). In all cases 1 ≤ a_i ≤ m < δ/2 and a₁+a₂+a₃ = δ.

**(s,d) = (101,202)**, δ = 101, m = 50, 6 terms: (49,45,7): −7478; (49,26,26): 4081; (48,48,5): 19504; (45,39,17): −100001; (44,29,28): 43487; (34,34,33): 40407.

**(s,d) = (61,97)**, δ = 36, m = 17, 19 terms: (17,16,3): 535804; (17,15,4): −1663379; (17,13,6): 6599644; (17,12,7): −10000000; (17,11,8): 4542273; (16,16,4): −1153763; (16,15,5): 4021845; (16,14,6): −1800603; (16,13,7): −4350119; (16,12,8): 8252286; (16,11,9): −7081840; (16,10,10): 2750723; (15,15,6): −2291947; (15,14,7): 2087400; (15,13,8): 1029735; (15,12,9): −2031434; (15,11,10): 917257; (14,14,8): −448895; (14,12,10): 85013.

**(s,d) = (31,91)**, δ = 60, m = 29, 27 terms: (29,29,2): −879382; (29,28,3): 3313523; (29,26,5): −4512736; (29,23,8): 6334802; (29,20,11): −6575236; (29,16,15): 2811133; (28,27,5): −2153008; (28,23,9): 2136959; (28,19,13): −3397635; (28,16,16): 2158783; (27,27,6): −4923661; (27,26,7): 9999998; (27,25,8): 1190069; (27,20,13): −7010822; (27,17,16): 4790248; (26,24,10): −9085462; (26,21,13): 7085598; (26,17,17): −2677339; (25,25,10): −135314; (25,18,17): 56734; (24,23,13): 4319547; (24,21,15): −2758560; (24,18,18): 697375; (23,19,18): 19365; (22,22,16): −2304436; (21,21,18): 2819013; (20,20,20): −1319556.

**Proposition 8.** These Φ are strict dual certificates.

*Proof (computer-assisted, exact integer arithmetic).* By Lemma 7, ψ̂_l(τ) = 𝒫_l(τ)h(l,τ²) with 𝒫_l(τ) > 0 and h(l,t) = Σ_a(w_a/n_a)H_a(l,t) ∈ ℚ[l,t]. So the claim is: h(1,0) = 0, and h(l,t) > 0 for all integers l ≥ 0 and all real t ≥ 0 with (l,t) ≠ (1,0). The program `verify_certificates.py` (Python integers, standard library only) checks the following.

* (V0) The a are admissible and distinct, n_a > 0, and Σw_a = 0. Since h(1,0) = Σ_aw_a, this is h(1,0) = 0.
* (V1) For each l with 0 ≤ l < L₀ the polynomial h(l,·), multiplied by a common denominator of the numbers 1/n_a, is computed in ℤ[t]. For l ≠ 1 it is positive on [0,∞); for l = 1 the constant coefficient is 0, and h(1,t)/t is positive on [0,∞). Positivity of an integer polynomial p on [0,∞) is decided by Descartes' rule of signs: p(0) > 0; if p has no negative coefficient, nothing more is needed; otherwise, for some k the polynomial p(2^k+2^ky) has no sign change in its coefficients and p(2^k) > 0; and (0,2^k) is bisected until for every subinterval I the polynomial (1+x)^{deg p}p(φ_I(1/(1+x))), φ_I : (0,1) → I affine, has no sign change, the values at the division points being positive. (No sign change means no zero in I.)
* (V2) Write h(l,t) = Σ_kp_k(l)t^k. The degree of p_k is ≤ D−2k, D = 2(3m−δ). From the values at l = L₀,…,L₀+D the forward differences Δ^ip_k(L₀) are computed; all of them are ≥ 0, and p_0(L₀) > 0. By Newton's formula p_k(l) = Σ_iΔ^ip_k(L₀)·binom(l−L₀,i) ≥ 0 and p_0(l) ≥ p_0(L₀) > 0 for all integers l ≥ L₀, so h(l,t) > 0 for l ≥ L₀, t ≥ 0.

Result (file `verify_output.txt`): all checks are positive, with L₀ = 320, 320, 400 and D = 54, 30, 98 for s = 31, 61, 101. ∎

A second program (`second_check.py`, exact rational arithmetic with python-flint, output `second_output.txt`) confirms this in a different way: it builds h with l as a variable directly from the Gamma quotients of Lemma 6, isolates all complex zeros of h(l,·) in certified balls for l < L₁, and checks that all coefficients of h(L₁+x,t) in the monomials x^it^k are ≥ 0, with L₁ = 160, 280, 220.

**Proof of Theorem 6.** The first sentence is Proposition 8. If s ≥ 62 and d−s ≥ 36, Theorem 5 applies with (s₀,d₀) = (61,97) (s ≥ s₀+1, d−s ≥ d₀−s₀ = 36), so (s,d) is not positive (by Theorem 4(i) and Theorem 5(i), or by the Corollary in Section 4). If s ≥ 32 and d−s ≥ 60, use (s₀,d₀) = (31,91). If s_k → ∞ and d_k−s_k → ∞, then s_k ≥ 62 and d_k−s_k ≥ 36 for large k, so (s_k,d_k) is not positive for large k. ∎

In fact Theorem 5(ii) gives more: in these ranges T_s is, up to a constant factor, the only kernel in 𝓑_s with (A1) and positive semi-definite forms.

## 7. Checks and remarks

* *Direct test of the definition* (`check_definition.py`, `definition_output.txt`; double precision, evidence only). For the three certificates ψ̂_l(τ) was computed by quadrature directly from the definition for (l,τ) = (0,0), (1,0), (1,0.7), (2,0), (3,2.5), (5,12), (7,20), (12,6), (30,0). It agrees with 𝒫_l(τ)h(l,τ²) up to 10^{−13} of the sum of the absolute values; the values are positive, and 0 for (1,0). So the normalizations in Lemma 6, Lemma 7 and in the program are the right ones. The formula of Lemma 6 was also tested for d = 2, 3, 4, 5 with non-integer exponents (20 cases, relative deviation ≤ 10^{−13}).
* *Averaging.* For d₀ = 3, s₀ = 1.6, k = 2, j = 1.5 the quotient 𝓐T_s/T_{s₀} is constant (four triangles, 7 digits), the Gaussian integrals ∬exp(−x|a|²−y|b|²−z|a−b|²)dG_j are proportional to (xy+yz+zx)^{−j/2} (this shows the invariance (4.1) again), and the coefficients c_i(l,τ) are ≥ 0, with c_l > 0.
* *Negative test.* If two of the weights are changed (for (61,97) by 300, for (101,202) by 100, for (31,91) by 30000, keeping the sum 0), the program rejects the list.
* *How the certificates were found.* A linear program in double precision for all functions S_a with integer exponents (75, 27, 225 of them for s = 31, 61, 101), then thinning and rounding. This plays no role in the proof. On a grid of points (l,τ) without the neighbourhood of (1,0) the smallest quotient of h and the sum of the absolute values of its terms is 1.7·10^{−8} for (31,91), 1.4·10^{−8} for (61,97) and 5·10^{−5} for (101,202). So the first two pairs leave little room in this class of Φ, and exact arithmetic is needed.
* *Why integers a_j.* All transforms then have the same transcendental factor 𝒫_l(τ), for every parity of s and d. So the infinitely many inequalities become polynomial ones.
* *Degenerate cases.* T_s itself satisfies all hypotheses of Theorem 4(ii), so the statement is not empty, and it does not satisfy (A2), so there is no conflict between (i) and (ii). In Theorem 5(ii) the condition j ≤ d−d₀ is used for (4.3) (the averaged forms stay positive), and j ≥ 1 for the existence of the measure G_j; so nothing is said here about real s in (61,62), and nothing is claimed there.

## 8. Literature

Searched only after the proofs had been written down (04:07–04:10 PT, 22 December 2026). No result came from a copy of this repository.

* That p_s changes sign for s > 1, so that there is no identity of Melnikov type, is known: H. Farag, Publ. Mat. 43 (1999) and Pacific J. Math. 196 (2000); for 0 < s < 1, p_s > 0, see L. Prat, Int. Math. Res. Not. 2004, and J. Mateu, L. Prat, J. Verdera, arXiv:math/0411441. These papers ask for positivity of p_s itself, not for decompositions into positive semi-definite kernels.
* I found no paper on decompositions of p_s into positive semi-definite kernels at the three vertices, on their uniqueness, or on dual certificates for them. The method is related to linear and semidefinite programming bounds for three-point functions (C. Bachoc, F. Vallentin; H. Cohn, J. Woo, arXiv:1103.0485), which concern configurations on spheres.
* Seen in the search, not checked, and not used: a preprint of 24 September 2026, "Riesz transforms and uniform rectifiability in higher codimension" (doi:10.83295/x64v-efgw), announces the implication "L² bounded n-Riesz transform ⇒ uniformly rectifiable" for all integers 2 ≤ n ≤ d−2. This does not contradict Theorem 6, which only says that kernels of a certain kind do not exist.

## 9. What was used without proof

Textbook facts: Funk–Hecke formula, addition theorem, Bochner's theorem for the Gelfand pair (ℝ×O(d),O(d−1)) and its compact case, Schoenberg's theorem on positive semi-definite zonal functions on spheres, the mean value property of harmonic functions, Gamma and Beta integrals, dominated convergence and Fatou's lemma, Descartes' rule of signs, Newton's interpolation formula. The black box "Theorem 3 of the statements A" is used only for Theorem 5(i) as it is stated; Theorem 6 does not depend on it.
