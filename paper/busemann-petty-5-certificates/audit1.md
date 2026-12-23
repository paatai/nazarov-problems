Curated by Paata Ivanisvili

# Paper audit 1: *The fifth Busemann–Petty problem in dimensions five to twelve*

22 December 2026; first version 16:40 PT, final version 16:44 PT.
Audited text: `paper/busemann-petty-5-certificates/main.tex`, md5 7a879324af5a36b1ac83247a089d0d07 (12 pages). `STATUS.md` was read first. The report of the second auditor was not read.

## Verdict

**ACCEPT WITH FIXES. FATAL: 0. MAJOR: 0. MINOR: 5** (and 2 optional changes).

- Theorem 1 is proved for every n = 5, …, 12 by the text together with the programs. I found no gap in Sections 2–4, and no error in the four programs.
- **Proposition 4.3: VALID.** I proved it again (Section 1); the explicit numbers of the proof were tested for eight choices of (n; a₂, a₃), n between 3 and 30.
- All programs were run again for all eight dimensions; the outputs agree with those in `code/` (Section 3).
- **Third proof.** I wrote my own rigorous programs from the printed text. They prove Proposition 5.1 (all 1211 elements) and Proposition 5.2 for all n = 5, …, 12 again (Section 3). In particular the two new certificates for n = 6 are confirmed.
- The text describes the programs correctly, with two exceptions that do not affect the proof: the neighbourhood of the ball in the second verifier, and the number at which the function q in (E2) has its simple zero (issues 1 and 2).

The exact replacements are in `code_audit1/changes.md`; `code_audit1/fixes.diff` contains all of them (11 replacements; `patch -p1`; the changed copy compiles to 12 pages without warnings and overfull lines, also after `set_range.py` for 5 ≤ n ≤ 11).

This report confirms the second reading that `STATUS.md` asks for in its points 1–3. It does not replace the blind reconstructions for n ≠ 6.

## 1. Proposition 4.3 (point 1 of STATUS.md): own proof

Notation: a = (n−1, n+2, a₂, a₃)ᵀ, P the orthogonal projection onto a^⊥, e = (1,0,0,0)ᵀ, one term (d,m,ζ) = (1,1,ζ), no α, β, ω and no t, γ. M_l = M_l′ + NP.

**(S).** Since Pa = 0, aᵀa/|a|² = 1 and aᵀe = n−1, we have aᵀT⁰a = 1, aᵀT¹a = ζ/2, σᵀa = 1, τᵀa = nζ/2. With m = (n−1)ν_l this gives

aᵀM_l a = 1 + λ_lζ/2 + 2m + λ_l nζ m + (9/10)m² − ζ²λ_l m² = (1 + 2m + (9/10)m²) + ζλ_l(1/2 + nm − ζm²),

the formula of the paper. The numbers |m| decrease in l, and m = −15/((n+1)(n+3)) for l = 6. So m ≥ −15/24 = −5/8 for all even l ≥ 4 and n ≥ 3. The function 1 + 2m + (9/10)m² is increasing for m ≥ −10/9 and equals 13/128 at −5/8. There is l₀, which does not depend on ζ ∈ (0,1], with n|m| + m² ≤ 1/4 for l ≥ l₀; for these l the second bracket is at least 1/4. For the finitely many even l with 4 ≤ l < l₀ the second summand is at least −Cζ. So aᵀM_l a > 0 for all even l ≥ 4 if Cζ < 13/128. Fix ζ. T¹ = (ζ/2)aaᵀ/|a|⁴ + P is positive definite, and M_l′/λ_l → T¹ because ν_l → 0 and λ_l → ∞. So M_l′ is positive definite for l ≥ l₁, and M_l ≥ M_l′. For each of the finitely many l in [4, l₁) the form M_l′ is positive on ℝa = ker P, so M_l′ + NP is positive definite for large N (compactness of the unit sphere). For l = 2 only the vectors with x₁ = 0 matter, for T⁰ those with x₀ = 0. As a₁ = n+2 ≠ 0 and a₀ = n−1 ≠ 0, a is not among them; P is positive definite there, and N large is again sufficient. ∎ (S)

**(P′).** At ρ = c = 1, D = 0: g = 0, ġ = a, b = 1. Hence Φ₁ = ζ/2 − ζ, Φ₂ = −2τᵀa + ζ = −nζ + ζ. In ∂Φ₀/∂D the terms with b contribute 2(∂b/∂D)σᵀg + 2η(b−1)∂b/∂D − μ₂(1)∂b/∂D = 0, and the term with ζ contributes (n−1)ζ. For θ = (n−1)ζ + ε: Φ₂ + θ = ε, so (4.4) says −ζ/2 + ε²/(4ζ²) < 0 and (n−1)ζ < θ; both are true for 0 < ε² < 2ζ³. For D = 0, x = ρ−1, x′ = c−1, up to third order: gᵀT⁰g = x² (because g = xa + O(x²) and Pa = 0), σᵀg = x, b−1 = x′−x, μ₁(c)g₀ = (6/5)x′x. The coefficients of Φ₀(ρ,0,c) are: x²: 1 − 2 + 9/10 = −1/10; xx′: 2 − 9/5 − 6/5 + 1 = 0; x′²: 9/10 − 1 = −1/10. So the second derivative is −(1/5)·identity. All functions are continuous, so the second part of (P′) holds on 𝒩 for small δ. With r = 1 − δ/2, R = 1 + δ/2, c₂ = 1 + δ we have |ρ−1| ≤ δ/2 and 0 ≤ D ≤ 1 − r/R ≤ δ in the whole domain, so the first part of (P′) is empty. (4.3) and Z = ζ² > 0 are clear. ∎

**Test** (`prop43.py`): for (n; a₂, a₃) = (3; 1, −1), (3; −2, 6), (4; −3, 9), (5; −3, 12), (6; 1, 2), (9; −7, 22), (13; 6, 21), (30; 3, −4) the numbers of the proof were written in the format of the certificate files. `verify.cpp` proves (S), and own ball arithmetic proves (P′) on the whole set 𝒩, with θ = (n−1)ζ + ζ²/4 and δ between 2⁻²⁵ and 2⁻¹⁹.

**The sentences on the local theorem** (after the proof): correct. If B ⊂ K ⊂ (1+ε)B after a linear map, then the matrix of the second moments is (1+O(ε)) times a multiple of the identity, so the map to the normalized solution is close to a multiple of an orthogonal map, and r ≤ h ≤ R holds for small ε. Moreover 1 ≤ c ≤ max h by Lemma 2.1(b), so c ≤ c₂. Proposition 4.2 gives the ball.

**Remark 5.3:** correct. By (S) T¹ = lim M_l/λ_l is positive semidefinite; at ρ = h = 1 the terms with m_j ≥ 2 vanish in Φ₁ and those with m_j = 1 give −ζ_j; Φ₁ < 0 is necessary for (4.4). In the files: elements without terms ζ_j: 87 of 150, 122 of 124, 99 of 152, 152 of 204, 175 of 226, 76 of 113, 77 of 114, 78 of 128 (more than half for every n); every element near the ball has a term with m_j = 1, ζ_j > 0.

## 2. The proofs, line by line

| Statement | Verdict | Remarks |
|---|---|---|
| Section 1.1: (P5) is Problem 5; invariance under linear maps | VALID | |
| Lemma 2.1 | VALID | Jensen, Hölder, Blaschke–Santaló; the direction of all inequalities checked |
| Lemma 2.2, formula for V_♭ | VALID | both comparisons and both monotonicity statements proved again |
| Lemma 2.3 | VALID | I does not depend on u because h·b = c |
| Lemma 3.1 | VALID | the maximum over {\|x\| ≤ R, ⟨x,N⟩ ≤ d} and its monotonicity in d |
| Lemma 3.2 | VALID | the averages over rotations are smooth and converge in H¹ |
| Proposition 3.3, Remark 3.4 | VALID | signs of ∇F checked; equality for a ball without caps |
| Lemma 3.5 | VALID | also tested with zonal functions for n = 3, 4, 5, 6, 9, 12 (relative error 2·10⁻¹³) |
| Proposition 4.1 | VALID | degree 0 uses 𝔼ρ^{n−1} = 1, degree 2 uses the isotropic position; the bound is affine in y |
| Proposition 4.2 | VALID | also for boxes that are not cubes (issue 1) |
| Proposition 4.3 and the text after it | VALID | Section 1 |
| Section 5.1 (Theorem 1 from Propositions 5.1, 5.2) | VALID | |
| Section 5.2, degrees l > L | VALID | for fixed ν_l, ν_l² the matrix is affine in 1/λ_l, so the two end points 0 and 1/λ_L are sufficient |
| Section 5.4, (E1), (E2), finitely many cells | VALID | with issue 2; C₁ > 0 is used in the last inequality |
| Section 5.6, concavity argument, a priori region, the two additional reasons | VALID | V_♭(1/n) = 2/((n+1)(n+2)) checked |
| Remarks 5.3, 5.4 | VALID; 5.4 is numerical evidence and says so | the numbers agree with the sources |

## 3. The computation

**Do the programs do what the text says?** I read all four programs line by line.

| Text | Program | Verdict |
|---|---|---|
| Reading of the numbers (5.1) | `verify.cpp` reads in rounding to nearest, then switches to rounding upwards; symmetry of T⁰, T¹, signs of ω, γ, ζ, Z, and (4.3) are tested | agrees |
| (S), l ≤ L one by one; L = 64, 128, … (5.2) | `spectral` | agrees |
| (S), l > L: only the two end points 1/λ_l = 0 and 1/λ_l = 1/λ_L, with ν_l and ν_l² in intervals | `tail`: B = matrix at 0, M = λ_L times the matrix at 1/λ_L | agrees |
| Boxes, one-sided values at t_j (5.3) | `main`, variable `seg`; the terms are taken with the values on the open interval between two nodes | agrees |
| Choice of θ, θ′ | `thopt`: from a finite list the pair with the smallest value of the larger one of the two functions at the midpoint. No influence on the rigour, since the inequalities are then proved for these constants on the whole box | agrees; the text is less exact (optional change 6) |
| Interval extension and mean value form, the smaller bound for each function | `verifyBox` | agrees; values that are not finite are never accepted |
| Direction of the bisection; deletion of boxes outside of h ≤ H(ρ) | `verifyBox`, `Dmax` | agrees |
| (P′): δ = 2⁻ⁱ·0.016, one θ, (4.4) and the second derivative for the whole 𝒩 at once | `nearCheck`, on a slightly larger set | agrees |
| Cells, r₀, R₀, (E1), (E2) (5.4) | `cover.py` | agrees, except the zero of q (issue 2) |
| Second verification (5.6) | `second_verify.py`, `second_cover.py` | agrees, except the set 𝒩 (issue 1) and the zero of q (issue 2) |

The formulas of Section 4.1, programmed again from the text, agree with the functions inside `verify.cpp` and `second_verify.py` at 2220 points (all dimensions; relative difference at most 6·10⁻¹¹; `text_vs_programs.py`).

**Runs** (on a copy, one process):

| program | n = 5, …, 12 |
|---|---|
| `verify.cpp` | all verified (150, 124, 152, 204, 226, 113, 114, 128); outputs identical, byte by byte |
| `cover.py` | everything covered (RESULT: True) for all n; outputs identical, byte by byte |
| `second_verify.py` | all verified; outputs identical up to the running times |
| `second_cover.py` | ALL COVERED for all n; outputs identical up to the running times |

Every number in Tables 1 and 2 agrees with these outputs (`tables.py`).

**A third proof of both propositions with my own programs.** They were written from the formulas of the printed text, in ball arithmetic with 96 and 128 binary digits. I had read the four programs of the paper before; no code was taken over, but the list of candidates for θ and θ′ (a heuristic without influence on the rigour) is similar.
- *Proposition 5.2* (`third_cover.py`): the region of Section 5.6 is divided adaptively. EVERYTHING COVERED for all n = 5, …, 12 (between 25 771 and 49 992 boxes; one or two seconds for each n).
- *Proposition 5.1* (`third_verify.py`): (S) by elimination in ball arithmetic for l ≤ L and by the two end points for l > L; (P) and (P′) by the interval extension and the mean value form, with derivatives in closed form and constants θ, θ′ for each box. ALL PROVED:

| n | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|
| elements proved | 150 of 150 | 124 of 124 | 152 of 152 | 204 of 204 | 226 of 226 | 113 of 113 | 114 of 114 | 128 of 128 |
| boxes | 629 160 | 76 521 | 75 347 | 96 246 | 182 784 | 88 228 | 136 636 | 249 143 |
| largest L | 4096 | 256 | 128 | 64 | 512 | 1024 | 1024 | 1024 |

(An earlier version of `third_verify.py` did not finish for four elements for n = 10, because it divided the boxes in a bad direction when an enclosure was not finite. The rule was corrected; the table contains the runs of the final version for all n.)

**Own tests in floating point** (evidence, not part of the proof):
- *The two new certificates for n = 6* (point 2 of STATUS.md): accepted by both programs of the paper and by my own program (13 021 and 9 868 boxes); M_l positive definite for 4 ≤ l < 3000, and Ψ ≤ −0.0059·((ρ−1)² + (c−1)² + D) at 300 000 random points (ρ, h, c, y, z, s) for each of them.
- *Covering* (`covering_random.py`): 400 000 random points (c, v, w) for each n; of the 32 000 to 46 000 points that are not excluded by the a priori bounds and by the optimal form of (E2), each one belongs to an element of 𝒞_n.
- *Wrong data are not accepted* (`negative_controls.py`, four elements, n = 6 and 9): with larger intervals [r, R], with 2Z instead of Z, with 0.9σ instead of σ, and with a wrong mark (P)/(P′) no element is accepted by any of the three verifiers (the paper's two and mine, `negative_controls_third.py`). For the smaller changes c₂ + 0.1 and 1.1·T⁰ some elements are still accepted, always by both verifiers of the paper; for one of them I confirmed by my own test that it is still a certificate. Without one of the two elements near the ball, and without three of five other single elements, `second_cover.py` and `third_cover.py` find that the covering is not complete.

## 4. Statements about earlier work

| Statement in the paper | Source | Verdict |
|---|---|---|
| Text of Problem 5 [BP56, p. 91] | original paper, p. 91 | literal |
| Plane: Radon curves [Day47]; Lutwak's form of the problem, Open Problem 12.6 | companion papers; [MSY25], Section 9.2 | correct |
| Local theorem for every n ≥ 3 [ANRY21] | arXiv version | correct; no size of the neighbourhood is given there |
| Explicit neighbourhood, order n⁻² | sheet N112, item (xiii) | correct |
| Bodies invariant under O(p)×O(q) [Iv2, Theorem 2]; bodies of revolution in even dimensions [Iv1, Theorem H] | companion papers | correct |
| Faces of solutions [Iv1, Theorem A] | companion paper, Theorem A(i) | correct |
| Positive answer for n ≥ n₀, n₀ not computed, no information for a specific dimension [Iv4] | companion paper, Theorem 1 and its introduction | correct; also "the methods are different" |
| [MSY25]: I²K = cK, and the quotation | arXiv version, Section 9.2 | correct, literal |
| [Fei26] gives C₀ ≥ ¾\|K\| for n = 3 | preprint, Theorem 2 (the maximal cone has at least a quarter of the volume) | correct |
| Problem 8 for n = 3, 4 [Iv3], n = 5, 6 [N113], n ≥ n₀ [Iv4] | companion papers, sheet N113 | correct. The paper `busemann-petty-8-dimensions-five-six` can be cited for n = 5, 6 when it is final |
| "the first result on Problem 5 for all convex bodies in a given dimension" | search of 22 December 2026 (arXiv: fifth Busemann–Petty problem; intersection body and polar body; computer-assisted) | no earlier result found; "as far as we know" is in the text |

The state of the problem in the paper (positive for 5 ≤ n ≤ 12 and n ≥ n₀; open for n = 3, 4 and 13 ≤ n < n₀) agrees with these sources. The claims are not larger than the theorems, and "computer-assisted" stands in the abstract, in the heading of Theorem 1 and after it.

## 5. Issues

1. **MINOR** (Section 5.6, (P′)). The second verifier does not use the cube 𝒩 but the box |ρ−1| ≤ δ, 0 ≤ D ≤ δ, 1 ≤ c ≤ 1+δ′ with δ′ = δ or δ′ = c₂ − 1. This box is different from the cube for one of three elements near the ball for n = 8, for two of three for n = 9, and for all of them for n = 10, 11, 12 (for example δ = 0.0078, δ′ = 0.004). The proof of Proposition 4.2 is the same for such a box: it uses only that the segment from (ρ, D, c) to (ρ, 0, c) stays in the box, that t_j ≤ 1−δ, and Φ₀(ρ,0,c) < 0 for (ρ,c) ≠ (1,1). The text should say so.
2. **MINOR** (Sections 5.4 and 5.6, (E2)). Both programs put the simple zero of q at a number R₁ that is slightly larger than the computed upper bound of R₀ (factor 1+10⁻¹² in `cover.py`, 1+10⁻¹⁴ in `second_cover.py`), not at R₀. This is harmless, because q ≥ 0 on (0, R₁] ⊃ (0, R₀]. As printed, (E2) is not what is tested.
3. **MINOR** (Table 1). The column "largest bound" is rounded upwards to one digit (−3.9·10⁻¹⁴ is printed as −3·10⁻¹⁴). Say so.
4. **MINOR** (Section 1.5). "There is numerical evidence that the method in its present form also fails for n ≥ 13": the experiments were made for n = 13, 14, 17 and 24 only. Name them.
5. **MINOR** (Section 1.3). "The method does not apply to Problem 5" (about [Iv3]) stands without a reason. [Iv3] gives one: (P5) does not determine the surface area measure of K. Add it.
6. *Optional* (Section 5.3): say exactly how θ and θ′ are chosen.
7. *Optional* (Section 5.6): "Taylor expansion of order 5" is the Taylor polynomial of degree 4 with a bound for the remainder.

## 6. Form

Author line and `pdfauthor` are exactly as prescribed; one unnumbered Acknowledgments subsection with exactly the prescribed sentence; no other names of people of this project, no e-mail addresses. All 18 references are cited. Three runs of pdflatex: no warnings, no overfull or underfull lines.

## 7. Limits of this audit

- My programs are a check, not a part of the paper. They need not be added to `code/`.
- The numerical experiments behind Remark 5.4 were compared with the notes of the constructor and not repeated. The remark says that they are not a proof.
- [Day47], [Lut93] and the unrefereed notes [OMN26] were compared only through the companion papers.

## Files in `code_audit1/`

`changes.md` (exact replacements), `fixes.diff`, `apply_changes.py`; `third_verify.py`, `third_cover.py`, `negative_controls_third.py`, `prop43.py`, `text_vs_programs.py`, `covering_random.py`, `negative_controls.py`, `tables.py` with their outputs `output_*.txt`.
