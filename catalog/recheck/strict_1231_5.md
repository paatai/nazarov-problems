Curated by Paata Ivanisvili

# Strict re-reading of green disks, reader 5 (31 December 2026, 05:13 to 05:27 PT)

| problem | vote | confidence | class or part that is not covered (quotation) | wording to change |
|---|---|---|---|---|
| N013 | **BACK TO HALF** | 70:30 | commutators that are compact but not of finite rank: "intertwined up to a compact operator" (source); "it is not known which K occur" (sheet, "Not settled") | our_status and first lines, see below |
| N082 | **STAYS GREEN** | 85:15 | none in the printed question. In our catalogue statement only: "φ>0 solving the same equation" (openness file, P034-Q2); this version is open | catalogue statement and restatement, new text below (green only together with this correction); label unchanged |
| N019 | **STAYS GREEN** (weak) | 60:40 | No named class is uncovered. The doubt: the source fixes no notion of bump ("how one can bump general measures?"), and the sheet says "we do not claim that the average is the right notion" | `catalog/openness/A1_bellman.md`, line 21: "so that no paper can settle them as stated: … P077-Q3" contradicts a green disk; new text below |
| N138 | **STAYS GREEN** | 97:3 | none. Printed question: "we do not know whether one can take Δ = 1" (in Russian); the answer is no | only an outdated line in `CATALOG.md` (P007-Q1, "Assessment"): "for all 1-separated frequencies and all complex coefficients the question is open"; new text below |

I did not open the other strict reports.

## N013. Operators that almost intertwine two singular unitary operators

**Named classes.** Source (Section 7, item 1): (1) "almost---meaning that they are intertwined up to a compact operator", for two *singular* unitary operators; (2) "Even if 'almost' means 'up to rank-one operator'"; (3) the kind of answer: "two-weight Hilbert transform and … the critirea of its boundedness". Sheet: "Describe the operators Z that almost intertwine U_1 and U_2, in particular when ZU_1−U_2Z has rank one". Catalogue: "describe the bounded Z with ZU1 − U2Z compact (or of rank one)".

**Covered by.** Rank one: literature. Every finite rank: Part D (tests on the two spectral measures), complete. Compact, infinite rank: only Part A(i), Z = c·J_2*J_1 with an auxiliary pair V_1, V_2. This is a true description, but it does not say which commutators occur, and for compact K outside of the trace class it "says nothing about the spectra of V_1 and V_2" (sheet, Part A, comment 1), so it even leaves the class of singular operators. Part D (v) shows that for trace class the tests do not suffice. This excludes one criterion; it does not give an answer.

**Earlier objections.** The objection of 22 December "for rank r ≥ 2 a criterion in terms of the two spectral measures" is removed by Part D. The objection "it moves the question to such pairs; it does not say which Z occur for given spectral measures" (panel 3) is removed for finite rank only. All three members of the panel of 29 December wrote it down as the strongest objection against their own vote for infinite rank (votes 75:25, 60:40, 70:30) and answered that the source does not ask for this. So it was outvoted, not removed by a theorem. Member B: "If 'compact' is read as a case that needs a criterion: then half."

**Target.** Open-ended. The source gives no theorem as the target, but it gives the general class (compact) and the kind of answer (criteria). In the general class this kind of answer is missing, and the first page of the sheet says so.

**Why not green.** With rule 8 a complete result for finite rank stays half, because the source itself defines "almost" by compact operators. *Best argument for green:* the question is only "what can be said about Z", the one special case that is named is settled, and Part A says something about every Z.

**Wording if half:** our_status should begin "partially solved: for commutators of every finite rank a two-weight testing criterion decides which ones occur; for compact commutators of infinite rank only the form of Z is known". If it stays green, the words "for every finite rank" and "not for compact commutators of infinite rank" have to stand in the first sentence of our_status, not in the third.

## N082. Can the map in F = φ·(U∘h) be chosen bi-Lipschitz with controlled differential?

**Named classes.** Source (arXiv v2, Section 7.1; I read the TeX file): "for *any* solution F … with *small smooth* potential q, there exist a harmonic function U, *a positive function φ*, and a … homeomorphism h"; "C¹-smooth *(or Lipschitz)*"; "‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖)". The sheet has the same statement, the title on the sheet and in `problems.yaml` names nothing more.

**Covered by.** Theorem P: every real solution F ≢ 0, every real bounded q with ‖q‖ ≤ ε₀, both alternatives (C¹ includes Lipschitz), both derivatives, constant 1 + C‖q‖, φ positive with |φ−1| ≤ C‖q‖ (version 1 of the source asks for two-sided bounds; they are there). The order of the choices is that of the printed sentence: F first, then U, φ, h. The motive that the source names also follows: since φ > 0, {F>0} = h⁻¹{U>0} with a bi-Lipschitz h. The other reading, φ fixed before F as in Lemmas 3.3 and 3.4, is decided, too (no, for every constant).

**Earlier objections (22 December, three readers "partial").** Missing was: "good φ and h for every F" (reader 6), "good pairs for every F" (reader 4), "one good map for every F, or an F without one" (reverse audit 1). Theorem P is this statement, word for word. Removed by a theorem, not outvoted. Reader 6 also wrote that "a positive answer would" settle the printed question.

**Target.** A precise yes/no question; it is reached (yes).

**The one weak point is our own catalogue.** `catalog/openness/C2_nodal.md`, P034-Q2, still states the question with "φ>0 *solving the same equation*". For this version (φ a solution, chosen after F) nothing is decided. If rule 8 is applied to this line literally, the disk would be half. I do not do so, because the condition is not in the source, the last line of the same block says that it was "our addition", and the sheet and `our_status` name the open version openly. But the statement has to be corrected; otherwise a reader who compares the two texts finds a contradiction.

**New text for the openness statement:** "For ΔF+qF=0 in 𝔻 with smooth q, ‖q‖_∞<ε₀, can one always factor F=φ·(U∘h), with U harmonic, φ a positive function with two-sided bounds, and h a homeomorphism of 𝔻 satisfying ‖dh‖_∞, ‖dh⁻¹‖_∞ ≤ C(‖q‖) independent of F? (Until 31 December 2026 this statement required in addition that φ solves the same equation. The source does not ask for this; with this condition the question is open.)" In `CATALOG.md`, restatement of P034-Q2, replace "can one always choose such a factorization" by "can one always choose a factorization F=φ·(U∘h) with a positive function φ, not necessarily a solution,".

*Best argument against green:* Lemma 3.4, which the question recalls, has a φ that solves the equation, and a specialist may have expected such a φ. The printed sentence does not say so.

## N019. How can one bump general measures?

**(a) Classes named.** Source (arXiv:1202.2406, §5.2): T_μ: L^p(μ) → L^p(ν), all Calderón–Zygmund operators, measures that are "not necessarily absolutely continuous, they even can be purely singular". Catalogue (P077-Q3): arbitrary Radon measures, p = 2. Sheet: moreover the Orlicz bumps of the source must be contained.

**(b) Covered by.** All pairs of locally finite measures, all T_μ, Orlicz bumps contained: theorem of the sheet, parts (a), (b), (d). All 1 < p < ∞: the supplement, with the exact condition on θ. The condition is not empty for purely singular pairs (own check, also numerically): for the Cantor measure and point masses m_k in the middle of the gaps of length 3^{-k}, A₂ allows m_k = (2/9)^k, the bump allows (2/9)^k k^{-1-ε}.

**(c) Earlier objections** (22 December, three votes "partial").
- Panels 7, 8: a bump that admits singular pairs whose A₂ product does not tend to 0, or a proof that there is none. Removed by part (f): there is none.
- Openness file: a one-cube bump that is sufficient and necessary, or a proof that there is none. Removed by part (e): there is none.
- Panel 9: a bump that is "more than a function of averages or side lengths and reduces to the Orlicz bumps for densities, or a reason why there is none". Removed only under the hypotheses of part (g): if the bump has the invariance of the Orlicz norms under dilations, it is infinite for point masses.
- Panels 7 to 9: our restatement is satisfied by a trivial bump, a function of the side length. True; the sheet says so and no longer rests the status on the restatement.
- Panel 7: "There is no definite answer"; hostile audit of the new theorems: "The question of the source is open-ended and is not settled by this." **Not removed, only outvoted.** It names no missing statement, so no theorem can remove it; test (d) has to decide.

**(d) Target.** The next sentence of the source names it: Orlicz norms work "only for absolutely continuous measures"; wanted is a way that works for all measures. It is reached for the whole class, all p and all operators. This is the difference from N013, where a class named in the source has no criterion.

**(e) Would I defend it?** Yes, but it is the weakest of my green votes. My answer to the authors: "By a function of the averages, and exactly these functions are allowed; no bump computed cube by cube is exact, and none with the invariances of your norms is finite for point masses." They may reply "we wanted the right notion", and can quote our sheet: "we do not claim that the average is the right notion". This is the reason for 40. (That the sufficiency is a corollary of Rahm–Spencer and Lerner concerns the credit, and the label says it.) If the other reader votes half, I do not insist: then there is doubt, and rule 10 says half.

**(f) Wording.** `A1_bellman.md`, line 21, new text: "Vague or methodological as printed, so that the status is a judgement and not only a theorem: P009-Q2, P018-Q2, P024-Q1, P032-Q2, P077-Q3 (P077-Q3 was judged answered on 29 December 2026; see the last line of its block)." `CATALOG.md`, P077-Q3, "Assessment: precision=vague, difficulty=hard, note=open-ended" needs the same dated remark. *If the disk goes back to half,* our_status should begin: "partially answered (open-ended question): general measures, also purely singular ones, can be bumped by a function of their averages, and exactly the functions with ∫₁^∞ dt/(tθ(t)) < ∞ are allowed; that this is the right notion of bump is not claimed".

## N138. The L¹ inequality for 1-separated real frequencies on an interval of length exactly 1

**(a) Classes named.** Source (Algebra i Analiz 7 (1995), p. 107): all real λ_j with gaps ≥ 1, all a_j ∈ ℂ, a constant that depends only on Δ; "unfortunately, we do not know whether one can take Δ = 1". This is one question with the answer yes or no. The restatements on the sheet, in `CATALOG.md` and in `E1_uncertainty.md` are the same question. The case a_j = 1 (Littlewood) is named by us only.

**(b) Covered by.** The question: Main Theorem, no; for every ε > 0 there are rational frequencies with gaps in [1, 2) and real coefficients for which the quotient is at most ε. The weaker reading, in which the constant may depend on the sequence of frequencies, is answered too ("One sequence"). The case a_j = 1: Theorem A, yes. Further questions, not printed in the source: the order of the loss for N frequencies, and the sets of frequencies for which Δ = 1 is allowed. The second half of Question 2 in the survey of Jaming and Saba ("what is the right behaviour of the constants") is open; it belongs to another source, and the label claims only the first half.

**(c) Earlier objection.** Until 29 December the disk was half, because the source asks for all complex coefficients and only classes of coefficients or of frequencies were settled. The Main Theorem removes this objection completely; nothing was outvoted.

**(d)** Not open-ended.

**(e) Would I defend it?** Yes. On the way I read the proof of the Main Theorem on the sheet line by line, with all constants (kernel bounds, one block, many blocks, ranks of the frequencies): correct. It has one page and uses only the Dirichlet kernel and random signs, so that a specialist can check it at once.

**(f) Wording.** `CATALOG.md`, P007-Q1, last sentence of "Assessment", new text: "for all 1-separated frequencies and all complex coefficients the answer is no (29 December 2026, sheet N138)."
