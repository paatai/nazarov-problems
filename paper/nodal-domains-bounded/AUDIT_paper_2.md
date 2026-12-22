Curated by Paata Ivanisvili

# Paper audit 2: "On the boundedness of nodal domains of planar Gaussian fields"

Audited file: `paper/nodal-domains-bounded/main.tex`, md5 `a59ece1e22700a293384a9b4089f7f00` (24 pages, draft 1), the same at the start and at the end of the audit. 22 December 2026, 03:48–04:40 PT. The report of the first auditor was not opened.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 10. All theorems, lemmas and remarks are proved completely and correctly. The fixes concern the scope of two sentences in the abstract, three small omissions in proofs, one chapter number, two bibliographic data and three credits. `code_audit2/fixes.diff` contains all of them; it was applied with `patch -p1` to a copy, and the result compiles without warnings (25 pages).

## 1. Proofs, line by line

| Statement | Result | What was checked |
|---|---|---|
| (R1)–(R4), nodal lines, measurability | correct | nodal lines are proper curves; (R4) for set-valued variables |
| Lemma 3.1, Lemma 3.2 | correct | the branch of the argument of the difference vector, the value of n, tangencies with the vertical line, infinite limits |
| Lemma 3.3 (T is a tree) | correct | finitely many intersections by Sard, detours around ovals, every edge is a bridge |
| Lemma 3.4 (at most two lines) | correct | contraction of arcs keeps the graph planar and simple; 3m ≤ 2(m+l); 2l ≤ number of zeros on the circle |
| Lemma 3.5, direction M(e), set Π(F), (3.3) | correct | order of the three curves on the small circle, L(S,y) = L″, independence of y, monotone limits for an infinite end |
| Theorem 1, cases (i) and (ii), Steps 0–4 | correct | ergodicity is used only for translation-invariant objects; rotation by α needs α ∉ πℤ; the ray argument is simultaneous for all rays |
| **Remark 3.6** (finitely many unbounded components) | **proof complete and correct** | even number of vertices, alternating signs, one end is a component of {F>0}; one-sided infinite chain excluded by (R3) |
| **Remark 3.7** (closed sets) | **proof complete and correct** | V∖Z(F) connected and dense; the flow is global, moves points by at most 1 and increases F strictly on Z(F) |
| Remark 3.8 | correct | the two theorems of Benjamini–Lyons–Peres–Schramm say what is used |
| Corollary 2 | correct | cosine expansion with nonnegative coefficients, tightness, the double cover w ↦ w², the barrier Σ, convergence in law on an open set |
| **Remark 4.1** (sphere without a cut) | **proof complete and correct** | both directions; 𝒱′_A is open |
| Section 5: (5.1)–(5.6), Lemma 5.1 (parity), halving, Theorem 3 | correct | parity of the zeros, separation 4m+8, exponents 11 and 12, constants depend only on a and b |
| Theorem 7 | correct | monotone class step; T − p(I⊗K) ≥ 0; singular K; the theorem of Chen, Dafnis and Paouris is applied with all p_i = c₁/c₂ in (0,1] |
| **Lemma 6.1** (new short proof) | **correct; one closing line is missing** (m2) | φ(ω/ε) as a Fourier integral, positivity of κ₀ |
| Remark 6.2 | correct | both examples |
| Lemma 7.1, Theorem 4, Corollary 5, Remark 7.2 | correct | see m3, m4 |
| Lemmas 8.1–8.6, Theorem 6 (a), (b), Remark 8.7 | correct | a₁ = 2^(−17χ), a₂, a₃, C₁, C₃ depend only on χ; s₀ may depend on the law; separation of the annuli; β > 4 enters only in the mixing step |
| Appendix A: Lemmas A.1–A.8, Theorem 8 | correct | see below |

*Where positive association enters.* Theorems 1 and 3, Corollary 2 and Appendix A use none. Theorem 7 uses Pitt's theorem only for the field F₁ with spectral measure c₁ρ₀, whose covariance c₁κ₀ is nonnegative, conditionally on F₂. Theorems 4 and 6 use only Theorem 7: for two decreasing events in each cut, and for at most 68, 5, 3 or k+1 increasing events per scale. The number of events never grows with the scale. Severo's theorem needs no positivity.

*Appendix A.* Lemma A.2: only the first variable of each chaos kernel is projected, the other k−1 factors are isometries; the operator T is a convolution on each circle, and its norm is at most Cn/(aℓ) (numerically at most 2n/(τℓ)). Lemma A.4: the constant in P(Ω_s^c) ≤ Cs^(−20) does not depend on ε, only s₀(ε) does; this is needed in Step 7 of Lemma A.8, because p is chosen after C₅. Lemma A.8: the order p, L, m₀, ε, ε₀, δ, K is consistent; (A.6) gives Claim 1; at least m₀/2 inner pieces; Claim 3 needs 300pL−1 ≥ 60pL; Claim 4 needs 12pε < 1/200 and the fact that an end point of a component of σ∩σ′ is an end point of σ or of σ′. The final recursion is correct in both cases.

## 2. Abstract and introduction

The theorems are stated with all hypotheses, and the introduction claims what is proved. The open case is stated clearly three times: at the end of the abstract, in Section 1.1 ("This is open") and in "What remains open". Two sentences of the abstract are broader than the theorems (m1).

## 3. Issues

Each old text occurs exactly once in `main.tex`. The exact old and new texts are the lines of `fixes.diff`; here they are described.

- **m1 (abstract, scope).** (a) "it gives bounds for the nodal domains of random spherical harmonics on the sphere cut along an arc": Corollary 2 treats the domain next to an end point of the arc. "In half-planes we also prove rates of decay": Theorem 3 needs isotropy and a spectral measure in an annulus. (b) "Under mild regularity assumptions": (1.2) also asks for a positive density near 0. New: "it gives a bound for the nodal domain of a random spherical harmonic next to an end point of a cut along an arc. For isotropic fields with spectral measure in an annulus we also prove rates of decay in half-planes." and "Under mild further assumptions on this measure".
- **m2 (proof of Lemma 6.1).** The proof bounds ρ₀, the lemma is about ρ. Add: "Finally, ρ ≥ c₁ρ₀."
- **m3 (Remark 7.2).** The letter f denotes two different functions. Use g*g for the density of ρ₀.
- **m4 (Section 7, Step 3).** The limit of q(I″_u) as u → u₀ is used but not mentioned. Add: "By the same argument as for the continuity q(I″_u) → q(I)."
- **m5 (Section 2.1).** For Bulinskaya's lemma for fields on the plane the reference to Azaïs–Wschebor must include Chapter 6 (Rice formulas for random fields); Chapters 1 and 3 treat one-dimensional parameters.
- **m6 (credit, box-crossing without positive association).** Muirhead's Theorem 1.8 holds if and only if the two summands have the same variance. Missing: Beliaev, Muirhead, Wigman (Ann. Inst. Henri Poincaré Probab. Stat. 57 (2021), 2189–2218), for ensembles with asymptotically nonnegative correlations. The Ising result of Beffara and Gayet includes the antiferromagnetic case. Versions 1 and 2 of their preprint (Theorem 1.16, Corollary 1.17) also treat lattice Gaussian fields with oscillating covariances, and two papers in the bibliography quote this; version 3 no longer contains it. A neutral sentence avoids a misunderstanding.
- **m7 (credit, half-planes).** Corollary 1.3 of Klausen and Kravitz (no infinite cluster in a half-plane for self-dual laws with finitely many infinite clusters) is the lattice analogue of the half-plane part of Theorem 1 in case (ii). Say so.
- **m8 (credit, Appendix A).** The closest known result to Theorem 8 is not cited: D. Vernotte, arXiv:2410.01453, Theorem 1.13. For fields q*W with fast decay and the symmetries of the square, *without* positive correlations, all nodal curves of diameter at least R in a box of size R have length at least cR^s, s > 1, with probability close to 1. It gives no rate for the mean, and it does not cover the random plane wave. So the sentence "At the level 0 we know of no earlier bound with the gain of a power for the random plane wave" stays correct.
- **m9 (bibliography).** Muirhead–Wigman: volume 194 is of 2026 (zbMATH, Crossref), not 2025.
- **m10 (bibliography).** Duminil-Copin et al.: add the erratum, Ann. Probab. 52 (2024), no. 1, 381–385. It corrects a proof; the statement quoted here is not affected.

## 4. Citations

Opened and compared with the use in the paper: Nazarov–Sodin (quotation in 1.1.3 exact; Appendices B, C.2), Alexander (Lemmas 2.5(i), 2.6, Remark 2.10, Proposition 2.7, Theorems 3.4, 3.10, Conjecture 3.11), Severo (Theorem 1.1: κ ∈ C⁸, ergodic, non-degenerate, density bounded below near 0; sets {F ≥ a}), Chen–Dafnis–Paouris (Theorem 1(ii)), Beliaev–Muirhead–Rivera (Corollary 1.2, Remark 1.3 and its proof; the constants are locally uniform, as claimed), Muirhead–Rivera–Vanneuville (Conjecture 1.11, Theorem 1.3, Section 4.2, Remark 4.7), Muirhead (Theorems 1.2, 1.5, 1.8), Rivera–Vanneuville (Theorem 1.1), Beffara–Gayet 2017 (Theorem 1.3), Beffara–Gayet 2026 (versions 1–3), Klausen–Kravitz (Theorem 1.2, Section 1), Timár, Muirhead–Wigman (Sections 1.2, 1.3), Howard–Newman (Section 1.3), Chaika–Krishnan (Corollary 2.14), Benjamini–Lyons–Peres–Schramm (Theorems 10.1, 12.2), Tassion, Rivera, Duminil-Copin et al. All statements are quoted correctly. The data of all entries agree with Crossref except m9 and m10. Not opened: Pitt, Borell, Burton–Keane, Grimmett (p. 289 is quoted by Klausen–Kravitz), Janson, Azaïs–Wschebor (contents only).

## 5. Novelty

Searched on 22 December 2026: arXiv (30 queries, newest entries of 17 December 2026), Crossref, zbMATH Open, HAL, DataCite with Zenodo, the public index of World Research State (12,195 papers, 17,678 question records), Hexagon (no matching works). Terms: nodal domains, nodal lines, random plane wave, monochromatic waves, percolation without FKG, half-plane, non-coexistence, box-crossing, treelike, winding, reverse hypercontractivity.

No source for Theorems 1, 3, 4, 7 or 8 was found, and no answer to the question for the random plane wave. Looked at and different: R. Baldasso, arXiv:2607.13308 (no infinite cluster at criticality under abstract hypotheses; assumes the FKG inequality). The remark that Theorem 6(a) may overlap with an unpublished result of Vanneuville is fair. "To the best of our knowledge … new" is justified.

## 6. House style

Author line and `pdfauthor` are exactly "Curated by Paata Ivanisvili"; Creator and Producer of the PDF are empty. The disclosure sentence occurs exactly once, in the Acknowledgments. No other names of tools, companies or project members, no e-mail address, no internal jargon. All references are cited, all labels resolve.

## 7. Files

`code_audit2/fixes.diff` (tested), `code_audit2/check_paper.py` and `check_paper.txt` (numerical and algebraic checks of Lemma A.2, Theorem 7 for pairs of quadrants, Remark 6.2, Corollary 5(iii), the constants of Section 8 and of Lemma A.8, the final recursion, the expansion of P_n: all pass; evidence only).
