Curated by Paata Ivanisvili

# Paper audit 2: `paper/radial-multipliers-decoupling`

"Radial Fourier multipliers, cone multipliers and endpoint local smoothing in dimensions three and higher", draft 1, 23 pages.
`main.tex` md5 a697081fd1c329b58531625483691d0a at the start (03:38 PT) and at the end (04:12 PT), 22 December 2026. FINAL VERSION.
The files `blind_reconstruction_d3_*.md` were not opened. `AUDIT_paper_1.md` was opened only after this verdict and all of Sections 1–8 had been saved (04:12 PT); the comparison is in Section 9.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 9; after the comparison I join one MAJOR point of audit 1 (credit to X. Lai, not mathematics)

All proofs are complete and correct, also for d = 3. The fixes concern one constant that does not follow from the formula it is deduced from, and the wording of sentences on hypotheses, sources and history. They are in `code_audit2/fixes.diff` (md5 9bd2193eae4e4e955a55e9f50e628d1a; `patch -p1` inside the paper folder). With them the paper compiles in three runs without warnings, undefined references or overfull lines (24 pages; only five references are on the last page).

## 1. What rests on what

| Statement | p < 2(d+1)/(d+3), q > 2(d+1)/(d−1) | the rest: p < 2d/(d+1), q > 2d/(d−1) |
|---|---|---|
| Theorem 1.5 (discrete inequality), Theorem 1.1 (Sph), Theorem 1.4 (local smoothing), (1.5) in Theorem 1.2 | Bourgain–Demeter, Theorem 1.2 | in addition (LS)_d and (RS)_d |
| (1.1) in Theorem 1.2 | the same and Heo–Nazarov–Seeger (J. Geom. Anal. 2011), Corollary 1.4 | in addition (LS)_d and (RS)_d |
| Theorem 1.3, both statements | the same and Corollary 1.3 there | in addition (LS)_d and (RS)_d |
| failure for p ≥ 2d/(d+1) | nothing | nothing |

(LS)_d and (RS)_d are taken from two unrefereed preprints, and the second is a deduction from the first. For d = 3 there is a second pair, also unrefereed, in which again the second text uses the first.

*Is this said clearly?* In the abstract, in the convention of Section 1.2 and in Section 1.3: yes, with the exact ranges. In the theorems: no; they say only "p < p_♯". Fixes 1 and 3 repair this.

## 2. Statements

| Statement | Proof read line by line | Result |
|---|---|---|
| Lemmas 2.1, 2.2, 2.3 | yes | complete and correct |
| Proposition 3.1 (a), (b), for both exponents | yes | complete and correct |
| Proposition 4.1 | yes | complete and correct |
| **Proposition 5.1 for d ≥ 4** (new common formulation) | yes | complete and correct |
| Proposition 5.2, Theorem 1.5 | yes | complete and correct |
| **Remark 6.1** (the L² bound is false for d = 3) | yes | complete and correct |
| **Lemmas 6.2–6.7, Proposition 5.1 for d = 3** | yes, twice | complete and correct; one harmless constant (fix 5) |
| Proposition 7.1, Theorem 1.1 with the failure for p ≥ 2d/(d+1) | yes | complete and correct |
| Theorem 1.2 | yes | complete and correct; (1.1) is the cited corollary, its hypotheses hold |
| Theorem 1.3, first statement | — | the cited corollary, its hypotheses hold |
| **Theorem 1.3, second statement** (Section 7.4, not in the reports of the target) | yes | complete and correct |
| Lemma 7.3, Theorem 1.4 | yes | complete and correct |

The abstract and the introduction claim nothing beyond these statements, except for the wording in fixes 1–4.

## 3. What I checked in the proofs

- **Section 2.** Lemma 2.1(a): r|ξ| = rv₁+|v′|²/(|ξ|+v₁), number of caps. (c): main term, both error terms, the ranges σ < L/2 and σ > 4L. Lemma 2.2: |∇Φ|² = (b−u)²+bu|ω−ω_*|², the parametrization of the sphere, the orders n = 2N+2d; in (b) T ≥ 4 is needed and assumed. Lemma 2.3: the passage from a partition into sectors to arbitrary separated directions.
- **Section 3.** The Fourier supports use only the factors with l ≥ i, so removing the masks from the coarse to the fine scales is right. The power of Z vanishes exactly at 2(d+1)/(d−1). At 2d/(d−1): the extension of (RS)_d to families, the sum of the squares of the cutoffs, and (3.5) with R = (100Z)^(4d+10); all powers of R cancel.
- **Section 4.** Fixed point μ^(1−p_♯) of the recursion. Step 2–3: measure of the strips and Hölder's inequality give exactly ν_i. Step 4: identity (4.11) (the product has no frequencies in the support of φ̂), |a′| ≤ √d on cubes of side D², the Schur sum over cubes that are not heavy.
- **Section 5 and the endpoint summation.** Order of the choices δ → k → B → L₀; no constant depends on μ, U or the set. x_* and 𝒫′ are chosen before the masks. In the proof of Theorem 1.5: Vitali's lemma, |𝒪| ≤ CU^(−1+δ)M_j; the exponents in n and U are negative because p > 1, p < p_♯−δ, p < (1−δ)p_♯; the sum over j costs a factor 4 only.
- **Section 6.** Lemma 6.3: n₀ ≥ H^0.987; the error terms in Step 3; at most two balls of radius H^0.31; H^3.34 against H^3.94. Lemma 6.4: H^(−0.0084) against H^(−0.019). Lemma 6.5: 𝒱 is an isometry, (6.6)–(6.8), all five parts. Lemma 6.6: the factor 1+1/H. Section 6.5: density for j = m; the points near the boundaries of the grid; uniform bounds (6.17) in the number of steps; a sphere is in at most C(r′/T)² lists; in Step 10 only the amplitude of the smaller sphere is removed near the contact, and Lemma 2.2(b) needs no more.
- **Section 7 and the interpolation.** Proposition 7.1(b): (7.3) and the Riesz–Thorin theorem for L²-valued functions. Theorem 1.1: the constant 2^(−jd/p′), both ends of the sum over j. Section 7.4: the weak type (p₀,p₀) with λ(p) < λ(p₀) < λ, L², Marcinkiewicz, the beta integral with the constant 1/B(λ₀+1, λ−λ₀), dilations in τ. Theorem 1.4: the total power of R is α(q); the decomposition with maximal cubes; the gain 2^(−εℓ) makes the sum over ℓ converge.
- **Numerical control** (`code_audit2/check_formulas.py`, `.txt`; no proof depends on it): the exact formulas of Lemma 2.2 and (3.1), all exponents for d = 3,…,11, Lemma 6.2(b) on 200,000 quadruples, the chain (6.14), (6.15), the numbers of Lemmas 6.3 and 6.4, the beta integral. No contradiction.

## 4. Citations, compared with the originals

| Reference | Result |
|---|---|
| Bourgain–Demeter (arXiv:1403.5335v3), Theorem 1.2 | exact: cone over 1 ≤ \|ξ\| ≤ 2, caps of size δ^(1/2), loss δ^(−ε) up to the exponent 2n/(n−2), n = d+1 |
| Heo–Nazarov–Seeger, Acta (arXiv:0902.0943v2) | Theorem 1.1 and the quotation (p. 2) exact. Theorem 1.2 is stated there in the form (1.6); its Section 10 shows that (1.3) is equivalent. (7.6) is the analogue of Theorem 10.1 there: fix 9 |
| Heo–Nazarov–Seeger, J. Geom. Anal. (arXiv:1001.2789) | Hypothesis Sph, ψ, Theorem 0.1, Corollaries 1.3 and 1.4 (d ≥ 2, 1 < p < p₁ < 2d/(d+1), p ≤ ν ≤ ∞) and the quotation (p. 3) exact. I also read the proofs (Sections 3–6 of the arXiv version): the dimension enters only through d ≥ 2, p < 2d/(d+1) and the hypothesis, so nothing is lost for d = 3 |
| the manuscript of 25 October 2026, Theorem 1.2 | all n ≥ 2, exponent 2n/(n−1), loss (log)^(2/p), every cutoff away from 0. The dilation by R gives (LS)_d; the sign of the phase is changed by conjugation. Correct |
| Temur, arXiv:2611.07085, Theorem 1 | loss (log)^(5/p); arbitrary functions in the sectors, constant independent of the net, other radial bands and enlarged sectors allowed. This contains (RS)_d. It is stated under the assumption of results of the preceding manuscript: fix 3 |
| the manuscript of 24 September 2026, Proposition 10.1; Temur, arXiv:2610.12681, Theorem 1 | both with a power loss, d = 3; correct |
| Problem 10 in arXiv:1701.06637 | contributed by Seeger; range d > p/(2−p), and the version with r^(d−1+ε) for p ≤ 2(d+1)/(d+3): correct |
| Roos–Seeger, arXiv:2511.11283v2 (10 May 2026), p. 26 | both quotations found; the first drops a citation number: fix 7 |
| Guth–Wang–Zhang, footnote 2 | correct |
| Cladek, Theorems 1.2, 1.4 | 13/12 (restricted strong type), 36/29, product structure: correct. Conjecture 1.1 there: fix 6 |
| Lee–Rogers–Seeger, Theorem 1.4 | correct; they also ask the question for d = 2, 3: fix 6 |
| Kim (two papers); Lee–Seeger 2013 | range of the paper of 2011: correct (the last one by its description in the survey arXiv:1812.11616; the text itself was not accessible) |
| Lai, Hexagon 2612.04146v2 and 2612.04130v2 | still the newest versions; theorems and all section numbers correct; for the credit in Section 1.5 see Section 9 |
| Goel, Hexagon 2612.02023v1; Beltran–Garrigós–Seeger, 20 December 2026 | correct |
| journal data of all 12 articles | agree with Crossref (for Sogge 1991 Crossref has issue 1; "no. 2" is the usual reference, no change) |

## 5. Novelty

Searches on 22 December 2026, 03:50–04:10 PT (all by words, titles and abstracts unless stated): arXiv (11 queries, one without answer), Crossref (journals since 2024, posted content since June 2026), zbMATH (4), HAL (4), Zenodo and other repositories through DataCite (9), Hexagon (10), World Research State (full text, 6), the collection that contains the two manuscripts (787 titles), two web searches.

**Nothing found** that contains Sph(p,3) for some p > 1, the weak type bound for cone multipliers or the endpoint of local smoothing for d = 3, or these statements for d ≥ 4 beyond the range of 2011, or a proof of (1.1) for all bounded radial m if d ≥ 3. On 20 December 2026 Beltran, Garrigós and Seeger still quote for general functions only d ≥ 4, p > 2+4/(d−3).
Neighbours, no change needed: D. Goel, Zenodo 25444071 (20 December 2026), Theorem 1.1, is a second text with the estimate (RS)_d, for all smooth cones with definite curvature, with a power loss, based on the same manuscript; X. Chen, Zenodo 23965051 (4 November 2026), has critical local smoothing with a loss for more general phases.

## 6. House style

Author line, running head and `pdfauthor`: correct. The disclosure sentence occurs exactly once, in the unnumbered Acknowledgments. No names of companies, products or assistants, no e-mail addresses; the title of Wang's text is left out for this reason, which is acceptable because the arXiv number is given. All 23 references are cited, no undefined labels, no unused macros.

## 7. Issues (all MINOR; exact texts in the diff)

1. **Hypotheses in the theorems.** One sentence is added to the convention ("each of the Theorems 1.1–1.5 contains two statements …"), each theorem refers to the convention, and the sentence "New, as far as we know" gets the upper ends of the ranges and the hypotheses.
2. **Abstract.** "the local smoothing estimate without loss of derivatives": the estimate has the order α(q) > 0; what is absent is the additional ε.
3. **Section 1.3.** Temur's estimate is deduced from results of the other preprint, so both inputs depend on that text.
4. **Section 1.1.** "For d = 2 the answer is known" rests on an unrefereed preprint; now said.
5. **(6.15).** From (6.14) one gets Σ_{l≤j} log H_l ≤ (1+2/κ) log H_j, not 2/κ. (For the chain that is constructed 2/κ is true, but the text deduces it from (6.14).) Now 3/κ, and in Step 6 6τJ/κ = 0.06 and H_j^(0.01+0.06) ≤ H_j^(1/10). Nothing else changes.
6. **Section 1.4.** The conjecture for multipliers supported in an annulus, in the full range, is Conjecture 1.1 of Cladek; Lee, Rogers and Seeger ask for a characterization for some p > 1 in dimensions two and three. Both added.
7. **Section 1.1.** The omission in the quotation from Roos and Seeger is marked.
8. **References [4], [17].** "without named authors" → "without named human authors".
9. **Section 7.5.** Credit for the form (7.6): Theorem 10.1 of the Acta paper.

*Optional, not in the diff:* the remark after Corollary 1.3 of Heo–Nazarov–Seeger (J. Geom. Anal.) says, without details, that Sph(p₁,d) for some p₁ > 1 implies for Re λ = (d−1)/2 the bound H¹ → L^{1,∞} of the global cone multiplier. By Theorem 1.1 this would now hold for every d ≥ 3 without further hypotheses. It could be mentioned with this reservation.

## 8. For the release

The case d = 3 needs no change of the mathematics, except for the constant in fix 5. As STATUS.md says, it is to be released only when the second reconstruction of this part is final; this audit gives no reason against it.

## 9. Comparison with audit 1 (after my verdict was saved)

Both audits, made independently, find all proofs complete and correct, with the same table of inputs. Four fixes coincide (hypotheses in the theorems, d = 2, the quotation, the ranges in "New, as far as we know"). The other points of audit 1, checked by me:

- **F9 (MAJOR, credit): I agree.** I had taken the credit in Section 1.5 as sufficient, because the sections are named. I have now read Sections 4 and 5 of his first preprint and Sections 4, 5 (statement and beginning of the proof) and 9 of the second one next to the paper: Proposition 3.1 for p_♯ = p_c is Lemmas 4.2 and 9.1 of Lai's second preprint. Proposition 4.1 with its proof is Proposition 5.1 of his first preprint, with other exponents, and his second preprint has the same statement for d ≥ 3 (also Proposition 5.1; other scales). Proposition 5.2 and the summation follow its Section 9. "Follows the scheme" says too little; the text of F9 is right. I add only the second reference for Proposition 4.1.
- **F3, F4 (MINOR): correct.** For bounded Λ the region in Lemma 2.2(a) contains α = 0, and its contribution is trivially O(1). In Proposition 3.1(b) the support of ϖ̂ has to be small so that τ stays positive for small L. I had passed over both; neither affects a statement.
- **F5 (MINOR): correct.** The proof gives the failure of (1.5) for all p with 2d/(d+1) ≤ p < ∞, as Section 1.6 says.
- **F6 (MINOR): correct;** Theorem 1.3 of arXiv:2502.05973v2 compared. Its Remark 1.4 also says that the endpoint is open for d = 2, 3.
- **F1 is better than my fix 1**, because each theorem then shows its hypotheses.

**For the merge:** `code_audit2/merged_audits_1_2.diff` (md5 ff321429f5694128459614556cb49d2b) contains all fixes of both audits with the overlaps resolved (F1–F9 with the addition above; my fixes 1 (last part), 2, 3, 5, 6, 8, 9). It applies to draft 1 with `patch -p1`, and the result compiles in three runs without warnings, undefined references or overfull lines (24 pages). It can be used in place of the two single diffs.
