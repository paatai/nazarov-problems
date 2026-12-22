Curated by Paata Ivanisvili

# Paper audit 2: `paper/sparse-loss-one-weight`, draft 1

Tuesday 22 December 2026, work from 05:59 PT; first version 06:27 PT, final version 06:28 PT.
Audited: `main.tex` md5 6fde1591d44f68f7a12b6b63d0d28cae (26 pages); unchanged at the end of the audit.
Not opened: `AUDIT_paper_1.md`, `code_audit1/`, all `blind_*` files. Read for context: STATUS.md, the hostile audit of the target.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 2, MINOR 7. All theorems, lemmas and remarks of the draft are correct as printed, and their proofs are complete. The two major points do not
concern a proof: the draft cites a withdrawn preprint (M1), and one theorem with the open question attached to it has been overtaken (M2).

| file in `code_audit2/` | content | status |
|---|---|---|
| `fixes.diff` | M1 and m1–m7 | needed; applied alone: 26 pages, no warnings |
| `optional_A.diff` (after `fixes.diff`) | M2: Theorem 5 without the logarithm, new Section 9 | strongly recommended; the proof is by the hostile auditor (A3), one independent line-by-line check (this audit); my small changes to it are listed in Section 3 and have been read only by me |
| `optional_B.diff` (after A) | Theorem 4(b), (c) without logarithms and for all families without (E) | recommended; without logarithms: proof by the hostile auditor (A2), checked by the writer and here; weaker hypothesis: my observation, not yet checked by anyone else (Section 5) |
| `checks.py`, `checks.txt` | exponent and constant arithmetic | no proof depends on them |

With all three diffs: 25 pages, no warnings. `patch -p1` was tested on a fresh copy in this order.

## 1. Major points

**M1 (a cited preprint was withdrawn).** Section 1.4, "Related questions": "Rule [Rul26] deduces sparse form bounds for an operator from its boundedness for all weights."
arXiv:2608.22988 was withdrawn on 25 August 2026 (version 2). The comment of its author says that Theorem 1.6 is not true (counterexample: the iterated maximal function). So the
sentence is false. *Fix:* sentence and bibliography entry deleted. The paper does not use this reference.

**M2 (Theorem 5 and open question 2 are out of date).** The draft says "We do not know whether the logarithm is needed" and lists this as open question 2. The hostile audit of the target was
extended at 06:02 PT, after the draft was finished. Its point A3 now proves ‖A_S‖ ≤ C‖R‖² on L^p(w) for one Riesz transform, n ≥ 2, all 1 < p < ∞. I checked this proof line by line (Section 3 below): **complete and correct.**
So the logarithm, Remark 9.2 and open question 2 should go. This also changes Section 1.5: for one Riesz transform the bound stated by Nieraeth is true. *Fix:* `optional_A.diff`.
If it is not used, at least the two sentences "We do not know …" and open question 2 have to be reworded, because they are no longer true.

## 2. Statements and proofs of the draft

I re-derived every step. "New to the paper" marks proofs that no blind reconstruction covers.

| statement | result |
|---|---|
| Lemma 2.1 (N ≥ c by Lebesgue points; new to the paper) | complete, correct. With m2 below also the meaning of the norm for general weights is clear |
| Lemma 2.2 (thin families), remarks after (2.6) | correct; the m cubes that contain a point include R′ and exclude R |
| Lemma 2.3 (supremum; shorter proof, new to the paper) | complete, correct: t log₂(1/t) ≤ 2√t, geometric growth of t_j |
| Lemma 2.4 | correct; the case r > 1 needs only that the F with inf_F G > λ lie in {G > λ} |
| Lemma 2.5 | correct |
| Lemmas 3.1–3.3, Section 3.1 (rotation), Theorem 1(a), Theorem 4(a) | correct; in Lemma 3.3 σ is locally integrable before the dual bound is used |
| Lemma 4.1, Lemma 4.2, Theorem 1(b) | correct. Step 1: the light cubes lie outside a cube of side (4A+5)γℓ; Step 2 loses (4/3)^k, Step 3 wins 3^{−k}; Step 4 for p ≤ 2 by Hölder on Q |
| Remark 4.3 (new to the paper) | complete, correct |
| Lemma 5.1 | correct. (J) is used only through (1.4) for 𝒯^t and a function g that is bounded, has compact support and mean 0 |
| Lemma 5.2, Lemma 5.3, Theorem 1(c) | correct. The property (5.2) is symmetric in w and σ, so the same family 𝒮′ serves for both packing constants |
| Lemma 6.1 (a) (new to the paper) | complete, correct: h_i = g_i^{p/2}h^{1−p/2}, Σg_i^p = h^p, then Hölder with 2/(2−p), 2/p |
| Lemma 6.1 (b), Lemma 6.2 | correct; the kernel bound (6.8) and the sum over l were recomputed |
| Theorem 2(a) | correct |
| Proposition 7.1 (i), (ii), (iv), Lemmas 7.2, 7.3 | correct; all powers of N, η, κ, 8^k, 16^k recomputed (`checks.py`) |
| Proposition 7.1 (iii) (new to the paper) | complete, correct; no circle: Theorem 1(c) is proved in Section 5 and applied to the bounded weight u |
| Theorem 2(b), Corollary 3 | correct |
| Theorem 4(b), (c), the example with (J) without (E) | correct; the multipliers for k = 1, 3 recomputed |
| Remark 8.1 (no logarithms; new to the paper) | complete, correct. All pairs (i,k) are covered: both shells in E, or \|i−k\| ≤ 3, or r_i < 1 and i < k−3 |
| Theorem 5, Lemma 9.1, Section 9 | correct; order of the constants c_1, ε, γ, θ, η checked, C_1 does not depend on K_0 |
| Remark 9.2 | correct (Hölder over the generations) |
| Remark 9.3 | correct; it uses that the class is stable under T ↦ −T^t |
| Remark 9.4 (Banach function spaces) | complete, correct; Theorem 3.26 and Proposition 3.4 of Nieraeth read at the source, the hypotheses are satisfied |
| Section 10 | correct except for one sentence (m1) |

## 3. Second check of A3 (Theorem 5 without the logarithm): VALID

*Compactness lemma (Lemma 9.1 in `optional_A.diff`).* Mass of a function f ≥ 0 near R sits, up to a small part, in a slab S of width ≪ ℓ, and the averages of f over 2^kP grow at most like 2^{k/2}; then |R_1f| ≥ c⟨f⟩_R on 2R∖S outside a small set. The points where such a proof can
fail, and why it does not: (i) the part of R_1f that comes from outside P is not bounded, only its oscillation is; the constant κ_i may tend to ±∞, but then |R_1f_i| → ∞ and nothing is to prove; (ii) the oscillating part V_i is holomorphic in a complex neighbourhood that does not depend on i, with a
bound that uses only Σ2^{−k}2^{k/2} < ∞; so a limit exists and is real-analytic; (iii) the limit function vanishes on a set of positive measure in one of two convex sets, hence identically there; (iv) near the hyperplane R_1μ ≥ cs^{−n}μ(B(z,s)), so boundedness forces μ(R) ≤ Cs for all s,
against μ(R) ≥ 9^{−n}. The weak∗ limit cannot lose the mass of R (closed neighbourhoods).
*Bad cubes.* Lerner's inequality is applied in L^p(w) to σ1_Q and in L^{p′}(σ) to g; 𝔸 is the same number; C_1 does not depend on K_0 because the bad cubes are removed before the families are thinned.
*Type 1.* The estimate runs in the lattice of the cubes P_R; the packing constant of these cubes with respect to σ1_Q is at most Cm_σ(𝒮), since σ1_Q(P_R) ≤ Cσ(R).
*Type 2.* The four exceptional parts of 2R take at most half of it; the remaining sets F(R) are disjoint; R_1^t = −R_1 gives the norm N on L^{p′}(σ).

In the diff I changed three things against A3: the part of f in P∖S is treated inside the lemma, not by two further exceptional sets; the constants are those of the paper (ℓ_P ≤ 9ℓ_R); Lemma 3.3 is no longer needed in Section 9. Remark 9.2 of the diff keeps the class of Remark 9.3 of the draft only for
real-analytic Ω. (For smooth Ω with Ω(u)u_1 > 0 the draft has the bound with the logarithm; this side remark is lost.) The more general Remark 2 after A3 is not used.
Remark 9.3 of the diff also says that sparse families of arbitrary cubes, as in Nieraeth's paper, are controlled by 3^n dyadic ones; this is needed for the sentence that his bound is true for one Riesz transform.
*Credit.* Without the logarithm the inequality of Theorem 5 is contained in the statement of Theorem A of Nieraeth, whose proof does not cover this operator. The diff says so in Section 1.4, and it no longer calls Theorem 5 new.

## 4. Minor points (all in `fixes.diff`)

- **m1** (Section 10, item 1). "By Theorem 4(c) the first inequality in Theorem 1(c) is false for such families": Theorem 4(c) assumes Ω_j(u) = Ω_j(−u) = 0 for all j, but if (E) fails there may be a common zero at u only. Condition added. (With `optional_B.diff` the sentence is right as it stands.)
- **m2** (Section 1.2). Lemmas 2.1 and 3.3 speak of ‖T‖_{L^p(w)} for weights that are not known to be in A_p. The norm is now defined by bounded functions with compact support.
- **m3** (Section 1.4). Nieraeth's Proposition 3.4 is for one operator; so it contains Theorem 4(a) for a single operator, not for a family that satisfies (ND) with two different members.
- **m4** (Section 1.4). "can be computed from the Riesz transforms" is too strong; the constants are comparable. The expression is now written out.
- **m5** (Section 1.5). Credit: for p-convex and q-concave spaces results of the kind of Theorem A are due to Rutsky (Studia Math. 221 (2014), Theorem 1), as Nieraeth says. Sentence and reference added.
- **m6** (after Corollary 3). Janson's Corollary 4 is for real multipliers, the paper has real kernels; half a sentence added.
- **m7** (Section 9, first line). "We may assume that n ≥ 2" is a hypothesis of the theorem; deleted.

## 5. Optional change B: Theorem 4(b), (c)

(i) Remark 8.1 becomes Step 1 of the proof, so the logarithms disappear from the theorem and the detour through (1.6) and the A_∞ constants is not needed. (ii) The hypothesis "Ω_j(u) = Ω_j(−u) = 0 for all j" is weakened to "Ω_j(u) = 0 for all j", that is, to the failure of (E). *Proof:* let u = e_n. The zero is used once,
for K_j(x−y) with x near L_+ and y near L_−, where x_n−y_n > 2, so only Ω_j(e_n) = 0 is needed. In the other direction (y near L_+, x near L_−) the weights satisfy w(y)^{−1} ≤ 1, w(x) ≤ 1, and ∫∫|x−y|^{−2n} over the two tubes is finite because 2n > 2. (iii) So the best exponent in [w]_{A_2} ≤ C‖𝒯‖^s is 4 if the Ω_j have a common zero, and
2 if they do not; that 2 cannot be lowered follows from Proposition 7.1 with q = 2, where [w]_{A_2} ≥ N² and ‖𝒯‖ ≤ CN. Point (ii) and the last remark are mine and need a second check (a few lines each).

## 6. Sources opened

Nieraeth, arXiv v3: p. 3–4, 15–16, 27: both quotations are exact, Theorem A, Proposition 3.4 and Theorem 3.26 are as described; the description of what is and is not affected (Section 1.5) is accurate and fair. Uchiyama: p. 215–219, Corollary 2, exactly condition (J). Janson: p. 150–151, the quotation is exact. Lerner 2013: (3.1), (3.2). Lerner–Nazarov:
Theorem 3.1, Remark 3.2, Section 6.1, Theorem 13.2, quotation from Section 14 exact. Treil: Theorem 2.1. Hytönen–Pérez: (1.1), Theorem 1.3, (1.5). Hytönen–Lacey: Theorem 1.1. Tsutsui (preprint version, other numbering). Rutsky 2014: Theorem 1. Cen: abstract, introduction. Rule: arXiv listing (withdrawn). The companion paper: both quotations, Theorems 2 and 6,
Remark 9.4, Section 10. Crossref: Nieraeth, Tsutsui, Hytönen–Lacey, Hytönen–Pérez, Lerner, Janson, Uchiyama, Rutsky agree.
Not opened: the two books of Stein, Buckley, Petermichl, Fujii, Burkholder, Coifman–Fefferman, Fefferman–Stein, Marcinkiewicz–Zygmund, Nazarov–Treil–Volberg (standard statements).
Three web searches (lower bounds for the norm of one operator by sparse operators or by the A_2 characteristic; Nieraeth and Rutsky) found nothing that contains Theorems 1, 2 or 4(b), (c).

## 7. Form

Author line, pdfauthor, Acknowledgments sentence: as required. No names of companies, products or assistants, no e-mail addresses. No warnings, no overfull boxes. Abstract and introduction claim nothing beyond the theorems. The text is clear and has no unused parts.

## 8. Consequences for other files (not edited)

- `paper/sparse-information-loss/main.tex`, note of version 1.1 in Section 10: "for X = L^p(w) and one Riesz transform it is proved in [SOF, Theorem 5] up to a logarithm" has to be changed if A is applied: proved without a logarithm, and for all X by Remark 9.3.
- `targets/sparse-information-loss-2/audit_hostile_A.md`, Section 8, lists arXiv:2608.22988 as related work; the withdrawal should be noted there. The sheet N028 should not cite it.

## 9. Checksums

| file | md5 |
|---|---|
| `main.tex` (audited) | 6fde1591d44f68f7a12b6b63d0d28cae |
| `main.tex` after `fixes.diff` | 5c9f7875c10a545a1d425a8549db8a1c |
| … and `optional_A.diff` | 1fd71b6194f0cc02f05d8d511f969853 |
| … and `optional_B.diff` | 54d203dbc07c462e903ca6fa3e9405bc |
| `fixes.diff` | 239298f5769571bb59d6ba54b7ef94bd |
| `optional_A.diff` | dbcc9ae6ffd233014d2d0ccf2d490c4a |
| `optional_B.diff` | c124542c602ccf657a56fa1066c53b31 |
