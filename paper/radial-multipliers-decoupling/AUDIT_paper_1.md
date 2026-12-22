Curated by Paata Ivanisvili

# AUDIT_paper_1 — paper/radial-multipliers-decoupling (draft 1)

Audited: `main.tex`, md5 a697081fd1c329b58531625483691d0a (1101 lines, 23 pages), unchanged at the end of the audit. Times (PT, Tuesday 22 December 2026): started 03:32, final version 04:03.

## Verdict: ACCEPT WITH FIXES — 0 FATAL, 1 MAJOR (credit, not mathematics), 8 MINOR

Every proof was read line by line and re-derived, including the case d = 3 (Section 6). I found no gap.
**The one MAJOR point (F9):** Sections 3–5 follow two preprints of X. Lai much more closely than "follows the scheme of Lai" says; the statements and proofs of Propositions 3.1 (for p_♯ = p_c), 4.1 and of Section 5.2 are his with minor changes. The source is named with section numbers, so nothing false is claimed, but this should be said plainly before release.
The eight MINOR fixes are wording, two small imprecisions in proofs, one range and one reference. All fixes are in `code_audit1/fixes.diff` (`patch -p1` in the paper folder); together they compile without warnings (24 pages).

**What this verdict does not cover.** (LS)_d and (RS)_d are taken as hypotheses: I compared their statements with the two preprints, not their proofs. The proofs of the refereed inputs (Bourgain–Demeter; Heo–Nazarov–Seeger) were not re-read either. I did not open `blind_reconstruction_d3_*.md` or `AUDIT_paper_2.md`. The release condition of STATUS.md for d = 3 (second blind reconstruction) is not replaced by this audit.

---------------------------------------------------------------------------------------------------------------------------

## 1. What rests on what

| Statement | p < p_* = 2(d+1)/(d+3) (q > q_*) | p_* ≤ p < p_c = 2d/(d+1) (q_c < q ≤ q_*) |
|---|---|---|
| Theorem 1.1 (Sph) | [BD, Thm 1.2] | in place of it (LS)_d and (RS)_d |
| Theorem 1.1, failure for p ≥ p_c | nothing | nothing |
| Theorem 1.2, (1.1) for all bounded radial m | [BD, Thm 1.2], [HNS2, Cor. 1.4] | (LS)_d, (RS)_d, [HNS2, Cor. 1.4] |
| Theorem 1.2, (1.5) for an annulus | [BD, Thm 1.2] | (LS)_d, (RS)_d |
| Theorem 1.3, both statements | [BD, Thm 1.2], [HNS2, Cor. 1.3] | (LS)_d, (RS)_d, [HNS2, Cor. 1.3] |
| Theorem 1.4 (local smoothing), Theorem 1.5 | [BD, Thm 1.2] | (LS)_d, (RS)_d |

I searched Sections 2–7 for all citations: these are the only outside results used in proofs, apart from textbook facts. In particular nothing is used from the two preprints of Lai; the parts that follow them are proved in full.
*Is it said clearly?* In the abstract and in Section 1.3: yes, with the correct ranges. In the theorems: only through the symbol p_♯ and the "Convention" before Theorem 1.1. A theorem quoted alone does not show its hypothesis. **Fix F1** writes the hypothesis into each of the five theorems.

## 2. The inputs, compared with the sources

| Input | Source opened | Result |
|---|---|---|
| Lemma 2.3 | [BD], arXiv version, Theorem 1.2: supp f̂ in the δ-neighbourhood of the truncated cone in ℝⁿ, loss δ^{−ε} for 2 ≤ p ≤ 2n/(n−2) | exact; with n = d+1 the critical exponent is q_*. The passage to separated sets and to the sectors (1.4) is correct |
| Hypothesis Sph, (1.2) | [HNS2], p. 2 | exact |
| Sph ⟹ weak type; Sph ⟹ (1.1) | [HNS2], Corollary 1.3 (stated for d ≥ 2, p_1 > 1, 1 < p < p_1) and Corollary 1.4 (1 < p < p_1 < 2d/(d+1), any Schwartz η ≠ 0, L^p → L^{p,ν}) | exact, hypotheses satisfied |
| Quotations, Theorems 1.1, 1.2 of [HNS1]; quotation from [HNS2], p. 3 | arXiv versions | exact |
| (LS)_d | the manuscript [LS], Theorem 1.2: ‖U(T)P_Nf‖_{L^p(ℝⁿ×[1,2])} ≤ C[log(2+N)]^{2/p}‖f‖_p at p = 2n/(n−1) | (LS)_d follows by scaling, as claimed |
| (RS)_d | [Te] = arXiv:2611.07085v1, Theorem 1: loss [log(2R)]^{5/p}, arbitrary Schwartz pieces, fixed bands and enlargements allowed | (RS)_d follows with R = D²; for bounded D it is trivial. The text deduces its theorem from [LS], as the paper says |
| second source for d = 3 | [CLS, Proposition 10.1], [Te3, Theorem 1] | exact |

The journal versions of [HNS1], [HNS2] were not accessible to me; page numbers refer to the arXiv versions, as the paper says.

## 3. The theorems and the questions on the four sheets

| Sheet, question as printed in the source | Answer in the paper | Complete? |
|---|---|---|
| N157: does the characterization hold for all d ≥ 2, 1 < p < 2d/(d+1); in particular for m supported in an annulus | Theorem 1.2, both questions, d ≥ 3 | yes for d ≥ 3; d = 2 is Lai's preprint |
| N159: (a) ρ_λ for λ > λ(p); (b) weak type for λ = λ(p); 1 < p < 2d/(d+1) | Theorem 1.3, both parts, d ≥ 3 | yes for d ≥ 3 |
| N160: for which (p,d) does Sph(p,d) hold | Theorem 1.1: d ≥ 3, exactly 1 ≤ p < 2d/(d+1) | yes for d ≥ 3 |
| N219: (1.3) without loss for d ≥ 2, q > 2d/(d−1) | Theorem 1.4 for f ∈ 𝒮, hence by density for all f in the potential space | yes for d ≥ 3 |

"Yes" means: for p < p_* on refereed inputs, for p_* ≤ p < p_c under (LS)_d and (RS)_d. The sheets N159, N160 and N219 still list d = 3 as open; STATUS.md gives the reason for the difference. The paper claims nothing else beyond the sheets.

## 4. Proof check, statement by statement

"Correct" means that I re-derived every line. Statements with * were not checked twice before (STATUS.md) or are new in the paper.

| Statement | Verdict | Points re-derived |
|---|---|---|
| (2.1), Lemma 2.1 | correct | constants c_± = e^{∓iπ(d−1)/4}; r^{d−1}A^{−(d−1)} from r^s caps; the main term of (c), its phase σ + ⟨y_0,ν⟩ − π_ν(P) |
| Lemma 2.2 | correct (F3) | \|∇Φ\|² = (b−u)² + bu\|ω−ω_*\|²; exact phase ρ(ς + \|α\|²/2); (b) uses only the amplitude of the smaller radius |
| Lemma 2.3 | correct | see Section 2 |
| Proposition 3.1(a) | correct | only factors with index l ≥ i enter the i-th Fourier support, so the masks have to be removed from coarse to fine, as is done; ⟨z_l,θ_i⟩ = ⟨z_l,θ_i−θ_l⟩ = O(D_i^{−1}); the powers of Z cancel at q = q_*; for q = q_c the transference (3.5) with R = (100Z)^{4d+10} and the exponent −s + d/q = 0 |
| Proposition 3.1(b) | correct (F4) | (d−1)/p_c − s = 1/q_c, (d−1)/p_* − s = 2/q_* |
| Proposition 4.1 | correct | (4.5); mass bound (4.8); pointwise bound (4.9); heavy cubes; identity (4.11): the product of the mask (frequencies ≤ c_1) with φ^♯(·−w) − δ_w has no frequencies in supp φ̂; on cubes of side D² the third coordinate satisfies \|a'\| ≤ √d; powers V^{2ε_1}Aν = V^{2ε_1}E |
| Proposition 5.1, d ≥ 4 | correct | classes; three ranges of L; the sum over R ≥ X is where d ≥ 4 is used: X^{(3−d)/2}U ≤ 1 |
| Proposition 5.2* (both exponents) | correct | order of choices δ → k → B → L_0; V < 2μ^{p_♯} ≤ 2μ²; constants independent of μ, U and the set |
| Theorem 1.5, summation | correct | support estimate with w = U^{δ/d}; (5.4) for n < 0 and n ≥ 0; sum over j by the lacunary values, over n because 1 < p < p_♯ − δ, over U because p < (1−δ)p_♯ |
| Remark 6.1* | correct | \|z\| − l = 𝖤 + O(𝖤²/l), 𝔼 sin(2πρ𝖤) > 0, sum c/l gives log N |
| Lemma 6.2 | correct | area ≥ σ³/4, height ≥ σ²/4, determinant ≥ σ⁵/8 |
| Lemma 6.3* | correct | at least H^{0.987} contacts for each point of 𝒳_1; four exact contacts leave two solutions, z = 0 and z = (H/𝗊(z_1))z_1; count n_0⁴ ≤ H^{3.34} against H^{3.94}, a large margin |
| Lemma 6.4* | correct | ε⁴ = H^{−0.0084} against the loss H^{−0.019} |
| Lemma 6.5* | correct | exact phase (6.7); (6.10); 2κJ ≥ 2·10⁵ makes all tails negligible; e_P = O(H^{−κ+κ/50}) |
| Lemmas 6.6, 6.7* | correct | factor 1 + 1/H, not a constant; a contested tile gives a pair counted in Lemma 6.3 |
| Section 6.5, Steps 1–11* | correct | (6.13)–(6.15); x_* and 𝒫' are chosen for all i before the amplitudes; (6.17) uniform in the number of steps, exponent 4τJ/κ = 0.04; each larger sphere is in O((r'/T)²) lists; Step 10: \|ς\| < T^{1/20} forces a marked direction, and then only the amplitude of the smaller sphere is small, which suffices for Lemma 2.2(b); sums over groups converge because T runs through different powers of two |
| Proposition 7.1* | correct | convergence needs only p' > 2 + 1/(d−1); (7.3); interpolation with values in L²(W) |
| Theorem 1.1 | correct | scaling factor 2^{−jd/p'}, kernel norm min(2^{jd},2^{−jd}); necessity with H_N |
| Theorem 1.2 | correct (F5) | |
| Theorem 1.3, second statement* (Section 7.4, "please check") | **correct and complete** | λ(·) is decreasing, so p_0 < p exists; Marcinkiewicz between weak (p_0,p_0) and L²; the subordination integral equals B(λ_0+1, λ−λ_0)(1−x)^λ; dilations in τ preserve multiplier norms |
| Lemma 7.3, Theorem 1.4 | correct | total power of R is α; atomic decomposition for each t; (1.6) by scaling |

*Independence of d ≥ 4 from Section 6:* confirmed. For d ≥ 4 everything is proved without Section 6, so the fallback in STATUS.md works.

## 5. Issues and fixes (F1–F8 MINOR, F9 MAJOR)

| # | Place | Issue | Fix (exact text in the diff) |
|---|---|---|---|
| F1 | Convention, Theorems 1.1–1.5 | the hypothesis on (LS)_d, (RS)_d is hidden in p_♯, q_♯ | "let 1 < p < p_*, or 1 < p < p_c if (LS)_d and (RS)_d hold" in each theorem; Theorem 1.4 with q |
| F2 | end of Section 1.1 | "For d = 2 the answer is known" rests on an unrefereed preprint, which is said only in Section 1.4 | "For d = 2 the answer is yes; except for the first statement on ρ_λ this rests on a recent unrefereed preprint" |
| F3 | proof of Lemma 2.2(a) | the remaining region is \|α\|² ∼ Λ only for large Λ; for bounded Λ it contains α = 0, where the α-gradient vanishes | one sentence: for bounded Λ this region contributes O(1) |
| F4 | proof of Proposition 3.1(b) | "supp ϖ̂ compact" does not keep τ in a compact subset of (0,∞) for small L, as (1.4) requires | supp ϖ̂ ⊂ {\|·\| ≤ c_0/2} |
| F5 | Theorem 1.2, its proof, Section 1.6 | the theorem says that (1.5) fails for p_c ≤ p ≤ 2, Section 1.6 says for all p ≥ p_c; the proof works for p_c ≤ p < ∞ | p_c ≤ p < ∞ in the theorem and in the proof |
| F6 | Section 1.4 | the best earlier local smoothing range for d ≥ 3 (Gan, He, Li, Wu, arXiv:2502.05973, Theorem 1.3) is not mentioned | half a sentence and a bibliography entry |
| F7 | Section 1.1 | in the quotation from Roos and Seeger a reference number is left out without a mark | "[…]" |
| F8 | Section 1.4 | "Sph(p,3) for every p > 1" read literally contradicts Theorem 1.1; for the annulus (1.1) is Lai's | "the cases d = 3, p > 1 and d ≥ 4, p ≥ 2(d−1)/(d+1) of Theorem 1.1, the corresponding cases of (1.1) for general m, …" |
| **F9** | Section 1.5; heading of Proposition 4.1 | credit to Lai too weak, see the verdict and Section 7 | "is due to Lai, and we follow his texts closely (…). In particular, Proposition 3.1 for p_♯ = p_c is [La2, Lemmas 4.2 and 9.1], Proposition 4.1 and its proof are those of [La1, Proposition 5.1] with minor changes, and the level set estimate and the summation in Section 5 are as in [La2, Section 9]. We give complete proofs."; heading "(after [La1, Proposition 5.1])" |

*Remark, no change needed:* for p_* ≤ p < p_c the second statement of Theorem 1.3 needs only (LS)_d by another argument (sheet N159, Theorem 1; claimed also in [Go]). The paper's version is correct but assumes more.

## 6. Numerical checks

`code_audit1/check_identities.py` (output `out_check_identities.txt`); floating point, evidence only. Confirmed: (2.1) for d = 3, 4, 5, 7; the main term in Lemma 2.1(c); (3.1) and the bounds for 𝓛; (4.11) with relative error 10^{−13}; (6.7); the determinant bound of Lemma 6.2; the second solution in Lemma 6.3; the subordination formula; all exponent identities of Sections 3, 4 and 7 in exact arithmetic for 3 ≤ d ≤ 39.

## 7. Credit, literature, novelty

- *Credits to Lai, Sections 3–5 of the paper (F9):* compared with [La1, Sections 4, 5, 11] and [La2, Sections 4, 5 (beginning), 9]. The masks, the removal from coarse to fine scales, the transference (3.5) with the same R = (100Z)^{4d+10}, the scales (4.1), the measure for each direction, the heavy cubes, the strips, identity (4.11) with its proof (his (5.10)), the choice of the scales in Proposition 5.2 and the summation in Section 5.2 are there. New in these sections: decoupling at q_* in place of (LS)_d and (RS)_d, the general exponent p_♯, and the L² step for d ≥ 4 with arbitrary coefficients, whose idea is credited to [HNS1].
- *Credits to Lai, Section 6:* compared with [La1, Section 9 (first half), Section 10] and the statements of his Propositions 7.1 and 8.2. Section 1.5 is accurate here ("we follow Sections 9 and 10 closely"): the change of variables, the deletion operators, the chain of scales, the random translation, the lists and the comparison of groups are Lai's; the counting Lemmas 6.3 and 6.4 replace his two propositions and are different. The L²-average form of Proposition 7.1(b) is as in [La1, Lemma 13.1], covered by "Sections 12 and 13".
- *Other statements compared with the sources:* [GOPSS, Problem 10], [RS, p. 26], [GWZ, footnote 2], [Cl, Theorems 1.2, 1.4], [LRS, Theorem 1.4], [Ki1, Theorem 1.1], [Ki2, Theorem 1.2], [Go], [BGS]: all correct. Crossref agrees with the journal data of the twelve published entries, except that it gives no pages for [LRS], no volume for [BD], and issue 1 for [So] (the paper's "no. 2" is the usual one; no change). The texts [GS], [LeS], [Mo] and [So] were not opened.
- *Novelty* (22 December 2026: two web searches, the 40 most recent hits of an arXiv abstract search, up to 17 December, and a title search on the preprint server of [La1], [La2], [Go]): no other text on Sph(p,d), on (1.1) for general m, on the critical order for the cone or on (1.3) for d ≥ 3 beyond the range of 2011. "New, as far as we know" is justified, with the wording of F8.

## 8. House style

Author line and pdfauthor "Curated by Paata Ivanisvili": yes. The disclosure sentence occurs exactly once, in the unnumbered Acknowledgments. No other product, company, model or assistant names and no e-mail addresses. The entries [Go], [La1], [La2] contain the name of the preprint server, which is needed to find them; [LS], [CLS], [Wa] are cited without the names in question, and the text says how to find them. All references are cited, there are no undefined labels, no warnings and no overfull boxes.
