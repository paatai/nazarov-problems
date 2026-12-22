Curated by Paata Ivanisvili

# Second check of the optional additions to version 2

22 December 2026, 03:58–04:12 PT, by the writer of the paper, who also made the merge. The numbers of statements are those of the final version 2.

| Addition | Author | In the paper | Verdict |
|---|---|---|---|
| `code_audit4/optional_1.diff` (md5 5aa1d84fec39e1a1da9d57b361235eb7) | paper audit 4 | Theorem 1.4(c) | **VALID** |
| `code_audit4/optional_2.diff` (md5 2ce03eb7e0c134130685a1eda4eda374) | paper audit 4 | Theorem 1.9 (area) | **VALID** |
| `code_audit4/optional_3.diff` (md5 7d867b866c9d9918edd61df4df351e51) | paper audit 4 | Section 6.3 (closed disc) | **VALID** |
| `code_audit3/optional_2_polynomials.diff` (md5 834a1e2ef2aa9ff7f69663e255d776e3) | paper audit 3 | Proposition 4.2 (polynomials) | **VALID** |
| `code_audit3/optional_1_closed_disc.diff` (md5 3479eb68fba85f8c3bf168ed3c2293c7) | paper audit 3 | only the remark on the upper bounds, in Section 6.3 | that remark: **VALID**; the rest was not needed and not checked |

No proof needed a repair. Small changes of wording are listed in Section 6.

*Order of the work.* A trial merge with these additions was in `main.tex` of this folder from 03:57 PT, before this check was complete. The check was finished before the status was set to FINAL.

*Independent proofs.* I had my own proofs of the first two additions at 03:17 PT, before the diffs existed (statements A and B of a note that is not in the repository, md5 4f9d2a9b0f228fbb445131df9d3d4390; read again now, correct). For Theorem 1.4(c) the idea is the same, many small atoms near the circle, with other parameters. For Theorem 1.9 my proof uses images of dyadic squares and a stopping time in place of Vitali's lemma.

## 1. Theorem 1.4(c): the order with absolute constants

1. *Reduction.* If cδ ≥ ρ, part (b) is enough. If cδ < ρ: ρ/ε ≤ 1+δ/ε by Lemma 2.3(i), so log(ρ/ε) ≤ δ/ρ and (ρ/ε)^c ≤ e. Hence ρ ≤ e ε^c ρ^{1−c}, and cap A_{cδ} ≤ 240ρ suffices. For 60ρ > 1 this is trivial, because cap A_{cδ} ≤ 1.
2. *Parameters.* ℓ = 60ρ ≤ 1, m = 2ρ, n > 2m/(cδ) > 4, d = ℓ/n < 1/4.
3. *Positive measure.* log|φ_a| = U_{δ_a} − U_{P_aσ} on 𝔻. The density at ζ is 1 − (m/n)ΣP_{a_j}. We have |ζ−a_j| ≥ d and |ζ−e^{ijd}| ≥ 2t_j/π, hence |ζ−a_j| ≥ max{d, t_j/π}. The points θ−jd lie in an interval of length < 1, so a half-open arc of length d contains at most one of them; this gives at most two j for each q. The terms with q ≤ 3 < π give 4, the others Σ_{q≥4}π²/q² ≤ π²/3. Total ≤ (4/d)(4+π²/3) = 29.2/d < 30/d = n/m. The total mass is 1.
4. *u ≤ −δ on E_{s_0}.* 1−|a_j|² = 2d−d² ≥ d, so |1−ā_jz| ≥ d−s_0 ≥ d/2 and |φ_{a_j}| ≤ e^{−nδ/m}. The discs lie in 𝔻.
5. *Energy.* |a_j−a_q| ≥ |j−q|d/π because 2(1−d) ≥ 1. The mean of log|z−y| over a circle is at least the value at its centre, so the mutual energies are at most log(1/|a_j−a_q|), also without disjointness. n! ≥ (n/e)^n. The sum is δ/m + log(1/ℓ) + log π + (log n)/n + 2, and log π + 1/e + 2 = 3.52 < log 60 = 4.09.
6. *cap E_{s_0} ≥ ε.* δ/m = ½log(1+y) with y = δ/ε; 2x ≤ 2 sinh x.
7. *Choice of s.* I(λ) ≥ n^{−2}log(1/(2s)) − log 2, so cap E_s → 0. Since nδ/m > 2/c > 2, we have 2s < de^{−2} < d/π ≤ |a_j−a_q|; so the discs are disjoint and the scalar product is positive. The image of a measure under T has an energy larger by at most log(s/s'). So cap E_s is continuous and monotone and takes the value ε.
8. *Upper bound.* For |z−1| ≥ 4ℓ: |z−a_j| ≥ ½|z−1|, 1−|z|² ≤ 2|z−1|, 1−|a_j|² ≤ 2d. So −u ≤ m·2/n < cδ. A_{cδ} lies in a disc of radius 4ℓ = 240ρ.

The constant C is the larger one of the constant in (b) and 240e. The sentences on "an absolute constant factor" in the abstract and after Proposition 1.6 follow from (a), (c) and Proposition 1.6.

## 2. Theorem 1.9: area

1. *The function f.* s^{1/2}log(e²/s) has the derivative s^{−1/2}(½log(e²/s)−1) ≥ 0 on (0,1]. So f(s)/s is nonincreasing, and it tends to ∞ as s → 0; f is nondecreasing, f ≤ 1. (3.7) follows.
2. *From capacity to area.* cap F ≥ (|F|/π)^{1/2} for compact sets is [Ra, Theorem 5.3.5]; this number is confirmed by a paper of the author of the book, arXiv:2610.24702, formula (4). For Borel sets use compact subsets. The bound in Proposition 1.7 increases with the capacity, and log(1/s^{1/2}) = ½log(1/s) ≤ log(e²/s). So r ≤ k_1f(α(F))^{1/2} implies the hypothesis of Proposition 1.7 for (u,F,δ).
3. *Good radii.* At a density point α(E∩D(x,r)) ≥ r²/2 for small r, and f(r²/2)/r² → ∞. So 0 < r(x) ≤ k_1. The disc D(x,r(x)) is the union of discs with good radii, hence u ≤ −cδ on its part in 𝔻.
4. *Covering.* The radii are bounded, so Vitali's lemma applies; no measurability of r(x) is needed. 5r_i > r(x_i) is not a good radius, although s_i > 0; so 25r_i² > k_1²f(s_i). The disc of radius r_i/2 exists because x_i ∈ 𝔻 and r_i ≤ 1.
5. *Constants.* 2+log π = 3.15 ≤ 4 ≤ 4log(1/|E|) for |E| ≤ 1/e; π^{−c}5^{−2(1−c)} ≥ 1/(25π). For |E| > 1/e the trivial bound is enough, also if |E| ≥ 1.
6. *Sharpness.* The sets E and A_{cδ} of the family u_a are discs with radius equal to the capacity; |E|/π = ε²; log(1/|E|) ≤ 2log(1/ε); 4^{2(1−c)} ≤ 16. All small η occur.

## 3. Section 6.3: the closed disc

{u < −δ+η} is open and contains K, so it contains sK for s near 1; sK ⊂ 𝔻 and cap(sK) = s cap K. The number cδ/(δ−η) is less than 1 exactly if η < (1−c)δ, and it leads to the same set A_{cδ}. The right side of (1.2) is continuous in all parameters, also at cap K = 1. For Theorem 1.4(a) the hypothesis δ−η ≤ log(1/(s cap K)) holds, and ρ is continuous. For Proposition 1.6: (1−c')(δ−η) = (1−c)δ−η with c' = cδ/(δ−η).

*Upper bounds.* In (b) and (c) the density of μ on the circle is continuous, so U_μ is continuous near the circle and equal to its boundary value 0 there. In the example for Proposition 1.6 the set is a closed disc in place of an open or closed one, with the same capacity.

## 4. Proposition 4.2: polynomials

1. For a > 0 we have m < 1 and u = 0 on the circle. θ exists by the continuity of (4.1). D̄(a,s) ⊂ E ⊂ 𝔻, so the circle does not meet D(a,s).
2. (4.3) is sufficient: on the circle v ≤ 0, on |z−a| = s v ≤ u ≤ −δ; maximum principle for the subharmonic function v. If v(z) ≤ −cδ, then u(z) ≤ −cδ+θ in both cases, because −δ ≤ −cδ.
3. U_{ν_τ}: substitute w = z/(1+τ) ∈ 𝔻 and use the proof of Lemma 4.1(i). The difference to g tends to 0 uniformly, because a < 1.
4. The density 1−mP_a vanishes only at ζ = 1, so arcs of equal small measure are short. The weights (1−m)/(n−j) and 1/n differ little, because (n−j)/n → 1−m.
5. |j/n−m| ≤ 1/n and |log|z−a|| ≤ log(2/s) for s ≤ |z−a| ≤ 2. So v−u = −θ/2 + (at most θ/4) + (at most θ/4) lies in [−θ,0]. The degree is n.

The sentence after Corollary 1.8 follows: for fixed c and δ and small ε we have cδ ≥ ρ and ρ ≤ 2δ/log(1/ε).

## 5. Numerical tests (evidence only)

Own script, not in the repository:
- Theorem 1.4(c), 400 random triples with n ≤ 1500: (m/n)·max ΣP ≤ 0.21 (bound 1); −u/(cδ) ≤ 0.26 outside D(1,4ℓ) (bound 1); I(ν) ≤ log(1/ε)−2.59; (|a_j−a_q|−2s_0)/d ≥ 0.87; u ≤ −δ on the circles.
- Theorem 1.9: monotonicity of f and f(s)/s, and step 2, for 300 pairs (c,δ). For the family u_a with m = 0.001 the quotient |A_{cδ}|/(η^c(δ/log(1/η))^{2(1−c)}) agrees with its limit (64π)^{1−c} up to 2.3%.
- Proposition 4.2: (4.3) holds on a grid with n = 100 for (a,δ,c) = (0.5,1,0.5) and (0.7,0.4,0.3).

## 6. Changes of wording against the auditors' diffs

1. Abstract: "We also prove a sharp bound of the same kind for the area" → "For fixed c and δ we also find the order of the best lower bound for the area" (the sharpness is proved only for fixed c and δ).
2. Proof of Theorem 1.4(c): for 60ρ > 1 the triple of part (b) is named, since a triple has to exist; the reason for (s'/s)cap E_s ≤ cap E_{s'} is given (energies of a measure and of its image).
3. Proof of Theorem 1.9: the inequality log(1/s^{1/2}) ≤ log(e²/s) is stated.
4. Section 6.3: "to the lower bound in Proposition 1.6"; one sentence on the upper bounds, after paper audit 3.
5. Section 1.3, sentence before (1.3): "up to absolute constants, for all values of c, δ and cap E with δ ≤ log(1/cap E)". Section 1.4: one linking sentence each for Proposition 4.2 and Theorem 1.9.

## 7. Novelty of the additions

A web search and five further queries on arXiv (area of sublevel sets, spreading lemma, Remez inequality and area, lemniscates, logarithmic capacity of sublevel sets; one of them failed) gave nothing that compares two sublevel sets in this way. The nearest results are about one sublevel set (Lubinsky; Andrievskii; Krishnapur, Lundberg and Ramachandran). The dilation inequalities for polynomials on convex sets compare two sublevel sets, but for a fixed δ they give only a constant factor in place of the power |E|^c (own estimate).
