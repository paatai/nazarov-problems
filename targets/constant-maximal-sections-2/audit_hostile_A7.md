Curated by Paata Ivanisvili

# Hostile audit of N110, text A7 (Theorems 33, 34)

Auditor: hostile auditor no. 1 (also integrator of N110). Started 30 December 2026, 01:41 PT.
Audited file: `n110_A7_audit_version.md` = `constructor_A7.md`, md5 f9c2f6dff1344a0ee27df2f9a2e9e738 (in the shared folder since 30 December, frozen 02:19 PT). Steps 0 to 3 were written before the text was read. The blind reconstruction was not read.

## Verdict per claim

| Claim | Verdict |
|---|---|
| Theorem 33 (nonlinear odd Lipschitz solutions of V_φ = c, small in C⁰; uncountably many, common Lipschitz constant) | **VALID** |
| Lemmas 35, 36, 37, 38 | **VALID** |
| Theorem 34 (finitely many Fourier modes, twofold axis, d = 3) | **VALID** |
| Text for the sheet (Section 7) and the third sentence of the status | **VALID WITH FIX** (issue 1) |

No fatal issue. Theorem 33 does not touch the question of the source, and the text says so.

## Steps

### Step 0 (01:44 PT). Tests of the statements without the text

**Theorem 34, own proof.** Put e = pole, u = u(β₀) on the equator. C_u is the great circle through ±e at the longitudes β = β₀ ± π/2, and there ∂_uφ = ∓(1/sin ϑ)∂_βφ. As φ is odd, ∂_uφ is even on C_u. So with g_k = k f_k/sin ϑ and Π = projection of L²(0,π) to the functions with mean 0

V_φ(u) = 2 ∫_0^π (Πw)² dϑ, w = Σ_k i g_k e^{ikβ} = Σ_k (…)  ⟹  V_φ(u)/2 = Σ_m e^{imβ} Σ_{k+l=m} ∫ a_k a_l dϑ, a_k = Π(i g_k).

Oddness: f_k(π−ϑ) = (−1)^{k+1} f_k(ϑ). Twofold axis at the longitude 0: f_{−k}(π−ϑ) = f_k(ϑ). Reality: f_{−k} = conj f_k. Together: f_k is real for odd k and imaginary for even k; in particular f_0 = 0, because it is real, too. If N ≥ 1 is the largest index with f_N ≠ 0, the coefficient m = 2N of V_φ is ∫ a_N² = ±‖a_N‖². So V_φ = const on the equator gives a_N = 0, that is f_N = C sin ϑ. For a function that is differentiable at e, f_N(ϑ) = o(ϑ) if N ≥ 2, so C = 0. Hence N = 1 and φ = 2C sin ϑ cos β is linear. **So Theorem 34 is true.**

**The regularity in Theorem 34 cannot be lowered to "Lipschitz".** φ = sin ϑ cos 3β is odd, Lipschitz, invariant under (ϑ,β) → (π−ϑ,−β), has two Fourier modes, V_φ = 0 on the equator, and it is not linear. What the proof needs is only: φ Lipschitz (or f_k absolutely continuous with the integrals finite) and differentiable at the pole e.

**Theorem 33, what a proof has to overcome (written before the text was read).** With T M(u) = ∫_{C_u}⟨M(θ)u,u⟩ for tensor fields M, Sφ(u) = ∫_{C_u}∂_uφ, m_φ = Sφ/|C|: V_φ = T(∇φ⊗∇φ) − |C| m_φ².

1. *The condition "V_φ < c" alone is not a good relaxation.* It is open in C¹ and contains φ = 0, but the energy that can be added near θ is seen by all u in a neighbourhood of C_θ. If the deficit c − V_φ is very small on small caps around a dense set of directions, only little can be added, although ∫(c − V_φ) is not small. A Baire argument needs a gain that depends only on the size of the deficit. The right relaxation is c − V_φ = T G with a positive tensor field G ("subsolution (φ,G)").
2. *Cross terms are of order zero.* For a wave ψ with direction ξ̂ ∈ C_θ and high frequency λ the functions T(∇φ⊙∇ψ) and m_φ Sψ are small, of the order λ^{−(d−2)/2}, but T^{-1} has the order (d−2)/2. So G has to be changed by ±2t(m_φ(ξ̂) − ⟨∇φ(θ),ξ̂⟩), t = amplitude, and this does not tend to 0 as λ → ∞. The amplitude must therefore be small compared with G, or the direction must be chosen well.
3. *Bound for the Lipschitz constant.* tr(∇φ⊗∇φ + G) changes by ±2t m_φ(ξ̂). A bound |∇φ| ≤ Λ that is only imposed as a constraint can stop the scheme before G = 0. (If only the directions of a fixed orthonormal frame η_i are used, |∇φ|² + tr G − 2Σ_i m_φ(η_i)⟨∇φ,η_i⟩ is conserved up to small errors, and this solves the problem.)
4. *Almost every u:* if ∇φ_j → ∇φ in L²(S^{d−1}), bounded in L^∞, then V_{φ_j} → V_φ in L¹(du), because ∫∫_{C_u} F dσ du = const ∫F dθ. So this point is harmless.

### Step 1. What Theorem 33 means for convex bodies (own derivation, independent of the text)

1. For convex bodies K_i → K in the Hausdorff metric (K with interior points) P_{K_i} → P_K and M_{K_i} → M_K uniformly on S^{d−1}. So the set of all K with M_K ≡ c₁, P_K ≡ c₂ is closed, and a small rapid oscillation of h_K changes neither function in the limit.
2. The scheme behind Theorem 33 lives on the opposite effect: V_φ is only lower semicontinuous under uniform convergence of Lipschitz functions, and the defect is filled by oscillation of ∇φ. For support functions this effect is absent: if h_K = 1 + f, |f| ≤ δ, then ∇²f + f g ≥ −g, and a function that is semiconvex in this sense has |∇f| ≤ C√δ (δ ≤ 1). So V_f ≤ C δ: the energy cannot stay fixed while sup|f| → 0.
3. In a multi-scale construction with bounded second derivatives a wave of frequency λ has a gradient of size ≤ C/λ and adds the energy O(λ^{-2}); but the correction that is left by the wave before it is not small in this sense (zero order, see Step 0, item 2). So the scheme does not close at the level C^{1,1}. (This item is a heuristic argument, not a proof.)
4. Besides, V is only the second-order term. P_K − M_K = ½V_f + error needs f small in C² (F3); for functions like those of Theorem 33 it has no meaning.

### Step 2. Own proof of Theorem 33 (sketch with all decisive points; written before the text was read)

n = d−1, κ = c/|C|, η̂ = unit vectors. *Patches.* Finitely many disjoint open sets O_j, closed under θ → −θ, with null complement, and on O_j stereographic coordinates x_1,…,x_n (extended evenly) with x_i ≠ 0. η_i = ∇x_i/|∇x_i| is an orthonormal frame, and the level sets of x_i are small spheres that are not totally geodesic. So θ ↦ η_i(θ) is a local diffeomorphism (its differential is −⟨v,η_i⟩θ − S(v), S = shape operator, invertible).

*States.* (φ,g): φ ∈ C^∞ odd, G = Σ g_iη_i⊗η_i smooth, even, g_i > 0, **c − V_φ = T G** exactly. Start: φ = 0, g_i = κ.

*Perturbation.* ψ = λ^{-1}χ s(λx_i)/|∇x_i| (odd extension), χ smooth with compact support in O_j, s smooth, periodic. Then exactly c − V_{φ+ψ} = T G_λ with
g_i → g_i − χ²s′² + 2χs′(m_φ(η_i) − ⟨∇φ,η_i⟩) + e_λ, g_k → g_k + e_λ (k ≠ i), e_λ → 0 uniformly.
Reason: with the Funk transform R, F_b(u) = ∫_{C_u} b(θ,u)f(θ), the operator R^{-1}F_b is a pseudodifferential operator of order 0 with the principal symbol ½(b(θ,ξ̂)+b(θ,−ξ̂)). This gives the linear terms with an error R(e_λ) = T(e_λ I). For the quadratic term (Sψ)² stationary phase is used: because of the local diffeomorphism, Sψ is a sum of waves of size λ^{−(d−2)/2} without caustics, and R^{-1}((Sψ)²) = O(λ^{−(d−2)/2}). The same fact gives sup|m_{φ+ψ} − m_φ| → 0.

*Conserved quantity.* H = |∇φ|² + Σg_i − 2Σ_i m_φ(η_i)⟨∇φ,η_i⟩ changes only by o(1). As H = nκ at the start and |m_φ| ≤ ε in all steps, |∇φ| ≤ Λ for every Λ > (nκ)^{1/2} if ε is small. This is sharp: the mean of V_φ over u is at most |C| Lip(φ)²/n.

*Gain.* χ ≈ min(√g_i/2, g_i/(8Λ)) keeps g_i > 0, and ∫Σg_i decreases by at least β(∫Σg_i), β > 0 continuous and increasing (Jensen). With λ_j → ∞ fast, ∇ψ_j is almost orthogonal to the earlier terms, Σ‖∇ψ_j‖² < ∞, so ∇φ_j → ∇φ in L², ∫Σg_i → 0, V_{φ_j} = c − T G_j → c in L¹(du), and V_φ = c a.e. Oddness and |φ| ≤ ε are clear. Uncountably many: free choice of phases in every step.

**So Theorem 33 is true.** The audit of the text decides only whether its proof is complete.

### Step 3 (01:56 PT). Numerical test of the two analytic facts used in Step 2 (d = 3; `n110_A7_audit_code/`)

`zero_order.py`: φ a cubic polynomial, ψ a wave with compact support in the coordinate x₁. F = cross terms of V_{φ+ψ}. For λ = 12, 24, 48: sup|F| = 1.13, 0.78, 0.55 (decays), but sup|R^{-1}F| on the patch = 0.94, 0.64, 0.69 (does not decay); the distance to the predicted function 2χs′(⟨∇φ,η₁⟩ − m_φ(η₁)) is 0.96, 0.55, 0.29, like 1/λ. So item 2 of Step 0 is confirmed: the cross terms are of order zero.

`s_decay.py`: sup|Sψ|·λ^{1/2} = 6.9, 7.1, 6.6, 6.6, 6.5 for λ = 48, 96, 192, 384, 768. For the wave with the phase θ₁, for which {θ₁ = 0} is a great circle, Sψ(e₁) = 2π for all λ: sup|Sψ| does not tend to 0. **To be checked in the text: which phases are used, and whether sup|Sψ| → 0 is claimed.**

### Step 4 (02:22 PT). Line-by-line reading of the text

| Place | What I checked | Result |
|---|---|---|
| (1.1) | Fubini on {(θ,u): θ ⟂ u}; mean of T(u,u) over the unit sphere of θ^⊥ is tr T/n | right |
| Lemma 35 | level sets are {x_i − c x_d = c}, not great spheres for c ≠ 0; D_Xe_i = κX, D_{e_i}e_i = −θ + (tangential to Y); Hessian on C_u is κ abs(∇y_i) times the metric | right; this excludes the caustic of Step 3 |
| (2.1) | parameters u: for u outside a neighbourhood of ±e(B̄) no critical point on supp f, with a lower bound of the gradient by compactness; near ±e(B̄) one nondegenerate point; derivatives in u cost one factor abs(μ) each; sum over k by rapid decrease | right |
| Lemma 36, Claim | triangular system because ⟨e(θ_u),u⟩² = 1 and L_0 has no zeros; remainder even and O(λ^{-1}) in C^l, l = l(d) fixed before 𝒩 = l+1 | right |
| Lemma 36 (i)–(iii) | leading coefficients; b odd and ∂_uψ = σ abs(∇ψ), so the product is even; in (iii) frequencies k+k′ ≠ 0 give λ^{−(d−2)/2}𝒪, k+k′ = 0 a function that is O(λ^{−(d−2)}) in every C^l | right |
| 𝒳₀ | (0,(c/abs(C)) g) belongs to it; abs(∇φ) ≤ Λ + √n | right |
| Lemma 37 | mean square −s₋s₊ = κ; sign of −2 abs(C) m_φ m_w; T′ diagonal; T′_i ≥ T_i/4 − O(λ^{−1/2}) by convexity in χ; abs(∇φ − b_φ)² + tr T changes by O(λ^{−1/2}) only | right |
| Lemma 38 | one wave for each ball; the conditions on B_{l+1} are strict and are changed by ≤ ε; 81/400 ≥ 1/5 | right |
| Section 4 | ∇ is of the first Baire class (heat semigroup); V_{φ_j} → V_φ in L¹(du) by Cauchy–Schwarz; no isolated points; 0 is not in X_c | right |
| Section 5 | f_k real / imaginary, f₀ = 0, coefficient of order 2N, regularity at the poles | right; the same as Step 0 |

**The points named in the task.** (1) *Relaxation:* it is the set 𝒳₀ of pairs (φ,T) with the exact equation V_φ + I_T = c, T ≥ const > 0 diagonal in the frame, and the strict bound by Λ². It is not empty. Openness is not needed: only strict inequalities are used to absorb the errors O(λ^{−1/2}), and the gain in Lemma 38 is a fixed multiple of ∫tr T, so it does not degenerate near the boundary of the class. (2) *Nonlocality:* it enters by m_φ (order zero, treated exactly by a = ∂_eφ − m_φ(e)) and by the errors r_λ, which are spread over the whole sphere but tend to 0 uniformly. (3) *Almost every u against almost every θ:* only (1.1) is used. (4) *Oddness:* w is the odd extension from B to −B, all tensors are even. (5) *Measurability:* T_i is continuous on Ω, nothing is chosen pointwise. (6) *Theorem 34:* C¹ is needed only at ±e; for Lipschitz functions the statement is false (Step 0; the text has the same example).

### Issues

1. **To be fixed (text only).** Section 7: "They are not of class C^{1,1}, which is the class that belongs to convex bodies", and in the status "Convex bodies near the ball with P_K constant correspond to functions with bounded second derivatives". The first half is not proved: the construction gives no regularity beyond Lipschitz, but it is not shown that no element of X_c is C^{1,1}. The second half is not exact: h_K need not be C^{1,1}. *Complete replacement:* "The construction gives only Lipschitz functions. For an odd function φ, 1 + tφ is a support function for small t > 0 if and only if φ is of class C^{1,1}; whether there are nonlinear solutions of this class is open." (Proof: 1 + tφ is a support function if and only if t∇²φ + (1+tφ)g ≥ 0 in the sense of distributions, so ∇²φ is bounded below; as φ is odd, it is bounded above, too.)
2. **Cosmetic.** Remark 2 in Section 4, "heuristically yes for small α": there is no argument in the text. Omit it on the sheet and in a paper.
3. **Cosmetic.** Section 4, uncountability: to get uncountably many solutions with abs(φ) ≤ ε, apply the same argument to the open subset {φ ∈ X: sup abs(φ) < ε} of X.

### What Theorem 33 means for the source (five lines)

(1) No counterexample body of class C^{1,1} (or any convex body) can come from the same method. (2) M_K and P_K are continuous in the Hausdorff metric, so for fixed c₁ < c₂ the set of counterexamples is closed, and small rapid oscillations of h_K have no effect in the limit. (3) The method uses the opposite: V_φ jumps because ∇φ oscillates; for support functions 1 + f with abs(f) ≤ δ ≤ 1 we have abs(∇f) ≤ 2√(2δ), so V_f = O(δ). (4) P_K − M_K ≈ ½V_f is proved only for f small in C²; Theorem 33 gives no body. (5) It shows that Lemma V is false for Lipschitz functions, so a proof must use more regularity; for C¹, C^{1,1} and C^∞ the question stays open.

### Novelty and credit

The scheme (Baire category for differential inclusions: Dacorogna–Marcellini, Kirchheim, Müller–Šverák; nonlocal constraints: De Lellis–Székelyhidi) is known and should be cited; the application to V_φ is new as far as I can tell.
