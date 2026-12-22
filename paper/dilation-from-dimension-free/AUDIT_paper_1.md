Curated by Paata Ivanisvili

# Paper audit 1: `paper/dilation-from-dimension-free` (problem N104)

**Verdict: ACCEPT.** 0 FATAL, 0 MAJOR, 2 MINOR (clarifications; exact text in `code_audit1/fixes.diff`).

**Theorem 1.3 is correct.** The numerical value 0.985 < 1 came from a grid; an exact test gives no value below 1, and it gives exactly 1 in the cases of equality (Section 1).

- Audited version: `main.tex` md5 9796681a3834044759782e6331dcbc8d (05:53 PT). My task named md5 d50bbea706641136df1bf9b151f9fef4. The file was replaced within a minute of my start; I recovered the old text (same md5) and compared: the only changes are one new sentence at the end of the third paragraph of Section 1.4 and the new Remark 6.2 (cones for n ≥ 2). Both versions are covered by this report. In the new version the remarks of Section 6 are numbered 6.2 (cones), 6.3 (weak form of (E)), 6.4 (gluing), 6.5 (converse).
- Work: 05:53–06:42 PT, 22 December 2026. The file of the second paper auditor was not opened. The target's `AUDIT.md` and passages of `audit_hostile_A.md` were read only after the proof check and the first complete exact test of Section 1.

## 1. Theorem 1.3 (the operation ♯): proof and exact test

### 1.1 The proof, line by line
All steps of Section 5 are correct. The points where an error could hide:

1. *Trivial cases of (5.1)* (point mass; x = y; x = z and ν not a point mass): correct, also for x ∉ A, which is needed for D_*.
2. *(P)* uses P(x) ∈ A^♯ ⊂ A when P is constant on [y,z]; otherwise the push-forward of ν is log-concave on [P(y),P(z)] ⊂ K. Correct. *(S)*: B∩[y,x′) = B∩[y,x) and ν([x′,z]) ≤ ν([x,z]). Correct.
3. *Measurability:* the set S also contains quadruples with y = z ∈ B, but they give only points of B, so the equivalence for x ∈ A holds. A^♯ is A minus an analytic set.
4. *A_δ ⊂ A^♯:* the core of A′ in the open segment I is computed from segments [c,x] ⊂ K, where x ∈ A_δ applies. Correct.
5. *D_* is closed in K:* y, z, ν are fixed while x moves, and ν has a density. *D_*∩B is a null set:* ½ + 2^{−δ} > 1 because δ < 1. Correct.
6. *Gaps:* for p = 0 the limit y → a, z → b₀ has total mass 1. For p, p′ > 0: a, b ∈ K, hence a, b ∈ D_*; σ(1−p′)−p = p′(1−σ) > 0 gives the splitting point t; the core side has the proportion σ on both parts, and the two bounds add up to 1−σ^δ = χ(μ(J)). Correct.
7. *Sum:* χ is convex and χ(0) = 0, so it is superadditive; μ(B∩D_*) = 0. This gives μ(B) ≤ 1−μ(D_*)^δ. Correct.
8. *n ≥ 2:* Corollary 2.2 needs μ₀(G) < 1, which holds because μ₀(G) < w^δ ≤ 1; the points of D∩I lie in the ♯-core of A∩I in I by (P). Correct.
9. *Part (ii)* (Section 5.5): for x ∈ D₁ one direction is empty, and in the other one ν([y,x]) ≤ ν(D₁) and ν(B₁) ≤ 1−ν(D₁)^δ by Theorem 1.1. Correct.

### 1.2 Why a grid gives values below 1, and an exact test
Every instance (y,z,ν) of (5.1) removes points from A^♯. If only finitely many instances are tested, the computed set is too **large**, and the quotient μ(A)/μ(A^♯)^δ becomes too **small**. So a value below 1 on a grid says nothing. In reverse: a value computed with finitely many instances is a *lower bound* for the true quotient.

For K = (0,1) and B a finite union of intervals the condition can be solved exactly (`code_audit1/exact_sharp.py`, `fast_sharp.py`):
- by Theorem 2.1 it is enough to take ν with density ∝ e^{sr} on [y,z];
- on the core side the longest interval is the worst one (∂_pΘ ≤ 0, proof of Lemma 4.1), and on the other side the worst end point is an end point of an interval of B;
- for x in a component of A, (5.1) then reads x ≥ x_j(s) (or ≤) with an explicit function x_j(s). So each end point of A^♯ is a supremum of explicit functions over j and s ∈ ℝ, including the limits s → ±∞. There is no grid in the set, in x, y or z.

Two separately written implementations agree up to 2·10^{−8}, and none of 213,373 test points of A_δ lies outside the computed A^♯. (A first version of my program had an underflow for large |s|, which made A^♯ too small. The comparison of the two programs revealed it; all numbers below are from the corrected programs.)

| Test (`code_audit1/results.txt`) | Result |
|---|---|
| Random sets with 1–6 intervals, random δ, random log-concave μ (minimum of up to 3 log-affine functions) | 12,000 sets, core of positive measure in 9,414: no quotient below 1 (tolerance 10^{−12}); 7,435 of them have 0.02 < μ(A^♯) < 0.98 |
| μ = the measure for which (5.1) is tight at an end point of A^♯, 60 digits | 11,525 measures from 5,000 sets: no quotient below 1 (smallest value 1 − 4·10^{−17}; the end points are double precision numbers). In the 1,176 nontrivial cases in which the proof predicts **equality** the quotient is 1 up to 3·10^{−13} |
| Sets built from the extremal law of Section 3 (same mass and centroid in finitely many cells), μ uniform | 30 of 40 are **cases of equality**: A^♯ = (0,u] and \|A\| = u^δ up to 10^{−10}, for u between 0.2 and 0.8 |
| Search that minimizes the quotient with 0.05 < μ(A^♯) < 0.95 | smallest value 1 up to rounding (10^{−15}) |
| One of the equality sets (δ = u = ½), (5.1) tested **only** for s ∈ {−4,4}; {−1,1}; {−0.1,0.1}; {−0.1,0,0.1} | apparent quotients 0.99366; 0.99777; 0.999975; 1.000000 |

The last row reproduces the effect that led to the suspended verdict: at sets with equality any coarse choice of instances gives a value below 1, and it tends to 1 under refinement. The hostile auditor has since come to the same conclusion; his verdict on the theorem is final and VALID (06:13 PT, `targets/dilation-from-dimension-free-2/AUDIT.md`).

*Observation, not used and not proved:* the equality sets are finite unions of intervals, so for n = 1 the number ε in Theorem 1.3(ii) seems to be unnecessary.

## 2. The items that were not checked twice (STATUS.md, items 1–4): all complete and correct

1. **Remark 5.1** (♯ is the largest core operation with (S) and (1.2) for n = 1). Correct. x passes to the ♭-core of A∩I by (P), of A′ by (M), and [x,z) by (S); (1.2) for A′ is (5.1). The bounded interval that (S) needs is I. ♯ itself has the two properties by Theorem 1.3.
2. **Remark 6.3** ((E) ⟺ (S) and (E₀)). Correct: (E₀) puts x into the core of A∪[z,z′) in (y,z′), and (S) in this interval gives [x,z′). That ♯ fails (E₀) follows from Theorems 1.3(ii) and 1.4. **Remark 6.4** (gluing). Correct. For A_δ a segment with the end point x lies in K₁ or in K₂. For ♯: x ∈ A₁^♯ by Section 5.5, the core of K₂ in K₂ is K₂, the displayed inequality is (5.1) for the uniform measure on [−R′,d], its limit is δ(d−x), and (6.2) gives 1−|A₁| ≤ δ(1−u), against the choice of A₁.
3. **Remark 6.5** (converse for n = 1). Correct; the assumption is applied in I_ε, whose core contains ξ, and ε → 0. **Remark 6.2** (new in this version). Correct. A segment from height h₀ ≤ u to height h₁ has at most the proportion (h₁−c)/(h₁−h₀) ≤ (1−c)/(1−u) = δ outside A, c = δu+1−δ; strict convexity of sⁿ gives 1−cⁿ > δ(1−uⁿ); (1.3) then forces |A_δ| = uⁿ|K|, so it is a case of equality. The conclusion on constructions A^R ⊂ K^R is the limit of (1.1) and is stated with the right restriction ("at least for the cones above").
4. **Section 3.** *Lemma 3.1:* recomputed. *Lemma 3.2:* formula (3.1), the bound f ≤ f₀, the affine dependence on F(x), the formulas for y/(e^y−1) and (y coth y)″, and the passage across e are correct. *Proposition 3.3:* the perspective of h is 1/F(1/ρ); correct. The closed form P(Y > r) = P(T < u(1−r)/(r(1−u))) is correct. Numerically: E Y = u^δ to 10^{−12}; Proposition 3.3 for 400 random f with adaptive quadrature, smallest quotient of the two sides 1.000000003.

## 3. The other proofs
- **Theorem 2.1 / Corollary 2.2.** The statement agrees with the restatement in Fradelizi 2009, Section 4 (arXiv:0807.0080), and with the verbatim quotation of [FG, Theorem 2], p. 329, in `targets/dilation-lifting/audit_hostile_B.md`; so the number of the theorem, which the writer could not check, is right. The hypotheses hold in all three applications.
- **Lemma 4.1.** Reduction to y = 0 and the three cases are correct. In Case 2 the choice of v_M makes the two bounds meet; in Case 3 all constants depend only on u, δ, δ′, so M does not depend on ν. The sets of Section 4.1 were also tested with finitely many cells: (0,u) lies in the ♯-core already for M = 10 in all five examples.
- **Sections 4.2, 4.3** (localization; products; general K): correct.
- **Lemma 6.1, Theorem 1.4, Section 6.2** (both proofs for n = 1): correct. In Theorem 1.4 only (1.1) for n = 1 is used, as stated.

## 4. Claims, credit, literature
- Title, abstract, Sections 1.3 and 1.4 claim exactly what is proved: a partial result, no answer to the question, no new derivation for n ≥ 2, and (1.3) for n = 1 is elementary. The logic of "What remains open" is right.
- The quotation of Bobkov and Nazarov, with the spelling "opposit", was compared with the paper (p. 55, copy on the web page of the first author); so were Theorem 1.1 there and the statement on universal measurability. "Independently" for Fradelizi is his own statement (Introduction of his paper).
- Bibliographic data of [Ball], [BM], [BN], [Bor74], [Bor75], [FG], [Fra], [Kla] agree with Crossref. Theorem 2.2 of [Bor74] is the weak compactness that Fradelizi and Guédon also use (quoted in the audit just mentioned). The statements of [DL], [DT] that are used are in those papers. Not opened by me: [Bor74], Ball's Theorem 5 and Klartag's Theorem 2.2 (used only for credit), and Kechris (Theorems 17.25 and 21.10 are the standard statements).
- Two web searches found no earlier work on the question of Bobkov and Nazarov besides [DL].

## 5. Form
Three runs of pdflatex: no errors, no warnings, no over- or underfull boxes, 10 pages. All references resolve; no unused bibliography entry. Author line, `pdfauthor` and the Acknowledgments sentence (once) are as required. No names of tools, companies or e-mail addresses.

## 6. Issues

**MINOR 1 (Section 2.1, second paragraph).** "This case follows from the inequality for K′" needs K′ to be open in its affine hull, and a point mass has to be mentioned. Replace the last two sentences by:
> In (1.2) the measure ν may be carried by a convex set K′ ⊂ K that is smaller than K or has smaller dimension. If ν is not a point mass, we may take K′ relatively open. Then this case follows from the inequality for K′, considered as an open convex set in its affine hull, since A_δ∩K′ is contained in the core of A∩K′ in K′. For a point mass (1.2) is clear, because A_δ ⊂ A.

**MINOR 2 (Remark 6.2).** The text compares volumes in different dimensions. Replace "such that the complement of the set keeps its volume, as in Section 6.2" by "such that the volume of K^R∖A^R, taken in the dimension of K^R, is equal to |K∖A|, as in Section 6.2".

*For `STATUS.md`, not for the paper:* the section "Open point in the checks" is out of date, because the hostile audit is final (VALID).

`code_audit1/fixes.diff` contains both changes. It was tested: `patch -p1` applies, the result compiles without warnings and has 10 pages.
