Curated by Paata Ivanisvili

# Paper audit 3.1 of `paper/central-section-perimeters/main_v2.tex` (version 2)

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 5.** (22 December 2026, PT)
All proofs are complete and correct. The five fixes concern wording, one missing reference and one symbol; no theorem and no step of a proof changes.

| File | md5 |
|---|---|
| `main_v2.tex` (audited; the same at the start and at the end) | `7ba1fb86f93c93a7946286742697f746` |
| `main_v2.pdf` (24 pages) | `e5d64bfedebc0bc171fbc8b9644bc472` |
| `code_audit3_1/fixes.diff` (M1 to M5) | `45299db95b4460a8256406dad3e6344d` |
| `code_audit3_1/optional.diff` (one new remark, see Section 7) | `eddbb44c3fe0f3cfc7cd102ba484b8b4` |

Both diffs are for `patch -p1` in the folder of `main_v2.tex`; `optional.diff` comes after `fixes.diff`. The patched copies were compiled three times: 24 pages, no warnings, no overfull or underfull boxes, no undefined references.

What was done: every proof was read line by line and recomputed by hand, first the parts that are new in the text, then Theorems 1 to 3 and Proposition 8.13, then the parts from version 1.1. The numerical checks in Section 6 are evidence only. The report of the second auditor was not opened.

## 1. Results of the proof check

"One reader" means: before this audit only the writer had seen the text of this proof.

| Statement | Seen before | Result |
|---|---|---|
| **Lemma 8.5** (quadratic term, for Lipschitz f) and the sentence on smooth f after it | one reader | proof complete and correct |
| **Lemma 9.3** (inequality in one variable) | one reader in this form | proof complete and correct |
| **Section 7**: averages over rotations and (7.4), Lemma 7.5, Lemma 7.9 with the multiplier λ_j, Lemma 7.17, end of the proof | text: one reader; method: author and one reader | proof complete and correct |
| **Remark 9.7** and its use in open question (1) | one reader | proof complete and correct |
| Lemmas 3.5, 3.7, 4.1 with the constants 1.55, (4√3π)^{1/2}, 0.2083, and the constant 1/3 in Theorem A | one reader in this form | proof complete and correct |
| Corollary B.1(a), short proof | was a remark in version 1 | proof complete and correct |
| **Theorem 1**, with the statement on i-dimensional sections | two proofs, both audited | proof complete and correct |
| **Theorem 2** (Lemmas 8.1, 8.3, 8.7, Proposition 8.8) | author and one reader | proof complete and correct |
| **Proposition 8.13** | author and one reader | proof complete and correct |
| **Theorem 3**, (1.1) = Proposition 9.6, Lemmas 9.1, 9.4, 9.8 | two proofs, both audited | proof complete and correct |
| Theorems A, B, B′, C, Corollaries A.1, A.2, B.1(b), Lemma X, Remarks 3.6, 4.2, 5.10, 6.3 | version 1, two paper audits | proofs complete and correct |

## 2. The parts that are new in the text

**Section 7.**
- (7.2), (7.3): 1+G² ≤ ((1+ε)/(1−ε))² gives G² ≤ 4ε/(1−ε)², so G ≤ 3√ε. With ν″+ν ≥ 0 one gets z″ ≤ 1+z′².
- (7.4): an average of norms over rotations is a norm, and N_δ is smooth because the derivative can be moved to χ_δ. The gradients converge in L² by continuity of rotations; max N/min N < 1.06.
- Lemma 7.5. (a) t = G/4 gives 2‖z‖_∞ ≥ G²/16. (b) The constant is 2(n−1)+3·2 = 2n+4. (c) is proved first for the bodies K_δ, for which |∇ log ρ| ≤ 2G ≤ 1; then δ → 0 for fixed h.
- Lemma 7.9. The multiplier: the mean of e^{ijφ} log|cos φ| over φ is −(−1)^{j/2}/j, so λ_j = ((−1)^{j/2}/j)∫_S ϱ^j, and with ∫_S ϱ^j = |S|Γ(1+j/2)Γ(n/2)/Γ((n+j)/2) this is the printed value. Hence |λ_j| ≥ c j^{−n/2}, and Ω costs finitely many derivatives of m. In the proof of (7.11) the truncated integral is bounded uniformly: for |t| ≤ a by ∫|Ω| log(1/|⟨ω,u⟩|); for a < |t| ≤ b after a constant is subtracted, because ∫Ω = 0; for |t| > b it is 0. The three regions of the estimate are correct; the shift of the domain in (iii) changes it only near |y′| = 3 and near |y′| = b, where the kernel has bounded mass.
- (7.12): the invariant measure on orthogonal pairs, (7.7) and (7.8) give exactly the printed terms, with the coefficient n−2 of ζ|∇z|².
- Lemma 7.17. The second x-derivatives of Z are not bounded by Lemma 7.9. The proof does not use such a bound: Δ_x Z occurs only under the integral and is removed by the divergence formula. The limit of the bodies K_{δ′} is taken with g fixed.
- End: −1 + 1/(8n) + (n−1)/(2n) + 1/2 = −3/(8n).

**Lemma 8.5.** With 𝒞b = φ (n = 3): ∫H(Δφ+2φ) = ∫H·Rb = ∫RH·b, and (7.7) turns ∫_{C_x} b(u)⟨∇f,u⟩² into ∇²φ(∇f,∇f)+φ|∇f|². Only f Lipschitz is used. For smooth f, Bochner's formula with Ric = 1 gives the determinant form.

**Lemma 9.3.** Series and signs recomputed. Values: 16·8a(−1/4) = 5.5907, 4b(−1/4) = 0.1936, 8a(−s₀)/s₀² = 1.16567, b(−s₀)/s₀ = −0.64526, (8+8v₁−6v₁²)^{1/2} = 3.2232, |b(v₁)|/v₁ = 2.8479.

**Remark 9.7.** (8a−b²)/v² → 7, so 8a−b² ≥ cv² on J. The difference of the two sides of (9.5) is 2(μ+b/4)²+(8a−b²)/8 ≥ 4c′(v+μ)². The factor 1−c′ in the mean of e^{−2v} becomes 1−c′/2 by the inequality of the arithmetic and geometric mean, and c₁ = c′/4 follows. Numerically c′ = 0.0246, c₁ = 0.0061; this agrees with the computer-assisted variant with 1/200 in the target.

**Constants of Sections 3 and 4.** B(2) = 1.549899 ≤ 1.55 (the margin is only 0.0001, but it is a proof); 0.2+|(0.0049, 0.0065)| = 0.20814 ≤ 0.2083; 2π√1.55·0.2083 = 1.6294; (4√3π)^{1/2} = 4.6653; 1/3.03 < 1/3.

## 3. Theorems 1 to 3 and Proposition 8.13: the delicate places

1. *Proposition 8.8(b), scaling.* With f_k = λ_k²F_k and the metric divided by λ_k², the terms fΔφ, |∇f|²Δφ, ∇²φ(∇f,∇f) and GΔφ all have the same order, and fφ, |∇f|²φ have an additional factor λ_k². The limit is ΔF = det D²F, that is det D²V = 1.
2. *Lemma 8.7.* Only ΔV ≥ 2 as a measure and the growth of the means are used. The absolutely continuous part has trace ≥ 2 because its determinant is 1, and the singular part is non-negative.
3. *Contradiction.* The V_k are differentiable at 0, their limit has gradient 0 there, so ∇V_k(0) → 0 by convexity; F_k(0) is bounded, so the term F_k∇w_k tends to 0.
4. *Order of the constants in 8.6:* η, then k(η) and ε(η), then C₄, then ε₀. Correct.
5. *Maximal function.* The exponent 3/2 inside leads to the maximal theorem with exponent 4/3 > 1. Correct.
6. *Proposition 8.13.* g vanishes at the ends of the arc over a facet, and there the first body has a segment. So the first-order terms cancel. For small h the cone lies above the spherical part.
7. *Lemma 9.1.* β(0.54) = −0.00548 and r(0.54) = 0.5778 > 0.57.
8. *Theorem 3, second part.* L_j contains a fixed ball for large j, so L_j° → K°, and zonoids are closed under limits. Then Theorem 1 with n = 3 is used.

## 4. MINOR issues (old text occurs once in each case; all in `fixes.diff`)

**M1. Theorem 3, second statement: ambiguous.** "Some body with this property" can be read as "some body with constant section perimeters"; that would be a different and open statement. The abstract, the sheet N114 and the proof have the right meaning.
- Old: `Moreover, there is $\eps'>0$ such that $K=B$ for every origin-symmetric convex body $K\subset\R^3$ with $\per_K\equiv2\pi$ whose Hausdorff distance from some body with this property is at most $\eps'$.`
- New: `Moreover, there is $\eps'>0$ with the following property. If $K\subset\R^3$ is an origin-symmetric convex body with $\per_K\equiv2\pi$, and if the Hausdorff distance of $K$ from some origin-symmetric convex body whose polar body is a zonoid is at most $\eps'$, then $K=B$.`

**M2. Open question (1), last sentence: says more than is proved.** For general star bodies with C¹ radial functions the question is open (the sentence before says so), so one cannot say that the answer depends on the regularity.
- Old: `By Theorem~\ref{thmC} the answer depends on the regularity if convexity is not assumed.`
- New: `For star bodies with Lipschitz radial functions the answer is negative by Theorem~\ref{thmC}.`

**M3. Open question (3), first sentence: not exact.** For two-dimensional sections in ℝⁿ, Theorem 3 gives a result without closeness to a ball at once (see Section 7). The sentence is meant for hyperplane sections.
- Old: `For $n\ge4$ we have no result for bodies that are not close to a ball, and no analogue of Theorem~\ref{thm2} for the surface areas of central hyperplane sections.`
- New: `For $n\ge4$ we have no result on the surface areas of the central hyperplane sections of bodies that are not close to a ball, and no analogue of Theorem~\ref{thm2} for these areas.`

**M4. Section 1.6: the theorem of Jörgens has no reference.** The form for generalized solutions in the plane is in the paper of Jin and Xiong (opened: arXiv:1211.6183, Theorem 1.1, case α = 0).
- Old: `one can use the theorem of J\"orgens on entire solutions of $\det D^2V=1$ in its form for generalized solutions.`
- New: `one can use the theorem of J\"orgens \cite{Jor54} on entire solutions of $\det D^2V=1$ in its form for generalized solutions, see \cite[Theorem~1.1]{JX14} with $\alpha=0$.`
- New entries before `[Kol05]`: `[JX14]` (Comm. Partial Differential Equations 39 (2014), 306–320) and `[Jör54]` (Math. Ann. 127 (1954), 130–134); data from Crossref.

**M5. Remark 4.2: w₀ has two meanings.** In (2.3) and Section 3 the numbers w_a are the Wallis numbers, and w₀ = 1. In the remark the weight is now called W₀, like W in Lemma 2.5 (two places).

## 5. Literature, credits, form

**Quotations and theorem numbers** (sources opened for this audit unless stated otherwise):

| Source | Compared | Result |
|---|---|---|
| ANRY23 (both copies of the authors' preprint) | Problems 3 and 4 and the sentence after Problem 5 on p. 22; closeness in the Hausdorff distance in §2; pages 445–468 | word for word, correct |
| Rus08 (thesis) | Conjecture 2 (origin-symmetric convex bodies, 2 ≤ k ≤ n−1); Theorem 7 | correct. The thesis also quotes Gardner's problem with "centered convex bodies"; this supports the first sentence of §1.1 |
| Yas10 | §1, quotation and the report on HNRZ; theorem for 2 ≤ k ≤ n−1 | correct |
| RYZ13 | §3, Question 1 and the report on HNRZ | correct |
| RY13 | Theorem 2.4 | correct |
| Gar26 | report on Problem 7.6, last sentence and HNRZ | word for word, correct |
| ANRY21 | §6 (Lemmas 1 and 2, Corollary 1: convexity and maximal function); §7 (multipliers tend to 0) | the credit is exact |
| He26 | abstract and Theorem 1; the repository answers "410 Gone" for the DOI | correct, "record removed" is true |
| NU (current version compiled) | Theorems 1 and 2, Lemma 2.3 | numbers and content correct |
| DLMF 14.5.1 | consequence used in Lemma 3.4 | verified exactly for l ≤ 40 |
| Bol69 | abstract: Z is a limit of sums of segments if and only if its polar body is a central section of the unit ball of L¹ | supports the sentence after Theorem 3 |

Not opened by me: Gar06 (problem number, page and Corollary 7.2.7 agree with Yas10, RY13 and Rus08), Gar17 (quoted word for word in `AUDIT_paper_2.md`), HNRZ (unpublished; the paper says so), Str81, Kol05, Gro96, BtD85, EG92, Sch14, Ste93, Jör54. According to arXiv:1810.08105, Proposition 6.1, the isomorphism in Str81 is Lemma 4.3 there; the two citations could name it.

**Bibliographic data:** compared with Crossref for ANRY21, ANRY23, Bol69, BtD85, Gar06, Gro96, Kol05, RY13, RYZ13, Ste93, Str81, Yas10: correct.

**Priority.** Four searches (22 December 2026) found no earlier or competing result for Theorems 1 to 3. "New as far as we know" is fair. The credits to Rusu, to HNRZ (with "we have not seen it") and to ANRY21 are fair.

**Claims.** Apart from the sentence in M2 nothing goes beyond the theorems. The claims agree with the sheets N114 (Theorems 1 to 3 have the same numbers) and N115. The abstract says that the question is open for a general convex body.

**Form.** The title is accurate and should stay, because other texts cite it; it does not claim too much. First line under the title, author line and `pdfauthor`: exactly `Curated by Paata Ivanisvili`. The disclosure sentence stands exactly once, word for word, in an unnumbered subsection Acknowledgments. No internal vocabulary. All bibliography entries are cited.

## 6. Numerical checks (`code_audit3_1/`, evidence only)

| Script | Result |
|---|---|
| `check_lemma_3_4.py` | Lemma 3.4 exactly (rational arithmetic) for l ≤ 40 |
| `check_sections_3_4.py` | T_l ≤ B(l) for l ≤ 400; the largest T_l there is 1.09033; Lemma 4.1 on a grid: 0.2037 ≤ 0.2083 |
| `check_section_7.py` | λ_j with zonal harmonics for n = 3, 4, 5, 6, 7, 10 and j = 2, 4, 6, 10: 25 digits; (7.7), (7.8): 15 digits; (7.12) for n = 3 with functions that are not zonal: 13 digits |
| `check_section_8.py` | (8.6) for a function f with ridges (only Lipschitz): 3 digits, limited by the quadrature; Proposition 8.13: ‖E‖_{H^{1/2}}/h² and ‖ρ₂−ρ₁‖/h converge as h → 0 |
| `check_section_8b.py` | (8.4) on 20 great circles: relative error 3·10⁻⁷; (Δ+2)H = \|∇f\|²−det ∇²f: 12 digits |
| `check_section_9.py` | Lemma 9.3 on 40000 points, smallest (8a−b²)/v² = 0.749 at v = log 0.57; (P3) for 20000 polygons in closed form: 2·10⁻¹²; Lemma 9.4 for 15965 polygons: largest quotient 0.722 < 1; formula of Lemma 9.8 for three zonotopes: 5 digits |

The writer's three scripts in `code_v2/` were run again; the output is identical to the stored files.

## 7. Optional addition (`optional.diff`): one author only, needs a second check before it is used

*If K ⊂ ℝⁿ, n ≥ 3, is an origin-symmetric convex body whose polar body is a zonoid, and if all sections of K by two-dimensional linear subspaces have the same perimeter, then K is a ball.*
Proof. Let L be a three-dimensional subspace. The polar body of K∩L in L is the orthogonal projection of K° to L. This is a zonoid, because projections of limits of sums of segments are limits of sums of segments. By Theorem 3, K∩L is a ball, with centre 0 by symmetry. Any two points of the unit sphere lie in a common L, so ρ_K is constant. ∎

The text is one sentence with this proof after the examples that follow Theorem 3.

## 8. For the merger

1. Apply `fixes.diff`; M1 is the only fix in the statement of a theorem.
2. The companion paper cites Theorems A and C and Corollaries A.1 and B.1 of version 1.1 and Theorems 1 and 2 of the sheet N114. All of them have the same numbers in version 2.
3. After the merge the lines on this paper at the end of the sheets N114 and N115 need the new number of pages and the new content.
