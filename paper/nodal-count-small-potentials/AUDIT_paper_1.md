Curated by Paata Ivanisvili

# Paper audit 1: `paper/nodal-count-small-potentials` (draft 1)

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 11. All theorems and all proofs are correct as printed. The fixes concern one false phrase in the outline, credit and literature, two sentences of the numerical remark, and wording.

Audited file: `main.tex`, md5 7672f2db797af61fbfd760264b6d9ee1 at the start (21 December 2026, 23:24 PT) and at the end (22 December 2026, 00:02 PT). The TeX file gives the PDF in the folder (17 pages, no warnings).
`code_audit1/fixes.diff` (md5 673f1a5534e3d57a338dc745516db596, 14 replacements, `patch -p1`): tested, 17 pages, no warnings. `code_audit1/optional.diff` (md5 e92975f3e875992a669184ba3ac88505, to be applied after it; not part of the verdict): 18 pages, no warnings.
I read the whole paper line by line and re-derived every proof from the paper alone. Context read: the sheet N092 and the target's `AUDIT.md` (at the start), a few lines of `audit_hostile_A.md` on the sources of the question, and the list of fixes in `audit_hostile_B.md`. The proofs in the target folder and the file of the other auditor were not opened.

## 1. The points that STATUS.md asks to attack first
| Point | Verdict | What was checked |
|---|---|---|
| Lemma 3.1 (iii) | correct | Π_n(−h²Δ−1)ψ = 0 = h²tΠ_n(E−V)ψ, so Π_nVψ = EΠ_nψ exactly, also for t → 0. G₀: the boundary term gives f(Φ_{2π}ρ) = f(ρ), the integral of f vanishes. {\|ξ\|²,G} = Θ(V−V̄∘κ) with the factor 1/(2\|ξ\|); the commutator disappears between two Π_n. (1−Π_n)Op(v)Π_n = O(h²)/(2nh²) = O(h) because [−h²Δ,Op(v)] ∈ h²Ψ. All constants independent of t |
| Prop. 6.1, Steps 3–5 | correct | b vanishes for \|\|ξ\|²−1\|, \|q−E\| ≤ ϱ/2, so M_k ≥ (ϱ/4)² on its support; Taylor in y on a convex square gives the form (6.4) for ξ_j−∂_jS and for b₀(x,ξ)−b₀(x,η_i); hence ∂_jA_{i,k} = O(1) in L², Rellich. Jacobian \|x·(ω×∇V̄)\| = \|∂_τV̄\|. **Numerically confirmed with the absolute constant** (Section 4) |
| Lemma 5.1 (c) | correct | X_V has no zeros on {V̄ = E}; ω ↦ −ω maps X_V-curves to (−X_V)-curves, so equal periods; evenness of ν (real functions) makes the two multiples equal; c_* = 1/(2ϖ) |
| Prop. 7.2 | correct | \|∇χ_j\| estimate (projection of ∂ζ, Σζ_i² ≥ 1); Σ_jχ_j∇χ_j = 0; pigeonhole for j(Ω); (2.7) and ∇w = 0 a.e. on {w = 0} give area ≥ h²/C; B(x_j,2rh) ⊂ B(x,3rh); at most 3r+3 domains; the subsequence does not depend on r, ε |
| Order of choices, Theorem 1 | correct | r (C₀ absolute) → γ → p (Fatou, open condition; C¹-convergence on \|ω₂\| ≤ (1−r²)^{1/2}) → V₀ → η < γ/2 → n₁, n₂ |

## 2. The points not covered by two checks
| Statement | Proof |
|---|---|
| Remark 9.1 (t = 0) | **complete and correct.** ⟨VBψ,ψ⟩ = ⟨Bψ,Π_nVψ⟩ because Bψ ∈ ℋ_n, and ⟨BVψ,ψ⟩ = ⟨Π_nVψ,B*ψ⟩; E is real. I went through all places where t or H_t enters (Lemma 3.1, Lemma 4.1, Lemma 5.1(b), the operators L_k in Lemma 6.2, the test identity in Prop. 7.2): nothing else changes |
| Lemma 8.1 (b) | **complete and correct** for functions of class C¹ near 𝒦^⊥. The two values of \|∂_τb\| stay apart: each value of \|F′\| is taken at two antipodal zeros, two of the four lie within 2m of the first value of \|F₀′\| and two within 2m of the second |
| Lemma 8.5 | **complete and correct.** Both test vectors are orthogonal to x; the values of q−d₂\|·\|² are −(d₂−d₁)x₂² and (d₃−d₂)x₂²; compactness gives γ; d₁ < s < d₂ and the ellipse lies in the open unit disc |
| Section 1.5 | Macià–Rivière: Props. 2.2, 2.3, 4.2 and Theorem 4.3 of arXiv:1505.04945 are as described. Jung–Zelditch, Theorem 1.5: correct, but the circle bundles are non-trivial and over surfaces (M4) |
| Theorem 1, Corollary 2 (not on the sheet at the time of the draft; STATUS.md names the checks) | **complete and correct**, read line by line |

The other statements (Lemmas 2.1, 2.2, 4.1, 6.2, 7.1, 8.2, 8.3, 8.6, Theorems 3 and 4, N ≤ D) were re-derived too: correct. In Theorem 3, c and ε₀ do depend on d₁, d₂, d₃, δ only.

## 3. The question and the citations
* **2010:** the quotation agrees word for word with arXiv:1003.4237, Section 6.5; Theorem 5.7 there is the theorem on f_n. **2016:** author's version of the lecture notes (April 2013), Section 4.3: the passage is repeated, "the following more naïve question", Question 8 with limsup N(f_λ) = +∞, and the sentence on a small potential: exact. **2020:** slides, Question 4 and "a small random potential": exact.
  Section 1.3 is fair: it says that the version of 2020 ("at least some portion of them"), Question 8 and metrics are not decided.
* Opened and compared: Dyatlov–Zworski, Appendix E of the authors' file, version 1.0 (Props. E.16, E.17, E.22, Theorems E.33, E.42–E.44, (E.2.15)): numbers and hypotheses are right. Nazarov–Sodin 2009, Theorem 1.1. Kurlberg–Wigman, Lemma 6.1 (see M2). Abstracts of [AS], [BGS], [Bo], [BW], [In], [RS], [EK], [JZ]: described correctly. Bibliographic data: 16 entries agree with Crossref; [NS2] agrees up to the online date.
  Not opened: Weinstein, Guillemin, Colin de Verdière, Cheng (known statement of Theorem 2.5), Gilbarg–Trudinger, the printed version of [So1].
* Search for earlier work (12 queries on arXiv, OpenAlex and Crossref for the entries): no earlier result on the nodal count of −Δ+V on the sphere found. Missing: Stern 1924 and Lewy 1977 (M3).

## 4. Numerical checks (own programs, `code_audit1/`, results in `results.txt`)
* *Core of the proof.* For V₀ with mean b₄, eigenfunctions of Π_nV₀Π_n were fitted near many points by two plane waves. Measured amplitudes divided by a_i = 2(c_*/(2π|∂_τV̄(ω_i)|))^{1/2}, c_* = 1/(2ϖ): for n = 300, away from caustics, the means over 12 nearby points lie between 0.998 and 1.002 (spread at most 0.02); the residual of the fit decays like 1/n.
* *Remark 9.5.* The run for n = 60 was repeated: 0.0402 and 0.0656 as printed. An independent count (other grid, other treatment of exact crossings) agrees: equal counts at 64 points per wavelength, means equal within 1 % at 40 points for n = 60 and n = 120. The share of the omitted regions is not correct (M9).
* All formulas of Section 8 and Remark 8.4: errors below 10^{−14}.

## 5. Issues (all MINOR; exact replacements in `fixes.diff`)
1. **M1, Section 1.4 (two places): false as printed.** "almost every circle C_x meets {V̄ = E} in four points". The exceptional set has positive measure for every E that satisfies (1.2) (proof in `optional.diff`; for b₁₀ and E = 0.5 it is 12 % of the sphere, for the quadratic form slightly above the saddle value 8 %). Replace by "most circles". The theorems are not affected.
2. **M2, Section 1.4, credit.** Lemma 6.1 of Kurlberg–Wigman states that a Nazarov–Sodin constant is 0. The remark on closed nodal lines is in its first proof, for orthogonal directions. Say so; a linear change of variables gives the general case.
3. **M3, Section 1.5, literature.** For every n ≥ 1 there is a spherical harmonic of degree n with exactly two (n odd) or three (n even) nodal domains: Stern 1924, Lewy 1977; see Bérard–Helffer 2016. One sentence and two references added.
4. **M4, Section 1.5.** Jung–Zelditch: "non-trivial circle bundles over surfaces".
5. **M5, Section 1.5.** "This property is not stable" is not proved; what is unstable is the mechanism (all meridians meet at the poles). "This mechanism".
6. **M6, Section 1.2.** The degree of V₀ is large "in our construction"; no lower bound is proved.
7. **M7, abstract.** The positive proportion in the examples depends on δ. Say so.
8. **M8, Remark 9.3.** V̄₀ means two things (V_ε with ε = 0, and the polynomial of Theorem 1). Rephrased.
9. **M9, Remark 9.5: number not correct.** "on average they cover less than one percent of the sphere": the program averages over grid points without the area weight. By area the share is below 0.1 % for n = 60, 120 and about 1.4 % for n = 240.
10. **M10, Remark 9.5.** State the number of random samples (12 and 6).
11. **M11, bibliography.** [So1]: Section 4.3 and Question 8 are the numbers of the author's version.

House style: author line, pdfauthor and the acknowledgment are exactly as required; no other names; novelty is stated as "as far as we know". All 20 references are cited.

## 6. Optional addition (needs a second check before use)
`optional.diff` adds a remark with a complete proof: under (1.2) the set S²∖𝒢(b,E) always has positive measure, so Theorem 4 can never give D(φ) = o(λ), not even along a sequence with E_k → E. Proof: otherwise almost every C_x meets Γ in exactly two points, Crofton's formula gives length(Γ) = 2π,
and the hemisphere argument from Fenchel's theorem puts Γ into an open hemisphere (equality would force an antipodal pair on Γ, which (1.2) excludes); then an open set of circles C_x misses Γ. Crofton's formula was also tested numerically on four level sets. This explains the limit described in Remark 9.2.
