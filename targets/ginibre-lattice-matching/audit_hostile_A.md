Curated by Paata Ivanisvili

# Hostile audit A: invariant matching of √πℤ² with the infinite Ginibre process, tails C exp(−cR⁴) (N063, part (iii))

**Audited text:** `constructor_A.md`. First version read line by line: md5 03b0d74efa906ef50a9ab625aa81b336 (17:53 PT). All later changes were read as differences: 64929731021182ea9c3ae6ad8c0ab1d0 (17:57; the letter 𝔼 for expectations, a sentence on null events in 8.3, credits, numerics), 179a9e8140e5d920bfd0bc55643ac009 (18:00; typography of tables, one
sentence on the removed manuscript); the last one is the final version of the constructor. No mathematical statement changed between these versions; the verdict is for the last one. Audit of 21 December 2026, 17:41–18:10 PT; **final**. The files of the blind reconstruction were not opened.

## 1. Verdict

| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1 (a) bijection, (b) invariance of the law of (𝒢,ξ) under Λ, (c) P{\|ξ_λ\|>R} ≤ Ce^{−cR⁴}; ξ is a function of (𝒢,Θ,τ) | **VALID** | complete proof; no fix needed |
| Corollary 2 (transportation of m/π to 𝒢, stationary version) | **VALID** | |
| Proposition 3 (P{\|ξ_0\|>R} ≥ ce^{−4R⁴}) | **VALID** | |
| Theorem 4 (criterion: smooth statistics sub-Gaussian at all scales ℓ ≥ 1) | **VALID** | the list of used properties in 8.4 is complete |
| Lemmas 2.1, 2.2, 2.3, Proposition 2.4 | **VALID** | all constants recomputed |
| Lemma 3.1 (stationary field E, ∂̄E = πΣδ_a−1) | **VALID** | |
| Lemmas 4.1, 4.2, 4.3 | **VALID** | Jensen's inequality replaces a net; no logarithm is lost |
| Lemmas 5.1–5.4 (integer flow, invariance, one-scale estimate) | **VALID** | |
| Lemma 6.1, (6.1)–(6.6), (7.1)–(7.3), (8.1), (8.2) | **VALID** | no circularity in the choice of κ_0 |

**Does it answer the question?** Yes. N063 (iii) asks for "the same as (ii) with 𝒵 replaced by 𝒮, and by 𝒢": a translation-invariant perfect matching with P{|ξ(0)|>λ} ≤ Ce^{−cλ⁴}. Theorem 1 is this statement for 𝒢 (lattice √πℤ², intensity 1/π, kernel as on the sheet). For 𝒮 it is Theorem 1.1 of Elboim–Spinka–Yakir. With the recorded parts (i), (ii) all three parts of N063 are answered affirmatively.

**Novelty:** NEW AS FAR AS WE CAN TELL, with two reservations (Section 5): the statement was claimed before in the removed manuscript that is described on the sheet N063; and an announced, not yet available work of Pete and Timár (October 2026) may contain it.

## 2. Fixes

No mathematical fix is required. Two credits in Section 11 should be changed (they do not touch the proof):

**F1 (Section 11, item "The field E").** Osada's convergence is proved at the *points of the process* (in L²_loc of the one-point Campbell measure: (2.13), (2.14) and Lemma 7.2 of arXiv:1004.0301), not at a fixed x∈C. Replace "The convergence of Σ_{|x−a|<r}1/(x−a) for the Ginibre process and its use as logarithmic derivative are due to H. Osada" by
"For a point x of the Ginibre process (that is, under the reduced Palm measures) the convergence of Σ_{|x−a|<r}1/(x−a) and its use as logarithmic derivative are due to H. Osada".

**F2 (Section 11, missing item).** Add: "- *An announcement.* G. Pete, *Optimal factor matchings between point processes and Z^d*, abstract of a talk on joint work with Á. Timár (Probability Seminar, University of Washington, 26 October 2026): 'We provide an almost sharp discrepancy condition for such a process to have a factor perfect matching with Z^d with some given tail for the length', with i.i.d. perturbed lattices as a corollary. The abstract does not name 𝒢; no text was available, so we do not know whether the condition covers it."
In the last sentence of the item "A removed manuscript" replace "no other proof is available" by "no other proof is publicly available".

## 3. Line-by-line check

**Section 1.** (1.1): squares with centres in D(z,r) lie in D(z,r+√(π/2)) and cover D(z,r−√(π/2)). Covariance of K under translations: K(z+w,z'+w) = K(z,z')exp(zw̄−Re zw̄+wz̄'−Re wz̄'), which is the stated phase. (1.2): the expansion with ρ_n ≤ π^{−n} converges uniformly in N; K_N → K pointwise. (1.3): the Gram matrix of a radial weight is diagonal, |z|² has the law Gamma(k+1).

**Lemma 2.1.** Δ(b|z−z_0|²) = 4b, so q−b|z−z_0|² is superharmonic and ⟨q⟩_r ≤ q(z_0)+br²; ∫_0^∞e^{−br²}2πr dr = π/b. Correct for every b > 0; nothing is assumed about a lower bound of Δq. This is the point where one could fear a hidden condition for large t; there is none.

**Lemma 2.2.** (d/dt)log D_N(t) = ∫ψB_{N,t}dm, B_{N,t} ≤ b/π with b = 1+tN_ψ/4, ψ ≥ 0 and t ≥ 0. Integration: π^{−1}(t+N_ψt²/8)∫ψ. Passage to the infinite process by (1.2) with 1+φ = e^{tψ}, a convergence and not only a semicontinuity. (2.1) follows.

**Lemma 2.3.** Quantile functions: x' = 1/J, J' = −V'(x), J'' = −V''(x)/J ≤ −2/J, J_0'' = −2/J_0. At a negative minimum of J−J_0 the second derivative would be ≤ −2/J+2/J_0 < 0. The boundary values are 0 because 2k−1 ≥ 1. So T' = J_0/J ≤ 1. N(0,1/2) gives the factor s²Lip²/4. First group: 16ℓ²·c_1²t²/(4ℓ²) = 4c_1²t². Second group: Y_k ≠ 0 implies γ_k < 4ℓ² < k/4;
4e^{−3/4} = 1.89 > e^{1/2} = 1.65, so (2.3) holds; ½Σe^{−k/2} = 0.77 ≤ 1. Valid for all ℓ > 0 (for ℓ < 1/4 the first group is empty).

**Proposition 2.4.** ψ+χ ≥ 0 because χ = 1 on the supporting disc; N_{ψ+χ}∫(ψ+χ) ≤ (1+c_2)ℓ^{−2}·5πℓ². With 2t in place of t: ½·(5(1+c_2)/8)·4t²+½·C_1·4t² = (1.25(1+c_2)+2C_1)t² ≤ C_0t². The optimal t gives exp(−s²/(4C_0A²)). The bound for the variance follows from the expansion at t = 0.

**Lemma 3.1.** φ_k(w) = 2^{−k}(Φ_2−Φ_1)(2^{−k}w); ∂^αφ_k has scale 2^{k+2} and size C2^{−k(1+|α|)} also for the Laplacian condition. Σ_k𝔼 sup_D|D_k| < ∞. ∂̄Φ_R = πδ_0+θ_R, ∫θ_R = −π, so the mean of θ_R∗𝒢 is −1; its variance is O(R^{−4}), which is summable along R = 2^k. 𝓔 = E+x̄ has ∂̄𝓔 = πΣδ_a: simple poles, residue 1.
*Attack:* the sum Σ1/(x−a) converges only conditionally, so the centre of the cut-off matters. Here it is centred at x, therefore E_R[𝒢+ω](x+ω) = E_R[𝒢](x) holds exactly for every R; with the cut-off at 0 one would get E+x̄. The equation for ∂̄E is consistent with the first choice only. No conflict.

**Lemma 4.1.** (Φ_ε∗ρ_ε)(w) = ε^{−1}(Φ_1∗ρ)(w/ε). Hölder's inequality with p_i = S/A_i gives C_0S²t², S ≤ C/ε. The Gaussian linearization with α = ε²/(8C_4) gives √2. The dyadic pieces are not independent and independence is not used.

**Lemma 4.2.** 𝔼X_ψ ≤ 36L², deviation 4L², size of χ_{3L} independent of L.

**Lemma 4.3.** k_ε = 0 for |w| ≥ ε by the mean value property; ∫k_ε = 0 (odd); ∫|k_ε| ≤ 2·2πε. π(E−E∗ρ_ε) = k_ε∗∂̄E = πΣ_ak_ε(·−a). Smooth part: probability ≤ 2exp(−c_3ε²·η²L²) with ε > ηL/2, so 2exp(−c_3η⁴L⁴/4). Total 160π+4π = 515.3 < 520. *Uniformity in x:* the exponential moment of the average of |E∗ρ_ε|² over D is at most the average of the exponential moments. So neither a net nor a bound for the oscillation is needed; this removes the
point in which the plan was incomplete.

**Section 5.** ∮z̄dz = 2i·area, area π, hence (5.1). The closed paths of sides are integer combinations of the ∂Q_λ. (5.2) determines h (the grid is connected). Lemma 5.2: h(·−ω) = H(𝒢+ω,Θ') with Θ' = Θ+(function of 𝒢) mod 1, which is uniform and independent of 𝒢. Lemma 5.3: the increments of arg(z−a) along a segment are at most π; |∫_S(z̄−μ̄)dz| ≤ √π·√(π/2) < 2√π; mean value property on discs of radius 3.
Lemma 5.4: 11.26² = 126.8 < 127; (L+1.26)² ≤ 2L² for L ≥ 10; C_6L² ≤ (κ/2)L³ for L ≥ 2C_6/κ = 1/η, and L ≥ 2/η is assumed.

**Section 6.** (6.3): only a union bound over (200L+2)² centres for each dyadic L > t/2. (6.4): |λ−μ|(1−1/200) ≤ ½min. **Lemma 6.1** (the new argument): K_0 is finite by Borel–Cantelli since Σ_λ(3+|λ|)^{−cs⁴} < ∞ for large s; (log y)^{1/4} ≤ y^{1/2} for y ≥ 3; b_{i+1}² ≤ b_i²+K_0b_i; the number of successors of λ_i is ≤ 4ℛ(λ_i)² ≤ 4K_0²(2log b_i)^{1/2}. So there are at most q_n^n chains with q_n = O((log n)^{1/2}), and
q_n^n/(n+1)! → 0. The chains depend only on (𝒢,Θ), the labels are independent of them, the points of a decreasing chain are distinct. Correct. The unbounded degree of the relation ≈ is harmless.
The greedy rule is a recursion over a finite tree; 𝒩 is a maximal set without related points.

**Section 7.** ∫_0^{2R}W(A_t)dt ≤ √πΣ_{|μ−c|≤2R}w(μ); 2R ≤ L < 4R; 64√π = 113.4 ≤ 114; 114·8 = 912. On [R,2R] the sets A_s change only at the values |μ−c| and are right-continuous in s, so the finite set of radii contains a minimiser. (7.2): 0.98ℛ(c') ≤ 1.02ℛ(c)+0.02; 6ℛ+2+ℛ/8 ≤ 7ℛ for ℛ ≥ 32; (7/(1/8))² = 3136. (7.3): an edge between two different owners is a boundary edge of some A(c') or a(c') with c' near c;
|B(c)| ≥ ℛ²/256; κ_0 = 1/(512C_7), and C_7 = 3136·2·912·4 does not depend on κ_0. The constants of Lemma 5.4 are used only afterwards, for κ = κ_0. No circularity.

**Section 8.** Export X(c) ≤ ½|B(c)| ≤ |B(c)|+ΣG = n(B(c)). Every point of 𝒢 has one block and one holder; the holder c has |B(c)| points. (8.2): 4ℛ(c)+4ℛ(c')+√π+√(π/2) ≤ 12ℛ(c)+4 ≤ 13ℛ(c), 13·1.0205 < 14. Equivariance: all rules use distances, the lexicographic orders of Λ and of C, and the labels; all commute with shifts of Λ. So the law of (𝒢,ξ) is invariant without any averaging and without weak limits, and bijectivity is not an issue of a limit.

**Section 9.** Corollary 2: U+w = U'+ω; the shifted pair is built from U' and from the shift by ω = ω(U) of (𝒢,ξ), whose conditional law given U is that of (𝒢,ξ). Proposition 3: the γ_k are stochastically increasing in k; at most 4R² factors, each ≥ e^{−R²}; the other factors have a product ≥ ∏(1−e^{−k/2}) > 0.

**Theorem 4.** I went through Sections 3–8 with a general 𝒫 in mind: used are the intensity measure m/π, the invariance under Λ, simplicity, and (2.4) for the C_c^∞ functions ∂^αφ_k(x−·), θ_R(x−·), Φ_ε∗ρ_ε, φ_i∗ρ_ε, χ_{3L}, all of scale ≥ 1. The variance bound follows from the bound for the Laplace transform. Determinantal structure is used only in Section 2 and in Proposition 3.

## 4. Attempts to break the proof; numerical checks (evidence only)

1. *Is (2.4) compatible with known large deviations?* Overcrowding: s ≫ ℓ² points in D(0,ℓ) cost exp(−(½+o(1))s²log(s/ℓ²)), less than e^{−cs²}; a hole costs e^{−ℓ⁴/4}, s = ℓ². Compatible at both ends.
2. *Exact Laplace transforms.* Radial cut-off, ℓ = 0.7, 1.5, 3, −60 ≤ t ≤ 60, from the product over k: t^{−2}log 𝔼e^{t(X−𝔼X)} ≤ 0.47; the bound (2.1) gives 1.86, (2.2) gives 15. Non-radial functions with changing sign (N = 40, 60, 110; ℓ = 2, 4, 7; |t| ≤ 20, Gram determinants): between 0.09 and 1.19, not growing in |t|.
3. *The map T in Lemma 2.3:* max T' = 0.94, 0.91, 0.87, 0.78 for k = 1, 2, 5, 50.
4. *Flow.* Four samples of 900×900 matrices, 19×19 cells, exact increments of arg(z−a): integrality up to 1.5·10^{−14}, no violation of (5.3) in 4·361 cells, mean |g| ≈ 0.26, max |g| = 2.
5. *Blocks.* Own implementation of Sections 6–8 with a constant scale of 3, 4, 5 cells on a 1400×1400 sample: in all 68+41+25 inner blocks the export is at most the number of points; all complete blocks hold as many points as lattice points; no point is used twice.
6. *Hole probability:* −R^{−4}log P = 0.60 (R = 2), 0.43 (R = 3), decreasing to 1/4.

## 5. Literature and novelty

| Source (opened) | What it proves for 𝒢 | Contains the claim? |
|---|---|---|
| Elboim, Spinka, Yakir, IMRN 2026, no. 5, rnag034, arXiv:2506.16873v1, Section 4.2 (pp. 13–14) | Nothing: "Can one construct a translation invariant perfect matching which achieves this hole probability as a tail upper bound? We are not aware of any results in this direction in the literature." | No; states it as open |
| Butez, Dallaporta, García-Zelada, arXiv:2404.09549v4 (22 Sept. 2026), Proposition 8 | For every p ≥ 1 an invariant field ξ^{(p)} with E\|ξ_0\|^p < ∞ and {k+ξ_k} = 𝒢 in law; then: "An interesting question would be to show that the Ginibre ensemble can be viewed as a sub-exponential or sub-Gaussian perturbed lattice". | No (polynomial moments). Theorem 1 answers this question too |
| Lachièze-Rey, Yogeshwaran, arXiv:2402.13705v4, Theorem 5 | Hyperuniform stationary planar determinantal processes with ∫log\|z\| \|K(0,z)\|²dz < ∞ are L²-perturbed lattices. | No (p = 2) |
| Huesmann, Leblé, Probab. Math. Phys. 7 (2026), no. 1, 123–173, arXiv:2404.18588 | Theorem 1: finite regularized Coulomb energy ⇒ finite 2-Wasserstein distance to Lebesgue; hyperuniform processes of classes I–III are L²-perturbed lattices. | No (p = 2) |
| Prod'homme, thesis, Toulouse 2021, Theorem IV.2; Jalowy, arXiv:2111.03595v3, Theorem 3 | N eigenvalues: E W_2² ≤ C/N; E W_1 ≤ 4/√n. | No (finite N, mean cost) |
| Armstrong, Serfaty, Ann. Probab. 49 (2021), 46–121, Theorem 1 | N-particle gas, every β, in the bulk, R ≥ ρ_β: log E exp(½βF^{□_R}) ≤ Cβχ(β)R² for the local energy (1.17), χ(β) = 1+(−log β)^+, and (1.19) for the discrepancy. | No matching; an alternative source for Sections 2–4 |
| Berman, arXiv:1906.08529, Theorems 1.2, 1.5, Corollary 1.3 | Sharp sub-Gaussian inequalities for linear statistics of N particles, β ≤ 1 in his normalization (1 = Ginibre), with an additive error in the exponent that grows with N. | No matching. The error term is why Proposition 2.4 cannot simply be quoted for the infinite process at a fixed scale. Credit is given correctly |
| Lachièze-Rey, survey arXiv:2510.18392; Hawat, master thesis on the gravitational allocation to 𝒢 | Nothing on tails for 𝒢. | No |
| Pete, abstract of a talk on joint work with Timár, University of Washington, 26 October 2026 (abstract page opened; no text found) | "Given a translation-invariant point process on R^d, how close is it to Z^d? We provide an almost sharp discrepancy condition for such a process to have a factor perfect matching with Z^d with some given tail for the length. […] As a corollary, we obtain optimal factor matchings from i.i.d. perturbed lattices to Z^d, answering several recent questions of Elboim-Spinka-Yakir." | **Unknown.** 𝒢 is not named; see below |
| Björklund arXiv:2608.16547; Koivusalo, Lagacé (appendix by Björklund, Hartnick) arXiv:2401.01803; Smilansky, Solomon arXiv:2609.01763; Spinka, Yakir arXiv:2601.08983; Flimmel arXiv:2610.24650 | Other processes. | No |

*The removed manuscript* (sheet N063, "A removed claim") stated this theorem for 𝒢 and for the zeros of the Gaussian entire function. It is unrefereed and its repository removed it on 18 December 2026; a cached text can still be found. I compared the arguments: there real-valued fluxes (solid angles) through the sides of adaptive dyadic squares, moment bounds for *disc counts* of 𝒢, Hall's theorem, averaging over shifts and a weak limit; here an integer flow from the phase of the field, Laplace transforms of *smooth* statistics, explicit equivariant rules, and ξ as a function of (𝒢,Θ,τ).
Common to both: an adaptive partition in which the outflow of a block is at most half of its number of points (Elboim–Spinka–Yakir use a partition into cubes, each crossed by at most as many displacements as it has lattice points). I did not audit that manuscript. The sheet must continue to say that it claimed the statement.

*The announcement of Pete and Timár.* It concerns general translation-invariant processes and factor matchings, that is, matchings that are functions of the point set alone. My estimate, a heuristic and not a statement of the abstract: in a dyadic scheme the displacement on the scale L is about D_L/L, where D_L is the discrepancy of a square of side L, and for 𝒢 one expects log P{D_L > s} ≈ −s³/L² for L ≤ s ≤ L² and −s²/L for s ≤ L.
Then D_L ≤ RL(R/L)^{1/4} holds for all dyadic L ≥ R outside an event of probability e^{−cR⁴}, and the displacements add up to O(R). So a discrepancy condition that is sharp enough would cover 𝒢, even with a factor matching. Therefore the sheet must mention the announcement, both for the novelty and under "Still open", and the literature should be checked again before the result is published as new.

*Searches.* Abstracts on arXiv: Ginibre with matching (13 hits), transport (9), allocation (1), Wasserstein (6), lattice (23); "hole probability" with matching (2); "invariant matching" (26); "perturbed lattice" (157, the newest 30 by title). Citing works of Elboim–Spinka–Yakir (9), Butez–Dallaporta–García-Zelada (10), Berman (7). General searches with the words Ginibre, matching, transport, allocation, tails, factor matching. Nothing else found.

**Credits that the sheet must give:** Berman (inequalities), Kostlan, Osada (sums of 1/(x−a) at the points of the process), Elboim–Spinka–Yakir (part 𝒮, adaptive partitions, the question), the announcement of Pete and Timár, Butez–Dallaporta–García-Zelada, Lachièze-Rey–Yogeshwaran, Huesmann–Leblé (earlier moment results), Shirai and Hough–Krishnapur–Peres–Virág, Proposition 7.2.1 (hole probability), the removed claim.

## 6. The plan of the proof (checked before the text appeared)

The plan used the potential u = log|F|−|x|²/2, the function M = F/σ, blocks along a fixed enumeration of Λ, and an averaging argument. I found no error in it. Two of its steps needed more than was written: the uniformity in x of the one-scale estimate, and the surjectivity in the weak limit (which follows from Σ_λP{λ+ξ_λ∈Q_0} = 1 = E#(𝒢∩Q_0) for an injective invariant ξ). The written proof avoids both: Jensen's inequality in Lemma 4.3, and Lemma 6.1 with i.i.d. labels instead of averaging. This also gives more: ξ is an equivariant function of (𝒢,h,τ).

## 7. Text for the sheet N063

`code_audit_A/n063_text.tex`, blocks header, previous (two items: earlier results for 𝒢; the announcement of Pete and Timár), ginibre, credit, open, audit, bib; each block quotes the text that it replaces or its place. The quotations agree with the version of the sheet of 18:03 PT (md5 4920e3627a3d810920e1f2d2e2458920, new credit for σ). Tested in a copy of that version: 5 pages, 0 overfull boxes, 0 undefined references; the outline of the proof takes less than half a page.
DOIs of the new entries compared with the DOI records. Osada is quoted as in F1. "Verified" in the header presupposes that the blind reconstruction is also positive.
**What remains open:** a matching or a transportation with these tails that is a function of the point set alone (for 𝒵 and for 𝒢; possibly covered by the announcement of Pete and Timár). Not claimed: the constant in the exponent, decay of correlations of ξ for 𝒢, other temperatures.
