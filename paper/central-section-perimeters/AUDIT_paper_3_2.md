Curated by Paata Ivanisvili

# Paper audit 3_2 of `paper/central-section-perimeters/main_v2.tex` (version 2)

Tuesday 22 December 2026, Pacific time. Started 09:21, finished 09:37.
Audited file: `main_v2.tex`, md5 7ba1fb86f93c93a7946286742697f746, at the start and at the end; 24 pages.
I did not open `AUDIT_paper_3_1.md` or any file of the other auditor.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 6.** Every proof was read line by line. All are complete and correct. The six fixes concern wording and hypotheses in the text; none changes a theorem in substance or a step of a proof. The patch is `code_audit3_2/fixes.diff` (against `main_v2.tex`, `patch -p1`), md5 d8efbeefc04518bb7076ea02c3a76bea; the patched file builds without warnings, 24 pages.

## 1. Statements that had been read only by the writer

| Statement | Proof | What I did |
|---|---|---|
| (7.4) and the approximation by the bodies K_δ | complete, correct | Averages of x ↦ ‖hx‖_K are norms; ∇a_δ(x) = ∫h⁻¹∇a(hx)χ_δ; the bound needs only max N ≤ 2 min N, and the ratio is at most 1.06 for ε ≤ 1/40. Convergence of the gradients in L² is continuity of translations. |
| Lemma 7.5(b), (c) | complete, correct | (b): the constant is 2n+6; own test with three ellipsoids. (c): the derivative of e^{−sX}∇z(e^{sX}x) contains ∇²z and one more term of size \|X\|\|∇z\|; both are covered. |
| Lemma 7.9 with λ_j | complete, correct | λ_j rederived with a Gaussian integral; numerically confirmed for n = 3, 4, 5, 7 and j ≤ 10. Uniform bound of the truncated integrals: log⁺min(B, M/q) is 1-Lipschitz in log(1/q), so the bound C‖Ω‖_∞ holds for all a < 1 < b and t. Parts (i)–(iii) and the choice of s checked. |
| Lemma 8.5 | complete, correct | Rederived, also the parity argument for odd φ and the Bochner form. Own test with a Lipschitz function that is not C¹: the difference of the two sides tends to 0 under refinement (10⁻³ → 10⁻⁴ for degree 6). |
| Lemma 9.3 | complete, correct | Both series rederived; the six numerical values recomputed: 5.59, 1.1657, 0.194, −0.6453, 3.223, 2.848. |
| Remark 9.7 | complete, correct | Completion of the square, the constant c′, the Cauchy–Schwarz step and c₁ = c′/4 checked. Numerically c′ up to 0.0247 is admissible, so c₁ > 0 is real. |
| Lemma 3.5 (𝒦 ≤ 1.55), Lemma 3.7, Lemma 4.1 (δ = 0.2083) | complete, correct | All inequalities rederived; B(2) = 1.54990; T_l for l < 120 is at most 1.0904; 2π√1.55·0.2083 = 1.6294; (4√3π)^{1/2} = 4.6654. |
| Corollary B.1(a), short argument | complete, correct | Strict monotonicity of the perimeter; every direction with \|θ₃\| < s₁ lies on a circle C_u with s(u) = \|θ₃\|. |

## 2. Main theorems

- **Theorem 1.** Correct for all n ≥ 3, also the reduction from i-dimensional sections (ε_{n,i} = ε_{i+1}). Checked: (7.1)–(7.3); Lemma 7.5(a) (G² ≤ 32‖z‖_∞, then ‖z‖₂² ≥ c‖z‖_∞^{n+1} and the gap 2n); (7.7), (7.8); the identity (7.12), also numerically for n = 3 and a body that is not of revolution (difference 10⁻¹³); (7.13)–(7.16); Lemma 7.17, including the monotonicity of A(1+log⁺(L/A)), the divergence of x ↦ e^{(n−2)z′}∇_xZ(x, ∇z′(x)) with all chain-rule terms, and the limit δ′ → 0 for fixed g. The final sum is −1 + 1/(8n) + (n−1)/(2n) + 1/2 = −3/(8n).
- **Theorem 2.** Correct. Checked: Lemma 8.1 (it uses (7.2), (7.3) for a body whose z is not normalized; see F5); the expansion (8.4) with the fibre derivatives of a and 𝖰 and their symmetry; Lemma 8.7 (Alexandrov expansion, det 𝖠 = 1, superharmonic function with bounded means); Proposition 8.8(a); in (b) the scaling of every term of (8.6) (common factor λ_k²), the two bounds (8.11), convergence of the gradients, and the contradiction at 0. The constants are chosen in the order η → ε(η), k(η) → C₄ → ε₀; there is no circle.
- **Proposition 8.13.** Correct. The linear term vanishes since segments are extremals and g = 0 at the ends of the arcs; Ψ and ∂_ψΨ are bounded by C(ε)h².
- **Theorem 3, (1.1).** Correct. Checked: (P1)–(P3); Lemma 9.1 (β(0.54) = −0.00548, r(0.54) = 0.5778); (9.5) and Wirtinger's inequality for the period π; Lemma 9.4, also for 1948 random bodies (largest quotient 0.74); the means over u in Proposition 9.6; Green's formula and ν(S²) = 4 avg N in Lemma 9.8; the compactness argument.
- **Theorems A, B, B′, C and their corollaries.** Correct. All formulas of Sections 2–6 rederived, in particular Lemma 2.5, (2.3), Lemma X with its sharpness, Lemma 5.4, (5.7)–(5.9), the equation for g′ in the proof of Theorem B′, the conditions (6.2) and the contraction.
- Remark 4.2: [NU, Lemma 2.3] (Fredholm of index 0, a priori estimate) and [NU, Theorem 2] have these numbers and say what is needed.

Comparison with the sheets: Theorems 1–3, (1.1) with the case of equality and Proposition 8.13 are on the sheet N114. Not on the sheets N114 and N115, but proved completely in the text: the constant 1/3 of Theorem A, Corollary A.2, the zone-local parts of Theorem B and Theorem B′, the explicit form of Theorem C (all of these are in version 1, which passed two paper audits, there with the constant 0.2772), and Remarks 4.2, 9.7 and 9.9.

## 3. MINOR issues (all in `fixes.diff`)

**F1. Theorem 3, second sentence.** "from some body with this property" can refer to the zonoid or to the constant perimeters.
Old: `Moreover, there is $\eps'>0$ such that $K=B$ for every origin-symmetric convex body $K\subset\R^3$ with $\per_K\equiv2\pi$ whose Hausdorff distance from some body with this property is at most $\eps'$.`
New: `Moreover, there is $\eps'>0$ with the following property. Let $K,L\subset\R^3$ be origin-symmetric convex bodies whose Hausdorff distance is at most $\eps'$. If $\per_K\equiv2\pi$ and $L^\circ$ is a zonoid, then $K=B$.`

**F2. After (1.1).** Lemma 9.8 needs per_K ≡ 2π.
Old: `For polars of zonoids the opposite inequality is true.`
New: `If, in addition, $K^\circ$ is a zonoid, then the opposite inequality is true.`

**F3. Corollary B.1(a).** "such a body" would include constant perimeters of all sections.
Old: `More generally, if $K$ is such a body and all central sections by planes`
New: `More generally, if $K$ is an origin-symmetric convex body of revolution and all central sections by planes`

**F4. Section 1.2, largest sections.** ½(A−A) ⊂ K needs convexity.
Old: `If $K$ is origin-symmetric and $A$ is a section parallel to $u^\perp$, then`
New: `If $K$ is an origin-symmetric convex body and $A$ is a section parallel to $u^\perp$, then`

**F5. Section 7.1.** "These statements" includes (7.1), which does use the normalization.
Old: `These statements did not use the normalization of $z$ or any property of the sections, and they hold for every origin-symmetric convex body $K$ with $(1-\eps)rB\subset K\subset(1+\eps)rB$.`
New: `The estimates \eqref{eq:slope} and \eqref{eq:semiconcave} do not use the normalization of $z$ or any property of the sections. They hold for every origin-symmetric convex body $K$ with $(1-\eps)rB\subset K\subset(1+\eps)rB$, $\eps\le\frac1{40}$.`

**F6. Remark 9.9, last sentence.** Smoothness of 1/ρ_K and the normalization are missing.
Old: `So for a body with constant section perimeters that is not a ball this integral is negative.`
New: `So this integral is negative if $1/\rho_K$ is smooth, $\per_K\equiv2\pi$ and $K\ne B$.`

## 4. Optional (not in the patch)

- O1. The letter 𝒮 denotes the operator of Corollary 3.8 and also a set of functions in Section 6.2.
- O2. Open question (1) could add "and is not a body of revolution".
- O3. Rusu's theorem: "converges absolutely in C¹ for |t| < δ".

## 5. Citations

Opened: Rusu's thesis (Conjecture 2; Theorem 7; Problem 7.6 with p. 289), the survey [ANRY23] (Problems 3 and 4 and the sentence after Problem 5 verbatim; Hausdorff metric in §2), [RYZ13] (Question 1; the report on [HNRZ]), [RY13] (Theorem 2.4), [Yas10] (Theorem for 2 ≤ k ≤ n−1; the quotation in §1), Gardner's update (quotation verbatim, version and date), [ANRY21] (§6), the page of [He26], the companion paper [NU]. All statements are quoted correctly. Not opened: the books [Gar06], [Gro96], [Sch14], [EG92], [Ste93], [Kol05], [BtD85] and [Bol69], [Str81]; they are cited for standard facts.

Search for missed work (web, 09:34–09:36): nothing on constant perimeters of central sections beyond the works cited. Looked at and not relevant: a manuscript of 15 October 2026 by A. Ferudun on sections of largest perimeter among parallel sections (it gives symmetry of the body, not constancy of the perimeters), and a survey (arXiv:2108.08917v2) whose remark on equal perimeters concerns projections. Credit in Sections 1.2 and 1.6 is fair.

## 6. Form

Author line, `pdfauthor` and the acknowledgment sentence are exactly as prescribed. No internal words, no undefined or missing references, no uncited entries. Three runs of pdflatex: no warnings, no overfull or underfull boxes.

## 7. Own programs (`code_audit3_2/`, evidence only)

`check_new_parts.py` (Lemmas 7.9, 8.5, 9.1, 9.3, 9.4, Remark 9.7, constants of Sections 3 and 4), `check_lemma_8_5_refine.py` (refinement study for a Lipschitz function), `check_identity_7_12_n3.py` ((7.12) for n = 3; Lemma 7.5(b)). The three scripts in `code_v2/` were rerun; their outputs are identical to the stored ones.
