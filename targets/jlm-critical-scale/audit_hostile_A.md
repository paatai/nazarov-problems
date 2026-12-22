Curated by Paata Ivanisvili

# Hostile audit A — target `jlm-critical-scale` (problem N076, α = 1)

**SECOND VERSION (22 December 2026, PT; proofs checked completely, literature done, simulations still running).** Started 01:22 PT. Audited: `constructor_A.md`, md5 b0cc41b67fbfa517b70432cca1d2078a; in addition `constructor_A2.md` as it was at 01:43 PT, md5 abb1a201e325b2cd732048af78b3ca0c (Section 5). No `blind_*` file opened. Programs: `code_audit_A/`; they are evidence, not proof.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemmas 1–8, Corollary 4 | **VALID** |
| Theorem 1: p_1(θ) = lim T^{-1} log E e^{θΦ_T} exists and is finite for all real θ; large deviation principle for Φ_T/T with speed T; I convex, even, finite, continuous, strictly increasing on [0,∞) | **VALID** |
| Theorem 2: large deviation principle for (n(r)−r²)/r with speed r and rate J(x) = 2πI(x/2π); L(1,δ) = −J(δ) for every δ > 0, one-sided versions included | **VALID** |
| Theorem 3: J(δ) ~ δ²/(2c_1) as δ → 0; J(δ) = (2/3)δ³+O(δ log δ) as δ → ∞ | **VALID** |
| Section 12 (credits), Section 14 (sheet text) | **VALID WITH FIXES** F1–F4 |
| Addition `constructor_A2.md`: Theorem 4 (variational formula), Theorem 5 (error bound), Proposition 11 (explicit upper bound) | **VALID** (Section 5) |
| Novelty | the result is new as far as I can tell; the splitting device is known (F1) |
| Status word for N076 | my recommendation: **solved**, with the form of the value at α = 1 in the same sentence (Section 8) |

No gap was found. The proof is complete, uses only standard tools, and does not depend on the earlier targets.

## 2. Required fixes (credits and wording; none in the proof)

- **F1 (credit for the splitting).** The status paragraph and Section 12 present the exact splitting F = ΣF_{Σ_k} as new. It is not. B. Tsirelson, arXiv:0801.1050 (2008), writes the Gaussian entire function as the white-noise integral with exactly this kernel and cuts the noise along lines: Section 4 for the process on the line with covariance e^{−|s−t|²/2}, Sections 6–7 for the field in the plane (quadrants); again in arXiv:1909.03238 (2019), Theorem 5.25. The Hölder inequality iterated over doubled scales is also in the paper of 2008 ("C-duplication", Theorem 1.2). He needs, and proves, only a small exponential moment of the leak, treats smooth test functions ("leaving aside interesting effects of sharp boundary"), and obtains moderate deviations; he names large deviations as the case not reached. New in the target: the leak of the *argument along a curve*, with a superexponential tail that is uniform in the cell (Lemma 3), hence all exponential moments (Corollary 4), the comparison with independent blocks at a fixed θ (Lemma 5), and the conclusion.
- **F2 (credit for the observable).** Increments of the argument of F along curves: J. Buckley, M. Sodin, J. Stat. Phys. 168 (2017), arXiv:1608.05590 (variance proportional to the "signed length", asymptotic normality). The same quantity as electric flux through curves: M. Sodin, A. Wennman, O. Yakir, arXiv:2211.01312. The variance of the winding of a stationary Gaussian process: P. Le Doussal, Y. Etzioni, B. Horovitz, arXiv:0904.0582 (2009); Buckley–Feldheim 2018. The last formula gives Theorem 3(a) independently: with C(s) = e^{−s²/2} the variance of the number of turns per unit length is (1/2π²)∫_0^∞C′²/(1−C²)ds = ζ(3/2)/(8π^{3/2}) = c_1/2π = v.
- **F3 (sheet text).** (a) Say that p_1 is defined as a limit and that no closed formula is known. (b) Describe Φ_T concretely: up to the sign it is the number of turns around 0 of the stationary Gaussian process F(x)e^{−x²/2} with covariance e^{−(x−y)²/2}. (c) "exponentially well approximated" must be explained: for every λ the λ-th exponential moment of the error is at most exp(C_λN), N ≍ r/ℓ, with C_λ independent of ℓ.
- **F4 (scales).** Section 11 is right for powers r^α. For general scales t = t_r the claims cover only t ≍ r; the windows r(log r)^{−15} ≲ t ≪ r and r ≪ t ≲ r(log r)^{1/2}, which the sheet lists as open, are not covered. They are settled by Section 6 below (second reader needed).

## 3. Answers to the points of attack

**3.1. Finiteness of p_1 for all θ; zeros on or near the segment.** Zeros near the curve are harmless for *exponential* moments, because each zero changes the increment of the argument by at most 2π (3π with its Blaschke factor); the danger is only the number of zeros, and that is controlled by Jensen's formula: |Δ arg f| ≤ 34V, V = max log|f|−log|f(z_0)|, with z_0 a maximum point of |f̂| in a unit disc on which the noise is complete ((G4)). A large V needs a large maximum (probability e^{−e^{cm}}) or a small maximum over a whole unit disc (probability e^{−cm²/log m}, Lemma 1(c)). So the tail of one block is exp(−cm²/log m) and every exponential moment is finite, uniformly in r. The passage from blocks to length T is Hölder's inequality with (6.3). Correct.

**3.2. "Subadditivity" and error terms.** There is no subadditivity argument. n(r)−r² is compared with a sum of *independent* identically distributed blocks from both sides (7.1), and the exponential moments of the error are ≤ C(1+λ)^{11}N with N ≍ r/ℓ. First r → ∞, then ℓ → ∞, then p → 1. The order of the limits is right and all three are needed.

**3.3. From the circle to straight segments; far arcs; corners.** For fixed ℓ the sector with the arc of length ℓ_r → ℓ converges, after the magnetic translation to the midpoint, to the strip with the segment; the phase 2r²sin(ℓ_r/2r)−rℓ_r is O(ℓ³/r). Convergence in law plus the uniform tail gives convergence of all exponential moments. Far arcs: different sectors use disjoint pieces of noise, so their contributions are exactly independent; every dependence is in the leaks. Corners: the ends of an arc are the only places where F_Σ and F_{Σ′} differ substantially; this is the leak, and its bound does not depend on the length of the arc or on r. For sectors of opening larger than π (first steps of the tree) (G2) was checked separately: the distance to the complement is ≥ t/π because the arc distance to the nearer end is at most πr.

**3.4. Independence at distance.** The potential log|F| is not local, but the proof never uses decay of correlations of log|F|. It uses F_Σ/F_{Σ′} = 1+F_{Σ∖Σ′}/F_{Σ′} and Var ≤ e^{−dist²}. The non-locality is hidden in small values of F_{Σ′}, and Lemma 3(iii) treats exactly these.

**3.5. Lemma 3 (the main step).** The three scenarios for |D| ≥ m: (i) a large increment on the first i_0 ≈ m^{0.45} units, allowed in Lemma 2 because i_0² ≪ m; (iii) at least k ≈ m^{0.2} unit arcs at distance ≥ i_0 on which |F̂_{Σ′}| < e^{−bi²/4}; (iv) fewer such arcs, one of them with an increment ≥ m^{0.8}/8. In (iii) the points belong to nets N_i of size 2δ_i^{−5/4}, their joint density is ≤ C_1^{k′} because they lie in one residue class modulo s_1 and Lemma 1(b) applies, and the sum over all sets of k′ indices is bounded by (Σ_{i≥i_0}Cδ_i^{3/4})^{k′} ≤ e^{−cm^{0.9}k′}. The exponent 0.9+0.2 = 1.1 results. The gradient event {L_i > δ_i^{−1/4}} has to be excluded for *all* i ≥ i_0; it is, in (ii). No dependence on |γ′| or r enters anywhere. I tried to break the uniformity with long arcs, sectors of opening near 2π and near 8/r, and arcs that end at the cut of the plane: no failure.

**3.6. Lemma 5 (tree).** 𝓔 = ΣE_ν is an identity (induction over the tree). E_ν is a function of the noise in Σ_ν, and the sets Σ_ν of one level are disjoint. With q_j = Q2^{(n−1−j)/20} one has Σ1/q_j = 1 and Σ_j2^jq_j^{10} ≤ C2^n. Without the superlinear tail exponent this step would fail (for Hölder exponents q_j → ∞ one needs all exponential moments of the leak).

**3.7. Exponential tightness, goodness, finiteness, strict monotonicity.** Finite p_1 on ℝ gives exponential tightness and goodness. I is finite because J is finite at arbitrarily large points (Proposition 10 with the upper bound of Lemma 7), even and convex. Strictly increasing: I(0) = 0, I(x) > 0 for x ≠ 0 by (8.2), convexity. Not circular: Proposition 10 uses none of Sections 5–8.

**3.8. Open and closed sets.** Differentiability of p_1 is not known, so the lower bound cannot come from the Gärtner–Ellis theorem for n(r) itself. It comes from the theorem for the block sums, whose pressures g_ℓ are real-analytic, and from exponential approximation. The step limsup_ℓΛ_ℓ*(y) ≤ Λ*(y) needs Λ* < ∞ at y±1; that is why finiteness of I is proved first. Correct.

**3.9. Uniformity of the two asymptotics.** Propositions 9 and 10 are statements for fixed δ and r → ∞ with a constant C independent of δ; together with the existence of the limit this is what Theorem 3(b) needs. For Theorem 3(a) the limits θ → 0, ℓ → ∞, p → 1 are taken in this order inside p_1; no uniformity in r is used. Correct.

**3.10. Consistency with α ≠ 1.** J(δ) ~ δ²/(2c_1) and (2/3)δ³ are the constants on both sides. By Section 6 more is true: the three regimes are one formula, −rJ(t/r).

## 4. Line-by-line notes (everything recomputed)

*Section 3.* (N1)–(N3): the phases e^{i Im(zw̄)}, e^{−i Im(yw̄)} recomputed; on the real axis the splitting is explicit, E F̂_S(x)F̂_S(y)‾ = e^{−(x−y)²/2}·½[erf(b−c)−erf(a−c)], c = (x+y)/2, S = {a < Re < b} (checked by quadrature). (G1)–(G4) correct; (G4): 8/π > 2.
*Lemma 1.* (a) 4e⁴·mean over D(0,2), E exp(|·|²/(2v²)) ≤ 2. (b) ¼e^{-1}−⅛e^{-1} = 1/(8e); s_0 = 3 already satisfies the condition; the true smallest eigenvalue is ½. (c) v_k ≥ e^{−4}/(k+1)!, exponent n(5−(3/2)t). (d) net of 2δ^{−5/4} points. *Lemma 2.* 3π/log(4/3)+1 = 33.8 ≤ 34; Harnack constants 2 and 2V/ϱ; R+5 ≤ 2R and 8R+5 ≤ 9R hold for R ≥ 8. The random point z_0 is harmless: all estimates are pathwise in fixed discs.
*Corollary 4.* Exponents 1.1 and 11 are conjugate. *Lemma 5(b).* cosh x ≤ 1+½x²e^{|x|}. *(6.2)–(6.5).* Signs checked: ∂_y log|F| = −∂_x arg F on ℝ; Σ_k rℓ_r/(2π) = r². *Lemma 6.* Orientation of γ_1−ir is from right to left; the sign agrees with the definition of Φ_ℓ^S. *Lemma 7.* Both inequalities (7.1), finiteness and convexity of λ^±; B ≥ 0; the choice λ = (Λ*(y)+2)/η.
*Section 9(a).* V_ℓ/(2p)−Cpq/ℓ ≤ … ≤ ½pV_ℓ+Cq/ℓ; v = c_1/2π; J ~ δ²/(4πv). *Lemma 8.* As in `jlm-constants-2`. *Proposition 9.* s_0 → δ²/4; ∫(2s−½y²)_+ = (16/3)s^{3/2}; log(√(2π)/(4√s)) < 0 for s ≥ 1, so no log r is lost (this is why the argument works at α = 1). *Proposition 10.* Entropy (2/3)(a²+2A)^{3/2}; ∫yω = e^{−a²/2}[1−(1+A)e^{−A}]; m_0 ≥ a−C/a (numerically a(a−m_0) decreases from 1.98 at a = 2 to 1.07 at a = 20); variance of the circular means ≤ max μ_k ≤ C(a)/r.
*Section 12.* See F1, F2.

## 5. The addition `constructor_A2.md` (md5 abb1a201e325b2cd732048af78b3ca0c, read completely)

**Theorem 4 (I(x) = min{h(Q) : e(Q) = x}, h the specific relative entropy with respect to white noise, e the mean flux): VALID.** Checked: the shifted basis e^{−ij Im y}φ_n(y−j) makes the magnetic translation a shift of the sequence (X_j), the remaining phase e^{ij Im z} is 1 on ℝ; superadditivity of relative entropy with respect to a product law; Lemma A (entropy inequality with λ → ∞, needs all exponential moments of the leak); H(R|P_T) ≤ Tg_T(2θ)−2Tg_T(θ); h(Q̄) ≤ T^{−1}H(R|P_T) by convexity and M/T+2 blocks; the computation of e(Q̄), where the leak and two arcs of length ≤ T are compared for every shift s; compactness of {h ≤ c}, continuity of e on it (equi-integrable densities), attainment; affinity of h and e, lower semicontinuity of Ĩ, second Legendre transform.
**Theorem 5 (|p_1(θ)−T^{−1}log E e^{θΦ_T}| ≤ C(1+|θ|)^{11}T^{−1/11}): VALID.** So p_1, and with it I and J, is a computable function: all constants are effective. A shorter proof of the same rate for g_ℓ, without Theorem 4: take q = ℓ^{1/11} in (7.1), use that g_ℓ is convex, even, ≥ 0 and bounded on compact sets uniformly in ℓ, so that p^{−1}g_ℓ(pθ)−g_ℓ(θ) ≤ C_θ(p−1).
**Proposition 11 (J ≤ J_G): VALID.** The claim for general s_1 is the proof of Proposition 10 word for word (s_1 is bounded above and below); the Lagrange condition and the two asymptotics recomputed (λ = 2√2 δ, J_G ~ 2√π δ²). Values of J_G are in `bounds.out`; for comparison I evaluated the lower bound that Lemma 8 gives (optimised): 13.8 ≤ J(4) ≤ 72.1, 229 ≤ J(8) ≤ 421, 940 ≤ J(12) ≤ 1289, with (2/3)δ³ = 42.7, 341, 1152.
Section 5 of that file still had a placeholder for its table; I did not check numerical values there.

## 6. Supplement by the auditor (second reader needed): all scales between √r and r²

**S1. Let t = t_r > 0 with t/√r → ∞ and t/r² → 0. Then, as r → ∞,**
 **log P{n(r)−r² > t} = −(1+o(1)) r J(t/r), log P{n(r)−r² < −t} = −(1+o(1)) r J(t/r).**
*So for t/r → 0 both are −(1+o(1))t²/(2c_1r), and for t/r → ∞ both are −(2/3+o(1))t³/r².* This closes the two windows that the sheet lists as open, r(log r)^{−15} ≲ t ≲ r(log r)^{1/2}, and unites the regimes ½ < α < 1, α = 1, 1 < α < 2.

*Proof.* It is enough to find, for every sequence r_j → ∞, a subsequence along which the claim holds; so let t/r → δ_0 ∈ [0,∞]. If 0 < δ_0 < ∞, use Theorem 2, monotonicity in t and continuity of J.

**(i) δ_0 = 0.** Let θ_r = t/r → 0, y ∈ ℝ. In (6.4) centre the variables: Φ° = Φ_{r,1}−EΦ_{r,1}, 𝓔° = 𝓔_r−E𝓔_r; since E n(r) = r², n(r)−r² = Σ_kΦ°_{r,k}+𝓔°. For the centred leaks E°_ν, (6.1) and e^x ≤ 1+x+½x²e^{|x|} give log E e^{λE°_ν} ≤ Cλ²(1+|λ|)^9 for all real λ, and the proof of Lemma 5(b) gives log E e^{λ𝓔°} ≤ Cλ²(1+|λ|)^9N (now without symmetry). By the uniform tails in Lemma 6, log E e^{λΦ°} = ½λ²Var Φ_{r,1}+O_ℓ(|λ|³) for |λ| ≤ 1, uniformly in r. Hölder's inequality as in (7.1), with λ = yθ_r, N/r → 2π/ℓ and Lemma 6(b), gives for Λ^±(y) = limsup/liminf of (r/t²)log E exp(y(t/r)(n(r)−r²))
 Λ^+(y) ≤ ½py²·2πV_ℓ+Cqy²/ℓ, Λ^−(y) ≥ p^{−1}·½y²·2πV_ℓ−Cpqy²/ℓ.
Let ℓ → ∞ (2πV_ℓ → 2πv = c_1), then p → 1: Λ^± = ½c_1y². As t²/r → ∞, the Gärtner–Ellis theorem with speed t²/r gives both tails with the rate 1/(2c_1). And rJ(t/r) = (1+o(1))t²/(2c_1r).

**(ii) δ_0 = ∞, t ≥ r log r.** This is contained in the theorem of `jlm-constants-2` (log P{±(n(r)−r²) > t} = −r⁴Z_{1±t/r²}+O(t log r), Z_{1+ε} ~ (2/3)|ε|³).

**(iii) δ := t/r → ∞, δ ≤ log r.** *Upper bounds.* Let μ = r²±δr, ρ = √μ. As in Proposition 9 (for the lower sign n(τ) ≤ μ on [ρ,r] and A_r−A_ρ ≤ μ log(r/ρ)−½(r²−μ) = −½r²ψ(μ/r²)), the event is contained in {A_ρ ≥ 2log δ}∪{A_r ≤ −s}, s = ½r²ψ(μ/r²)−2log δ = (¼+o(1))δ². The first event has probability ≤ exp(2ρ−ρδ⁴), negligible. In Lemma 8 take W = {k : r²ψ(k/r²) ≤ 2s}. As s ≤ (log r)², on W r²ψ(k/r²) = ½y²+O(|y|³/r), y = (k−r²)/r, M = (4√s+o(1))r, and ½log(2πk)−log M ≤ 0 for large r. So log P{A_r ≤ −s} ≤ −(16/3)s^{3/2}r(1+o(1))+O(√s r log s) = −(2/3+o(1))δ³r.
*Lower bound, upper sign.* Proposition 10 with a = δ+C′/δ, A = 4log a, η = 1/a, all depending on r. Entropy: H(Q|P) ≤ (2/3)(a²+2A)^{3/2}r(1+o(1)) = (2/3+o(1))δ³r. Mean: with weights ω(y)e^{−2ηy} (relative error O((log r)³/r)), I_+ = ∫_a^∞ ≥ ca^{−1}e^{−a²/2}, and the part y < a contributes at most Ca^{−3}e^{−a²/2} to the mass and Ca^{−2}e^{−a²/2} to the first absolute moment (e^{−2ηy} is bounded on [−2a,∞)); so N_Q(r−η) ≥ r²+ar−Cr/a. Concentration: for τ ∈ {r−η,r} the total mass of the weights is ≥ cra^{−1}e^{−a²/2} and their maximum ≤ Ce^{−a²/2}, so Var_QA_τ ≤ max_kμ_k(τ) ≤ Ca/r. By Jensen's formula n(r) ≥ (A^F_r−A^F_{r−η})/log(r/(r−η)) ≥ N_Q(r−η)−Ka^{3/2}√r with Q-probability → 1 if K = log r; and Ka^{3/2}√r = o(r/a). So Q{n(r)−r² > δr} → 1 if C′ is large, and the entropy inequality gives log P ≥ −(2/3+o(1))δ³r.
*Lower bound, lower sign.* The mirror image: m = ⌊r²−ar⌋, σ_k² = min{1,e^{−A}λ_m/λ_k} for k > m, σ_k = 1 for k ≤ m, and n(r) ≤ (A^F_{r+η}−A^F_r)/log((r+η)/r). For |y| ≤ K log r the weights are the mirror images of the former ones up to factors 1+o(1); for larger k they are negligible because r²ψ(k/r²) ≥ c min(y²,|y|r). ∎

*Remark.* (i) also reproves the theorem for ½ < α < 1 of the first pass, without its factor (log r)^{15}.
