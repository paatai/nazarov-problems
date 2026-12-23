Curated by Paata Ivanisvili

# N051 and N052(b): positive three-point forms at one point, and reflectionless measures whose support has small first variation

Constructor A, Tuesday 22 December 2026 (PT). First draft 08:03, with a weaker Theorem 3; this version was written at 08:24 and re-read completely before `MAIN_READY.txt` was written.

**Status: PARTIAL.** Question (1) of the task (do the results for good pairs extend to all pairs with a positive three-point form?) has a negative answer for the present method: Theorem 1. Question (2), the open case of N051 and N052(b), is **not** settled. New partial results, all without the hypothesis "good": Theorem 2 (cones), Theorems 3 and 4 and Corollary 5 (first variation of the support; all pairs 2 ≤ n < d). For good pairs: Proposition 6. Nothing here has been audited.

**References.** [P] = `paper/reflectionless-higher-codimension/main.tex` (final, md5 6c44dd35d8df12f56497da89d95ffb22). Its notation is used throughout: 𝓡 = 𝓡(d,n,c₀,C₀), Σ = supp μ, S, u, Λ, K, Φ, ũ, u_ε, 𝖡, 𝒬ₓ[h], h_{a,b,L}, (F1)–(F7), blow-up, blow-down, μ_{a,r}. "(2.1)", "(F5)", "Lemma 2.3" with no other source refer to [P]. [RSF] = `targets/riesz-square-function/constructor_A.md` (md5 6593ef59e9e1102d79dca4d929e73e71). [N] = `targets/riesz-null-forms-integer/constructor_A.md` (md5 0b85293272c59f8cec96ea6f1c93fda6). [D] = `targets/square-function-sio-direct/constructor_A4.md`. [CP] = `targets/constant-potential-flat/constructor_A2.md`. [HC], [HC2], [HC3] = `targets/reflectionless-higher-codimension/constructor_A.md`, `constructor_A2.md`, `constructor_A3.md`. C and c are positive constants that depend only on d, n, c₀, C₀ (and on c₁, C₁ where these occur).

**Good.** For real 1 < s < d the pair (s,d) is *good* if (G) holds: ψ(s/2)+ψ((d−s)/2) ≤ ψ(3/2)+ψ((d+1)/2), ψ = Γ'/Γ. For integers n this means d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12 ([RSF, Theorem 1]; [P, (1.6)]).

---

# 1. Claims

**Definitions for Theorems 3 and 4.** For x ∈ Σ∖S let T_x be the tangent space of Σ at x and div_ΣZ(x) = tr_{T_x}DZ(x) for a C¹ vector field Z on ℝ^d. Let 0 < c₁ ≤ C₁ < ∞. A *weight* on a Borel set G ⊂ Σ is a Borel function ϖ: G → [c₁,C₁]. For V = ϖ𝓗ⁿ⌞G let δV(Z) = ∫_{G∖S}div_ΣZ ϖ d𝓗ⁿ for Z ∈ C_c^1(ℝ^d;ℝ^d), and |δV|(U) = sup{δV(Z): Z ∈ C_c^1(U;ℝ^d), |Z| ≤ 1} ∈ [0,∞] for open U. V is *stationary* if δV = 0. (𝓗ⁿ(S) = 0. If G is a C² submanifold with mean curvature vector h and ϖ = 1, then δV(Z) = −∫_Gh·Z d𝓗ⁿ for Z with compact support that vanishes near Ḡ∖G.)

> **Theorem 1.** Let 1 < s < d, d ≥ 2, Φ(x) = −|x|^{1−s}/(s−1), K = ∇Φ, and for real α, β
>  𝖪_{α,β}(y,z) = α(K(y)−K(z))·K(y−z) + β[|y|^{−s−1}(Φ(y−z)−Φ(z)) + |z|^{−s−1}(Φ(y−z)−Φ(y))] + (α+β)K(y)·K(z).
> There are continuous, bounded, even functions b_l (l = 0,1,2,…) with ∬𝖪_{α,β}(y,z)ρ(y)ρ(z)dydz = Σ_{l,m}∫_ℝb_l(τ)|∫|y|^{−s−iτ}Y_{lm}(y/|y|)ρ(y)dy|²dτ for all bounded ρ with compact support. All b_l are ≥ 0 if and only if α+β = 0, α ≥ 0, and (α = 0 or (s,d) is good). In this case 𝖪_{α,β} = (α/(s−1))𝖡, where 𝖡 is the kernel B_0 of [RSF, Theorem 2] (for s = n the kernel 𝖡 of [P, (5.1)]).

> **Theorem 2 (cones).** Let 3 ≤ n < d and let (n−1,d−1) be good. If μ ∈ 𝓡(d,n,c₀,C₀) satisfies μ(λA) = λⁿμ(A) for all λ > 0 and all Borel sets A, and is not flat, then S(μ) = {0}.
> Pairs (n,d) that are not good and are covered: n = 4 and d ≥ 16; (5,13), (5,14), (5,15), (5,16), (6,12), (6,13), (8,13), (12,16).

> **Theorem 3 (all pairs).** Let 2 ≤ n < d and μ ∈ 𝓡(d,n,c₀,C₀).
> (a) If there are a Borel set G ⊂ Σ∖S with 𝓗ⁿ(G) > 0 on which u is constant and a weight ϖ on G such that ϖ𝓗ⁿ⌞G is stationary, then μ is flat.
> (b) If ϖ𝓗ⁿ⌞Σ is stationary for some weight ϖ, then μ is flat.
> (c) There is c_* > 0, depending only on d, n, c₀, C₀, c₁, C₁, such that |δ(ϖ𝓗ⁿ⌞Σ)|(B(x,r)) ≥ c_*r^{n−1} for all x ∈ S, r > 0 and all weights ϖ on Σ.
> (d) If R^{1−n}|δ(ϖ𝓗ⁿ⌞Σ)|(B(0,R)) → 0 as R → ∞ for some weight ϖ on Σ, then μ is flat.

For example, by (a) μ is flat if one connected component G of Σ∖S is a C² minimal submanifold with 𝓗^{n−1}(Ḡ∖G) = 0. (u is constant on G, and 𝓗ⁿ⌞G is stationary: ∫_Gdiv_ΣZ d𝓗ⁿ = 0 for fields Z that vanish near Ḡ∖G, and for general Z one uses the cut-off functions χ of Section 7.6 for the compact 𝓗^{n−1}-null set (Ḡ∖G)∩supp Z.)

> **Theorem 4 (all pairs).** Let 2 ≤ n < d, μ ∈ 𝓡(d,n,c₀,C₀), let ϖ be a weight on Σ, V = ϖ𝓗ⁿ⌞Σ, and let U ⊂ ℝ^d be open with |δV|(U) < ∞. Then 𝓗^{n−1}(S∩U) = 0 and |δV|(S∩U) = 0.

> **Corollary 5 (all pairs).** In the situation of Theorem 4 (with |δV|(U') < ∞ for all U' ⋐ U) let δV(Z) = −∫h·Z dV+∫Z·dβ for Z ∈ C_c^1(U;ℝ^d), where h ∈ L¹_loc(V⌞U;ℝ^d) and β is a vector measure with |β|(U∖S) = 0. Then β = 0. If h ∈ Lⁿ_loc(V⌞U), then S∩U = ∅. If U = ℝ^d and h ∈ Lⁿ(V), then μ is flat.

So for every pair μ is flat if Σ is a locally finite union of n-dimensional convex polyhedra, or a closed C² submanifold with mean curvature in Lⁿ. If (n,d) is good and μ is not flat, then |δ(ϖ𝓗ⁿ⌞Σ)|(B(x,r)) = ∞ for all x ∈ S, r > 0 and all weights (Theorem 4 and [P, Theorem 4(i)]).

> **Proposition 6 (good pairs).** Let (n,d) be good, let μ ∈ 𝓡(d,n,c₀,C₀) be not flat, and for x ∈ Σ, b ≥ 0 let F_x(b) = 𝒬_x[h_{0,b,1}]. Then with C = C(d,n,c₀,C₀):
> (a) F_x(b) ≥ 0, F_x(b') ≥ F_x(b)−C for b' ≥ b, and F_x(b) → ∞ as b → ∞, for every x ∈ Σ;
> (b) if 0 ∈ Σ, then for every b ≥ 0 there are arbitrarily large R with μ(B_R)^{−1}∫_{B_R}F_x(b)dμ(x) ≤ C;
> (c) ∫_{|y−x|≥1}max(0,l·(y−x)−u(y)+u(x))|y−x|^{−n−1}dμ(y) = ∞ for every x ∈ Σ and l ∈ ℝ^d.

# 2. Claim ledger

| Claim | Status | Depends on |
|---|---|---|
| Section 3 (table of uses of "good") | [checked line by line]; one remark there is marked [sketch] and not used | the files named there |
| Theorem 1 | [proved] | [RSF, Theorems 1, 2, Sections 3.6, 4.2–4.7] |
| Lemma A, Theorem 2 | [proved], given [P, Theorem 3(i)] for the good pair (n−1,d−1) | [P, Lemmas 2.3, 5.3, Theorem 3(i)] |
| Theorem 3 | [proved] | [P, Sections 2, 3.1, 3.2] only; no positivity |
| Lemma B, Theorem 4, Corollary 5 | [proved] | Theorem 3; (F4) |
| Proposition 6 | [proved], given [P, Section 5] | [P, Lemmas 5.2, 5.4, Theorem 3(ii)] |
| Identity (9.1) for cones | [proved]; checked numerically | [P, Section 3] |
| Extension of the sheet statements to all pairs with d ≤ 53 or min(n,d−n) ≤ 13 | **not proved, not claimed**; the method does not give it | Theorem 1 |
| The open case (2) | **not settled** | – |

---

# 3. Where goodness is used

All uses go through one import and one identity.

**(POS)** [P, Proposition 5.1(i)]; the same import is [CP, (6.3)] and [HC, (7.2)]; source: [RSF, Theorem 2' (second part), 5.3, (5.4), (5.5)] (in the paper version of [RSF]: Proposition 5.2 and (5.10)). For a finite measure ν with growth that vanishes near x, ∬𝖡(y−x,z−x)dν dν ≥ 0, and this number bounds the square functions of ν at x.
*Which property is used:* the multipliers of 𝖡 satisfy b_l(τ) > 0 for τ ≠ 0, b_1(0) > 0, b_l(τ) ≥ c_lτ² for |τ| ≤ 1 and l ≠ 1, and b_l(τ) ≥ c_l|τ|^{−N} for |τ| ≥ 1 ([RSF, Theorem 2(c)]). If equality holds in (G), then b_0 ≥ cτ⁴ near 0, which costs one more moment condition; for integers n this does not occur. So positivity is needed for every τ ≠ 0, with some polynomial lower bound, and **no quantitative margin is used**.

**(ID)** [P, Lemma 5.2, (5.5)]; also [CP, (6.2)], [HC, (7.4)]. For x ∈ Σ, 𝒬_x[h] = −2(n−1)∫h²(u−u(x))|y−x|^{−n−1}dμ+bounded terms. It uses the explicit half kernel 𝖻 of [P, (5.1)] and the reflectionless condition, no positivity; it holds for all pairs.

| Place | Uses |
|---|---|
| [P, Lemma 5.3] (cones: u constant, 𝒥 = 0) | no positivity; all pairs |
| [P, Lemma 5.4]; [CP, Lemma 6.2]; [HC, Lemma 7.5] | (POS) at one point |
| [P, Theorem 3(i)]; [CP, D(b), D(c) second statement]; [HC, Lemma 7.4, Section 8.4, Theorem 5] | (POS) and (ID) at one point x ∈ Σ |
| [P, Theorem 3(ii)]; [CP, D(a)]; [HC, Proposition 8.3] | (POS) and (ID) at every point of Σ separately |
| [P, Theorem 3(iii),(iv), Lemma 5.5, Section 6, Theorem 4, Theorem 5(i),(ii),(iv)]; [CP, D(d),(e)]; [HC, Theorems 6, 7]; [HC2, Theorems 8–10]; [HC3, Theorem 12, Proposition 13] | only through consequences of the two rows above; in [P] only through (8.1): "u attains its minimum on Σ ⟹ μ flat" |
| [P, Theorem 5(iii)] | Theorem 3(i) with an affine function |
| [HC, Lemma 7.6]; [CP, D(c) first statement] (μ(S) = 0) | (POS) and (ID) integrated over x; the result is known for all pairs ([P, Lemma 2.4]) |
| [P, Theorems 1, 2, Propositions 3.4, 3.5]; [HC2, Theorem 11] | nothing; all pairs |

**The point.** For the additional pairs the positive kernels are 𝖡+N, where the null form N has vertex sum zero ([N, (A1)]; [D]). Its contribution disappears after integration over x with symmetric weights. In all rows of the table that matter, x is one fixed point, and the term with N stays. (In the row of [HC, Lemma 7.6] a null form would do no harm [sketch, not used].) Theorem 1 shows that N cannot be chosen such that the reflectionless condition controls 𝖡+N at x by the same identity.

# 4. Theorem 1

**Why this class.** The identity (ID) is obtained from three quantities that the reflectionless condition controls at a base point x = 0 ∈ Σ: the transform at another point y of Σ, that is terms a(y)·K(y−z); differences of the potential, that is terms b(y)(Φ(y−z)−Φ(z)); and truncated transforms at x, that is terms c(y)·K(z) ((F3)). If the kernel is to be rotation invariant and homogeneous of degree −2s, then a = a₀K, b = b₀|y|^{−s−1}, c = c₀K; symmetrization gives a₀(K(y)−K(z))·K(y−z)+b₀[…]+2c₀K(y)·K(z), and this decays for |y|/|z| → 0, ∞ only if 2c₀ = a₀+b₀ (proof of (a) below). These are the kernels 𝖪_{α,β}. An additional multiple of K(y)·K(z) would change only the component of degree l = 1. This paragraph is an explanation; Theorem 1 is a statement about the kernels 𝖪_{α,β} only. In particular it is **not** claimed that the statements of the sheets fail for the other pairs, or that a null form cannot be controlled at one point in a different way.

**(a) Bounds and diagonalization.** For e^{−1} ≤ |y|/|z| ≤ e, |𝖪_{α,β}(y,z)| ≤ C|y|^{−s−1}|y−z|^{1−s}; otherwise |𝖪_{α,β}(y,z)| ≤ C(|y||z|)^{−s}min(|y|/|z|,|z|/|y|). By symmetry and homogeneity let |z| ≤ |y| = 1. If |z| ≤ e^{−1}, then K(y−z) = K(y)+O(|z|) and Φ(y−z)−Φ(y) = −z·K(y)+O(|z|²). So (K(y)−K(z))·K(y−z) = −K(y)·K(z)+O(|z|^{1−s}), |z|^{−s−1}(Φ(y−z)−Φ(y)) = −K(y)·K(z)+O(|z|^{1−s}), and Φ(y−z)−Φ(z) = O(|z|^{1−s}). The terms K(y)·K(z) cancel, and |z|^{1−s} = (|y||z|)^{−s}|z|/|y|. If |z| ≥ e^{−1}, then |K(y)−K(z)| ≤ C|y−z|, |K(y−z)| = |y−z|^{−s}, and the other terms are O(|y−z|^{1−s}). Since s−1 < d, these bounds, invariance, symmetry and homogeneity give the diagonalization with continuous, bounded, even b_l exactly as in [RSF, 4.2, 4.3]; 2πb_l is the Fourier transform of the l-th Funk–Hecke coefficient on the cylinder.

**(b) The values at τ = 0.** Let 𝖤 = 𝖪_{1,0} = (K(y)−K(z))·K(y−z)+K(y)·K(z). Inserting (s−1)Φ(w) = −|w|^{1−s} one sees that 𝖪_{s−1,−(s−1)} is the kernel B_0 of [RSF, Theorem 2], which is 𝖡 for s = n. So 𝖪_{α,β} = (α+β)𝖤−(β/(s−1))𝖡. By [RSF, (4.5), 4.7] 2πb_l = 2C_1τ Im k_l(τ) for 𝖡, and k_l has a finite limit at 0 for l ≠ 1; so b_l(0) = 0 for l ≠ 1, for every pair.
*Claim:* for l ≠ 1 the multiplier of 𝖤 at τ = 0 is −(C_1/(π(s−1)))κ_l, where κ_l = Γ((l+s)/2)Γ((l−1)/2)/[Γ((l+d−s)/2)Γ((l+d+1)/2)] and C_1 = π^{d/2}Γ((d+1−s)/2)/Γ((s−1)/2) > 0.
The kernel K(y)·K(z) has only a component of degree 1. Let 𝔢(y,z) = K(y)·K(y−z) = (|y||z|)^{−s}ε(log(|y|/|z|),cos∠(y,z)), and let ε_l(t) be the Funk–Hecke coefficients of ε. By the expansions in (a), ε(t,c) = −c+O(e^t) for t → −∞ and ε = O(e^{−st}) for t → ∞; for |t| ≤ 1, |ε| ≤ C|y−z|^{−s} at |z| = 1, which is integrable. So for l ≠ 1 Λ_l(ζ) = ∫ε_l(t)e^{−ζt}dt is analytic in −s < Re ζ < 1, and as in [RSF, 4.4] 2πb_l(τ) = 2Re Λ_l(iτ) for the kernel 𝔢(y,z)+𝔢(z,y).
Let −s < Re ζ < −1. By [RSF, (4.7)] ∫|y−z|^{1−s}|z|^{−(d−s−ζ)}Y_l(z/|z|)dz = C_1K_l(ζ)|y|^{1+ζ}Y_l(y/|y|), with K_l(ζ) = Γ((l+s+ζ)/2)Γ((l−1−ζ)/2)/[Γ((l+d−s−ζ)/2)Γ((l+d+1+ζ)/2)]. Since K(y−z) = −(s−1)^{−1}∇_y|y−z|^{1−s} and K(y)·∇ multiplies |y|^{1+ζ}Y_l by (1+ζ)|y|^{−s−1},
 ∫𝔢(y,z)|z|^{−(d−s−ζ)}Y_l(z/|z|)dz = −(C_1/(s−1))(1+ζ)K_l(ζ)|y|^{−s+ζ}Y_l(y/|y|).
In polar coordinates the left side is Λ_l(ζ)|y|^{−s+ζ}Y_l(y/|y|). So Λ_l(ζ) = −(C_1/(s−1))(1+ζ)K_l(ζ). For l ≠ 1 the only possible pole of K_l in −s < Re ζ < 1 is ζ = −1 for l = 0, and the factor 1+ζ cancels it. So the formula holds in the whole strip; at ζ = 0 it is the claim.
All arguments of Γ in κ_l are positive, except (l−1)/2 = −½ for l = 0, and Γ(−½) < 0. So **κ_0 < 0 and κ_l > 0 for l ≥ 2.**

**(c) Conclusion.** For 𝖪_{α,β} and l ≠ 1, b_l(0) = −(α+β)(C_1/(π(s−1)))κ_l. If α+β ≠ 0, then b_0(0) and b_2(0) have opposite signs, and one of them is negative. If α+β = 0, then 𝖪_{α,β} = (α/(s−1))𝖡. For α < 0, b_1(0) < 0, because the multiplier of 𝖡 for l = 1 is positive at 0 for every pair ([RSF, 4.6, 4.7]). For α > 0 all b_l are ≥ 0 iff this holds for 𝖡; if (G) holds, this is [RSF, Theorem 2(c)], and if (G) fails, then b_0(τ) < 0 for small τ > 0 by [RSF, 3.6]. ∎

*Numerical check (not used).* `code_A/multipliers.py`, output `multipliers.txt`: 2πb_l for 𝖡, 𝖤 and 𝖪_{2,−1/2}, (s,d) = (2,4), (3,7), (6,12), l ≤ 3, τ = 0, 0.7, 2.5, by direct quadrature and by the formula 2πb_l = −(2C_1/(s−1))Re{[α(1+iτ)+β]k_l(τ)}. The relative differences are at most 3·10⁻⁴ (for the value −0.0498 of 𝖡, (6,12), l = 0, τ = 0.7) and otherwise at most 5·10⁻⁵; where the formula gives 0, the quadrature gives less than 10⁻⁵. For 𝖤 and l = 0, 2, 2πb_l(0) = (26.3, −5.26), (38.3, −3.59), (11.8, −0.911).

# 5. Theorem 2

**Lemma A (splitting off a line).** Let 3 ≤ n < d, μ ∈ 𝓡(d,n,c₀,C₀), |e| = 1, and let μ be invariant under the translations by te, t ∈ ℝ. Identify e^⊥ with ℝ^{d−1}. There is ν ∈ 𝓡(d−1,n−1,c₀/2,2^{n/2−1}C₀) with μ(A) = ∫∫1_A(te+w)dt dν(w), and u_μ(te+w) = c_nu_ν(w)+a·w+a₀, where c_n = √πΓ(n/2)/Γ((n+1)/2), a ∈ e^⊥, a₀ ∈ ℝ.

*Proof.* (i) Let ν(B) = μ([0,1]e+B). By the uniqueness of Lebesgue measure μ = 𝓗¹⊗ν. For w ∈ supp ν, 2rν(B(w,r)) ≤ μ(B(w,√2r)) and μ(B(w,r)) ≤ 2rν(B(w,r)). This gives the constants.
(ii) *ν is reflectionless.* Let g be a Lipschitz function on e^⊥ with compact support and ∫g dν = 0, let φ ∈ C_c^∞(ℝ), ∫φ = 1, and f(te+w) = φ(t)g(w). Then ∫f dμ = 0, so the pairing (1.2) of f vanishes. Let ϱ be large. For |x| ≥ ϱ, |∫K(x−y)f(y)dμ(y)| = |∫[K(x−y)−K(x)]f(y)dμ(y)| ≤ C_f|x|^{−n−1}, and ∫_{|x|≥ϱ}|x|^{−n−1}dμ ≤ C/ϱ. So up to O_f(1/ϱ) the pairing is the integral of ½K(x−y)(f(y)−f(x)) over all x = te+w, y = t'e+w' with |w|,|w'| < ϱ. This integral converges absolutely: |f(y)−f(x)| ≤ C|x−y| near the diagonal, and if |t| is large, only y ∈ supp f contributes, with |K(x−y)| ≤ C|t|^{−n}. We take the component in e^⊥ and integrate over t and t' first. For w ≠ w',
 ∫∫(w−w')(|w−w'|²+(t−t')²)^{−(n+1)/2}(φ(t')g(w')−φ(t)g(w))dtdt' = c_n(w−w')|w−w'|^{−n}(g(w')−g(w)).
So we obtain c_n times the same integral for g, ν and the kernel w|w|^{−n} of order n−1, which converges absolutely because |w−w'|^{2−n} is locally integrable with respect to ν×ν. The tail estimate holds for ν in the same way. With ϱ → ∞ the pairing of g with respect to ν is 0.
(iii) *Potentials.* By (2.3), ∇u_μ(x)−∇u_μ(x') = ∫[K(x−y)−K(x'−y)]dμ(y) for x, x' ∉ Σ, absolutely convergent. Let x = te+w, x' = t'e+w'. Integrating first over the line direction of y, the component along e vanishes, and the component in e^⊥ is c_n(∇u_ν(w)−∇u_ν(w')). So u_μ(te+w)−c_nu_ν(w) is affine, and it does not depend on t by Section 2.2(d). ∎

**Proof of Theorem 2.** Let u(0) = 0. By Lemma 5.3 (all pairs) u = 0 on Σ. Let θ ∈ Σ∖{0}, and let ν be a blow-up of μ at θ, μ_{θ,r_j} → ν. By the proof of Lemma 5.3 ν is invariant under the translations by tθ, t ∈ ℝ. By Section 2.2(c) its potential with value 0 at 0 is u_ν(z) = lim_ju(θ+r_jz)/r_j. If z ∈ supp ν, then by (F2) z = lim z_j with θ+r_jz_j ∈ Σ; as u = 0 on Σ and u is Lipschitz, u_ν(z) = 0. By Lemma A, ν = 𝓗¹⊗ν'' with ν'' ∈ 𝓡(d−1,n−1), and u_{ν''} coincides with an affine function on supp ν''. Since n−1 ≥ 2 and (n−1,d−1) is good, ν'' is flat by [P, Theorem 3(i)]. So ν is flat. All blow-ups of μ at θ are flat, and θ ∉ S by Lemma 2.3(i). Hence S ⊂ {0}.
Now 0 ∈ Σ. If S = ∅, then Σ is near 0 a C¹ submanifold with a tangent space T at 0. For y ∈ Σ, λy ∈ Σ for all λ > 0, and dist(λy,T) = o(λ) as λ → 0; so y ∈ T. Then Σ ⊂ T, and μ is flat by (F5). ∎

*The list of pairs.* (n,d) is not good and (n−1,d−1) is good: if (n,d) is not good, then d ≥ 12 and min(n,d−n) ≥ 4. If d = 12, only n = 6 is not good, and d−1 = 11. If min(n−1,d−n) ≤ 3, then n = 4, and (4,d) is not good iff d ≥ 16. If min(n−1,d−n) = 4 and d ≤ 16: n = 5 and 13 ≤ d ≤ 16, or d−n = 4 and d = 16. If min(n−1,d−n) = 5 and d = 13: n = 6 or n = 8.
*Remark.* The argument cannot be repeated for ν'': it need not be conical. For pairs that are not good it is also not known whether blow-ups of general measures are conical.

# 6. Theorem 3

By (2.1) and since 𝓗ⁿ and μ are comparable on Σ, every V = ϖ𝓗ⁿ⌞G satisfies

(6.1) V(B(x,r)) ≤ Crⁿ for all x ∈ ℝ^d, r > 0, and V ≤ Cμ.

**6.1. Monotonicity identity.** Let V = ϖ𝓗ⁿ⌞G and suppose δV(Z) = ∫Z·dβ with a vector measure β of locally finite total variation. For x ∈ ℝ^d and 0 < r₁ < r₂, with (·)^⊥ the component orthogonal to T_y,

(6.2) r₂^{−n}V(B(x,r₂))−r₁^{−n}V(B(x,r₁)) = ∫_{r₁≤|y−x|<r₂}|(y−x)^⊥|²|y−x|^{−n−2}dV(y)−∫_{r₁}^{r₂}r^{−n−1}∫_{B(x,r)}(y−x)·dβ(y)dr.

This is standard (W. K. Allard; L. Simon). *Proof.* Let η ∈ C^∞(ℝ) be nonincreasing, η = 1 on (−∞,½], η = 0 on [1,∞), and insert Z(y) = η(|y−x|/r)(y−x). Here div_ΣZ = nη+η'·|(y−x)_{T_y}|²/(r|y−x|) and r∂_r[η(|y−x|/r)] = −η'·|y−x|/r. With I(r) = ∫η(|y−x|/r)dV and J(r) = ∫η(|y−x|/r)|(y−x)^⊥|²|y−x|^{−2}dV we get nI−rI'+rJ' = ∫Z·dβ, that is (r^{−n}I)' = r^{−n}J'−r^{−n−1}∫Z·dβ. Integrate over [r₁,r₂] and let η increase to the indicator function of (−∞,1). ∎

**6.2. Proof of (a).** Let u = τ on G, V = ϖ𝓗ⁿ⌞G. Almost every point of G is a point of density of G with respect to 𝓗ⁿ⌞Σ; let x₀ ∈ G be such a point. We may assume x₀ = 0. For X = (x,s) ∈ ℝ^d×(0,∞) let
 ϕ(X) = s|X|^{−n−1}, f(X) = ũ(X)−τ.
For x ∈ G let H_x = T_x⊕ℝe_{d+1}; dim H_x = n+1. We use three facts.

(6.3) tr_{H_x}D²f(x,s) = D(x,s) := (n+1)∫|(x−y)^⊥|²(|x−y|²+s²)^{−(n+3)/2}dμ(y) ≥ 0, ⊥ with respect to T_x.
This is (2.7) and (3.1) in ℝ^{d+1}.

(6.4) tr_{H_x}D²ϕ(X) = −q(X), q(X) = (n+1)(n+3)s|x^⊥|²|X|^{−n−5} ≥ 0.
Indeed ϕ = ∂_sΦ for the function Φ(X) = −|X|^{1−n}/(n−1) on ℝ^{d+1}, and tr_{H_x}D²Φ(X) = (n+1)|x^⊥|²|X|^{−n−3} by (3.1). Differentiate in s with H_x fixed.

(6.5) 0 ≤ f(x,s) ≤ Λs for x ∈ G.
Indeed f(x,0) = u(x)−τ = 0, and by the last component of (2.3) in ℝ^{d+1} ∂_sũ(x,s) = ∫s(|x−y|²+s²)^{−(n+1)/2}dμ(y) > 0; also ∂_sũ ≤ Λ.

*Step 1: an identity.* Let ζ(X) = χ(log|X|) with χ ∈ C_c^∞(ℝ), 0 ≤ χ ≤ 1, χ = 1 on [a,b], χ = 0 outside [a−1,b+1], |χ'| ≤ 2. For fixed s > 0 the field Z_s = ζ(ϕ∇_xf−f∇_xϕ)(·,s) on ℝ^d is smooth and has compact support. Let P_x be the orthogonal projection to T_x. The terms with ∇_xϕ·P_x∇_xf cancel, so on G
 div_ΣZ_s = ζ(ϕ tr_{T_x}D_x²f−f tr_{T_x}D_x²ϕ)+P_x∇_xζ·(ϕ∇_xf−f∇_xϕ).
Since V is stationary, ∫div_ΣZ_s dV = 0. We integrate this over s ∈ (s₁,∞), s₁ > 0, and add the integral with respect to V of the identity
 ∫_{s₁}^∞ζ(ϕf_{ss}−fϕ_{ss})ds = −ζ(ϕf_s−fϕ_s)|_{s=s₁}−∫_{s₁}^∞ζ_s(ϕf_s−fϕ_s)ds.
(On {s ≥ s₁} all functions are bounded, because |D²ũ(X)| ≤ C/s by (2.7) and (2.1).) By (6.3) and (6.4)

(6.6) ∫_{s₁}^∞∫ζ(ϕD+fq)dV ds = −∫ζ(ϕf_s−fϕ_s)|_{s=s₁}dV−∫_{s₁}^∞∫[P_x∇_xζ·(ϕ∇_xf−f∇_xϕ)+ζ_s(ϕf_s−fϕ_s)]dV ds.

For x ∈ G we have ϕ ≤ s|X|^{−n−1}, |∇ϕ| ≤ C|X|^{−n−1}, |∇ũ| ≤ Λ and (6.5). So |ϕf_s|+|fϕ_s| ≤ Cs|X|^{−n−1}, and on supp ζ |X| ≥ e^{a−1}; hence the first term on the right tends to 0 as s₁ → 0. In the second term |∇ζ| ≤ C/|X| on the two shells e^{a−1} ≤ |X| ≤ e^a and e^b ≤ |X| ≤ e^{b+1}, ∇ζ = 0 elsewhere, and |ϕ∇f|+|f∇ϕ| ≤ C|X|^{−n}. By (6.1) the measure dV ds of {|X| ≤ r} is at most Cr^{n+1}, so this term is at most C, independently of a, b, s₁. The integrand on the left is ≥ 0 by (6.5). With s₁ → 0, a → −∞, b → ∞ we obtain

(6.7) ∫_0^∞∫(ϕD+fq)dV ds ≤ C.

*Step 2: large scales.* By (6.2) with β = 0, r^{−n}V(B_r) is nondecreasing, and its limit at r = 0 is at least c₁ω_n, ω_n the volume of the unit ball of ℝⁿ. So V(B_r) ≥ c₁ω_nrⁿ for all r > 0. Let R_j → ∞ with μ_j := μ_{0,R_j} → ν ∈ 𝓡 (F2), and V_j(A) = R_j^{−n}V(R_jA). For the function D_j of μ_j we have D_j(x,s) = R_jD(R_jx,R_js). By scaling the part of (6.7) over {x ∈ B_{R_j}, R_j ≤ s ≤ 2R_j} is
 ∫_1^2∫_{B_1}(ϕD_j+…)dV_jds, and it tends to 0, because the integral (6.7) converges.
Here ϕ ≥ 5^{−(n+1)/2} and V_j(B_1) ≥ c₁ω_n. So there are x_j ∈ B_1 with R_jx_j ∈ G and s_j ∈ [1,2] such that D_j(x_j,s_j) → 0. Let T_j be the tangent space of Σ at R_jx_j. For a subsequence x_j → x, s_j → s and T_j → T. The integrands of D_j(x_j,s_j) converge locally uniformly in y and are at most C(1+|y|)^{−n−1}; by (2.1)
 ∫|(x−y)_{T^⊥}|²(|x−y|²+s²)^{−(n+3)/2}dν(y) = 0.
So supp ν ⊂ x+T, and ν is flat by (F5). By (F6) μ is flat. ∎

**6.3. Proof of (b).** Let V = ϖ𝓗ⁿ⌞Σ be stationary, θ ∈ C¹(ℝ) and Z ∈ C_c^1(ℝ^d;ℝ^d). The function u_ε = ũ(·,ε) is smooth, so 0 = δV(θ(u_ε)Z) = ∫θ(u_ε)div_ΣZ dV+∫θ'(u_ε)P_x∇u_ε·Z dV. As ε → 0, u_ε → u uniformly, |∇u_ε| ≤ Λ, and ∇u_ε(x) → 0 for every x ∈ Σ∖S by (3.4). So ∫θ(u)div_ΣZ dV = 0 for all θ ∈ C¹(ℝ), and hence for all bounded Borel functions θ. Let x ∈ Σ∖S, τ = u(x), G = {y ∈ Σ∖S: u(y) = τ}. By Lemma 2.3(i) G is open in Σ, so 𝓗ⁿ(G) > 0. With θ = 1_{{τ}} we see that ϖ𝓗ⁿ⌞G is stationary. Now apply (a). ∎

**6.4. Compactness.** *Let μ_j → μ in 𝓡, and V_j = ϖ_j𝓗ⁿ⌞Σ_j with weights ϖ_j. For a subsequence there is a weight ϖ on Σ such that for V = ϖ𝓗ⁿ⌞Σ*

(6.8) *∫Ψ(x,T_xΣ_j)dV_j → ∫Ψ(x,T_xΣ)dV for all continuous functions Ψ with compact support on ℝ^d×G(d,n),*

*where G(d,n) is the Grassmannian. In particular δV_j(Z) → δV(Z) for Z ∈ C_c^1, and |δV|(U) ≤ liminf_j|δV_j|(U) for open U.*
*Proof.* Let p ∈ Σ∖S(μ), and let g_j → g be the maps on the disc Δ from Lemma 2.3(iii). By (2.12) the tangent spaces along the graphs of g_j are Hölder continuous with exponent ½ and constants independent of j; so Dg_j → Dg locally uniformly on Δ. The densities ϖ_j(p'+g_j(p'))Jac(p') have, for a subsequence, a weak-* limit in L^∞(Δ), and it lies between c₁ and C₁ times the Jacobian of p'+g(p'). This gives (6.8) for Ψ with support over a small ball around p. We cover Σ∖S(μ) by countably many such balls and take a diagonal subsequence. Since μ(S(μ)) = 0 and V_j ≤ Cμ_j, for every compact F and η > 0 there is an open neighbourhood W of S(μ)∩F with V_j(W) ≤ η for large j (as in the proof of Lemma 2.5). So (6.8) holds for all Ψ. ∎

**6.5. Proof of (c) and (d).** For V_{x,r}(A) = r^{−n}V(x+rA) we have |δV_{x,r}|(B_R) = r^{1−n}|δV|(B(x,rR)).
(c) If there is no such c_*, then after translation and scaling there are μ_j ∈ 𝓡 with 0 ∈ S(μ_j) and weights with |δV_j|(B_1) → 0. By (F2), Lemma 2.3(iii) and 6.4 we get in the limit μ ∈ 𝓡 with 0 ∈ S(μ) and V = ϖ𝓗ⁿ⌞Σ with |δV|(B_1) = 0. Let ν be a blow-up of μ at 0. By 6.4 for the corresponding rescaled V there is a weight on supp ν with stationary product with 𝓗ⁿ. By (b) ν is flat. So all blow-ups of μ at 0 are flat, and 0 ∉ S(μ) by Lemma 2.3(i), a contradiction.
(d) The hypothesis does not depend on the origin; let 0 ∈ Σ. For a blow-down ν of μ at 0 we get in the same way a weight on supp ν whose product with 𝓗ⁿ is stationary in every ball B_k. So ν is flat by (b), and μ is flat by (F6). ∎

*Check by hand of (6.6).* Let μ = 𝓗ⁿ⌞(L₁∪L₂) with parallel n-planes at distance 1, G = L₁ ∋ 0. This μ is not reflectionless, but (6.6) uses only δV = 0 and (6.5), which hold for f(x,s) = b(s+(1+s²)^{1/2}−1). Here q = 0 on L₁, D = b(1+s²)^{−3/2}, ∫_{L₁}ϕdx = b, so the left side is b²∫_0^∞(1+s²)^{−3/2}ds = b². The flux of ϕ∇f−f∇ϕ through a half sphere is b|Sⁿ|/2 = b² where f ≈ bs (small spheres) and 2b² where f ≈ 2bs (large spheres). The difference is b². (b is the constant (1.3); b = |Sⁿ|/2.)

# 7. Theorem 4 and Corollary 5

**Lemma B (half-planes).** Let 2 ≤ n < d, let W be a linear (n−1)-dimensional subspace of ℝ^d, let e_1,…,e_k be distinct unit vectors in W^⊥, k ≥ 1, and let μ ∈ 𝓡 have the support Σ = ∪_i(W+[0,∞)e_i). Then μ is flat.
*Proof.* The sets P_i = W+(0,∞)e_i are disjoint, relatively open in Σ and connected, and S ⊂ W. So u is constant on each P_i (Lemma 2.3(i)), and by continuity with the same constant, because W lies in all closures.
*Case 1: there are ϖ_i > 0 with Σϖ_ie_i = 0.* By the divergence theorem ∫_{P_i}div_ΣZ d𝓗ⁿ = −∫_We_i·Z d𝓗^{n−1}. So Σ_iϖ_i𝓗ⁿ⌞P_i is stationary, and μ is flat by Theorem 3(b).
*Case 2: otherwise.* By Stiemke's lemma there is σ ∈ W^⊥ with σ·e_i ≥ 0 for all i and σ·e_{i₀} > 0 for some i₀; let |σ| = 1. Then −y·σ ≤ 0 for all y ∈ Σ. By (F4) with z = 0, e = −σ and arbitrary ϱ, ∫_{B_ϱ}|y·σ||y|^{−n−1}dμ(y) ≤ C for all ϱ > 0. But on P_{i₀} the part {y = w+te_{i₀}: |w| ≤ t, 0 < t < ϱ/2} alone contributes at least c∫_0^{ϱ/2}t·t^{−n−1}t^{n−1}dt = ∞, a contradiction. ∎

**7.1. A class of limits.** Suppose that 𝓗^{n−1}(S∩U) > 0 and |δV|(U) < ∞. Let λ be the total variation measure of δV in U; so δV(Z) = ∫Z·σdλ with |σ| = 1 λ-almost everywhere. By Theorem 3(c), λ(B(x,r)) ≥ c_*r^{n−1} if x ∈ S and B(x,r) ⊂ U. For M ≥ 1 and a unit vector σ₀ let 𝓒 be the set of all triples (ν,V,m) with ν ∈ 𝓡, V = ϖ𝓗ⁿ⌞supp ν with a weight ϖ, and a measure m such that 0 ∈ supp m ⊂ S(ν) and

(7.1) δV(Z) = σ₀·∫Z dm (Z ∈ C_c^1), c_*r^{n−1} ≤ m(B(x,r)) ≤ Mr^{n−1} (x ∈ supp m, r > 0).

If (ν,V,m) ∈ 𝓒, x ∈ supp m and r > 0, then (ν_{x,r},V_{x,r},m_{x,r}) ∈ 𝓒 with m_{x,r}(A) = r^{1−n}m(x+rA). Every sequence in 𝓒 has a subsequence that converges (in 𝓡, in the sense of (6.8), and weakly for m) to an element of 𝓒: points of supp m are limits of points of supp m_j, so the bounds in (7.1) pass to the limit, and supp m ⊂ S(ν) by Lemma 2.3(iii).

**7.2. 𝓒 is not empty for some M, σ₀.** Let S_M be the set of all x ∈ S∩U with dist(x,∂U) > 1/M and λ(B(x,r)) ≤ Mr^{n−1} for 0 < r < 1/M. By [Mat95, Theorem 6.9] the points of S∩U outside ∪_MS_M form a set of 𝓗^{n−1}-measure 0; so 𝓗^{n−1}(S_M) > 0 for some M, and λ(S_M) ≥ c𝓗^{n−1}(S_M) > 0 by the lower bound for λ and the same theorem. By the differentiation theorem for Radon measures there is x₀ ∈ S_M with λ(B(x₀,r)∖S_M) = o(λ(B(x₀,r))) and ∫_{B(x₀,r)}|σ−σ(x₀)|dλ = o(λ(B(x₀,r))) as r → 0. Let σ₀ = σ(x₀), r_j → 0, μ_{x₀,r_j} → ν, V_{x₀,r_j} → V_ν as in 6.4, and λ_j = r_j^{1−n}λ(x₀+r_j·) → m. Since λ_j(B_R) ≤ MR^{n−1} for large j, the second property of x₀ gives δV_ν(Z) = σ₀·∫Z dm. By the first property every point of supp m is a limit of points of r_j^{−1}(S_M−x₀); at these points the bounds c_*r^{n−1} ≤ λ_j(B(·,r)) ≤ Mr^{n−1} hold for r < 1/(Mr_j), and they pass to the limit. In the same way 0 ∈ supp m. Limits of singular points are singular, so supp m ⊂ S(ν). Hence (ν,V_ν,m) ∈ 𝓒.

**7.3. Averaged monotonicity.** Let (ν,V,m) ∈ 𝓒 and A_ϱ(x) = ∫_{|y−x|<ϱ}|(y−x)^⊥|²|y−x|^{−n−2}dV(y), ⊥ with respect to T_y. *Claim: ∫_{B_2}A_1dm < ∞.* Let x ∈ supp m. We use (6.2) with dβ = σ₀dm, r₂ = 1, and integrate over x ∈ B_R with respect to m, 2 ≤ R ≤ 3. The left side is at most Cm(B_3) by (6.1). In the last term of (6.2) the integral of (y−x)·σ₀ over {x,y ∈ B_R, |x−y| < r} is 0 by antisymmetry. The rest, x ∈ B_R and y ∉ B_R, is at most r∫_{B_R∖B_{R−r}}m(B(x,r))dm(x) ≤ Mrⁿm(B_R∖B_{R−r}). So
 ∫_{B_R}∫_{r₁≤|y−x|<1}|(y−x)^⊥|²|y−x|^{−n−2}dV(y)dm(x) ≤ Cm(B_3)+M∫_0^1m(B_R∖B_{R−r})dr/r.
The integral of the last term over R ∈ [2,3] is at most M∫_0^1r^{−1}·r m(B_3)dr = Mm(B_3). So for some R ∈ [2,3] the right side is finite and independent of r₁. Let r₁ → 0.

**7.4. A second blow-up.** By 7.3 there is x ∈ supp m∩B_1 such that A_1(x) < ∞ and x is a Lebesgue point with respect to m of all functions A_{1/k}, k ∈ ℕ (restricted to B_2). Let r_j → 0 such that the triples (ν,V,m)_{x,r_j} converge to (ν¹,V¹,m¹) ∈ 𝓒. By scaling, for R > 0 and every k,
 ∫_{B_R}∫_{|y−z|<R}|(y−z)^⊥|²|y−z|^{−n−2}dV_{x,r_j}(y)dm_{x,r_j}(z) = r_j^{1−n}∫_{B(x,Rr_j)}A_{Rr_j}dm ≤ r_j^{1−n}∫_{B(x,Rr_j)}A_{1/k}dm ≤ MR^{n−1}(A_{1/k}(x)+o(1)) (j → ∞).
As A_{1/k}(x) → 0 for k → ∞, the left side tends to 0. By (6.8) and the weak convergence of the m_{x,r_j} the same integral for (V¹,m¹), restricted to |y−z| > ε, is 0 for all ε, R. So for V¹-almost every y

(7.2) y−z ∈ T_y for m¹-almost all z, hence for all z ∈ supp m¹.

**7.5. End of the proof.** Let E = supp m¹ ∋ 0, W = span E, Σ¹ = supp ν¹. By (7.2) with z = 0, y ∈ T_y, and then W ⊂ T_y, for V¹-almost every y. So dim W ≤ n. Also dim W ≥ n−1: otherwise E∩B_1 is covered by Cr^{2−n} balls of radius r with centres in E, and m¹(B_1) ≤ CMr → 0.
*dim W = n.* Then T_y = W and y ∈ W for V¹-almost every y; so Σ¹ ⊂ W, and ν¹ is flat by (F5). This contradicts 0 ∈ E ⊂ S(ν¹).
*dim W = n−1.* By Theorem 3(c) every x ∈ S(ν¹) satisfies m¹(B(x,r)) = |δV¹|(B(x,r)) > 0 for all r > 0; so S(ν¹) ⊂ E ⊂ W. Hence N = Σ¹∖W is a relatively closed subset of ℝ^d∖W and an n-dimensional C¹ submanifold. By continuity of the tangent spaces T_y ⊃ W+ℝy for all y ∈ N. So the vector fields y ↦ w (w ∈ W) and y ↦ y are tangent to N. Their flows (translations along W and dilations) map ℝ^d∖W to itself, and an integral curve that starts in N stays in N: the set of times at which it lies in N is closed, and it is open, because the equation can be solved on the C¹ manifold N and solutions in ℝ^d are unique. So N is invariant under translations along W and under dilations, that is N = ∪_i(W+(0,∞)e_i), where {e_i} = N∩W^⊥∩S^{d−1}. This set is compact, and it is discrete because dim N = n; so it is finite, and it is not empty because ν¹(W) = 0. As ν¹(W) = 0, Σ¹ is the closure of N. By Lemma B ν¹ is flat, which contradicts 0 ∈ S(ν¹). So 𝓗^{n−1}(S∩U) = 0.

**7.6. |δV|(S∩U) = 0.** Let Z ∈ C_c^1(U;ℝ^d) and ε > 0. The compact set S∩supp Z is covered by finitely many balls B(x_i,r_i) with x_i ∈ S, r_i < ε, Σr_i^{n−1} < ε. Let χ = Π_iη_1(|x−x_i|/r_i) with a smooth function η_1, 0 ≤ η_1 ≤ 1, η_1 = 0 on [0,1], η_1 = 1 on [2,∞). Then |δV(Z)−δV(χZ)| ≤ C_ZΣ_i(1+r_i^{−1})V(B(x_i,2r_i)) ≤ C_Zε. As ε → 0, δV(χZ) = ∫χZ·σdλ → ∫_{U∖S}Z·σdλ. So ∫_SZ·σdλ = 0 for all Z, and λ(S∩U) = 0. ∎

**7.7. Proof of Corollary 5.** By Theorem 4 |δV|(S∩U) = 0. As V(S) = 0, the restriction of δV to S is β; so β = 0. Let h ∈ Lⁿ_loc and x ∈ S∩U. Then |δV|(B(x,r)) = ∫_{B(x,r)}|h|dV ≤ ‖h‖_{Lⁿ(V⌞B(x,r))}(Crⁿ)^{1−1/n} = o(r^{n−1}), which contradicts Theorem 3(c). If U = ℝ^d and h ∈ Lⁿ(V), then ∫_{B_R}|h|dV ≤ ∫_{B_{R₀}}|h|dV+C‖h‖_{Lⁿ(V⌞(ℝ^d∖B_{R₀}))}R^{n−1} = o(R^{n−1}), and Theorem 3(d) applies. ∎
*Polyhedra.* If Σ is a locally finite union of closed n-dimensional convex polyhedra and V = 𝓗ⁿ⌞Σ, then δV is carried by the (n−1)-dimensional faces and intersections and has locally finite total variation. On Σ∖S the tangent space is continuous and takes locally only finitely many values, so Σ∖S is locally a piece of a plane and δV = 0 there. So h = 0 and |β|(ℝ^d∖S) = 0.

# 8. Proof of Proposition 6

(a) F_x ≥ 0 is (POS). Let h = h_{0,b,1}, h' = h_{0,b',1}, g = h'−h; then 0 ≤ g ≤ 1 and g = 0 on (−∞,b]. By bilinearity 𝒬_x[h'] = 𝒬_x[h]+𝒬_x[g]+2𝒬_x(h,g), and 𝒬_x[g] ≥ 0. In 𝒬_x(h,g) = ∬h(log|y−x|)g(log|z−x|)𝖡(y−x,z−x)dμdμ we have |y−x| ≤ e^{b+1} and |z−x| ≥ e^b; by (5.2) and (2.1) it is at most C∬_{t≤b+1,t'≥b}e^{−|t−t'|}dtdt' plus C for the pairs of comparable distance. So |𝒬_x(h,g)| ≤ C. If F_x(b_j) were bounded for a sequence b_j → ∞, then all blow-downs of μ at x would be conical by Lemma 5.4(ii), hence flat by [P, Theorem 3(ii)], and μ would be flat by (F6).
(b) By (ID), F_x(b) ≤ −2(n−1)∫h(log|y−x|)²(u(y)−u(x))|y−x|^{−n−1}dμ(y)+C. We integrate over x ∈ B_R. The integrand is antisymmetric in (x,y); so only pairs with exactly one point in B_R contribute, and the integral of the first term is at most C(b+2)μ(B_R∖B_{R−e^{b+1}}). By the pigeonhole principle every interval [R₀,2R₀] with large R₀ contains R for which this is at most C(b+2)e^{b+1}R^{n−1} ≤ μ(B_R).
(c) Let I be the integral, and suppose I < ∞. By (ID) and u(y)−u(x) ≥ l·(y−x)−max(0,l·(y−x)−u(y)+u(x)),
 F_x(b) ≤ −2(n−1)l·∫h²K(y−x)dμ(y)+2(n−1)∫h²max(0,…)|y−x|^{−n−1}dμ(y)+C ≤ C(1+|l|+I)
for all b ≥ 0, by (F3) (as in the proof of [P, Theorem 3(i)]) and because the part |y−x| < 1 contributes at most C(1+|l|). This contradicts (a). ∎

Statement (c) contains [P, Theorem 3(i)] (if u ≥ ℓ on Σ, the integral is finite).

# 9. The open case: what this gives, and where the ideas stop

1. *Structure of a hypothetical example (all pairs).* No sheet of Σ∖S can be a minimal submanifold with small boundary (Theorem 3(a)), and near every point of S and at every scale the first variation of Σ is at least of the order of a boundary (Theorem 3(c)). If the total first variation is locally finite, S is 𝓗^{n−1}-null (Theorem 4). For good pairs it is infinite near every point of S.
2. *A monotone quantity.* For good pairs F_x(b) is almost nondecreasing in the logarithmic scale b. By [P, Lemma 5.4], if it is bounded at one point x, then all blow-downs at x are cones, and μ is flat. For a measure that is not flat it tends to ∞ at *every* point, although its averages over large balls stay bounded for each b (Proposition 6). So constancy in the scale does force a cone, but one has to bound F_x at a single point, and averaging over x cannot do this. **Missing:** a bound from below, along one sequence b_j → ∞ and at one point x, for ∫h_{0,b_j,1}²(u−u(x))|y−x|^{−n−1}dμ.
3. *Null forms at one point.* Excluded within the class of Theorem 1.
4. *Cones over C² links (all pairs).* Let μ ∈ 𝓡 be conical about 0, Σ∖{0} of class C² with mean curvature vector h, Σ_1 = Σ∩S^{d−1}, u(0) = 0, and D as in (6.3). Then

(9.1) ∫_0^∞s(1+s²)^{−(n+1)/2}∫_{Σ_1}[D(θ,s)+h(θ)·∇u_s(θ)]d𝓗^{n−1}(θ)ds = 0.

*Proof.* u = 0 on Σ (Lemma 5.3), and ũ(λX) = λũ(X) for λ > 0 (Section 2.2(a)). Let F(θ,s) = ũ(θ,s), θ ∈ Σ_1. By (6.3) F_{ss}+tr_{T_θ}D²u_s = D, and Δ_Σ(u_s|_Σ) = tr_{T_θ}D²u_s+h·∇u_s. As u_s(ρθ) = ρF(θ,s/ρ), at ρ = 1 Δ_Σ(u_s|_Σ) = s²F_{ss}+(n−1)(F−sF_s)+Δ_{Σ_1}F. Together (1+s²)F_{ss}−(n−1)sF_s+(n−1)F+Δ_{Σ_1}F = D+h·∇u_s. Let g(s) = ∫_{Σ_1}F(θ,s)d𝓗^{n−1}. Then d/ds[(1+s²)^{(1−n)/2}(sg'−g)] = s(1+s²)^{−(n+1)/2}∫_{Σ_1}(D+h·∇u_s)d𝓗^{n−1}. At s = 0 the bracket is 0, since 0 ≤ F ≤ Λs and 0 ≤ F_s ≤ Λ; for s → ∞ it tends to 0, since sF_s−F = −θ·∇_xũ(θ/s,1) is bounded and n ≥ 2. ∎
 So such a cone is flat if ∫_0^∞s(1+s²)^{−(n+1)/2}∫_{Σ_1}h·∇u_s ≥ 0. For small s the integrand has this sign in a formal expansion (∇u_s ≈ cs(∇κ+½κh) on Σ with c > 0, κ the density) [heuristic]; for large s we do not know it. Without the reflectionless condition the sign can be wrong. *Numerical check* (`code_A/cone_identity.py`, output `cone_identity.txt`): for the cones over S¹(r₁)×S¹(r₂) ⊂ S³ (n = 3, d = 4, uniform density, not reflectionless; then the right side of (9.1) is ∫_{Σ_1}u instead of 0) both sides agree up to a relative difference of about 10⁻⁵ for r₁ = 0.707, 0.6, 0.35. For r₁ = 0.35 the term with D is 3.07 and the term with h is −4.46.
5. *Lead.* The same question for general μ: for V = ϖ𝓗ⁿ⌞Σ the proof of (6.6) gives the additional term ∫_0^∞δV(ζ(ϕ∇u_s−f∇_xϕ))ds on the right side. A weight ϖ for which it is bounded above would settle the case of supports on which u is constant, for all pairs.

# 10. Steps an auditor should attack first

1. (6.6): the cancellation of the mixed terms, the sign in (6.4) (H_x is fixed while one differentiates in s), and the boundary term at s₁ → 0, which uses f ≤ Λs on G.
2. 6.2, Step 2: V lives on G only, but D contains all of μ; so the conclusion concerns the whole blow-down.
3. 6.3: the use of (3.4) at every point of Σ∖S.
4. 6.4: C¹ convergence of the graphs from (2.12).
5. 7.2–7.4: the two blow-ups; the constant direction σ₀ is what makes the antisymmetry in 7.3 work.
6. 7.5: S(ν¹) ⊂ supp m¹, and the invariance of N under the flows.
7. Theorem 1(b) for l = 0: the continuation across Re ζ = −1. The answer to question (1) rests on the opposite signs of κ_0 and κ_2.
8. Lemma A(ii): the tail estimate and the integration over t, t'.

# 11. Proposed text for the sheets N051 and N052 (only if confirmed)

```latex
\emph{All pairs.} Let $2\le n<d$ and let $\mu$ be an $n$-AD-regular reflectionless measure with support $\Sigma$, singular set $S$ and potential $u$. If $\mathcal H^n$ restricted to
$\Sigma$, or to a subset of $\Sigma\setminus S$ of positive measure on which $u$ is constant, is a stationary varifold (for example if one component of $\Sigma\setminus S$ is a $C^2$ minimal submanifold that is closed in $\mathbb R^d$),
then $\mu$ is flat. In general the first variation of $\mathcal H^n|_\Sigma$ has total variation at least $c\,r^{n-1}$ in $B(x,r)$ for all $x\in S$, $r>0$; if it is locally finite, then
$\mathcal H^{n-1}(S)=0$. In particular $\mu$ is flat if $\Sigma$ is a locally finite union of convex polyhedra, or a closed $C^2$ submanifold with mean curvature in $L^n$.
If $(n-1,d-1)$ is a good pair, for example if $n=4$, then a conical measure in this class that is not flat is singular exactly at its vertex.

\emph{Remark.} The larger range in which the three-point form is positive (sheet N041) does not extend the results for good pairs by the present method: these use the form at one fixed point, and there only
the kernel with $\psi(\frac n2)+\psi(\frac{d-n}2)\le\psi(\frac32)+\psi(\frac{d+1}2)$ is available.
```
`our_status` need not change: the open case is as before.

# 12. Literature

*Searches for this file,* 08:18–08:20 PT: arXiv interface (abstracts): "reflectionless measure(s)" (12 hits, titles read), and combinations of "Riesz transform", "Riesz energy", "Riesz potential" with "stationary varifold", "minimal surface", "minimal submanifold(s)", "mean curvature", "first variation" (no hits); three web searches. A first run of the arXiv queries was wrongly encoded and was repeated. In the full texts of arXiv:1309.6661 (Jaye–Nazarov), arXiv:2609.32179 (Chen–Liu–Liu), arXiv:2607.16457 (Tolsa's survey) and of the preprint on uniform rectifiability in higher codimension I searched for "varifold", "minimal surface/submanifold/cone", "mean curvature", "first variation", "stationary", "conical": nothing on supports of reflectionless measures. The searches for [P] (22 December, 05:50–06:22 PT, `AUDIT_paper_2.md` there) concerned Theorems 1–5 of [P], not the statements here.
*Verdict:* Theorems 1–4, Corollary 5, Proposition 6: NEW AS FAR AS WE CAN TELL; the search was short.
*Credit.* The function s|X|^{−n−1} and Green's formula replace the maximum principle on minimal surfaces used in [P, Section 3]; subharmonicity of |x−y|^{1−n}-type kernels on (n+1)-dimensional minimal surfaces is classical (J. Choe, Ann. Scuola Norm. Sup. Pisa 17 (1990), Lemma 2; see [P, Section 1.5]). Theorem 4 uses standard tools for varifolds (monotonicity, tangent varifolds; W. K. Allard, Ann. of Math. 95 (1972)). [Mat95] = P. Mattila, Geometry of sets and measures in Euclidean spaces, Cambridge 1995.

*Clock readings during the work* (PT): 07:41, 07:49, 07:59, 08:03 (first draft), 08:10, 08:18, 08:19, 08:24 (this version), 08:25.

---

# 13. Errata after the audit (22 December 2026, 09:10 PT; added by the recorder)

Nothing above this line was changed; the audited version has the md5 988bae9dc82278f83e37d746a6601d49.

- **E1 (fix F1 of the audit).** Theorem 1 is a statement about the quadratic forms on all *real* densities. The method for good pairs uses positivity only for nonnegative measures. So the answer to question (1) ("negative answer for the present method", Status and Section 3) is proved in this sense: in the family 𝖪_{α,β} only the nonnegative multiples of 𝖡 have a form that is nonnegative on all real densities, and, except for 0, only for good pairs. *One check only:* the hostile auditor wrote a proof that for s ≥ 2 the same is true for the forms on nonnegative densities (`audit_hostile_A.md`, Section 2, "Addition to Theorem 1"). Nobody else has read this proof. It is not used, and it is not claimed on the sheets.
- **E2 (fix F2).** The *Remark* in Section 11 is withdrawn, because it says more than Theorem 1 proves. The text that counts is the one on the sheets N051 and N052.
- **E3 (F3, for clarity).** In 6.2, Step 1, G may be any Borel set in Σ∖S on which u = τ, and the base point need not belong to G. Only Step 2 uses that the base point is a point of density of G.
- **E4 (credit, from the blind reconstruction).** Blow-ups at typical points of the boundary part of a first variation were studied before by L. De Masi, *Rectifiability of the free boundary for varifolds*, Indiana Univ. Math. J. 70 (2021), 2603–2651, for varifolds with a free boundary. There the boundary lies in a given hypersurface; the antisymmetry argument of Section 7.3 takes the place of this condition.
