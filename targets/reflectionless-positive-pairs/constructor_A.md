Curated by Paata Ivanisvili

# N051 and N052(b): does the larger range of positive three-point forms help? One-point rigidity, and cones for all pairs

Constructor A. Tuesday 22 December 2026. DRAFT, first version 08:03 PT; not yet re-read, references and numbers not yet checked.

**References.** [P] = `paper/reflectionless-higher-codimension/main.tex` (final, md5 6c44dd35d8df12f56497da89d95ffb22); its notation is used: 𝓡 = 𝓡(d,n,c₀,C₀), Σ = supp μ, S, u, K, Φ, ũ, 𝖡, 𝒬ₓ[h], (F1)–(F7). [RSF] = `targets/riesz-square-function/constructor_A.md` (md5 6593ef59e9e1102d79dca4d929e73e71). [N] = `targets/riesz-null-forms-integer/constructor_A.md`. [D] = `targets/square-function-sio-direct/constructor_A4.md`. [CP] = `targets/constant-potential-flat/constructor_A2.md`. [HC] = `targets/reflectionless-higher-codimension/constructor_A.md`, [HC2], [HC3] its parts 2 and 3. A pair (n,d) is *good* if [P, (1.6)] holds, that is d ≤ 11, or min(n,d−n) ≤ 3, or min(n,d−n) = 4 and d ≤ 15, or min(n,d−n) = 5 and d = 12.

## 0. Answers

**Question (1): no.** The results on the sheets that need a good pair cannot be extended to the pairs with d ≤ 53 or min(n,d−n) ≤ 13 by the recorded arguments. These arguments use the three-point form at *one fixed point* x, and there it must be the form with the kernel 𝖡 of [P, (5.1)], because only forms with kernels of a two-parameter class around 𝖡 are controlled by the reflectionless condition at one point, and among them only multiples of 𝖡 can be nonnegative. The new pairs are positive only for a kernel 𝖡 + N with a null form N; the contribution of N cancels only after an integration over x. Theorem 1 makes this precise: in the whole class of kernels for which the reflectionless identity is available, nonnegative multipliers occur only for multiples of 𝖡, and only for good pairs. Strictness: only b_l(τ) > 0 for τ ≠ 0 with polynomial lower bounds is used; no quantitative margin.

**New results found on the way** (both for pairs that are not good as well):
- **Theorem 2.** If (n−1,d−1) is good, a conical measure in 𝓡 that is not flat has exactly one singular point, its vertex. New for n = 4 and every d ≥ 16, and for (5,13), (5,14), (5,15), (5,16), (6,12), (6,13), (8,13), (12,16).
- **Theorem 3 (all pairs).** If the support of a conical measure in 𝓡 is, away from the vertex, a C² minimal submanifold, then the measure is flat. More generally an exact identity for cones over C² links.

**Question (2): not settled.** Section 6 gives the quantity that is almost monotone in the scale (good pairs), states exactly how it behaves for a measure that is not flat (Proposition 4), and says where each idea stops.

**Status.** Theorems 1–3, Lemma A and Proposition 4 are PROVED here (not yet audited). Not claimed: any statement of the sheets for the pairs d ≤ 53, min(n,d−n) ≤ 13 that are not good, except Theorems 2 and 3; flatness of all conical measures for such pairs; anything about the open case beyond Proposition 4.

---

## 1. Where goodness is used, line by line

Every use goes through one import, (POS), combined with one identity, (ID).

- **(POS)** [P, Proposition 5.1(i)] = [RSF, Proposition 5.2, (5.10)] = [CP, (6.3)] = [HC, (7.2)]: for a finite measure ν with growth, supported away from x, ∬𝖡_x dν dν ≥ 0, and it bounds every admissible square function of ν at x. Proof there: all multipliers b_l(τ) of 𝖡 are > 0 for τ ≠ 0, with b_l(τ) ≥ c_l τ² for |τ| ≤ 1, l ≠ 1, b_1(0) > 0, and polynomial lower bounds for |τ| ≥ 1 [RSF, Theorem 2(c)]. In the case of equality in the criterion (l = 0 only) the bound is c τ⁴ and one more moment condition is needed; for integers n equality never occurs. No numerical margin enters.
- **(ID)** [P, Lemma 5.2, (5.5)] = [CP, (6.2)] = [HC, (7.4)]: 𝒬_x[h] = −2(n−1)∫h²(u−u(x))|y−x|^{−n−1}dμ + bounded boundary terms. It uses the explicit half kernel 𝖻 of [P, (5.1)] and the reflectionless condition; no positivity, all pairs.

| Place | Uses |
|---|---|
| [P, Lemma 5.3] (cones: u constant, 𝒥 = 0) | (ID) only; all pairs |
| [P, Lemma 5.4]; [CP, Lemma 6.2]; [HC, 7.5] | (POS) |
| [P, Theorem 3(i), (ii), (iv), Lemma 5.5]; [CP, D(a)–(c)]; [HC, 7.4, 8.3, 8.4, Theorem 5] | (POS) and (ID) at one point |
| [P, Section 6, 7, Theorems 3(iii), 4, 5]; [HC, Theorems 6, 7, Section 9]; [HC2, Theorems 8–10]; [HC3, Theorem 12, Proposition 13] | only through "u attains its minimum on Σ ⟹ flat", which is Theorem 3(i) with a constant (compare [P, (8.1)]) |
| [HC, Lemma 7.6] (porosity, μ(S) = 0); [CP, D(c), first statement] | (POS) and (ID) integrated over x; the statements are known for all pairs anyway ([P, Lemma 2.4]) |
| [P, Theorems 1, 2, Propositions 3.4, 3.5] | nothing; all pairs |

In the row of [HC, Lemma 7.6] and [CP, D(c)] an additional null form would do no harm: after integration over x its contribution is bounded, because the weights are symmetric in x, y, z up to the ends of the range of scales and up to the cut-off in x [sketch]. Everywhere else the argument stands at one point x, and the null form stays.

---

## 2. Theorem 1: the kernels for which (ID) is available

Let 1 < s < d, d ≥ 2, Φ(x) = −|x|^{1−s}/(s−1), K = ∇Φ = x|x|^{−s−1}. For real α, β and distinct y, z ∈ ℝ^d∖{0} let

 𝖪_{α,β}(y,z) = α(K(y)−K(z))·K(y−z) + β[|y|^{−s−1}(Φ(y−z)−Φ(z)) + |z|^{−s−1}(Φ(y−z)−Φ(y))] + (α+β)K(y)·K(z).

These are, with x = 0, exactly the rotation invariant, homogeneous symmetric kernels of the form 𝔟(y,z)+𝔟(z,y), where 𝔟(y,z) combines a(y)·K(y−z) (a Riesz transform at y), b(y)(Φ(y−z)−Φ(z)) (a potential difference u(y)−u(x)) and c(y)·K(z) (a truncated transform at x), normalized to decay when |y| and |z| are very different. The coefficient of K(y)·K(z) is forced by the decay. These three ingredients are what the reflectionless condition controls at a fixed base point: Rμ is constant on Σ, u is constant on regular pieces, and truncated transforms at points of Σ are bounded ((F3)). The paper's kernel is 𝖡 = 𝖪_{n−1,−(n−1)} (s = n).

> **Theorem 1.** (a) 𝖪_{α,β} is symmetric, O(d)-invariant, homogeneous of degree −2s, continuous for y ≠ z, and |𝖪_{α,β}(y,z)| ≤ C|y|^{−s−1}|y−z|^{1−s} if e^{−1} ≤ |y|/|z| ≤ e, |𝖪_{α,β}(y,z)| ≤ C(|y||z|)^{−s}min(|y|/|z|,|z|/|y|) otherwise. For bounded ρ with compact support,
>  ∬𝖪_{α,β}(y,z)ρ(y)ρ(z)dydz = Σ_{l,m}∫b_l(τ)|∫|y|^{−s−iτ}Y_{lm}(y/|y|)ρ(y)dy|²dτ
> with continuous, bounded, even functions b_l = b_l^{α,β} (the *multipliers*).
> (b) For l ≠ 1, b_l^{α,β}(0) = −(α+β)c_s κ_l, with c_s > 0 and κ_l = Γ((l+s)/2)Γ((l−1)/2)/[Γ((l+d−s)/2)Γ((l+d+1)/2)]; so κ_0 < 0 and κ_l > 0 for l ≥ 2.
> (c) All multipliers of 𝖪_{α,β} are ≥ 0 if and only if α + β = 0, α ≥ 0, and (α = 0 or (s,d) is good). Then 𝖪_{α,β} = (α/(s−1))𝖡.

*Consequence.* If (n,d) is not good, no kernel in this class, and so no null form added to 𝖡 inside the class, has nonnegative multipliers. The kernels 𝖡 + N of [N] and [D] for the new pairs have positive multipliers and satisfy the bound in (a); by (c) they are therefore not in the class, since these pairs are not good. So for these pairs no form that the reflectionless condition controls at a point x (see the remark) is nonnegative.
*Remark (ID for the class; sketch, not used).* For μ ∈ 𝓡, x ∈ Σ and h = h_{a,b,L}, ∬h h 𝖪_{α,β}(y−x,z−x)dμdμ = 2β∫h²(u−u(x))|y−x|^{−n−1}dμ+O(1), with O(1) uniform in a, b, L ≥ 1. For 𝖡 this is (ID). For the potential part compare the truncated inner integral ∫h(Φ(y−z)−Φ(z))dμ(z) with u(y)−u(0) by [P, (2.4)]: the part |z| < e^a contributes O(1), and the part |z| > e^b a linear function y·V with |V| ≤ C, whose integral against |y|^{−n−1}y is bounded by (F3). The rest is 𝖤, a combination of the two and of |∫hK dμ|² ≤ C.
*Not claimed:* that the statements of the sheets are false for these pairs, or that no other argument could control N_x at one point. For all pairs the sheet statements stay open where they were.

**Proof.** *(a)* By symmetry and homogeneity let |z| ≤ |y| = 1. If |z| ≤ e^{−1}, Taylor's formula gives K(y−z) = K(y)+O(|z|), Φ(y−z)−Φ(y) = −z·K(y)+O(|z|²), so (K(y)−K(z))·K(y−z) = −K(y)·K(z)+O(|z|^{1−s}), |z|^{−s−1}(Φ(y−z)−Φ(y)) = −K(y)·K(z)+O(|z|^{1−s}), Φ(y−z)−Φ(z) = O(|z|^{1−s}). The terms K(y)·K(z) cancel by the choice of the last coefficient, and |z|^{1−s} = (|y||z|)^{−s}|z|/|y|. If |z| ≥ e^{−1}: |K(y)−K(z)| ≤ C|y−z| and |K(y−z)| = |y−z|^{−s}; the other terms are O(|y−z|^{1−s}). The diagonalization is [RSF, 4.2, 4.3], which uses only these bounds, invariance and homogeneity.

*(b)* Write 𝖪_{α,β} = (α+β)𝖤 − (β/(s−1))𝖡, 𝖤 = 𝖪_{1,0} = (K(y)−K(z))·K(y−z)+K(y)·K(z), and 𝖡 = 𝖪_{s−1,−(s−1)}, which is the kernel B_0 of [RSF, Theorem 2] (insert (s−1)Φ(u) = −|u|^{1−s}). By [RSF, 4.7, (4.5)] the multiplier of 𝖡 is (C_1/π)τ Im k_l(τ), k_l finite at 0 for l ≠ 1; so it vanishes at τ = 0 for l ≠ 1, for every pair.
Let l ≠ 1. The kernel K(y)·K(z) = (|y||z|)^{−s} ŷ·ẑ has only a component of degree 1. Let 𝔢(y,z) = K(y)·K(y−z) = (|y||z|)^{−s}ε(log(|y|/|z|), ŷ·ẑ) and ε_l(t) its Funk–Hecke coefficients. By the expansions in (a), ε(t,c) = −c+O(e^t) as t → −∞ and ε = O(e^{−st}) as t → ∞; so ε_l(t) = O(e^t), O(e^{−st}), and Λ_l(ζ) = ∫ε_l(t)e^{−ζt}dt is analytic for −s < Re ζ < 1. As in [RSF, 4.4], the multiplier of 𝔢(y,z)+𝔢(z,y), times 2π, is 2Re Λ_l(iτ).
For −s < Re ζ < −1, [RSF, (4.7)] says ∫|y−z|^{1−s}|z|^{−(d−s−ζ)}Y_l(ẑ)dz = C_1K_l(ζ)|y|^{1+ζ}Y_l(ŷ), with K_l(ζ) = Γ((l+s+ζ)/2)Γ((l−1−ζ)/2)/[Γ((l+d−s−ζ)/2)Γ((l+d+1+ζ)/2)]. As K(y−z) = −∇_y|y−z|^{1−s}/(s−1) and K(y)·∇ multiplies |y|^{1+ζ}Y_l by (1+ζ)|y|^{−s−1},
 ∫𝔢(y,z)|z|^{−(d−s−ζ)}Y_l(ẑ)dz = −(C_1/(s−1))(1+ζ)K_l(ζ)|y|^{−s+ζ}Y_l(ŷ), that is Λ_l(ζ) = −(C_1/(s−1))(1+ζ)K_l(ζ).
In −s < Re ζ < 1 the only possible pole of K_l for l ≠ 1 is ζ = −1 for l = 0, cancelled by 1+ζ. So the formula holds in the whole strip, and the multiplier of 𝖤 at 0 is −(C_1/(π(s−1)))K_l(0) with K_l(0) = κ_l. This is (b) with c_s = C_1/(π(s−1)). The signs: all Gamma arguments are positive except (l−1)/2 = −½ for l = 0, and Γ(−½) < 0.

*(c)* If α+β ≠ 0, then b_0(0) and b_2(0) have opposite signs by (b). If α+β = 0, 𝖪_{α,β} = (α/(s−1))𝖡. For α < 0 the multiplier for l = 1 is negative at 0, since that of 𝖡 is positive there ([RSF, 4.7]; the pole of Γ((−iτ)/2) gives a positive limit for all pairs). For α > 0 all multipliers are ≥ 0 iff those of 𝖡 are, iff (s,d) is good ([RSF, Theorem 1, 3.6, 4.7]). ∎

*Check.* `code_A/multipliers.py`: the multipliers of 𝖡, 𝖤 and a mixture for (s,d) = (2,4), (3,7), (6,12), l ≤ 3, by direct quadrature and by the formula −(2C_1/(s−1))Re{[α(1+iτ)+β]k_l(τ)}, agree (relative differences up to about 10⁻⁵ where the values are not small). Values at τ = 0 for 𝖤, l = 0, 2: (26.3, −5.26), (38.3, −3.59), (11.8, −0.91).

---

## 3. Theorem 2: cones have at most one singular point if (n−1,d−1) is good

**Lemma A (splitting off a line).** Let 3 ≤ n < d, μ ∈ 𝓡(d,n,c₀,C₀), |e| = 1, and let μ be invariant under x ↦ x+te, t ∈ ℝ. Identify e^⊥ with ℝ^{d−1}. There is ν ∈ 𝓡(d−1,n−1,c₀',C₀'), with constants depending only on n, c₀, C₀, such that μ(A) = ∫∫1_A(te+w)dt dν(w), and u_μ(te+w) = c_n u_ν(w)+A·w+a for all t, w, where c_n = √π Γ(n/2)/Γ((n+1)/2), A ∈ e^⊥, a ∈ ℝ.

*Proof.* (i) By uniqueness of Lebesgue measure μ = 𝓗¹⊗ν with ν(B) = μ([0,1]e+B). For w ∈ supp ν: 2rν(B(w,r)) ≤ μ(B(w,√2 r)) and μ(B(w,r)) ≤ 2rν(B(w,r)); this gives AD-regularity of dimension n−1.
(ii) *ν is reflectionless.* Let g be Lipschitz with compact support on e^⊥, ∫g dν = 0, φ ∈ C_c^∞(ℝ), ∫φ = 1, f(te+w) = φ(t)g(w). So ∫f dμ = 0 and ⟨R(fμ),1⟩_μ = 0. Let x with |x| ≥ ϱ, ϱ large. Then f(x) = 0 and |∫K(x−y)f(y)dμ(y)| = |∫[K(x−y)−K(x)]f(y)dμ(y)| ≤ C_f|x|^{−n−1}, and ∫_{|x|≥ϱ}|x|^{−n−1}dμ ≤ C/ϱ. So in the definition [P, (1.2)], up to an error O(1/ϱ), the pairing equals the integral over |w|, |w'| < ϱ and all t, t',
 P_ϱ = ½∬_{|w|,|w'|<ϱ}K(x−y)(f(y)−f(x))dμ(x)dμ(y), x = te+w, y = t'e+w',
which converges absolutely: near the diagonal |f(y)−f(x)| ≤ C|x−y|, and for large |t| only y ∈ supp f contributes, with |K(x−y)| ≤ C|t|^{−n}. Its component in e^⊥ is found by integrating over t, t' first: for w ≠ w', ∫∫(w−w')(|w−w'|²+(t−t')²)^{−(n+1)/2}(φ(t')g(w')−φ(t)g(w))dtdt' = c_nK_{n−1}(w−w')(g(w')−g(w)), with K_{n−1}(w) = w|w|^{−n}, and the absolute integral is at most C|w−w'|^{2−n} near w = w', which is integrable for ν×ν. So the e^⊥-component of P_ϱ is c_n times the corresponding integral for g and ν, and the same tail estimate for ν gives ⟨R(fμ),1⟩_μ^⊥ = c_n⟨R_{n−1}(gν),1⟩_ν. So ⟨R_{n−1}(gν),1⟩_ν = 0.
(iii) *Potentials.* For x = te+w, x' = t'e+w' off supp μ, [P, (2.3)] gives ∇u_μ(x)−∇u_μ(x') = ∫[K(x−y)−K(x'−y)]dμ(y), absolutely convergent. Integrate over the line direction of y first: the e-component vanishes (odd integrands), and the e^⊥-component is c_n∫[K_{n−1}(w−v)−K_{n−1}(w'−v)]dν(v) = c_n(∇u_ν(w)−∇u_ν(w')). So u_μ(te+w)−c_nu_ν(w) has a constant gradient almost everywhere, hence is affine; its part along e is 0 because u_μ is invariant along e [P, Section 2.2(d)]. ∎

> **Theorem 2.** Let 3 ≤ n < d and let (n−1,d−1) be good. Let μ ∈ 𝓡(d,n,c₀,C₀) satisfy μ(λA) = λ^nμ(A) for all λ > 0 and Borel sets A. If μ is not flat, then its singular set is {0}: Σ∖{0} is an n-dimensional C¹ submanifold of ℝ^d.

*Proof.* Let u(0) = 0. By [P, Lemma 5.3], which holds for all pairs, u = 0 on Σ. Let θ ∈ Σ∖{0} and let ν' be a blow-up of μ at θ, μ_{θ,s_j} → ν', s_j → 0. By the proof of [P, Lemma 5.3] ν' is invariant under the translations by τθ, τ ∈ ℝ. Its potential with value 0 at 0 is lim(u(θ+s_jz)−u(θ))/s_j ([P, Section 2.2(c)]); if z ∈ supp ν', then z = lim z_j with θ+s_jz_j ∈ Σ, and since u = 0 on Σ and u is Lipschitz, the limit is 0. So u_{ν'} = 0 on supp ν'.
By Lemma A with e = θ/|θ|, ν' = 𝓗¹⊗ν'' with ν'' ∈ 𝓡(d−1,n−1), and u_{ν''} is affine on supp ν''. As (n−1,d−1) is good and n−1 ≥ 2, [P, Theorem 3(i)] shows that ν'' is flat. So ν' is flat. All blow-ups of μ at θ are flat, so θ is regular by [P, Lemma 2.3(i)]. Hence S ⊂ {0}.
0 ∈ Σ because Σ is closed and conical. If S were empty, Σ would be a C¹ submanifold near 0 with tangent space T, and dist(λy,T) = o(λ) as λ → 0 for y ∈ Σ gives Σ ⊂ T by conicality; then μ is flat by (F5). ∎

*Remarks.* 1. For good (n,d) the theorem is weaker than [P, Theorem 3(ii)]. 2. If μ has two different vertices, it is invariant along the line through them, and the theorem applied at both vertices gives flatness; so for these pairs a conical measure that is not flat has exactly one vertex. 3. The theorem does not say that such cones exist for pairs that are not good. 4. For general measures that are not flat it gives nothing by itself: for pairs that are not good, it is not known that blow-ups are conical.

---

## 4. Theorem 3: cones over C² links, all pairs

> **Theorem 3.** Let 2 ≤ n < d and let μ ∈ 𝓡(d,n,c₀,C₀) be conical, μ(λA) = λ^nμ(A). Suppose that Σ∖{0} is a C² submanifold.
> (a) If Σ∖{0} is minimal (its mean curvature vector is 0), then μ is flat.
> (b) If μ is not flat, let Σ_1 = Σ∩S^{d−1}, h the mean curvature vector of Σ, u the potential with u(0) = 0, ũ its extension to ℝ^{d+1} ([P, Section 3.2]), u_s = ũ(·,s), and D(θ,s) = (n+1)∫dist(y,θ+T_θ)²(|θ−y|²+s²)^{−(n+3)/2}dμ(y) ≥ 0, T_θ the tangent space of Σ at θ. Then
>  ∫_0^∞ s(1+s²)^{−(n+1)/2} ∫_{Σ_1}[D(θ,s)+h(θ)·∇u_s(θ)] d𝓗^{n−1}(θ) ds = 0. (4.5)
> In particular the integral of h·∇u_s is negative.

*Proof.* As in Section 3, u = 0 on Σ, and ũ(λX) = λũ(X) for λ > 0 by uniqueness of the potential ([P, Section 2.2(a)]). For θ ∈ Σ_1, s > 0 put F(θ,s) = ũ(θ,s). Then F(θ,0) = 0 and 0 < F_s = ∂_sũ ≤ Λ, by the last component of [P, (2.3)] in ℝ^{d+1}. Σ_1 is a compact C² submanifold without boundary.
(4.1) *Trace identity.* [P, (3.1)] in ℝ^{d+1} at X = (θ,s) for the (n+1)-dimensional space T_θ⊕ℝe_{d+1}: F_ss(θ,s)+tr_{T_θ}D²u_s(θ) = D(θ,s).
(4.2) For the C² submanifold Σ and the smooth function u_s: Δ_Σ(u_s|_Σ)(θ) = tr_{T_θ}D²u_s(θ)+h(θ)·∇u_s(θ).
(4.3) On the cone, Δ_Σ = ∂_ρ²+((n−1)/ρ)∂_ρ+ρ^{−2}Δ_{Σ_1}, and u_s(ρθ) = ρF(θ,s/ρ). At ρ = 1: Δ_Σ(u_s|_Σ)(θ) = s²F_ss+(n−1)(F−sF_s)+Δ_{Σ_1}F(·,s)(θ).
Together:
(4.4) (1+s²)F_ss−(n−1)sF_s+(n−1)F+Δ_{Σ_1}F = D+h·∇u_s.
Integrate over Σ_1; the term Δ_{Σ_1}F gives 0. With G(s) = ∫_{Σ_1}F(θ,s)d𝓗^{n−1}(θ),
 d/ds[(1+s²)^{(1−n)/2}(sG'−G)] = s(1+s²)^{−(n+1)/2}[(1+s²)G''−(n−1)sG'+(n−1)G] = s(1+s²)^{−(n+1)/2}∫_{Σ_1}(D+h·∇u_s)d𝓗^{n−1}.
Boundary terms: |F|, |sF_s| ≤ Λs, so sG'−G → 0 as s → 0. By homogeneity ũ(θ,s) = sũ(θ/s,1), so sF_s−F = −θ·∇_xũ(θ/s,1) is bounded, and (1+s²)^{(1−n)/2}(sG'−G) → 0 as s → ∞, since n ≥ 2. h is bounded on Σ_1 and |∇u_s| ≤ Λ, so the part with h converges absolutely, and with it the part with D ≥ 0. This is (4.5).
(a) If h = 0, then D(θ,s) = 0 for all θ ∈ Σ_1, s > 0 (D is continuous). So y ∈ θ+T_θ for μ-almost every y, that is Σ ⊂ T_θ (the ray through θ lies in Σ, so θ ∈ T_θ). By (F5) μ is flat.
(b) If D vanished identically, μ would be flat as in (a). So the integral of D in (4.5) is positive. ∎

*Remarks.* 1. The density of μ is arbitrary in (a); only μ ∈ 𝓡 is used. 2. If μ is conical but not reflectionless (with ∫_{S^{d−1}}θ dσ = 0), the same proof gives (4.5) with ∫_{Σ_1}u d𝓗^{n−1} in place of 0 on the right side. So on a minimal cone, not a plane, the mean of u over the link is positive for every such conical measure. 3. *Check.* `code_A/cone_identity.py`: cones over the tori S¹(r₁)×S¹(r₂) ⊂ S³ (n = 3, d = 4, uniform density; not reflectionless): the two sides of the general form agree to about 10⁻⁶ for r₁ = 0.707, 0.6, 0.8, 0.35; without the curvature term they differ. For r₁ = 0.35 the curvature term is −4.46 and u < 0 on the cone: the sign of the curvature term is not determined in general. 4. The paper proves only that Σ∖S is C¹ (C^{1,1/2}). Whether it is C² for all pairs is open here.

---

## 5. Good pairs: the quantity that is almost monotone in the scale

> **Proposition 4.** Let (n,d) be good, μ ∈ 𝓡(d,n,c₀,C₀) not flat, u its potential, and for x ∈ Σ and b ≥ 0 let F_x(b) = 𝒬_x[h_{0,b,1}] ([P, Section 5]). C depends only on d, n, c₀, C₀.
> (a) F_x(b) ≥ 0, and F_x(b') ≥ F_x(b)−C for b' ≥ b. For every x ∈ Σ, F_x(b) → ∞ as b → ∞.
> (b) If 0 ∈ Σ, then for every b ≥ 0 there are arbitrarily large R with μ(B_R)^{−1}∫_{B_R}F_x(b)dμ(x) ≤ C.
> (c) For every x ∈ Σ and l ∈ ℝ^d, ∫_{|y−x|≥1}(u(y)−u(x)−l·(y−x))^−|y−x|^{−n−1}dμ(y) = ∞.

*Proof.* *(a)* F_x ≥ 0 is (POS). Let h' = h_{0,b',1}, h = h_{0,b,1}, g = h'−h ≥ 0, with support in [b,∞). In 𝒬_x[h'] = 𝒬_x[h]+𝒬_x[g]+2𝒬_x(h,g) the middle term is ≥ 0, and |𝒬_x(h,g)| ≤ C by the bounds [P, (5.2)] and (2.1): pairs with |y−x| ≤ e^{b+1}, |z−x| ≥ e^b contribute ∬e^{−|t−t'|} over t ≤ b+1, t' ≥ b, and a bounded amount for comparable radii. If F_x(b_j) stayed bounded for some b_j → ∞, then all blow-downs of μ at x would be conical by [P, Lemma 5.4(ii)], hence flat by [P, Theorem 3(ii)], and μ would be flat by (F6).
*(b)* By (ID), F_x(b) ≤ −2(n−1)∫h(log|y−x|)²(u(y)−u(x))|y−x|^{−n−1}dμ(y)+C. Integrate over x ∈ B_R. The integrand is antisymmetric in (x,y), so the double integral equals −(n−1)∬(1_{B_R}(x)−1_{B_R}(y))h²(…)(u(y)−u(x))|y−x|^{−n−1}dμdμ, at most C(b+2)μ(B_R∖B_{R−e^{b+1}}). For suitable R in every interval [R₀,2R₀] this is at most C(b+2)e^{b+1}R^{n−1} ≤ μ(B_R), if R₀ is large.
*(c)* Suppose the integral is finite, = I, for one x and l. By (ID) for h = h_{0,b,1}, F_x(b) ≤ −2(n−1)l·∫h²K(y−x)dμ+2(n−1)∫h²(u(y)−u(x)−l·(y−x))^−|y−x|^{−n−1}dμ+C ≤ C(1+|l|+I) for all b ≥ 0, by (F3) and since the part |y−x| < 1 contributes at most C(1+|l|). This contradicts (a). ∎

So for a measure that is not flat, the scale-by-scale energy at *every* point is infinite, while its *average* over large balls is bounded uniformly in the scale. By (ID), F_x(b) is the potential term −2(n−1)∫h²(u−u(x))|y−x|^{−n−1}dμ up to a bounded error; if it were bounded at one point x, the scale energy at x would be finite, all blow-downs at x would be cones, and μ would be a plane. This is the measure form of [P, Theorem 4(iii)]: around every point, u − u(x) − l·(y−x) has a negative part that is not integrable against |y−x|^{−n−1}dμ, for every l.

---

## 6. The open case (question (2)): what was tried and where it stops

1. *A null form at one point.* Blocked by Theorem 1. Example: for a cone μ and x ≠ 0 the contribution of a null form of [N] is a sum over all scales; at large scales the measure around x looks like the cone, and for the form of order 13 of [N] (b_3(0) > 0) the contribution grows linearly in the number of scales unless the third harmonic of the link vanishes.
2. *Averaging over the base point.* A null form cancels if the base point ranges over a region much larger than the scales involved. For all pairs this gives a Carleson bound for all square functions, that is, uniform rectifiability, which is known. Near a point of a measure that is not flat every large scale is non-flat ((F6)), but at these scales most points of the large averaging region see an almost flat measure. So the averaged quantity can be small although μ is not flat; the averaging loses the point.
3. *Cones and a weight.* For a cone the natural average is over the link, with weight |x|^{−n}, which is not symmetric in the three points. For a positive kernel 𝖡+N one gets the identity "link average of the form of 𝖡+N = link average of the form of N" ([P, Lemma 5.3] kills the part of 𝖡). So for a positive kernel the link average of the null form is ≥ 0, with equality only for planes. No contradiction arises without independent information on N.
4. *Dimension reduction.* Theorem 2. It does not iterate: the cross-section ν'' of a blow-up of a cone need not be a cone.
5. *Cones over C² links.* (4.5) reduces flatness to the sign of one integral. **Lead:** show ∫_0^∞s(1+s²)^{−(n+1)/2}∫_{Σ_1}h·∇u_s ≥ 0 for reflectionless cones. For a reflectionless cone with smooth density κ the integrand is ≥ 0 to leading order as s → 0: ∇u_0 = 0 on Σ in the normal directions, and ∂_s of the normal part of ∇u_s tends to cκh with c > 0, so h·∇u_s ≈ c s κ|h|². For non-reflectionless cones the integral can be negative (Section 4, Remark 3). Together with C² regularity of Σ∖S and Theorem 2 this would make conical measures flat for n = 4 in every dimension.
6. *The full question* would follow for good pairs from any argument that bounds F_x(b) at one point x (Proposition 4). By (b) one cannot use averages; by [P, Theorem 4(iii)] u goes down along curves from every point of S, but these curves are μ-null, and F_x only sees averages of u.

---

## 7. What an auditor should attack first

1. Theorem 1(b): the formula for the multiplier of 𝖤 for l = 0 (continuation across Re ζ = −1, the pole of K_0 cancelled by 1+ζ), and the sign of κ_0. The whole negative answer rests on b_0(0) and b_2(0) having opposite signs.
2. The explanation of the class 𝖪_{α,β} in Section 2 is an explanation, not a theorem; Theorem 1 itself is a statement about these kernels only.
3. Lemma A(ii): the tail estimate, and the integrability near w = w' (exponent 2−n against an (n−1)-dimensional measure).
4. Theorem 2: the use of [P, Theorem 3(i)] for the affine function A·w+a, with n−1 ≥ 2.
5. Theorem 3: (4.3), the boundary term at s → ∞, and that only 𝓗^{n−1} (not the density) enters.
6. Proposition 4(a): the bound for the mixed term 𝒬_x(h,g).

---

## 8. Text for the sheets (LaTeX, only if confirmed)

N051 and N052, after the higher-codimension theorems:
```latex
\noindent For conical measures more pairs are known. If $(n-1,d-1)$ is one of the pairs above (for example $n=4$ and every $d$, or $(n,d)=(6,12)$), then a conical
measure in the class that is not flat is singular exactly at its vertex. For every pair, a conical measure in the class whose support is a $C^2$ minimal submanifold
outside the vertex is flat. The method behind the other results at a single point works only for the kernel of the quadratic form used above;
the larger range of positive three-point forms (sheet N041) does not help here.
```
`our_status`: no change is needed; the open case is as before.

## 9. Novelty and times

(To be filled in from the record after the second reading.)
