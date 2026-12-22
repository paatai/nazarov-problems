Curated by Paata Ivanisvili

# Hostile audit A — target `jlm-critical-scale` (problem N076, α = 1)

Auditor A, 22 December 2026 (Pacific time), 01:22–02:28. Audited: `constructor_A.md`, md5 b0cc41b67fbfa517b70432cca1d2078a, and the addition `constructor_A2.md`, md5 1290dc60a2895d7004262f338092ea3d (Section 5). No `blind_*` file opened. Programs: `code_audit_A/`; they are evidence, not proof.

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

**3.5. Lemma 3 (the main step).** The three scenarios for |D| ≥ m: (i) a large increment on the first i_0 ≈ m^{0.45} units, allowed in Lemma 2 because i_0² ≪ m; (iii) at least k ≈ m^{0.2} unit arcs at distance ≥ i_0 on which |F̂_{Σ′}| < e^{−bi²/4}; (iv) fewer such arcs, one of them with an increment ≥ m^{0.8}/8. In (iii) the points belong to nets N_i of size 2δ_i^{−5/4}, their joint density is ≤ C_1^{k′} because they lie in one residue class modulo s_1 and Lemma 1(b) applies, and the sum over all sets of k′ indices is bounded by (Σ_{i≥i_0}Cδ_i^{3/4})^{k′} ≤ e^{−cm^{0.9}k′}. The exponent 0.9+0.2 = 1.1 results. The gradient event {L_i > δ_i^{−1/4}} has to be excluded for *all* i ≥ i_0; it is, in (ii). No dependence on |γ′| or r enters anywhere. I went through the estimates again for long arcs, for sectors of opening near 2π and near 8/r, and for arcs that end at the cut of the plane: no failure; in a simulation the law of D is the same for lengths 8, 16 and 32 (Section 7).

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

## 5. The addition `constructor_A2.md` (md5 1290dc60a2895d7004262f338092ea3d, read completely)

**Theorem 4 (I(x) = min{h(Q) : e(Q) = x}, h the specific relative entropy with respect to white noise, e the mean flux): VALID.** Checked: the shifted basis e^{−ij Im y}φ_n(y−j) makes the magnetic translation a shift of the sequence (X_j), the remaining phase e^{ij Im z} is 1 on ℝ; superadditivity of relative entropy with respect to a product law; Lemma A (entropy inequality with λ → ∞, needs all exponential moments of the leak); H(R|P_T) ≤ Tg_T(2θ)−2Tg_T(θ); h(Q̄) ≤ T^{−1}H(R|P_T) by convexity and M/T+2 blocks; the computation of e(Q̄), where the leak and two arcs of length ≤ T are compared for every shift s; compactness of {h ≤ c}, continuity of e on it (equi-integrable densities), attainment; affinity of h and e, lower semicontinuity of Ĩ, second Legendre transform.
**Theorem 5 (|p_1(θ)−T^{−1}log E e^{θΦ_T}| ≤ C(1+|θ|)^{11}T^{−1/11}): VALID.** So p_1, and with it I and J, is a computable function: all constants are effective. A shorter proof of the same rate for g_ℓ, without Theorem 4: take q = ℓ^{1/11} in (7.1), use that g_ℓ is convex, even, ≥ 0 and bounded on compact sets uniformly in ℓ, so that p^{−1}g_ℓ(pθ)−g_ℓ(θ) ≤ C_θ(p−1).
**Proposition 11 (J ≤ J_G): VALID.** The claim for general s_1 is the proof of Proposition 10 word for word (s_1 is bounded above and below); the Lagrange condition and the two asymptotics recomputed (λ = 2√2 δ, J_G ~ 2√π δ²). Values of J_G are in `bounds.out`; for comparison I evaluated the lower bound that Lemma 8 gives (optimised): 13.8 ≤ J(4) ≤ 72.1, 229 ≤ J(8) ≤ 421, 940 ≤ J(12) ≤ 1289, with (2/3)δ³ = 42.7, 341, 1152.
The table in Section 5 of that file (θ ≤ 6) agrees with my own simulation (Section 7). The bound Θ(x) for the maximum point in the remark on computability is correct: a subgradient of an even convex function I ≥ 0 at x is at most I(|x|+1).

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

## 7. Independent computations (evidence only)

- `ring.c`, `run_ring.sh`: the tilted laws dQ_θ ∝ e^{θw}dP for the winding number w, sampled with local white noise (for the circle: w = n(r)−r² exactly; for the line: the stationary process with covariance e^{−(x−y)²/2} on a ring of length 2πr). By Theorem 2, E_θw/(2πr) must tend to p_1′(θ) on the circle for both signs of θ, with the value of the line.

  | θ | line, L = 2πr: r = 5, 10, 20 | circle r = 5: +θ / −θ | circle r = 10 | circle r = 20 |
  |---|---|---|---|---|
  | 2 | 0.1121, 0.1122, 0.1126 | 0.1165 / 0.1096 | 0.1137 / 0.1115 | 0.1128 / 0.1114 |
  | 4 | 0.2024, 0.2018, 0.2022 | 0.2142 / 0.1925 | 0.2080 / 0.1983 | 0.2056 / 0.1992 |
  | 6 | –, 0.2670, – | – | 0.2764 / 0.2578 | – |

  (E_θw/(2πr) up to the sign; statistical errors 0.0003 to 0.0014.) The asymmetry between ±θ on the circle halves when r is doubled, and the mean of the two signs agrees with the line. This supports the passage from the circle to the line and the symmetry of J, and shows no finite-size effect beyond the statistical error. The values agree with the table in Section 5 of the addition (δ = 2πp_1′: 0.705 against 0.695 ± 0.006 at θ = 2, 1.270 against 1.27 ± 0.015 at θ = 4, 1.68 against 1.70 ± 0.03 at θ = 6). For θ ≥ 8 chains of this kind freeze (the winding number of a ring is an integer); I do not use them.
- `leak.py`: the leak D of Lemma 3 for a strip of width L in the plane, with the explicit covariance.
  Var D = 0.160, 0.158, 0.159 for L = 8, 16, 32; P(|D| > 1) = 0.032 each time. Under the tilt e^{λD} the mean of D is 0.39, 1.12, 1.67, 2.04, 2.26, 2.40, 2.52 for λ = 2, 4, 6, 9, 13, 18, 25 (L = 8), the same for L = 16 within 0.03. So the law of the leak does not depend on the length, and log E e^{λD} grows more slowly than λ²: the tail is much lighter than the exp(−cm^{1.1}) that is proved and needed.
- `bounds.py`: numerical values of the explicit bounds of Section 9 and of J_G (see Section 5): lower bound ≤ (2/3)δ³ ≤ J_G for δ ≥ 3, and (J_G−(2/3)δ³)/(δ log δ) bounded.
- Constants of the proof recomputed: 3π/log(4/3)+1 = 33.8; s_0 = 3 is admissible in Lemma 1(b); smallest eigenvalue of the covariance matrix at spacing 3 is 0.4998 against the bound 1/(8e) = 0.046; (x−2)_+² ≥ x²/2−4; c_1/2π = 0.0586436 = ζ(3/2)/(8π^{3/2}).

## 8. Does this answer the question for α = 1? Status word

The question: "to show that for α ≤ 2 and for δ > 0 there exists the limit … and to find its value."
*Existence* at α = 1: yes, completely, for every δ > 0 and for both tails.
*Value* at α = 1: −J(δ), where J is the Legendre transform of 2πp_1 and p_1 is the pressure (the limit of T^{−1}log E e^{θ·turns}) of an explicit one-dimensional stationary Gaussian process. It is not a closed formula.

**My opinion: "solved" is the right word, if the form of the value is stated in the same sentence.** Reasons.
1. The source itself says what kind of answer belongs to α = 1: "The point α = 1 corresponds to the classical large deviations principle" (Section 1.4.3). A classical principle for dependent variables has a rate function given as the Legendre transform of a limiting pressure. This is proved, for the full principle and not only for the tails.
2. The value is reduced to a simpler and universal object: a one-dimensional process without the radius r, the same for excess and deficiency; both ends of J are explicit and agree with the neighbouring regimes. If the addition (Theorems 4, 5) is verified too, J also has an exact variational formula and can be computed with a guaranteed error.
3. At α = 1 the answer depends on the microscopic structure of the process, not only on electrostatics. The one-component plasma has no known expression there either (Ghosh–Nishry 2018, Section 5). In the solvable case, the Ginibre process, the rate function is also given as a Legendre transform, only of an explicit integral (Fenzl–Lambert, Propositions 1.2 and 2.4).
4. Precedent in this collection: N197 is counted as solved by a variational formula, with the remark that no closed form and no numerical value is known.

*The case for "partial":* in statistical mechanics the existence of a thermodynamic limit is not called finding its value; p_1 is defined by a limit, and the theorem does not give a single number J(δ). Who reads "find its value" as "find a formula" must write partial. Then the open part is only: a closed formula for p_1 at α = 1. In either case the head of the sheet must contain the sentence "no closed formula for J is known".

## 9. Novelty and literature (own search, 22 December 2026)

*Searched:* arXiv (18 queries: large deviations of zeros of Gaussian analytic functions, disk counting statistics, full counting statistics, winding of Gaussian processes, increments of the argument, charge fluctuations, splittable fields, …), a citation index for the works citing Buckley–Sodin, Tsirelson 2008 and 2016, Buckley–Feldheim, Fenzl–Lambert (88 items; the works citing Nazarov–Sodin–Volberg and Ghosh–Nishry were checked for `jlm-constants-2` on 21 December), the DOI registry up to 22 December 2026 (18 items for "Gaussian entire function", abstracts of three deposits of December 2026 read), web.

*What is known at speed "perimeter".*
| Model | Result | Source |
|---|---|---|
| zeros of F, sharp disc | exponent only; asymptotic normality; moderate deviations for ½ < α < 1 (this project) | Nazarov–Sodin–Volberg 2008; Nazarov–Sodin 2010, 2011 |
| zeros of F, increments of the argument along curves | variance (signed length), asymptotic normality | Buckley–Sodin 2017; Sodin–Wennman–Yakir 2023 |
| zeros of F, smooth test functions | moderate deviations up to a logarithmic gap; the leak has a small exponential moment | Tsirelson 2008, 2016–2019 |
| Ginibre, disc | full principle at speed r with explicit pressure | Jancovici–Lebowitz–Manificat 1993, (2.9a,b); Lacroix-A-Chez-Toine et al. 2019; Fenzl–Lambert 2022; rotation-invariant determinantal processes: Charlier 2022 and others |
| zeros of the Hardy–Szegő function (determinantal), long windows of length L | principle at speed L with explicit pressure | Ai, Fang, Hou, arXiv:2608.17509 (August 2026, preprint) |
| one-component plasma, β ≠ 2 | nothing | – |
| winding of stationary Gaussian processes | variance, central limit theorem; the characteristic function in closed form for integer arguments only | Le Doussal–Etzioni–Horovitz 2009; Buckley–Feldheim 2018; Azaïs–Dalmao–León |
| real zeros of stationary Gaussian processes | exponential concentration, no principle | Basu–Dembo–Feldheim–Zeitouni 2020 |
Results at speed "area squared" (Zeitouni–Zelditch; Butez; Ghosh–Nishry; Dinh–Ghosh–Wu) concern α = 2 and do not touch this scale.

*Closed formula for the pressure:* none found. For the winding angle φ_t of a smooth Gaussian process Le Doussal, Etzioni and Horovitz write that the averages ⟨e^{in(φ_t−φ_{t′})}⟩ with non-integer n "are not simple functions, but rather unknown and more complicated functionals" of the covariance; they study them numerically. The zeros of F are not determinantal, so the product formula behind the Ginibre and Hardy–Szegő cases is not available.

*Predicted before:* the formula of Theorem 2 with both asymptotics is stated as a heuristic in the project's paper `jlm-constants` (Section "The case α = 1").

**Verdict: Theorems 1–3 (and S1) are new as far as I can tell; the splitting device and the iteration over scales are Tsirelson's.**

## 10. Accepted wording for the sheet

Head line: "… solved: the limit exists for every α ∈ [½,2] and every δ > 0. It is −δ²/(2c_1) for ½ < α < 1, −(2/3)δ³ for 1 < α < 2, −Z_{1+δ} for α = 2 (Ghosh–Nishry), and for α = 1 it is −J(δ), where J is the rate function of a large deviation principle for n(r)−r²: the Legendre transform of 2πp, p(θ) = lim T^{−1}log E e^{θν_T}, ν_T the number of turns around 0 on [0,T] of the stationary Gaussian process with covariance e^{−(x−y)²/2}. J(δ) ~ δ²/(2c_1) as δ → 0 and J(δ) = (2/3)δ³+O(δ log δ) as δ → ∞; no closed formula for J is known."

Text (test-compiled in a copy of the sheet, 0 overfull, 0 undefined; the tags (2), (3) are those of the proof for 1 < α < 2). The paragraphs marked [A2] and [S1] only after the checks named there.

```latex
\subsection*{The critical scale $\alpha=1$ (third pass, December 2026)}
Let $X(x)=F(x)e^{-x^2/2}$ for $x\in\R$. This is a stationary complex Gaussian process with $\E X(x)\overline{X(y)}=e^{-(x-y)^2/2}$. Let $\nu_T$ be $\frac1{2\pi}$ times the
increment of $\arg X$ along $[0,T]$, that is, the number of turns of $X$ around $0$; almost surely $X$ has no zeros.
\begin{theorem*}
\textup{(a)} For every $\theta\in\R$ the limit $p(\theta)=\lim_{T\to\infty}T^{-1}\log\E e^{\theta\nu_T}$ exists and is finite. The function
$I(x)=\sup_\theta(\theta x-p(\theta))$ is finite, convex, even and continuous on $\R$, and strictly increasing on $[0,\infty)$.

\textup{(b)} As $r\to\infty$, $(n(r)-r^2)/r$ satisfies the large deviation principle with speed $r$ and rate function $J(x)=2\pi I(x/2\pi)$. In particular, for every $\delta>0$
\[
\lim_{r\to\infty}\frac{\log\P\{n(r)-r^2>\delta r\}}r=\lim_{r\to\infty}\frac{\log\P\{n(r)-r^2<-\delta r\}}r=L(1,\delta)=-J(\delta).
\]

\textup{(c)} $J(\delta)\sim\delta^2/(2c_1)$ as $\delta\to0$, and $J(\delta)=\frac23\delta^3+O(\delta\log\delta)$ as $\delta\to\infty$.
\end{theorem*}
\noindent So the value at $\alpha=1$ is the rate function of a classical large deviation principle. It is given by the Legendre transform of the limit $p$; a closed formula for $p$ or $J$ is not
known.

\smallskip\noindent\emph{Main steps of the proof.} (1) \emph{Splitting.} Let $W$ be a complex white noise on $\C$ and $K(z,w)=\exp(z\bar w-\frac12|z|^2-\frac12|w|^2)$. For a set $\Sigma\subset\C$ let
$F_\Sigma$ be the entire function with $F_\Sigma(z)e^{-|z|^2/2}=\pi^{-1/2}W(\mathbf 1_\Sigma K(z,\cdot))$. Then $F_\C$ is a Gaussian entire function, for disjoint sets the functions $F_\Sigma$ are
independent and add up, and $F_\Sigma(z)e^{-|z|^2/2}$ has variance at most $\exp(-\operatorname{dist}(z,\Sigma)^2)$ (this device is due to Tsirelson \cite{Tsi08}). By the argument principle
$n(r)$ is $\frac1{2\pi}$ times the increment of $\arg F$ along $\{|z|=r\}$. Cut the circle into $N$ equal arcs $\gamma_k$ of length about $\ell$ and let $\Sigma_k$ be the corresponding sectors. Then
\[
n(r)-r^2=\sum_{k=1}^N\Phi_k+\mathcal E,\qquad \Phi_k=\frac1{2\pi}\Bigl(\Delta_{\gamma_k}\arg F_{\Sigma_k}-\frac{2\pi r^2}N\Bigr),
\]
where the $\Phi_k$ are independent and identically distributed.

(2) \emph{Two estimates.} (i) For an arc $\gamma$ of length at most $R$ in the closure of its sector $\Sigma$, $\P\{|\Delta_\gamma\arg F_\Sigma|\ge m\}\le C\exp(-m^2/(C\log m))$ if $m\ge CR^2$; this
follows from Jensen's formula and Cauchy's inequalities. (ii) If $\Sigma'\subset\Sigma$ are sectors with arcs $\gamma'\subset\gamma$, then $D=\Delta_{\gamma'}\arg F_\Sigma-\Delta_{\gamma'}\arg F_{\Sigma'}$
satisfies $\P\{|D|\ge m\}\le C\exp(-m^{1.1}/C)$, where $C$ does not depend on the sectors and on $r$. Indeed $F_\Sigma/F_{\Sigma'}=1+F_{\Sigma\setminus\Sigma'}/F_{\Sigma'}$, and at distance $i$ from the
ends of $\gamma'$ the numerator, times $e^{-|z|^2/2}$, is of order $e^{-ci^2}$. So a unit arc at distance $i$ contributes more than $e^{-c'i^2}$ to $D$ only if $|F_{\Sigma'}|e^{-|z|^2/2}<e^{-c'i^2}$ at some
point of it, which has probability at most $e^{-c''i^2}$; and since the values of $F_{\Sigma'}$ at distant points have a bounded joint density, the probabilities for $k$ such arcs multiply. If $|D|\ge m$,
then the first $m^{0.45}$ units contribute at least $m/4$, or at least $m^{0.2}$ further arcs are exceptional, or one of fewer exceptional arcs contributes at least $m^{0.8}/8$.

(3) \emph{The error $\mathcal E$.} Halving the circle again and again one writes $\mathcal E$ as the sum of boundary terms as in (ii) over a binary tree; the terms of one level depend on disjoint pieces of
the noise, so they are independent. H\"older's inequality between the levels, with exponents that grow geometrically towards the root, gives $\log\E e^{\lambda|\mathcal E|}\le C(1+\lambda)^{11}N$
for all $\lambda\ge0$, with $C$ independent of $\ell$ and $r$. As $N\le2\pi r/\ell$, for every fixed $\lambda$ this is $o(r)$ when first $r\to\infty$ and then $\ell\to\infty$.

(4) \emph{Conclusion.} As $r\to\infty$ with $\ell$ fixed, $\Phi_k$ converges, together with all exponential moments, to the corresponding variable for a segment of length $\ell$ in a strip. H\"older's inequality now shows
that $r^{-1}\log\E e^{\theta(n(r)-r^2)}$ converges for every $\theta$, and the same decomposition of $[0,T]$ identifies the limit as $2\pi p(\theta)$. The large deviation principle follows from the
G\"artner--Ellis theorem for the sums of independent blocks, whose limits are real-analytic in $\theta$, and from the exponential bound for $\mathcal E$; differentiability of $p$ is not needed.
$I$ is finite by (5), and $p(\theta)=O(\theta^2)$ near $0$ gives $I(x)>0$ for $x\ne0$.

(5) \emph{Asymptotics.} For small $\theta$, $p(\theta)=(\frac{c_1}{4\pi}+o(1))\theta^2$, since $\operatorname{Var}n(r)\sim c_1r$. For large $\delta$ the upper bound for the probability is \textup{(2)} and \textup{(3)} above
with $s=\frac14\delta^2-3\log\delta$ and about $2\delta r$ sample points; no factor $\log r$ is lost. For the lower bound let $a=\delta+C/\delta$, $m=\lceil r^2+ar\rceil$, and let $\zeta_k$, $k<m$, have the variance
$\min\{1,a^{-4}\lambda_m/\lambda_k\}$ instead of $1$. Then $n(r)\ge r^2+\delta r$ with probability tending to $1$, by Jensen's formula and a bound for the variance of circular means, and the relative entropy of the new law
is at most $(\frac23\delta^3+O(\delta\log\delta))r$. \qed

\smallskip\noindent\emph{How explicit is $J$?} %[A2: only after both checks of the addition]
Theorem and proof give more. $I(x)$ is the minimum of the specific relative entropy with respect to white noise over all stationary noises for which the mean number of turns per unit length is $x$.
The function $p$ can be computed with a guaranteed error: $|p(\theta)-T^{-1}\log\E e^{\theta\nu_T}|\le C(1+|\theta|)^{11}T^{-1/11}$ with an effective constant $C$. And
$J(\delta)\le\min\int_\R(s-1-\log s)\,dk$, where the minimum is over positive functions $s$ with $\int_\R(k-\delta)s(k)e^{-k^2/2}dk=0$.

\subsection*{All scales} %[S1: only after a second reader]
\emph{Let $t=t_r$ with $t/\sqrt r\to\infty$ and $t/r^2\to0$. Then $\log\P\{\pm(n(r)-r^2)>t\}=-(1+o(1))\,r\,J(t/r)$ for both signs.} This contains the results for $\frac12<\alpha<1$, $\alpha=1$ and
$1<\alpha<2$, also for scales that are not powers of $r$.
```
New reference: `\bibitem{Tsi08} B. Tsirelson, Moderate deviations for random fields and random complex zeroes, preprint, 2008, arXiv:0801.1050`; also Buckley–Sodin 2017 and Buckley–Feldheim 2018 in the credits.

*Wording to avoid:* "explicit value at α = 1"; "for all scales" without S1; "the exact splitting is new".

## 11. Sentences that become outdated (not changed)

- `problems/N076-…/problem.tex`: head ("except α = 1", "Open: α = 1"), the item "α = 1" of Section 2 ("no explicit value … has been conjectured" stays true), the row α = 1 of the table, the paragraph "Still open".
- `paper/jlm-constants/main.tex` (version 1.1, md5 7131acadc779e19bd5352fe584b6601a), Section "The case α = 1": line 569 ("remains open") and, after the display, "Heuristically, if the increments along disjoint long arcs were independent, one would get … we do not know whether Φ exists". The heuristic formula there is exactly Theorem 2 (Φ(θ) = p_1(2πθ)), and both asymptotics are predicted; now it is a theorem. Line 584 ("for every α ∈ [½,2] except α = 1"). Line 117 (reference to that section) stays correct.
- `targets/jlm-constants-2/AUDIT.md`, sections "Status word" and "Open".

## 12. Files
`code_audit_A/`: `ring.c`, `run_ring.sh`, `ring.out`, `leak.py/.out`, `bounds.py/.out`.
