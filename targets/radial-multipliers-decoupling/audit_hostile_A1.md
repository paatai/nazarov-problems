Curated by Paata Ivanisvili

# Hostile audit A1 of `constructor_A.md` (radial multipliers in the decoupling range; Theorems U, G, D, S, consequences W)

**Audited file:** `constructor_A.md`, md5 `24810d8d821585bda67767f7e20e61fe` (723 lines), read completely three times. Started 23:32 PT, Monday, December 21, 2026; finished 00:25 PT, Tuesday, December 22, 2026.

**Independence.** The verdicts below were fixed after two complete readings. After the second reading (23:54 PT) I saw the file `audit_hostile_A.md`, which the author of `constructor_B.md` had written in the meantime under the name intended for this report; it agrees with my verdicts. This report was written without opening `blind_statements_*`, `blind_reconstruction_A.md` or `audit_hostile_B.md`. I had checked the two related manuscripts of X. Lai before (the one on the plane line by line, the one on an annulus for the comparison in Section 4).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem U.** d ≥ 3, 1 < p < 2(d+1)/(d+3): annulus inequality; characterization of all bounded radial multipliers | **VALID** |
| **Theorem G.** d ≥ 2: the annulus inequality at one exponent p₂ < 2d/(d+1) implies the characterization for all 1 < p < p₂ | **VALID** |
| **Theorem D.** discrete inequality; d ≥ 4 arbitrary coefficients, d = 3 product majorants | **VALID** |
| **Theorem S.** d ≥ 4, 1 ≤ p < 2(d+1)/(d+3): inequality for arbitrary h(y,r), hence Sph(p,d) | **VALID** (one sentence on convergence to be added, F2) |
| **W.** N159(b) and N219 for d ≥ 4 in the corresponding ranges | **VALID**, given [HNS2, Cor. 1.3] and [HNS, §10] |

No gap was found. The fixes in Section 5 concern one quotation, one sentence on convergence, credits, and the texts for the sheets.

**Novelty:** new as far as I can tell, as results that depend on refereed work only (details and credits in Section 4).

## 2. What was checked

**Decoupling (Section 1).** At n = d+1, exponent 2n/(n−2) = 2(d+1)/(d−1) = q, the power of δ in [BD, Theorem 1.2] is −ε. Case 1 of Lemma 1.1: the restriction of f^{(i)} to a cell is exactly a sum of at most C of the functions f_θ; correct. Case 2: with V = D₀ω′ and x = V/(1+ω₁) the linear map sends t(ω,1) to tϱ(ω̃,1), ϱ = (1+ω₁)(1+|x|²)/2, ω̃ the inverse stereographic image of x; errors O(D^{−2}) become O((D₀/D)²); the factor |det|^{1−1/q} is the same on both sides.

**Packets (Section 2).** The isometry (2.3) is exact because −2s+(d−1) = 0. Lemma 2.3: only the internal tangency ||Δy|−|Δr|| occurs, because F_P is one half-wave. Lemma 2.4: recomputed; main term c₊σ^{−s}G₀(ν,σ−r₀), remainder of size L^{s−1}Z^C.

**Lemma 3.2 (the place where decoupling enters).** I attacked four points.
1. *Frequencies of g.* The masks move the r-frequency by at most kc₁, and the integral against φ keeps only frequencies in supp χ. So g may be replaced by a function with frequencies in [c₀/2, 2C₀].
2. *The supports (3.5).* For the product with the masks of index l ≥ i one has ⟨Ξ,θ_i⟩ = T+O(D_i^{−2}); the critical term is ⟨ζ_z^l,θ_i⟩/D_l = ⟨ζ_z^l,θ_i−θ_l⟩/D_l = O(1/(D_iD_l)), and l ≥ i is needed here. The masks with l < i would destroy this; they have been removed before (|b| ≤ 1) when the scale D_i is decoupled. The order of the operations in the text is the correct one.
3. *Losses.* The constants multiply to C_ε D₁^ε(D₂/D₁)^ε…(Z^{1/2}/D_j)^ε ≤ C_εZ^ε. The number j ≤ k of steps is fixed.
4. *Powers.* Lemma 3.1 gives Z^{−α_*/2}, Hölder over ≤ CZ^{(d−1)/2} pairs (θ⃗,τ) gives Z^{+α_*/2}. They cancel only at the critical exponent; this is where the range of p is fixed.

**Choice of scales (Proposition 4.1).** Order Z_{i−1} ≪ D_i ≪ X_i ≪ T_i = X_i² ≪ Z_i = X_i⁴, all powers of U with exponents bounded in terms of d, k, B. Checked: Z_{i−1}/D_i ≤ U^{−A₀} ≤ m_{i−1}, so derivatives of the profiles in the rescaled direction variable are harmless; a pair (𝔠,n) which is not dense has mass ≤ AH in *every* ball of radius H ∈ [H₀,T] that contains its point; all distances inside one cube Q ∈ 𝒟_X are ≤ T/2, so the row sum is A(H₀+ΣH^{1−s}) ≤ CAU^ε also for s = 1; Am = E; CD²T ≤ Z_i, so each exceptional ball meets O(1) cubes of 𝒟_{Z_i}; (m/A)^{1/q} = (m²/E)^{1/q} = m_i. The comparison (4.7) of the masks at P and at the base point of the small cube is used only in L¹, where the error U^{−A₀} suffices. The arbitrary η is spent once in each of the k steps. No constant depends on the number of parameters.

**Level-dependent choice of U and absorption of the loss (Section 8).** Order of the choices: δ → ε, k → B → L₀ = U^{C₉} → ε′; no circle. With U ~ λ^{p_*}, E = λ^{2−p_*} one has λ^{−1}E^{−κ} = λ^{−2}E = λ^{−p_*}. All losses are U^{O(ε)} ~ λ^{O(ε)}. They are absorbed because p < p_*(1−δ): the sum over the levels needs p < p₁ = p_*(1−δ), and the sum over the densities needs 1/p_* < (1−δ)/p. The requirement U ≥ 2u holds since λ ≥ (2u)^{1/p_*}; below this level (8.2) is used. The scales L < L₀ = U^{C₉} are only O(log U) many, so Lemma 3.3 with its L^{ε′} suffices there; for L ≥ L₀ nothing is lost, because the distant parameters are summed with a gain and the near ones are treated in cubes of side X_i, Z_k that do not depend on L. This is the point where a naive use of decoupling would lose L^ε.

**Distant parameters, d ≥ 4 (Section 6).** Row sums CuX^{1−s} and CuL^{2s}t^{1−s}; summable because s ≥ 3/2. The product structure is not used, so arbitrary coefficients are allowed.

**Counting for d = 3 (Section 7).** Lemma 7.1: rectangles in the density set; many groups force a very large value of Γ in the box. Lemma 7.2: b₂ ≥ l²/(48D) in both cases, volume D^{7/2}l^{−3}. Lemma 7.4: 7/6−19/20 = 13/60, 13/60+2/3 = 53/60 < 57/60, geometric mean of D^{19/20}n_* and D/n_* is D^{39/40}. Lemma 7.5: the induction hypothesis is applied only to the scales v > t, to subsets of 𝒜₂, with M_>(v)+M_v ≤ M_>(t); A₄ enters under a square root, C₇(1+A₄)^{1/2} ≤ A₄, with C₇ independent of the number of groups and of A₄. Numerical conditions with α = 10^{−4}: β₀−α/2 = −7α/16 < −c_*; 8α−1/80 < −2α; −1/40+6/1000 < −1/100; B_*c_* = 1/4; 10(9α−B_*β₀) < −2α. Identities (7.8)–(7.10) recomputed.

**Spherical measures (Section 9).** The Fourier coefficients c_n^±(r) depend on r only, so for d = 3 the majorant stays a product. Scaling exponent −ld/p′.

**Theorem G (Section 10).** The hypothesis is used as a black box at one exponent and for band limited radial kernels: in (10.2) the kernel H is cut into frequency annuli, and Σγ_l2^{−ld/p₂′} converges because ψ̂ vanishes to order 10d at 0. (10.3): ‖ψ∗σ_r∗g‖₁ ≤ (r^{d−1}2^μ)^{1/2}r^{(d−1)/2}2^{μd/2}‖g‖_∞ = r^{d−1}2^{−μ(d−1)/2}|W|‖g‖_∞. Lemma 10.1: H_z stays radial with the same support, all norms are 1 on both lines. (10.5)–(10.8), the change of the order of summation in the long range part, and the passage to arbitrary η (which uses that m is radial) are correct. Nothing is claimed at p₂ itself.

**Theorem S and W (Sections 9, 12).** [HNS2, Cor. 1.3] is stated for all d ≥ 2 under Sph(p₁,d); the function ψ there vanishes to order 200d at 0, so Theorem S applies. In [HNS, §10] the exponent is restricted only by Proposition 10.3, whose proof uses Lemma 6.2 there and scaling; Lemma 12.1 is this lemma in the larger range. I recomputed the scaling (2^{−kd/p−kd+2kd/p} = 2^{−kd/p′}); duality, Lemma 10.2 and the atomic decomposition there hold for all d ≥ 2 and all 1 < p < 2.

**Is the statement trivial or too strong?** Necessary condition p < 2d/(d+1): not violated. With the weight r^{d−1+ε} the inequality of Theorem S is a known consequence of decoupling ([GOPSS, Problem 10]); at p = p_* no claim is made. For arbitrary parameter sets and d = 3 the author's example on a light ray is correct: the method of absolute values fails there, which is why Theorem S is restricted to d ≥ 4.

## 3. Numerical tests (own scripts; no step of the proof depends on them)

* All exponent identities, exactly, for d = 3,…,12.
* Lorentz map of Lemma 1.1, 5400 random configurations, d = 3,4,5: normalized angle ≤ 1.97, normalized deviation from the cone ≤ 1.97, distortion of distances in [0.50, 1.00].
* (3.1), Jacobian D^{−(d+1)}: relative error ≤ 4·10^{−14}. (7.9): error ≤ 4·10^{−12}. Constants c_± of Lemma 2.1 for a non-constant b, d = 3: λ²|error| = 0.177 for λ = 5, 20, 80, 320.
* Lemma 7.2: the largest value of |Ω|l³D^{−7/2} over 3000 near-critical triples is 4796, 960, 638, 212 for D = 10³, 10⁴, 10⁵, 10⁶; no growth.
* (7.8): the quotient of both sides does not grow with |Δ|/w up to 1000. Lemma 4.2, d = 3, 4: (1+R)^s|I| stays bounded.
* Norm of (a_P) ↦ Σa_Pφ(t−π_v(P)) from ℓ^p to L^p in the flat model, d = 3, all P in a cube of side Z (nonlinear power iteration; these are lower bounds): at p = 4/3 it is 2.62, 2.75, 2.80 for Z = 4, 8, 16; at p = 1.7, beyond the critical exponent 3/2, it is 2.11, 2.43, 2.68. This agrees with Lemma 3.2.

## 4. Credit and novelty

* **X. Lai**, *Radial Fourier multipliers on a fixed annulus* (Hexagon 2612.04130v2, 37 pp.; compiled from the source): Theorem A (d ≥ 3, 1 < p < 2d/(d+1), fixed annulus), derived from a critical local smoothing estimate and a reverse square function estimate. The numbers quoted in Section 13 of the target are correct (Theorem 3.1, Lemma 4.2, Proposition 5.1, (5.12), Sections 6–9). The preprint does not mention decoupling, a range that depends on refereed work only, arbitrary coefficients for d ≥ 4, or general bounded radial m; it has a further result (Theorem 10.1, a sufficient condition in terms of L^{p_c} norms on shells). The scheme of the proof of Theorem D is his, and the target says so.
* **Heo–Nazarov–Seeger**: density, the atomic argument, the transfer to cone multipliers and to local smoothing. **Cladek**: product structure and multiple intersections of annuli; p < 13/12 (d = 3, restricted strong type) and p < 36/29 (d = 4), compactly supported m. **J. Kim** (arXiv:1511.00019, 1501.07669): quasiradial multipliers and maximal operators for d ≥ 4 and p < 2(d−1)/(d+1) only; (arXiv:1602.05978) sufficient Besov conditions for p < 2(d+1)/(d+3). None of them contains the claims.
* **To be added: Lee–Rogers–Seeger** (arXiv:1207.6582), Theorem 1.4: a sufficient condition in terms of B²_{α,q} norms for 1 < p < 2(d+1)/(d+3), d ≥ 2. They write that it "remains an interesting open problem to extend the range of (13) [the characterization], in particular to prove such a result for some p > 1 in dimensions two and three". For d ≥ 3 this is what Theorem U does.
* **To be added: Seeger's Problem 10** in [GOPSS]: the inequality of Theorem S with the weight r^{d−1+ε} follows from decoupling for p ≤ 2(d+1)/(d+3). New is the removal of the loss in the open range.
* *Endpoint local smoothing.* Expert texts still give the range of [HNS]: Roos–Seeger (May 2026); Beltran–Garrigós–Seeger, *Endpoint space-time regularity for radial solutions to the wave equation* (note, version of December 20, 2026), who prove the endpoint for radial functions and quote for general functions only p > 2+4/(d−3), d ≥ 4.
* Searched: citation lists of [HNS], [HNS2] and Cladek's paper in two indices, arXiv, Hexagon, web, December 21–22, 2026. No earlier statement of Theorems U, G, S or of W was found.

## 5. Fixes

* **F1.** Section 1.2: in arXiv:1403.5335 the truncated cone is 1 ≤ |ξ| ≤ 2, not 1 ≤ |ξ|² ≤ 2. Harmless, since the functions in Case 1 live over 1.1 ≤ |ξ| ≤ 1.32.
* **F2.** Theorem S: add that the double integral converges absolutely at every point. Indeed |ψ∗σ_r(x)| ≤ C_N(1+||x|−r|)^{−N}, and by Hölder one needs ∫₁^∞ r^{(d−1)(2−p′)}dr < ∞, which holds since p′ > 2d/(d−1) > 2+1/(d−1). The reduction to bounded h with compact support is then by dominated convergence and Fatou's lemma.
* **F3.** Section 13: add Lee–Rogers–Seeger, Seeger's Problem 10 and Kim's papers as in Section 4 above.
* **F4.** Section 15: the proposed texts use bibliography keys and statements about "what remains" that do not match the present sheets.
* Optional: Lemma 2.4 for bounded L is trivial (each term has bounded L¹ norm); one could say so.

## 6. Match with the four problems (results of this file only; refereed inputs only)

* **N157** asks for the characterization for all d ≥ 2, 1 < p < 2d/(d+1). *Answered here:* d ≥ 3 and 1 < p < 2(d+1)/(d+3), both forms of the question; and in every dimension the first form is reduced to the second one. *Not answered here:* d ≥ 3 and 2(d+1)/(d+3) ≤ p < 2d/(d+1).
* **N160** asks for the range of Sph(p,d). *Here:* d ≥ 4 and 1 ≤ p < 2(d+1)/(d+3) (before: 2(d−1)/(d+1)). *Not here:* d = 3, any p > 1; d ≥ 4 and 2(d+1)/(d+3) ≤ p < 2d/(d+1).
* **N159.** *Here:* (b) for d ≥ 4 and 1 < p < 2(d+1)/(d+3); by interpolation with L² this contains (a) in the same range, which was known in substance. *Not here:* (b) for d = 3; (a), (b) for d ≥ 3 resp. d ≥ 4 beyond this range.
* **N219.** *Here:* d ≥ 4 and p > 2(d+1)/(d−1) (before: 2(d−1)/(d−3)). *Not here:* d = 3; d ≥ 4 and 2d/(d−1) < p ≤ 2(d+1)/(d−1).

Results that use the local smoothing theorem of N158 or a square function estimate for the cone are not part of the audited file; the recorder has to take them from the other files of the folder and to say on what they rest.

## 7. Accepted wording (in substance)

*N157.* "Let d ≥ 3 and 1 < p < 2(d+1)/(d+3). For every annulus {a ≤ |ξ| ≤ b} there is C such that ‖K∗f‖_p ≤ C‖K‖_p‖f‖_p for all f ∈ L^p(ℝ^d) and all radial K ∈ L^p(ℝ^d) with K̂ supported in the annulus. For every Schwartz function η ≢ 0 and every bounded measurable radial m, ‖T_m‖_{L^p→L^p} ≍ sup_{t>0} t^{d/p}‖T_m[η(t·)]‖_p. In every dimension d ≥ 2 the first statement for one annulus and one exponent p₂ < 2d/(d+1) implies the second one for all 1 < p < p₂. The only deep input is the ℓ² decoupling theorem for the cone (Bourgain–Demeter). The scheme of the proof of the first statement is due to X. Lai."

*N160.* "For d ≥ 4, 1 ≤ p < 2(d+1)/(d+3) and every radial Schwartz function ψ with ∂^γψ̂(0) = 0 for |γ| < d, the inequality of Hypothesis Sph(p,d) holds for all h."

*N159.* "For d ≥ 4, 1 < p < 2(d+1)/(d+3) and λ = d(1/p−1/2)−1/2, T_λ is of weak type (p,p)."

*N219.* "For d ≥ 4 and 2(d+1)/(d−1) < p < ∞ the endpoint estimate holds."
