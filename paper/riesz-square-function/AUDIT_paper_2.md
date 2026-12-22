Curated by Paata Ivanisvili

# Paper audit 2: `paper/riesz-square-function` (N037, N041, N045, N050, N056)

22 December 2026, 03:49–04:24 PT. Audited: `main.tex` md5 915cce38f10b568d82267c5c3ea8d36e (22 pp., unchanged at the end). The files of the first auditor were not opened.

## 1. Verdict: ACCEPT WITH FIXES (0 FATAL, 1 MAJOR, 3 MINOR)

**All theorems are correct as printed, and all proofs are complete.** I derived every step again by hand. The major point is not an error of a proof: the sentences that call pairs *open* have been overtaken today by another target of this project (M1). The fixes are in `code_audit2/fixes.diff` (F1–F3); two optional diffs belong to M1 and to further credits. All combinations were compiled three times: 22 pp., no warnings.

## 2. Issues

**M1 (MAJOR; a decision of the coordinator is needed). The list of open pairs is out of date.** The abstract and Sections 1.4 and 1.8 call all pairs with d ≥ 12 and s_d < s < d−s_d open, with (n,d) = (6,12) as the first integer pair. This agrees with the literature and with the five sheets.
But today the target `riesz-null-forms-integer` has received a hostile audit (VALID, final 04:17 PT) and a blind reconstruction (VALID) for every s ≤ 13 in every dimension, every s if d ≤ 50, and d−s ≤ 3. (Its `AUDIT.md` is not written yet. I read only the statements and the verdicts and did not check its proofs.) With it (6,12) and all other pairs with d ≤ 50 are settled. The same target shows (audit and blind reconstruction: VALID) that kernels of this kind cannot give all pairs, for example not (31,91), (61,97), (101,202).
So the paper must not appear with these sentences. Two ways:
- (a) *Recommended:* insert the larger range at the place named in `STATUS.md` ("INSERTION POINT"). I checked the claim made there: of the added kernel, Sections 5–9 use only continuity, symmetry in y and z, the vanishing vertex sum and the bounds (2.1), (2.2); of the multipliers only formula (1.5), b_l ≥ 0 and lower bounds as in Lemma 4.5. This is right. Theorem 1.7 must then be stated with the new kernel, and the last paragraph of Section 1.8 (F1) has to be rewritten accordingly.
- (b) If the larger range becomes a paper of its own: `code_audit2/optional_range.diff` replaces "open" by "not covered" in the four places. This wording is true in any case.

**F1 (MINOR, must be changed). Section 1.8, last sentence.** "One can add to B_x other kernels whose integrals over all triples vanish by antisymmetry … It is open whether one can obtain in this way, for all 1 < s < d, a form that is non-negative for every x." As printed this has a trivial answer: yes. 2(s−1)K(x−y)·K(x−z) − B_x(y,z) is a sum of kernels that are odd under x ↔ y or x ↔ z, and the form of 2(s−1)K(x−y)·K(x−z) is 2(s−1)|K∗μ(x)|² ≥ 0.
What the proofs need is more: non-negativity for every x *and* the bounds of Lemma 2.1 (this kernel violates (2.2)) *and* multipliers bounded below as in Lemma 4.5. The new text says this and leaves open or not open unsaid. (Checked in `check_trivial_form.py`.)

**F2 (MINOR). Section 1.1 does not state the question that Theorem 1.4(c) answers** (N045): whether a measure μ ≠ 0 without atoms and with H^s(supp μ) < ∞ can have a bounded s-Riesz transform. It was open for s ∈ (1,d−1)∖ℤ: [JN19, Section 1.3] ("even showing that this qualitative property holds remains an open problem") and [ENV14, Section 22]. One sentence added.

**F3 (MINOR, credit). Section 1.7.** Ruiz de Villa and Tolsa (Indiana Univ. Math. J. 59 (2010), 115–130) proved for all non-integer s that the principal values of R^s(H^s|_E) cannot exist almost everywhere. It is the counterpart of [Tol08], which is cited. Sentence and reference added.

*Optional* (`optional_credits.diff`): three-point kernels that are positive definite in two points for every fixed third point are a known tool (Bachoc–Vallentin 2008; Bilyk, Ferizović, Glazyrin, Matzke, Park, Vlasiuk 2022); Tolsa's proof through the bilateral weak geometric lemma in codimension one (arXiv:2509.26547). Not in a diff: [MPV05] is also arXiv:math/0411441 (p. 217 is a page of the published version); step 3 of Lemma 6.1 is known in geometric measure theory as "cone splitting"; the quotation from [JN16, p. 3] corrects a misprint of the source ("condion").

## 3. The statements

"New" = marked in `STATUS.md` as not checked before, or checked by fewer than two readers.

| Statement | Correct | Proof |
|---|---|---|
| Theorem 1.1: identity (1.4), diagonalization (1.5) | yes | complete |
| Lemma 2.1; change of sign of B_x at the end of Section 2 (new) | yes | complete; both limits recomputed: s+1 and −½(s²−s+2) |
| Lemma 3.1; (3.7); the sentence after (3.7) (new) | yes | complete |
| Theorem 1.2, Lemmas 4.1, 4.2, Propositions 4.3, 4.4, for all real s and all d | yes | complete |
| Corollary 1.3 and the numbers after it | yes | complete; recomputed in interval arithmetic |
| Lemma 4.5, also in the case of equality in (1.6) | yes | complete |
| Propositions 5.1, 5.2, 5.3; Theorem 1.7(a), (b) | yes | complete |
| Lemmas 6.1, 6.2, Proposition 6.3 (new form); Theorem 1.4(a) | yes | complete |
| Propositions 6.4, 6.5 (new: the limit exists, no additive term); Remark 1.5 | yes | complete |
| Lemmas 7.1–7.3; Theorem 1.4(b), (c) (new: without "finite"), (d) | yes | complete |
| Proposition 8.1, Lemma 8.2; Theorem 1.6(a), (b), (c) | yes | complete, with the quoted theorems |
| Section 8.3: second proof of 1.6(a), reduction for bounded supports | yes | complete |
| Section 10, s = d−1 | yes | complete |

## 4. Remarks on the main steps

1. *Identity.* p^{−s−1}(r^{1−s}−q^{1−s}) is odd under x ↔ y, the second fraction under x ↔ z; the other two terms give 2(s−1)∫|K∗μ|²dμ. Majorant: products of two different numbers among p^{−s}, q^{−s}, r^{−s}.
2. *Lemma 3.1.* λ = γ₀(a₁)γ_l(a₂)/γ_l(a₁+a₂) with a₁ = d+1−s, a₂ = s+ζ; all three exponents have real part in (0,d) exactly for −s < Re ζ < −1. Continuation: for l = 1 the pole at 0 is cancelled; for l = 0 the subtraction |z|^{1−s} gives the term −σ(S)/(1+ζ), whose continuation to Re ζ > −1 is the missing part of m₀. Re m_l(iτ) = c₀τ Im k_l(τ) gives (1.3).
3. *Sign.* Lemma 4.1 needs M = (s+1)/2 > 1 at l = 0, where a = −½; s > 1 is used here. In (4.3) the bracket vanishes only for l = 0. Lemma 4.2 is Chebyshev's inequality with strictly increasing g; so (1.6), an inequality between two integrals of ψ′, gives E_l > 0 for all l ≥ 0 and τ > 0. Proposition 4.4: E₀/η tends to minus the difference of the two sides, so b₀ < 0 near τ = 0, and the test function is non-negative.
4. *Equality in (1.6).* The next term is governed by ψ‴/ψ′, which is decreasing; so b₀ ≥ κ₀τ⁴ and two moment conditions for l = 0 suffice.
5. *Truncations.* U_δ is invariant under permutations and B_x is bounded there. On E_δ one has ½ ≤ p/q ≤ 2, so (2.1) applies: Λδ·Λδ^{−1}. Only growth is used. In Proposition 5.2 the sign b_l ≥ 0 is needed to pass from Cauchy sequences for Q_x to L²(b_l dτ); the average of |·|^{1−s} over a ball is finite because s−1 < d.
6. *Rigidity.* The moment conditions leave T_{lm}(φ) = c∫φt^{s−1} for l ≥ 2 and a possible logarithm for l = 0, which positivity excludes. So ν is homogeneous of degree s about every point of its support; the composition of two dilations is a translation.
7. *Absorption.* C₁, C₂ do not depend on A; W_δ < ∞ for every finite ν. For normal pairs with r ≥ Nδ all radii rt with 1/N ≤ t ≤ 1 are ≥ δ, as the definition of G′ requires.
8. *Without additive term.* If the Wolff energy is infinite, 1.4(a) gives the limit ∞. If it is finite, ∭|B_x|dν³ ≤ C∫W^ν dν, the two error terms tend to 0 by dominated convergence, and Fatou's lemma in (5.10) gives (6.6). Correct.
9. *Lemma 8.2.* The radius ϱ(x) exists because the lower density vanishes; θ(x,ϱ(x)) ≤ κ by continuity from the left; on (ϱ(x),2R) the weight is > κ, so ∫β² ≤ κ. The hypotheses of [EdNV25, Theorem 2.11, U)] hold with Γ = 0, M = κ, b = 2ⁿκ. Contradiction for small κ.
10. *T(1).* Theorem C has exactly the form used in [ENV10, (5.3)] with [NTV97,NTV03]: growth and ‖R_ε1_Q‖²_{L²(μ|Q)} ≤ Cμ(Q) for all cubes. The proof of 1.7(b) does not use the sign; the remark that the equivalence holds for all 1 < s < d is right.

## 5. Independent computations (evidence only; `code_audit2/`)

- `good_pairs.py`, own enclosure of the digamma function in interval arithmetic: D_d(d/2) < 0 for d ≤ 11 and D₁₂(6) = 0.01616… > 0, both closed forms of the paper confirmed; the list of integer pairs in Corollary 1.3 for all d ≤ 60, no difference; s₁₂ = 5.35471, s₁₃ = 4.58471, s₁₄ = 4.27603, s₁₅ = 4.08365, s₁₆ = 3.94750.
- `check_identity.py`: symmetrization on random triples (10⁻¹⁵); multipliers by quadrature of the kernel, from its definition, against (1.3): five pairs, l ≤ 3, four values of τ, largest error 4·10⁻⁷.
- `check_signs.py`: 0 < Θ_l < π in 700 random cases with good pairs, also close to equality; b₀ < 0 for six other pairs; b₀/τ⁴ → 0.1025 at s₁₂; the decay τ^{−(d+1−s)}; the closed form of Section 10 (10⁻³⁰).
- `check_ball.py`: for Lebesgue measure on the unit ball of ℝ³ and s = 1.4, 2, 2.6 both sides of (1.4), the right one by (2.3), agree up to 3·10⁻⁸; for s = 2 the formula of Section 10 gives 64π³/45 up to 6·10⁻⁸.
- `check_plane.py`, a test of the whole chain on a singular measure: for a 2-plane the density of the error term in (5.3), computed from the kernel, is 28.6926; the sum of squares (5.5), computed from the multipliers, is 28.6916 for d = 3 and 28.6918 for d = 4. This also confirms the remark after Proposition 6.4 that the error need not tend to 0.

## 6. The questions of the five sheets

| Sheet | Question | Answer in the paper, for good pairs |
|---|---|---|
| N041 | Wolff energy condition necessary; γ_{s,+} ≤ C·C_{2(d−s)/3,3/2}; bounded potential implies finite energy | 1.4(b), (d): all seven formulations |
| N045 | no bounded R^s_μ, no bounded potential, if H^s(supp μ) < ∞ | 1.4(c), (d): both forms, (d) without a growth condition |
| N056 | all homogeneous odd kernels bounded ⟹ Wolff condition | 1.4(b) with the kernels x_j/\|x\|^{s+1}; said in Section 1.4 |
| N050 | rectifiability of sets of finite measure | 1.6(b) |
| N037 | criterion for the n-dimensional Riesz transform | 1.6(c) and 1.7(b) |

The paper claims no more than the sheets, with one exception: Remark 1.5 (the limit exists, comparison without additive term) is only partly on sheet N041; its proof (Propositions 6.4, 6.5) is complete, see Section 3. The abstract and the introduction claim what is proved; every statement carries the restriction to good pairs.

## 7. Citations and novelty

**Opened and compared** (statement, hypotheses, numbering, quotations): [JNT18] (Theorems A–D, 1.1–1.3, 3.1, 3.2, (2.2), Sections 1.1, 1.6), [EdNV25] (Definition 2.5, Theorem 2.11), [AT15] (Theorems 1.1, 7.1), [GS19] (Theorem 1, Lemma 1), [JN16], [JN19] (Section 1.2, Theorem A.1, Lemma A.2), [JNRT20] (Theorems 1.1, 4.1, Lemmas 3.5, 3.6, C.2), [ENV10] (Sections 5, 11, Corollary 11.4), [ENV14] (Introduction, Section 22), [CPT16] (Introduction), [MV09], [NToV14b] (Main Lemma 2.1), [Tol15] (Theorem 2.5), [Tol26] (Section 4), [DT26] (Theorem 1.2), [MPV05] (Sections 1, 2), [UR26] (Section 1). Abstract and introduction only: [BC07] (authors' version), [Far99], [JNV13], [Vih96]. Abstract only: [Eil00], [MV09b], [Cao26], [CLL26], [Hof26], [HHM26]. All are described correctly.
In particular: Theorem 4.1 of [JNRT20] does give the comparison without additive term for d−1 < s < d (scale μ); [BC07] has both restrictions that Section 1.7 mentions. **Entry [39] = [UR26]:** Theorem 1.3 is as quoted, 2 ≤ n ≤ d−2, AD-regular measures only; sets of finite measure are not treated; title, dates, 56 pages and DOI agree with the record.
*Not opened:* the books, [DS91], [NTV97], [NTV03], [NV08], [Pra04], [Leg99], [MMV96], [Mel95], [MeV95], [NToV14a], [Tol99], [Tol08], [Wei99], [HW83]; what the paper takes from them agrees with the quotations in the papers above or on the sheets, or is standard (density theorems, Hecke's formula; Weiss' formula checked for homogeneous harmonic functions). Bibliographic data: 36 entries compared with Crossref, the preprints with arXiv, [39] with DataCite: no error. (Crossref gives no usable record for [MeV95], [NTV97], [Pra04]; [DS91] was not compared.)

**Novelty.** arXiv (19 queries), Crossref, zbMATH, HAL, DataCite with Zenodo and the server of [39], World Research State (titles of the complete index, 12195 records), Hexagon, three web searches: no earlier or parallel work on the Mateu–Prat–Verdera conjecture for 1 < s < d−1, on sets of finite measure in higher codimension, or on an identity of this kind. "As far as we know, the following is new" is justified, with the restrictions given there.

## 8. Form

Author line and pdfauthor as prescribed; the sentence in the Acknowledgments exactly once; no other tools, companies, e-mail addresses or remarks on audits. Three runs of pdflatex: no warnings. All 46 references are cited; no undefined reference. Abstract: 1706 characters.

## 9. md5

`fixes.diff` 4d1ab71446d1056f51020f6b7ff45f1d, `optional_credits.diff` 2d62d9dc889ddc6914051b7572ddf286, `optional_range.diff` 27bdf59421f345db8a2bc0473930d0f3 (apply with `patch -p1` in this order, any subset after `fixes.diff`).
