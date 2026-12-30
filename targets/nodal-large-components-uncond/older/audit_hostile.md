Curated by Paata Ivanisvili

# N091, first bound text: hostile audit

**File opened 29 December 2026, 23:05 PT; work on it started 23:17 PT; this version 23:21 PT.** Text: older_texts/n091_first_bound_text.md, md5 059733691a803187dea3a8d06591c2b4 (confirmed). One automated reader. No other report on this text was read.

## Verdicts

| Statement | Verdict |
|---|---|
| Step 1 (even n: π₄(ρ) ≥ cn^{−2} up to the hemisphere) | VALID |
| Theorem 4 (π₄(ρ) ≥ cρ^{−C₂}, plane wave; f_n for ρ ≤ n^{c₂}) | VALID, with the additions A1 and "ρ₁ ≤ ½c₅d³, d₂ ≤ d³"; it uses nothing from N096 |
| Theorem 5 (at least n^{2−C_*β} components with diameter in [n^{−1+β}, n^{−1+C_*β}]) | VALID, with A2–A4, *given* the upper bound π₄(R) ≤ CR^{−a} for the plane wave (Theorem 1 of n096_variance_text.md; my audit of today: VALID WITH FIXES) |
| Headline "first unconditional lower bound that tends to infinity" | VALID WITH FIX F1: only for α close to 1 |

**Is it stronger than the sheet?** Yes. The sheet has lower bounds only under a hypothesis on closed curves ((4), (5)) or for arcs, not components ((6)), and names an unconditional bound as open. Theorem 5 answers this for α ∈ [1−β₀,1) and "diameter ≥ n^{−α}". It does not answer it for the window [n^{−α},2n^{−α}] nor for α far from 1; Section 7 of the text says so.

**Novelty.** Not found in the literature (searches of today). The topological fact in Step 1 is known in percolation (F2).

## Fixes (complete text)

**F1 (headline and sheet).** Say: "For every α < 1 that is close enough to 1 the mean number of nodal components of diameter at least n^{−α} is at least n^{2−C_*(1−α)}, which tends to infinity. The constants C_* and 1−β₀ are absolute and not explicit; they depend on the exponent a in the bound π₄(R) ≤ CR^{−a}. We take β₀ with C_*β₀ < 1. For the diameters between n^{−α} and 2n^{−α}, and for α far from 1, nothing is proved."

**F2 (credit, Step 1).** Add: "That on the projective plane exactly one of two complementary colours contains an essential loop, so that by symmetry each colour has it with probability exactly ½, is the starting point of M. H. Freedman, *Percolation on the projective plane*, Math. Res. Lett. 4 (1997), 889–894. The step from an event of probability ½ to the lower bound n^{−2} for four arms (count the pivotal points on a path to an independent copy) is standard for critical percolation." The sentence "New as far as I can tell: the use of the projective plane for a lower bound of the four-arm probability" should be restricted to Gaussian spherical harmonics.

**F3 (Step 3, order of the constants).** Write once: "d = n^{−Cc₁} with Cφd³ ≤ n^{−2−2c₁}; then λ; then ρ₁ ≤ min(cλ/R, ½c₅d³); then d₂ ≤ d³; w = φ(1+C₄d^{−3}). All exponents are absolute multiples of c₁, so C₆ in (iii) is absolute, and c₁ ≤ 1/(2C₆) is chosen last."

**F4 (statement (T)).** Add: "At o all members have the value 0, the gradient 0 and the same quadratic part up to a positive factor, and it is not degenerate almost surely; so the sectors at o do not change in a small neighbourhood of o, which may depend on the sample."

**F5 (Theorem 5, dependence).** Before (5): "Only the inequality π₄^{(n)}(R₂) ≤ ½π₄^{(n)}(R₁) is used from Theorem 1; here R₂ = R₁^{C′}." On the sheet Theorem 5 must not appear before Theorem 1 of the N096 text has its second proof. Theorem 4 can stand alone.

## Steps checked

| Step | What I checked | Result |
|---|---|---|
| Two Palm laws under one measure μ | conditioning kills a₀, a₁, b₁; −det∇² = const·(a₂²+b₂²) for f and F | correct |
| Step 1 | two-sided curves bound discs; maximal discs are disjoint; two essential loops meet; rerouting inside an embedded disc of angular radius < π/2; ∂_tf_t independent of f_t; mean number of critical zeros on the path N²/4, so π₄ ≥ 2/n² | correct |
| Step 2 | log(cos θ+i sin θ cos ψ) to order θ²; κ_k = 1+k²/2N+…; two partial integrations cancel the order 1/N | correct; n²max\|P̃^k−J_k\| is constant for n = 50,…,400, k ≤ 10 |
| (D), A1 | 9×9 Gram determinant; Łojasiewicz on the compact part; divided differences (order 1+1+3 = 5) and block form far out | correct |
| (i) | density r^{−5}; a₂, b₂, ∇²g = O(r) on the event; e = O(φr²); integral Cφd³ | correct; numerically density·r⁵ = 34.5–35.2, deviations proportional to r (r = 0.4,…,0.05) |
| (ii), (iii), (iv) | trace O(φ); mesh of width w/R², cost w^{−2}·w³; shift O(φd^{−3}r³) near o | correct |
| Claim, Case 1 | why two radii are needed: a tangency at one radius has probability φR ≫ n^{−2} | correct |
| Claim, Case 2 | critical value v along (1,0) → (1,3) → (0,3); sign σ of v(1,0); all other nearly critical points are excluded by (iii), (iv) | correct |
| End of Step 3 | shift only in the modes k ≥ 3, length ≤ n^{−1}; ξ independent of the weight | correct |
| Theorem 4 | choice of the smallest even n with n^{c₁} ≥ ρ+1; (4) for odd n | correct |
| Theorem 5 (a) | the nodal loop inside J must leave D_{R₁}, else two positive sectors are joined along it | correct |
| (b), A2 | exponents 2+2−5+1 = 0 near o; ∫r^{1/2}dr = R₂^{3/2} far out; tangencies at three radii | correct |
| (c), A3, A4 | det(H₀−cτI) = det H₀+c²τ²; second moment of X_j with close pairs; hR₂² = 1 | correct |

## The points that decide the validity

1. **An error φ > n^{−2} against a probability n^{−2}.** The simple coupling would lose everything, because one critical value below φ has probability about φ. The repair is sound for this reason: the two fields are never compared in law. The proof only shows that f° ∈ A_R implies F° ∈ A_{R−1} or F° + (one of n^{Cc₁} fixed functions of Cameron–Martin norm ≤ n^{−1}) ∈ A_R, outside an event with *two* small values, of probability n^{−4+Cc₁}. I looked for a circular choice of d, w, ρ₁, d₂ and found none (order in F3).
2. **No crossing estimate is used.** The only macroscopic input is the essential loop on the projective plane, so even n is needed there; odd n enters only through the plane wave.
3. **Four arms at one scale do not give a component.** One needs that the arms close up before R₂, i.e. π₄(R₂) ≤ ½π₄(R₁). This is the only place where Theorem 5 depends on the unpublished upper bound.

## Conclusion

(1) *Question of the sheet.* A partial answer to Question 6.2: a lower bound n^{2−O(1−α)} for α near 1, against the upper bound n^{2−(1+c)(1−α)}. The order of M_α(n), all α away from 1 and single dyadic windows stay open.
(2) *Novelty and credit.* Theorems 4 and 5 were not found elsewhere; add Freedman (F2). Beliaev–Muirhead–Rivera is credited correctly.
(3) *Not checked:* the numerical tests reported in the text (except the two above), and constants. A blind reconstruction of Step 3 is advisable before the result goes on a sheet.
