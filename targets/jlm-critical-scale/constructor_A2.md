Curated by Paata Ivanisvili

# N076, α = 1: how explicit is the value? A variational formula, an approximation with an error bound, and explicit bounds

Addition to `constructor_A.md` (md5 b0cc41b67fbfa517b70432cca1d2078a, unchanged). Constructor A, 22 December 2026 (Pacific time). Numbers of lemmas, formulas and sections refer to `constructor_A.md`.

**Status: PROVED (awaiting audit): Theorems 4 and 5, Proposition 11.** The numerical table in Section 5 is evidence only.

**Short answer to the question "find its value".** We found no closed formula for p_1 or I, and no integrable structure that would give one (Section 6). What can be proved is:
1. an exact variational formula: I(x) is the smallest specific relative entropy, with respect to white noise, of a stationary noise for which the mean flux per unit length is x (Theorem 4);
2. an approximation by finite quantities with an error bound, so that p_1 and I are computable functions (Theorem 5);
3. an explicit upper bound J ≤ J_G by a one-parameter family of elementary integrals, sharp to the leading order as δ → ∞ (Proposition 11).

---

## 1. Claims

> **Noise sequences.** Let 𝓧 = ℂ^ℕ and π = N_ℂ(0,1)^{⊗ℕ}. Fix an orthonormal basis (φ_n) of L²({0 < Re y < 1}). For j ∈ ℤ put φ_{j,n}(y) = φ_n(y−j)e^{−i j Im y} and X_{j,n} = W(φ_{j,n}), X_j = (X_{j,n})_{n≥1}. Then X = (X_j)_{j∈ℤ} is a sequence of independent variables with law π, and it determines W; P = π^{⊗ℤ} is its law, σ the shift. For T ∈ ℕ let S_T = {0 < Re y < T} and
>  Φ(T) = −(1/2π)Δ_{[0,T]}arg F_{S_T}, a function of (X_0,…,X_{T−1}); g_T(θ) = T^{−1}log E e^{θΦ(T)}.
> For a shift-invariant probability measure Q on 𝓧^ℤ with marginals Q_T on (X_0,…,X_{T−1}), let h(Q) = lim_{T→∞}T^{−1}H(Q_T|P_T) = sup_TT^{−1}H(Q_T|P_T) ∈ [0,∞] (specific relative entropy) and, if h(Q) < ∞, e(Q) = lim_{T→∞}T^{−1}E_QΦ(T) (mean flux per unit length; the limit exists by Lemma A).
>
> **Theorem 4.** p_1(θ) = max{θe(Q)−h(Q) : h(Q) < ∞} for θ ∈ ℝ, and I(x) = min{h(Q) : e(Q) = x} for x ∈ ℝ; the maximum and the minimum are attained. So L(1,δ) = −2π min{h(Q) : e(Q) = δ/2π}.
>
> **Theorem 5.** There is an absolute constant C, computable from the proof, such that for all θ ∈ ℝ and all integers T ≥ 8
>  |p_1(θ)−T^{−1}log E e^{θΦ_T}| ≤ C(1+|θ|)^{11}T^{−1/11}, |p_1(θ)−g_T(θ)| ≤ C(1+|θ|)^{11}T^{−1/11}.
> Here −Φ_T is the number of turns around 0 made on [0,T] by the stationary complex Gaussian process with covariance e^{−(x−y)²/2}.
>
> **Proposition 11.** For δ > 0 let λ = λ(δ) > 0 be the unique number with
>  ∫_ℝ(k−δ)e^{−k²/2}s(k)dk = 0, s(k) = (1−λ(k−δ)e^{−k²/2})^{−1} > 0 for all k ∈ ℝ,
> and J_G(δ) = ∫_ℝ(s(k)−1−log s(k))dk. Then J(δ) ≤ J_G(δ) for every δ > 0. Moreover J_G(δ) = (2/3)δ³+O(δ log δ) as δ → ∞ and J_G(δ) ~ 2√π δ² = ζ(3/2)·δ²/(2c_1) as δ → 0.

## 2. The mean flux
*Shift covariance.* With the notation of Section 3 of `constructor_A.md`, K(z+j,y+j) = K(z,y)e^{i j Im z}e^{−i j Im y} for j ∈ ℤ, and φ_{i,n}(y−j)e^{−i j Im y} = φ_{i+j,n}(y) (i in the first index is an integer). So F̂_{j+S_T}(z+j) = e^{i j Im z}·(the function F̂_{S_T}(z) evaluated at the shifted sequence). For real z the phase is 1; hence −(1/2π)Δ_{[j,j+T]}arg F_{j+S_T} = Φ(T)∘σ^j.

*Entropy inequality.* If Y ≥ 0 depends on M consecutive coordinates and λ > 0, then E_QY ≤ λ^{−1}(log E_Pe^{λY}+H(Q_{(M)}|P)), Q_{(M)} the marginal on these coordinates; for shift-invariant Q, H(Q_{(M)}|P) ≤ Mh(Q). The limit defining h exists and is a supremum because relative entropy with respect to a product measure is superadditive.

**Lemma A.** Let h(Q) < ∞. Then e(Q) exists, and for all T ≥ 8 and λ ≥ 1, |T^{−1}E_QΦ(T)−e(Q)| ≤ Cλ^{−1}(λ^{11}T^{−1}+h(Q)).
*Proof.* By Lemma 5(a), applied to S_{NT} and N strips of width T, Φ(NT) = Σ_{k<N}Φ(T)∘σ^{kT}+𝓔' with log E_Pe^{λ|𝓔'|} ≤ C(1+λ)^{11}N. By the entropy inequality E_Q|𝓔'| ≤ λ^{−1}(C(1+λ)^{11}N+NTh(Q)), and E_Q|Φ(T)| < ∞ because all exponential moments of Φ(T) under P are finite. With e_T := T^{−1}E_QΦ(T) we get |e_{NT}−e_T| ≤ Cλ^{−1}(λ^{11}T^{−1}+h(Q)) for all N ≥ 1. Compare e_T and e_{T'} through e_{TT'}, with λ = T^{1/11} and λ' = T'^{1/11}: (e_T) is a Cauchy sequence. Let N → ∞ in the last bound. ∎

## 3. Proof of Theorems 4 and 5
(3.1) *Crude bound:* log E_Pe^{θΦ(T)} ≤ C(1+|θ|)^{11}T and log E e^{θΦ_T} ≤ C(1+|θ|)^{11}T for T ≥ 8. Cut S_T into strips of equal widths in [8,16); use the Cauchy–Schwarz inequality, Lemma 5(a), Corollary 4 and the tail bound of Lemma 2 for one strip.

(3.2) *Gibbs inequality.* For every Q with h(Q) < ∞, Tg_T(θ) = log E_Pe^{θΦ(T)} ≥ θE_QΦ(T)−H(Q_T|P_T) ≥ θE_QΦ(T)−Th(Q). Divide by T, T → ∞ (g_T → p_1 by (8.1)): p_1(θ) ≥ θe(Q)−h(Q).

(3.3) *Almost maximizers.* Fix T ≥ 8 and let R be the law on 𝓧^T with density e^{θΦ(T)}/E_Pe^{θΦ(T)}. Then Tg_T(θ) = θE_RΦ(T)−H(R|P_T). As E_PΦ(T) = 0 (symmetry), g_T ≥ 0, and by Jensen's inequality for R and (3.1)
 H(R|P_T) = θE_RΦ(T)−Tg_T(θ) ≤ log E_Re^{θΦ(T)}−Tg_T(θ) = Tg_T(2θ)−2Tg_T(θ) ≤ C(1+|θ|)^{11}T.
Let Q̃ be the product measure under which the blocks (X_{kT},…,X_{kT+T−1}), k ∈ ℤ, are independent with law R, and Q̄ = T^{−1}Σ_{0≤s<T}Q̃∘σ^{−s}; Q̄ is shift-invariant. By convexity of relative entropy, and since a window of M coordinates meets at most M/T+2 blocks, H(Q̄_M|P_M) ≤ (M/T+2)H(R|P_T), so h(Q̄) ≤ T^{−1}H(R|P_T).
*e(Q̄).* Let 0 ≤ s < T. The variable Y_{N,s} = Φ((N+1)T)−Φ(NT)∘σ^s is the sum of a leak (Lemma 3 for Σ = S_{(N+1)T}, Σ' = s+S_{NT}) and of increments of arg F_Σ over two arcs of length ≤ T; by Corollary 4 and Lemma 2, log E_Pe^{λ|Y_{N,s}|} ≤ C_T(λ) for all N. So E_{Q̃}|Y_{N,s}| ≤ λ^{−1}(C_T(λ)+(N+1)H(R|P_T)); divide by NT, let N → ∞, then λ → ∞: the limits of (NT)^{−1}E_{Q̃}[Φ(NT)∘σ^s] and (NT)^{−1}E_{Q̃}Φ(NT) as N → ∞ agree if one of them exists. The second one: by Lemma 5(a) and the entropy inequality for Q̃, |E_{Q̃}Φ(NT)−NE_RΦ(T)| ≤ λ^{−1}(C(1+λ)^{11}N+NH(R|P_T)). Hence for every λ ≥ 1
 |e(Q̄)−T^{−1}E_RΦ(T)| ≤ Cλ^{−1}(λ^{11}T^{−1}+(1+|θ|)^{11}).
With λ = (1+|θ|)T^{1/11} and (3.2),
 (3.4) p_1(θ) ≥ θe(Q̄)−h(Q̄) ≥ g_T(θ)−C(1+|θ|)^{11}T^{−1/11}.
Let T → ∞: p_1(θ) = sup_Q(θe(Q)−h(Q)).

(3.5) *Attainment.* For c ≥ 0 let 𝓘_c be the set of shift-invariant Q with h(Q) ≤ c, with the weak topology (𝓧 with the product topology is a Polish space). h is a supremum of lower semicontinuous functions, and {ρ : H(ρ|π) ≤ c} is compact; so 𝓘_c is compact. *e is continuous on 𝓘_c.* By Lemma A it is the uniform limit of e_T(Q) = T^{−1}E_QΦ(T) as T → ∞; so let T be fixed and Q_i → Q in 𝓘_c. The densities dQ_{i,T}/dP_T are uniformly integrable, because H(Q_{i,T}|P_T) ≤ cT; so E_{Q_i}f → E_Qf for every bounded measurable function f of (X_0,…,X_{T−1}) (approximate f in P_T-measure by bounded continuous functions). And E_{Q_i}[|Φ(T)|;|Φ(T)| > M] ≤ λ^{−1}(log E_Pexp(λ|Φ(T)|1_{|Φ(T)|>M})+cT) is small uniformly in i if λ is large and then M is large. So e_T(Q_i) → e_T(Q).
If θe(Q)−h(Q) ≥ p_1(θ)−1, then (3.2) with 2θ gives θe(Q) ≤ ½(p_1(2θ)+h(Q)), so h(Q) ≤ p_1(2θ)−2p_1(θ)+2. So the supremum is a supremum of the upper semicontinuous function θe−h over a compact set 𝓘_c, and is attained; by (3.1) every maximizer satisfies
 (3.6) h(Q) ≤ p_1(2θ)−2p_1(θ) ≤ C(1+|θ|)^{11}.
*The formula for I.* Let Ĩ(x) = inf{h(Q) : e(Q) = x} (∞ if there is no such Q). e and h are affine on the convex set {h < ∞}: for h use that for μ = tμ_1+(1−t)μ_2 the difference tH(μ_1|P)+(1−t)H(μ_2|P)−H(μ|P) lies in [0,log 2], and divide by T. So Ĩ is convex. {Ĩ ≤ c} = e(𝓘_c) is compact, and the infimum is attained if it is finite. By what was proved, sup_x(θx−Ĩ(x)) = p_1(θ). A convex lower semicontinuous function is its own second Legendre transform, so Ĩ = p_1* = I. **Theorem 4 is proved.** ∎

**Theorem 5.** One half for g_T is (3.4). For the other half let Q be a maximizer at θ. By (3.2), Lemma A with λ = (1+|θ|)T^{1/11} and (3.6),
 g_T(θ) ≥ θT^{−1}E_QΦ(T)−h(Q) ≥ p_1(θ)−|θ||T^{−1}E_QΦ(T)−e(Q)| ≥ p_1(θ)−C(1+|θ|)^{11}T^{−1/11}.
*From g_T to Φ_T.* Φ_T = Φ(T)+D', where D' is a leak (Σ = ℂ, Σ' = S_T), log E e^{λ|D'|} ≤ C(1+λ)^{11}. If R (on the noise in S_T, with P outside) has density proportional to e^{θΦ(T)}, the Gibbs inequality gives log E e^{θΦ_T} ≥ θE_RΦ_T−H(R|P) = Tg_T(θ)+θE_RD' ≥ Tg_T(θ)−|θ|λ^{−1}(C(1+λ)^{11}+C(1+|θ|)^{11}T). If R' has density proportional to e^{θΦ_T}, then as in (3.3) H(R'|P) ≤ log E e^{2θΦ_T} ≤ C(1+|θ|)^{11}T, and Tg_T(θ) ≥ θE_{R'}Φ(T)−H(R'|P) = log E e^{θΦ_T}−θE_{R'}D'. Take λ = (1+|θ|)T^{1/11} in both cases. **Theorem 5 is proved.** ∎

*Remarks.* (1) The exponent 1/11 comes from the tail exponent 1.1 in Lemma 3. With i_0 = ⌈m^{0.49}⌉ and k = ⌈m^{1/3}⌉ the same proof gives the tail exponent 1.3 and hence 3/13 in place of 1/11. The true error is probably O(1/T); for the analogous periodic quantities the numerical error is already invisible for lengths ≥ 12 (Section 5). (2) All constants in the proof are effective: Lemmas 1–5 use only explicit inequalities. For rational θ the number E e^{θΦ_T} is a Gaussian expectation that can be computed to any prescribed accuracy (finitely many Taylor coefficients and the tail bounds of Lemmas 1 and 2). So p_1 is a computable function in the sense of computable analysis, and so is I(x) = max_{|θ|≤Θ(x)}(θx−p_1(θ)), where one may take Θ(x) = J_G(2π(|x|+1))/2π ≥ I(|x|+1) (a maximum point θ is a subgradient of I at x, so |θ| ≤ I(|x|+1)).

## 4. Proof of Proposition 11
Let s_1 : ℝ → (0,∞) be continuous, s_1 = 1 outside a compact set, and m(s_1) = ∫ks_1(k)e^{−k²/2}dk/∫s_1(k)e^{−k²/2}dk. *Claim:* J(m(s_1)) ≤ ∫(s_1−1−log s_1)dk if m(s_1) > 0. Repeat the proof of Proposition 10 with σ_k² = s_1((k−r²)/r): the entropy satisfies r^{−1}H(Q|P) = r^{−1}Σ_k(σ_k²−1−log σ_k²) → ∫(s_1−1−log s_1)dy; (N_Q(r−η)−r²)/r → ∫ye^{−2ηy}s_1(y)e^{−y²/2}dy/∫e^{−2ηy}s_1(y)e^{−y²/2}dy, which tends to m(s_1) as η → 0; max_kμ_k(t) ≤ C(s_1)/r, because s_1 is bounded above and below. So for every δ' < m(s_1), Q{n(r) ≥ r²+δ'r} → 1 and J(δ') = −lim r^{−1}log P{n(r) ≥ r²+δ'r} ≤ ∫(s_1−1−log s_1). Let δ' → m(s_1) and use the continuity of J.
Now let δ > 0, a(k) = (k−δ)e^{−k²/2}, λ* = 1/max a. For 0 ≤ λ < λ* the function s_λ = 1/(1−λa) is positive, and B(λ) = ∫a s_λ dk is increasing with B(0) = −δ√(2π) < 0; B(λ) → ∞ as λ ↑ λ*, since 1−λ*a has a double zero at the maximum point of a. So λ(δ) exists and is unique, and B(λ) = 0 means m(s_λ) = δ. Apply the claim to continuous functions s_1 that equal s_λ on [−R,R] and 1 off [−R−1,R+1], with values between; as R → ∞, m(s_1) → δ and ∫(s_1−1−log s_1) → ∫(s_λ−1−log s_λ), because |s_λ−1| ≤ C|a|. By continuity of J, J(δ) ≤ J_G(δ).
*J_G is the best bound of this kind:* s ↦ s−1−log s is convex and the constraint ∫a s dk = 0 is linear; s_λ satisfies the Lagrange condition 1−1/s = λa. So J_G(δ) = min{∫(s−1−log s)dk : m(s) = δ}. In particular J_G(δ) ≤ (2/3)δ³+O(δ log δ) by the choice made in Proposition 10, and J_G ≥ J ≥ (2/3)δ³−O(δ log δ) by Proposition 9. As δ → 0: λ = 2√2 δ+O(δ²) from −δ√(2π)+λ∫k²e^{−k²}dk = O(δ²), and J_G = ½λ²∫k²e^{−k²}dk+O(δ³) = 2√π δ²+O(δ³). ∎

(In the language of Theorem 4: these are the stationary Gaussian noises that multiply the component of frequency k of the process F̂(x), x ∈ ℝ, by s(k)^{1/2}.)

## 5. Numerical values (evidence only)
The table was computed with `code_A/tilted_winding_mcmc.py`: the winding number w_L of the periodic process Σ_jc_jζ_je^{ik_jx}, k_j = 2πj/L, c_j² = (√(2π)/L)e^{−k_j²/2}, L = 12, was sampled by a Metropolis chain from the law with density proportional to e^{θw_L} (64 chains, 9000 moves each, proposals that preserve the Gaussian tilt of Proposition 11). Then δ(θ) = 2πE_θw_L/L estimates 2πp_1'(θ), integration in θ gives 2πp_1(θ), and J(δ(θ)) = θδ(θ)−2πp_1(θ). Statistical errors: about 0.004 in δ for θ ≤ 2, 0.015 for θ = 4 and 5, 0.03 for θ = 6. For θ > 7 the chains do not mix and the output (kept in `code_A/tilted_L12.txt`) should not be used.

| θ | δ(θ) | 2πp_1(θ) | c_1θ²/2 | J(δ) | δ²/(2c_1) | (2/3)δ³ | J_G(δ) |
|---|---|---|---|---|---|---|---|
| 0.5 | 0.181 | 0.045 | 0.046 | 0.045 | 0.045 | 0.004 | 0.116 |
| 1 | 0.372 | 0.183 | 0.184 | 0.189 | 0.188 | 0.034 | 0.492 |
| 1.5 | 0.529 | 0.408 | 0.415 | 0.386 | 0.380 | 0.099 | 0.999 |
| 2 | 0.695 | 0.716 | 0.737 | 0.674 | 0.655 | 0.224 | 1.73 |
| 3 | 1.015 | 1.575 | 1.658 | 1.47 | 1.40 | 0.70 | 3.72 |
| 4 | 1.27 | 2.73 | 2.95 | 2.35 | 2.18 | 1.36 | 5.87 |
| 5 | 1.47 | 4.10 | 4.61 | 3.25 | 2.93 | 2.12 | 7.97 |
| 6 | 1.70 | 5.68 | 6.63 | 4.5 | 3.9 | 3.3 | 10.8 |

So for δ ≤ 1 the rate is within about 5 % of the Gaussian value δ²/(2c_1), slightly above it; for δ between 1 and 2 it grows faster than the Gaussian value, and it is far below the bound J_G, which becomes sharp only for much larger δ. A second run with period L = 20 (`code_A/tilted_L20.txt`) gives 2πp_1 = 0.181, 0.729, 1.59, 2.72 at θ = 1, 2, 3, 4, against 0.183, 0.716, 1.58, 2.73 for L = 12: no effect of the period is visible beyond the statistical error. The values for small θ agree with the independent simulation of n(r) in Section 10 of `constructor_A.md`.

## 6. Why no closed formula is offered
- Φ_T is the winding of the stationary process f(x) = F̂(x) with covariance r(x−y) = e^{−(x−y)²/2}. Only for integer k is E exp(2πikΦ_T) a function of r(T) alone; for other exponents the continuous branch of the argument matters, and exponential functionals of the winding of a smooth Gaussian process are known in closed form only in special cases.
- *A solvable relative.* If the coefficients are replaced by those of Σζ_kz^k (spectral density proportional to e^{−k}1_{k>0} instead of e^{−k²/2}), the zeros form a determinantal process (Peres–Virág), the number of zeros in {|z| < ϱ} is a sum of independent Bernoulli variables with parameters ϱ^{2k}, k ≥ 1, and the pressure is −Li_2(1−e^θ) per unit of 1/(2 log(1/ϱ)). For the zeros of the Gaussian entire function the correlation functions are quotients of permanents and determinants, and no Bernoulli decomposition is known; the variance constant c_1 = Σ_{a≥1}a^{−3/2}/(4√π) shows already at second order an infinite series, not the single term of a determinantal process.
- The zeros z_1,…,z_N of Σ_{k≤N}c_kζ_kz^k have a joint density proportional to |Δ(z)|²(Σ_k|e_{N−k}(z)|²/c_k²)^{−N−1}, Δ the Vandermonde determinant and e_i the elementary symmetric functions. The second factor couples all the zeros; no change of variables that would make E e^{θn(r)} a determinant is known to us.
We searched for "winding" with "Gaussian process", "full counting statistics" with "Gaussian analytic", and "disk counting statistics" (see Section 12 of `constructor_A.md`), and found no exact result.

## 7. Steps an auditor should attack hardest
1. (3.3): h(Q̄) ≤ T^{−1}H(R|P_T) and the computation of e(Q̄) for the randomly shifted product measure.
2. (3.5): continuity of e on {h ≤ c}.
3. Lemma A: that the entropy inequality is applied with the total entropy NTh(Q) and that this still gives an error o(1) per unit length (the factor λ^{−1} with λ → ∞ is what makes it work; it needs all exponential moments of the leak).
4. Section 4: the claim for general s_1 (concentration and the limit of N_Q).

## 8. Remarks after the audit (22 December 2026, added by the recorder)
The audited version of this file has the md5 1290dc60a2895d7004262f338092ea3d. Theorems 4 and 5 and Proposition 11 are VALID as they stand; nothing is corrected.
1. *Theorem 5, better exponents.* The blind reconstruction (`blind_reconstruction_A2.md`, Section 3) proves |p_1(θ)−T^{−1}log E e^{θΦ_T}| ≤ C(1+|θ|)^{9/2}T^{−1/8} for all θ ∈ ℝ and all integers T ≥ 1. This version is on the sheet. The true rate seems to be 1/T (numerical evidence).
2. *Section 5.* The values in the table (θ ≤ 6) were confirmed by an independent simulation of the auditor. For θ > 7 chains of this kind do not mix, as the text says.
