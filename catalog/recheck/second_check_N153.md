Curated by Paata Ivanisvili

# Second check: N153, the Erdős–Herzog–Piranian lemniscate conjecture (sharp form, all degrees)

**Verdict: SOLVED** (affirmatively, in every degree, with all cases of equality). The source is an unrefereed preprint; its complete proof has now been checked by us.

Second independent check, Monday, December 21, 2026 (Pacific time), read-only. The verdict and sections 1–8 were written and saved before the first check was opened (section 9 compares); only the item on Eremenko's list in section 7 was added afterwards. Papers, programs and logs stayed outside the repository.

Summary:
1. **Match.** Theorem 1.3 of T. Zhang, arXiv:2611.12830v1, is the conjecture of the sheet word for word: every n ≥ 1, every monic p of degree n, full length of {|p| = 1}, comparison with zⁿ − 1. It also proves that equality holds only for p(z) = (z − z₀)ⁿ − e^{iθ}.
2. **Human part.** I re-derived every lemma, proposition and theorem from the TeX source (table in section 3). No gap and no false statement; only cosmetic remarks (section 6).
3. **Computer part.** For 4 ≤ n ≤ 255 the proof reduces to finite lists of strict inequalities on closed boxes, with explicit error terms. I read the author's programs, re-ran them, and wrote my own programs from the text of the paper for **every** degree 4 ≤ n ≤ 255 (not only for 4, 5, 10, 50, 255). All tests pass.
4. **n = 3** rests on a second unrefereed preprint (B. E. Dahlke, 2026, 9 pages, elementary). I checked it line by line as well: valid.
5. **Formal proof.** A proof in the Lean proof assistant has been public since November 24, 2026. Its main statement is exactly the conjecture with the equality cases, written with library notions only. A third party compiled all 8447 modules; the axioms are the three standard ones. I did not compile it myself.
6. **Reception.** No objection, erratum or withdrawal found. Not refereed yet.

## 1. Citation

- Teng Zhang, *A proof of the Erdős–Herzog–Piranian lemniscate conjecture*, arXiv:2611.12830v1 [math.CV], submitted November 9, 2026 (10:29 PT), 63 pages, 5 figures, DOI 10.48550/arXiv.2611.12830. v1 is the only version (v2 gives "not found" on December 21, 2026). Preprint, not refereed, no journal reference. Read from the TeX source (7430 lines) and the PDF.
- Automated assistance disclosed by the author: language editing, figures, exploratory discussions of approaches to selected parts. He states that the arguments and proofs were developed, checked and written by him.
- Supplement: public code repository `zhangteng2000/ehp-lemniscate-verification-20261108`. Commit `ca8c451b` (November 9, 2026) is the one cited in the paper; commit `f40d41fa` (November 24, 2026) adds the formal proof.
- Used for n = 3: B. E. Dahlke, *The cubic Erdős–Herzog–Piranian lemniscate inequality*, preprint, Zenodo, May 2026, doi:10.5281/zenodo.20318611. Not refereed.
- Other inputs, opened in the source: A. Eremenko, W. Hayman, Michigan Math. J. 46 (1999), 409–415 (arXiv:0805.2295v2), Lemmas 4 and 5; A. Fryntov, F. Nazarov (2009; arXiv:0808.0717), Lemma 1 and §6; O. S. Kuznetsova, V. G. Tkachev, Manuscripta Math. 112 (2003), 519–538 (arXiv:math/0306327), Theorem 4. Tao's theorem (arXiv:2512.12455, J. Anal. Math., to appear) is **not** used in the proof.

## 2. Match

The theorem, verbatim (Theorem 1.3, p. 2):

> Let p : ℂ → ℂ be a monic complex polynomial of degree n ≥ 1, and set p₀(z) := zⁿ − 1. Then ℓ(∂E₁(p)) ≤ ℓ(∂E₁(p₀)). Equality holds if and only if p(z) = (z − z₀)ⁿ − e^{iθ} for some z₀ ∈ ℂ and θ ∈ ℝ.

Here E₁(p) = {|p| < 1}, ∂E₁(p) = {|p| = 1} = p⁻¹(𝕋), and ℓ is arclength without multiplicity.

| Item | Sheet | Theorem 1.3 | Same? |
|---|---|---|---|
| Objects | monic polynomials of degree n, no other condition | the same | yes |
| Degrees | every n ≥ 1 | every n ≥ 1 | yes |
| Set and length | L_p = {∣p∣ = 1}, its length | the same set, arclength (one-dimensional Hausdorff measure) | yes |
| Comparison | ∣L_p∣ ≤ ∣L_{p₀}∣ with p₀ = zⁿ − 1 | the same | yes |
| Value | 2^{1/n}B(1/2, 1/(2n)) | the same (Remark 1.2; recomputed) | yes |
| Equality | not asked in the source | classified | more than asked |

Nothing of the question stays open.

## 3. The proof, item by item

Notation: x = 1/n, b = (1 − x)/2, U_n = 2π − 2πΓ(−x)/Γ(b)². For a monic F of degree n and a line 𝓛, the deficit Δ(F, 𝓛) is the limit, as R → ∞, of 2nR minus the length of F⁻¹(segment of half-length Rⁿ of 𝓛).

**Strategy.** (i) Take a maximizer p with all critical values on 𝕋. (ii) Move all critical values by the same Möbius map M_β(w) = w/(1 − βw) and lift the motion to monic polynomials F_β. The average of the transported length over |β| = r is a power series in r² with nonnegative coefficients. For r → 1 the circle becomes a line, and one gets ℓ(p) + Σ_{k≥1}𝓔_k + ⟨Δ(F_ξ, 𝓛_ξ)⟩ ≤ U_n, where 𝓔_k ≥ 0 and U_n − ℓ(p₀) < 2π − 8 log 2 < 0.739. (iii) If p has two different critical values, lower bounds for Δ (and for 𝓔_k) make the left side too large, except when all critical values lie on a very short arc. (iv) For a short arc, compare the circle directly with a line (Lemma 3.14). (v) The lower bounds for Δ come from counting missing real zeros of slices.

### 3.1 Preliminaries (Section 2)

| Item | Verdict | What I checked |
|---|---|---|
| Lemma 2.1 (existence of a maximizer with all critical values on 𝕋) | VALID | Read Eremenko–Hayman, Lemmas 4 and 5, line by line. Lemma 4: the length tends to 0 when the zeros separate (Cartan's lemma, constants recomputed); continuity from uniform integrability of Σ1/∣p′∣. Lemma 5: subharmonic motion of one critical value; the open–closed argument along the path is implicit but clear. Lemma 16.1 below gives a second, self-contained proof of what is needed. |
| Lemma 2.2 (n = 3) | VALID | Full check of Dahlke's proof, section 3.8. |
| Lemma 2.3, Remark 2.4 (local maximality near zⁿ + v) | VALID | Read Fryntov–Nazarov §§5–6: ∣L_p∣ ≤ ∣L_{p₀}∣ − ca + C(r² + a²/r) with r = a^{2/3}, a = max∣a_k∣^{1/k}. The hypotheses (centred, real constant term after a rotation) are met. The rotation in the remark is correct. |
| Lemma 2.5 | VALID | Connection formula for ₂F₁(a, a; 1; u) with 1 − 2a = −x; the duplication formula turns 2πΓ(x)/Γ(a)² into 2^x B(1/2, x/2). |
| Lemma 2.6 | VALID | Zero count gives p = (z − z₀)ⁿ + v; blow-up argument for compactness. |
| Lemmas 2.7, 2.15, 2.19, Remark 2.16 | VALID | Standard facts (area theorem, capacity). The arc {∣t∣ ≤ α} has capacity sin(α/2). |
| Lemma 2.8, Remark 2.9, Corollary 2.10 | VALID | Theorem 4 of Kuznetsova–Tkachev has exactly these hypotheses. The critical level follows by continuity of the length and monotone convergence. Tested: quadrature and series agree to 10⁻¹¹. |
| Lemma 2.11, Remark 2.12, Lemma 2.13 | VALID | Change of variables, exponent −1 + 1/m, normalization of the Crofton formula. |
| Lemma 2.14 | VALID | Residue computation repeated; numerical error 10⁻¹⁶. |
| Lemma 2.17, Corollaries 2.18, 2.20 | VALID | Lift of the exterior map, single-valuedness (n turns), univalence, first n − 2 coefficients, weighted homogeneity; M_{iτ}([−1,1]) is an arc of capacity 1/(2√(1+τ²)). |

### 3.2 Deformation of the circle (Section 3)

| Item | Verdict | What I checked |
|---|---|---|
| Lemma 3.1, Remark 3.2 | VALID | Limit under the Crofton integral, O(R⁻¹) at the ends, scaling Δ(F_s, sⁿ𝓛) = sΔ(F, 𝓛). |
| Lemma 3.3 | VALID | F² = F′Q + R; the resultant identity and Lemma 2.6 exclude blow-up; F_β stays centred and monic; continuation to ξ ∈ 𝕋 with ξv_j ≠ 1; injectivity of the source flow. |
| Lemma 3.4 | VALID | Convergence on bounded sets by Crofton; the tail bound (derivative of −ρ^{−x}√(1 − ρ²/4T²)) recomputed. Tested for n = 3, 4, 5: three to four digits at r = 0.9999. |
| Proposition 3.5 (the main inequality) | VALID | Degrees and leading coefficients of A_k, Parseval in β, equality of the leading singularities, Fatou for the positive part, O((1 − r²)^{1−x}) for the negative part (this is where Lemma 2.3 is used). Tested: section 8, place 1. |
| Corollary 3.6 | VALID | Integral formula for J(s), ∫k = log 2, J(x) + J(−x) > 8 log 2. |
| Lemma 3.7, Corollary 3.8, Remark 3.9 | VALID | Only (j, s) = (n, 0) contributes to w^{−n}; ΣC(b,k)² = Γ(1+2b)/Γ(1+b)²; H² = n/B(b,b) ≤ n/π. Coefficient identity tested to 10⁻¹⁴. |
| Lemma 3.10, Remark 3.11, Corollary 3.12 | VALID | (1 + iτr)/(1 − iτr), group law M_α∘M_β = M_{α+β}; the farthest pair keeps the other values on the short arc because γ < π/3. |
| Lemmas 3.13, 3.14 (circle against line, explicit error) | VALID | All constants re-derived: e, M, A, B_tail, the kernel K(v,m), the cancellation of the pair (0,n) on the straight rays, the Schur bound with 𝒯, the row 𝒜. Tested: section 8, place 2. |
| Lemma 3.15 | VALID | Expansions of R₅,…,R₈ checked symbolically, the elementary maximizations by hand. Numerical maxima 0.17678, 0.2612, 0.3498, 0.4799, against the bounds 1/(4√2), 0.27, 0.36, 0.53. |
| Lemma 3.16 | VALID | First variation gives ∫A₁ds = 0; orthogonality and Cauchy–Schwarz; the three groups of Laurent coefficients are disjoint. |
| Lemma 3.17 | VALID | Affine change of the target, the flow (c_β, d_β, ν_β), s_b² − b² = t_b, s_b(b+1) − 2b = 2t_b/b. Second-coefficient identity tested to 10⁻¹². |
| Proposition 3.18 (n = 5,…,8) | VALID | Lower bounds for ∣h_n∣ and ∣γ₂∣, the antipodal rearrangement, J_x, monotonicity in τ. The interval tests were redone with my own program. |
| Lemma 3.19 and the cell test | VALID | Discriminant = −27D and the phase expansion (3.51) checked symbolically; all second-derivative bounds (3.52) re-derived. |

### 3.3 Angular means, n ≥ 256, passage to the circle (Sections 4–6)

| Item | Verdict | What I checked |
|---|---|---|
| Identity (4.1) and Lemma 4.1 | VALID | Total variation of the argument; c_* = B(3/4,1/2)²/(2π) = 0.91389…; superadditivity; elliptic coordinates; 𝒞(t) ≥ 2t/(1+t+√t). |
| Lemma 4.2 | VALID | Rolle, Jacobian of the line parametrization, Fourier series of P_k, contour shift to ∣ω∣ = 0.9r, (1+c)/(4c²−c) = 95/117. Tested: section 8, place 3. |
| Lemma 4.3 | VALID | Moment recurrence by parts, Maclaurin's inequality, 33·9.2²/(2·223·213.8) = 0.0293 < 1/32. |
| Theorem 5.1 (n ≥ 256: Δ > (4/5)(d/2)^{1/n} for every line) | VALID | All four steps by hand. This part needs no computer. The 34 scalar inequalities of Lemma 4.3, Theorem 5.1, Lemma 6.1 and Propositions 6.2 and 15.1 were re-checked in ball arithmetic. |
| Theorem 5.2 (sharp asymptotic constant 2) | VALID | Not needed for Theorem 1.3; checked anyway. |
| Lemma 6.1, Proposition 6.2 (n ≥ 28) | VALID | All constants; concavity in δ reduces the test to two end points (margins 0.0032 and 1/180). |

### 3.4 First moments and degrees 28–255 (Sections 7–8)

| Item | Verdict | What I checked |
|---|---|---|
| Lemma 7.1 | VALID | Reduction to a disk average that increases with η². |
| Lemma 7.2 | VALID | Extreme points have at most three atoms; splitting into pairs; Σt_i/sin²(φ_i/2) ≤ 4/3. |
| Lemma 7.3 | VALID | Prefix bound A + 2A(h−1)/(m−h); piecewise linear majorant of y^q. |
| Proposition 8.1 | VALID | Zero counts at all derivative orders, interpolation bounds, recovery of Q′ from two heights, Rouché, all critical values in a disk of radius < 1. The scalar tests for all 228 degrees were redone by me. |

### 3.5 Degrees 15–27 and 9–14 (Sections 9–10)

| Item | Verdict | What I checked |
|---|---|---|
| Lemmas 9.1, 9.2 | VALID | Recursion for the coefficient caps, concave majorant, descent; every update uses earlier bounds only. |
| Lemma 9.3 | VALID | Companion matrix, nonnegative coefficients of 𝒱. |
| Lemmas 9.4, 9.5 | VALID | Gonçalves' inequality; collinearity gives ∣Σζ̄_i w_i∣ = ∣Σζ_i w_i∣. |
| Proposition 9.6 | VALID | Own computation, all 13 degrees. |
| Lemma 10.1, formulas (10.4)–(10.7) | VALID | The mean decreases outside the root disk; Re A > 1/2; Schwarz' lemma twice for A; the extra entry for the coefficient bands. |
| Proposition 10.2 | VALID | Own computation; strips for n = 9 with my own mesh. |
| Lemmas 10.3, 10.4 | VALID | Young and Cauchy–Schwarz steps; numerical maximum of ∣R₉∣ is 0.6533 < 0.9. |
| Proposition 10.5 | VALID | Own interval tests for all 19 degrees. |

### 3.6 Degrees 8, 7, 6, 5, 4 (Sections 11–15)

| Item | Verdict | What I checked |
|---|---|---|
| Lemma 11.1, Proposition 11.2 (n = 8) | VALID | Own caps and own strips: area ≥ 0.8438 (needed 0.78). |
| Lemma 12.1 (n = 6, 7) | VALID | Own cover of the phase domain; all 128 entries of the table confirmed. The author's terminal trees were also verified with my evaluator (complete, the same leaf numbers as in the paper). |
| Proposition 12.2 | VALID | Three tests for a nonreal pair, the signed test, the paired heights h and −h, the symmetries. Own computation. |
| Proposition 13.1, Lemmas 13.2, 13.3; Section 14 (n = 5) | VALID | Formulas (13.7), (13.8) verified; own covers. |
| Lemma 15.2, Proposition 15.1 (n = 4) | VALID | Parametrization of the four branches; own cover; all scalar inequalities. |

### 3.7 Equality (Section 16)

| Item | Verdict | What I checked |
|---|---|---|
| Lemma 16.1 | VALID | Flow ẇ = Π(w − v) over the critical values on 𝕋; the lift is conformal near the lemniscate; the Laplacian of the length is ∫∣V′∣²ds > 0 when some critical value is off 𝕋, because V = −R_p/p′ then has a pole. So **every** maximizer has all critical values on 𝕋. |
| End of the proof | VALID | Each degree comparison excludes two different critical values for every such maximizer; Lemma 2.6 gives the form. |

### 3.8 Degree 3 (Dahlke)

VALID. Normal form p_φ = z³ − 3c²z − cos φ with 2c³ = i sin φ, 0 ≤ φ ≤ π/2; the Chebyshev identity for T₃ and the Joukowski map turn {|p_φ| = 1} into two rays; the three-branch inequality (derivative of the sum of three square roots, recomputed); L(p_φ) ≤ (2/3)(ab)^{1/3}(K(a) + K(b)); K(c) < 8 for c ≤ 1/√2; the final bracket is at most −(50/7)λ² + (6/7)λ⁴ < 0. The inequality is strict for φ > 0, that is, for two different critical values on 𝕋. Numerical test at seven values of φ: consistent (for example φ = 1: 7.9874 ≤ 8.2985 ≤ 8.9247 < 9.1797).

## 4. The computer-assisted part

**Is it a finite rigorous check?** Yes. Each test is a strict inequality on a closed box, or a scalar inequality, with explicit bounds for truncation, interpolation and rounding. The author's programs use integers and rationals with outward rounding; one of the two programs for n = 5, 6, 7 uses floating point with a proved error allowance. There are two programs for almost every test. The covers start from the full closed domain, and every child box is accounted for.

**Do the programs prove what the paper needs?** Yes. I compared the formulas in the programs with the text (coefficient caps, descent, contour bound, variance, Gram ratio, discriminant, second-derivative allowances, cover logic, area tests). They agree.

**Re-run of the author's programs** (one process, Linux). All parts for n = 3, 4, 5, 8, 9–14, 15–27, 28–255, n ≥ 256 and both programs for n = 6, chart A, passed with the numbers printed in the paper. For n = 6, 7 I also verified his certificate files for all four charts (169 026 terminal boxes, complete subdivision, least margin 0.007) with my own evaluator; this replaces the run of his slow counter for chart 6B and for n = 7.

**My own programs** were written from the paper only: ball arithmetic for all scalar parts; double precision with safety terms far above the rounding error for the covers. Other meshes and other contour radii than the author's.

| Degrees | Statement | Result of my programs | Needed |
|---|---|---|---|
| 28–255 | Prop. 8.1 | all 228 degrees pass: min c = 0.0385 (n = 32), min Z = 0.0196 (n = 30), max V₀/(nr^{n−1}Z) = 0.0814 (n = 28), max Y₀ = 0.7065 (n = 31) | > 0, > 0, < 1, < 1 |
| 15–27 | Prop. 9.6 | worst n = 15: ∣𝒱∣/2 ≤ 0.93985, Gram ratio ≤ 0.83729; n = 16: 0.476, 0.415; n = 27: 0.004, 0.005 | < 1 |
| 10–14 | Prop. 10.2 | n = 10: 0.9304 and 0.9307; n = 11: 0.4853, 0.5038; n = 14: 0.103, 0.111 | < 1 |
| 9 | Prop. 10.2 | caps below the paper's; ∣𝒱∣/2 ≤ 0.9322; strip area ≥ 0.9931 | < 1; > 0.82 |
| 8 | Prop. 11.2 | caps below the paper's; ∣𝒱∣/2 ≤ 0.9632; strip area ≥ 0.8438 | < 1; > 0.78 |
| 7 | Lemma 12.1, Prop. 12.2 | covers complete (41 440 and 51 560 boxes tested in A and B); certified area ≥ 0.7432 (A), ≥ 0.7395 (B) | > 0.734 |
| 6 | Lemma 12.1, Prop. 12.2 | covers complete (25 272 and 37 568 boxes); certified area ≥ 0.7354 (A), ≥ 0.7343 (B) | > 0.73 |
| 5 | Lemmas 13.2, 13.3 | covers complete (6504 and 21 496 boxes; 65 657 nodes for the critical points) | — |
| 4 | Lemma 15.2 | area ≥ 2.501, 1.569, 1.561 on the three branches | > 1.45 |
| 4–14 | error of Lemma 3.14 on short arcs | 1.3562, 0.8581, 0.6802, 0.5230, 0.6840, 0.7505 for n = 4,…,9; ≤ 0.498 for 10–14 | < 1.45, 1.0625, 0.73, 0.734, 0.78, 0.82, 0.875 |
| 5–27 | interval tests in δ | all pass; smallest pointwise margins 0.0011 (n = 15), 0.0027 (n = 7), 0.0041 (n = 6), 0.0047 (n = 9) | > 0 |

The y-intervals that need the signed or the paired test are the same as in the paper (24–29 in 6B, 29–31 in 7A, 22–31 in 7B).

His scalar programs for the 32 y-intervals of each of the charts 6A, 6B, 7A and 7B all passed.

## 5. The formal proof

- Theorem `EHP.erdos_herzog_piranian`: for all n : ℕ and p : ℂ[X] with 1 ≤ n, p monic, natDegree p = n, one has μH[1]{z : ‖p(z)‖ = 1} ≤ μH[1]{z : ‖zⁿ − 1‖ = 1}, and equality holds iff p = (X − C z₀)ⁿ − C(exp(θi)) for some z₀ ∈ ℂ, θ ∈ ℝ.
- I read the statement and all definitions it uses. They are library notions only (monic, degree, evaluation, norm, one-dimensional Hausdorff measure on ℂ, which is arclength here without an extra constant). So the statement is the conjecture. A second theorem gives the version with frontiers and real numbers, and a third one shows that the lengths are finite. A public collection of formal problem statements contains the same inequality.
- The development also contains the central analytic statements of the paper as separate theorems: Proposition 3.5 (`mobius_boundary_mass_bound`), Corollary 3.6 (`universal_length_comparison`), Theorem 5.1 (`large_affine_line_deficit`), Lemma 16.1.
- Published axioms: propositional extensionality, choice, soundness of quotients. My scan of the 4708 source files finds no placeholder, no extra axiom, no evaluation outside the kernel and no code that adds declarations behind the kernel.
- Independent compilation: a third party compiled the pinned commit `f40d41fa` in a public build service on November 28, 2026 (8447 modules, about 8.6 machine hours), and the log prints the same three axioms. I read the configuration and the log. I did not compile the project myself (15–20 processor hours).
- The formal proof covers all degrees n ≥ 1, including n = 3 and the reduction to critical values on 𝕋. So it does not depend on Dahlke's preprint.

## 6. Fixes

No mathematical repair is needed. Remarks for a referee (none affects the proof):
1. The motion of critical values in Eremenko–Hayman, Lemma 5, uses an open–closed argument that is not written out; Lemma 16.1 makes it unnecessary for Theorem 1.3.
2. (3.52): the constants 16/3 in U_α and 4 (first term of U_β) are not sharp (8/3 and 2 suffice); harmless.
3. Proposition 3.5: one line on the measurability of ξ ↦ Δ(F_ξ, 𝓛_ξ) would help (it is a limit of continuous functions).
4. In degrees 6 and 7 the certified margins over L₆ = 0.73 and L₇ = 0.734 are small (0.0002–0.004), but the smallest deficits that I could find are more than three times larger (section 8, place 5).
5. A misprint in the introduction ("correponding").

## 7. Provenance and reception (December 21, 2026)

- arXiv: v1 only, no withdrawal, no comment on an error. No published objection found (web search, the discussion page of problem 114 on the Erdős problems site, public code repositories).
- The Erdős problems site: the main text credits only Tao's theorem for large n, the public data file still has the old status, and the last comment is from September 2026. The page has a heading "Recent developments" whose content I could not read.
- A. Eremenko's list of unsolved problems (web page, read today; found through the first check) says that the problem is solved completely by Teng Zhang with automated assistance. The disclosure in the paper is narrower (section 1). Eremenko is thanked in the paper and, according to the first check, has joint preprints with Zhang, so this is not an independent report.
- Other work of 2025–2026 on the same conjecture: T. Tao, arXiv:2512.12455 (all large n; the threshold is effective but not computed; J. Anal. Math., to appear). Dahlke (n = 3, May 2026). A second write-up for n = 3 with a formal development whose hypothesis is reported to be false (not used here). A computer search for 3 ≤ n ≤ 14, withdrawn by its author on October 1, 2026, because its bounds were not rigorous. Research notes on n = 3, 4 on a problem website (cited by Zhang). None contradicts Theorem 1.3.

## 8. The five places where an error is most likely, checked a second time by another method

**Attempt to refute.** About 1400 polynomials of degree 3–10 with critical values on 𝕋 (random, clustered, two clusters), followed by local ascent: the ratio ℓ(p)/ℓ(zⁿ − 1) is always below 1 (largest values 0.9916, 0.9504, 0.8969, 0.8583, 0.7955, 0.7153, 0.6092 for n = 3, 4, 5, 6, 7, 8, 10). It comes close to 1 only when the critical values merge.

**Place 1: Proposition 3.5 (everything rests on this inequality and on the constant U_n).** First check: derivation. Second method, twice:
- For p₀ = zⁿ − 1 the flow is explicit: F_β = zⁿ − 1/(1+β), Φ_β′ = (1+β)^{−2x}(1 − βzⁿ/(1+β))^{−1−x}. So the identity can be tested without any limit theorem: ⟨∫∣Φ_β′∣ds⟩ = (1 − r²)^{−x}ℓ(p₀) (nine digits for n = 3, 4, 7, 20), and Σ_{k≥1}𝓔_k = U_n − ℓ(p₀) exactly.
- For four other polynomials I computed all terms separately. The sum ℓ(p) + Σ𝓔_k + ⟨Δ⟩ is 9.8390 (U₃ = 9.8398), 11.749 and 11.736 (U₄ = 11.7643), 13.688 (U₅ = 13.7169); the tail of Σ𝓔_k is extrapolated. The inequality holds and the constant is right.

**Place 2: Lemma 3.14 (longest estimate, many constants).** First check: derivation. Second method: direct quadrature of the three differences for random F at the τ₀ of the paper. The true total error is at most 0.0071, 0.0050, −0.0009, −0.0036 for n = 4, 5, 6, 8, against the bounds 1.356, 0.858, 0.680, 0.684. Each of the three pieces is below its own bound. The lemma is far from sharp, so a small slip in a constant would not matter.

**Place 3: Lemmas 4.2 and 10.1 (differentiation changes the target angle; used for all n ≥ 8).** First check: derivation. Second method: for (m, k) = (3,2), (4,3), (5,2) I counted real zeros of the differentiated slices on a grid of 10⁶ lines and compared with the area integral (4.6): 1.2457/1.2460, 3.3765/3.3818, 3.4189/3.4193. The angular mean of directly computed deficits equals U(G). The final inequalities hold in all of 240 random cases for n = 6, 8, 10, 12.

**Place 4: reduction to critical values on 𝕋 and the equality cases.** Two different proofs exist and both are correct: quasiconformal motion plus subharmonicity (Eremenko–Hayman) and the explicit polynomial flow (Lemma 16.1). Numerical test of the Laplacian formula: 0.16633/0.16639, 0.6028/0.6026, 0.5127/0.5115 for n = 3, 4, 5.

**Place 5: the finite certificates with small margins (n = 6, 7, 10, 15, 28–32).** First check: my own programs. Second method:
- The certified bounds are far from the true values. Direct minimization of Δ over polynomials with collinear critical values of diameter 2 found nothing below 1.78 (n = 4), 2.00 (n = 5), 2.5 (n = 6), 3.3 (n = 7), 4.1 (n = 8), 5.9 (n = 9), 6.9 (n = 10), against the certified 1.45, 1.0625, 0.73, 0.734, 0.78, 0.82, 0.875. In 1200 random tests of Lemmas 12.1 and 13.2 the true deficit is at least 4 times the bound.
- For 15 ≤ n ≤ 31 the estimates of Section 10 can replace those of Sections 9 and 8. They give ∣𝒱∣/2 and Gram ratio below 0.035 for n = 15 and below 0.002 for n = 28,…,31, instead of 0.94 and the narrow tests of Section 8 (I ran n = 15–20, 24, 27–31).
- The criterion of Section 8 also holds for n = 256,…,329, 400, 512, 700. This confirms the beginning of the range of Theorem 5.1 by another method.

**Open doubts.** None about the mathematics. Formal reservations: the paper is not refereed; I did not compile the formal proof myself; my covers for n = 4–7 use double precision with safety terms (the author's covers use exact integers).

## 9. Comparison with the first check

First check: `catalog/recheck/sweep2_E2.md`, block N153 (opened only after the verdict above was saved).
- Same conclusion on the match: Theorem 1.3 is the conjecture, for all n, with the equality cases; the formal statement is the same.
- Its verdict is "CLAIMED, change to SOLVED (preprint) proposed". It did not check the proof, and its own compilation of the formal proof was stopped after 395 of 4708 modules without a failure. The present check supplies what was missing: the line-by-line check of the human part, the audit and re-implementation of the computer part, and the check of the case n = 3.
- It found two things that I had not: the entry in Eremenko's problem list (now confirmed, section 7) and the priority for n = 2: Wang Chunjie, Acta Math. Sci. (Chin. Ed.) 18 (1998), no. 3, 297–301, Zbl 0926.31001, one year before Eremenko–Hayman. It also gives Wang–Peng (2006) for the family zⁿ + c. I did not open these two papers.
- No contradiction between the two checks.

## 10. Proposed text for the sheet

Status line: *Literature status: SOLVED (affirmatively, in every degree; unrefereed preprint, proof checked by this project).*

> **Solution.** T. Zhang \cite{Zh}, Theorem 1.3 (arXiv:2611.12830v1, November 9, 2026, 63 pp., unrefereed): for every n ≥ 1 and every monic p of degree n, |L_p| ≤ |L_{p₀}|, with equality iff p(z) = (z − z₀)ⁿ − e^{iθ}. Method: Möbius motion of all critical values of a maximizer until the unit circle becomes a line, a sharp mass inequality, and lower bounds for the number of missing real zeros; analytic for n ≥ 256, rigorous finite computations for 4 ≤ n ≤ 255; n = 3 uses \cite{Dah}. The proof uses the local maximality of zⁿ − 1 from \cite{FN} and the extremal polynomials of \cite{EH}. A formal proof of the exact statement (standard axioms only) is public \cite{ZhF} and was compiled by a third party. This project checked the whole proof line by line and repeated all computations for 4 ≤ n ≤ 255 with independent programs (December 21, 2026). Earlier: n = 2 by Wang \cite{Wa} and Eremenko–Hayman \cite{EH}; all large n by Tao \cite{Tao}.

Bibliography entries:
- `\bibitem{Zh}` T. Zhang, *A proof of the Erdős–Herzog–Piranian lemniscate conjecture*, arXiv:2611.12830v1 (2026), doi:10.48550/arXiv.2611.12830.
- `\bibitem{ZhF}` T. Zhang, *Polynomial lemniscate verification*, computational supplement and formal proof, public code repository zhangteng2000/ehp-lemniscate-verification-20261108, commits ca8c451b (November 9, 2026) and f40d41fa (November 24, 2026).
- `\bibitem{Dah}` B. E. Dahlke, *The cubic Erdős–Herzog–Piranian lemniscate inequality*, preprint, Zenodo (2026), doi:10.5281/zenodo.20318611.
- `\bibitem{Wa}` Wang Chunjie, *The arc length of the lemniscate |w²+c| = 1*, Acta Math. Sci. (Chin. Ed.) 18 (1998), no. 3, 297–301, Zbl 0926.31001 (reference taken from the first check).

Sentences of the present sheet to remove or change: "n₀ effective but not computed" is no longer relevant for the status; "no expert assessment has been recorded" is outdated; the formal proof is by the author of the preprint, not by a third party (only the compilation is).
