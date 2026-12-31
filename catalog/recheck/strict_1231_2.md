Curated by Paata Ivanisvili

# Strict re-reading, reader 2: N028, N058, N138, N233

31 December 2026, 05:13 to 05:21 PT. **N058, N138 and N233 stay green, N028 goes back to half.** The other strict reports were not opened. No proof was checked again; I noticed no error.
Read: the sheets, `problems.yaml`, `catalog/openness/`, the sources (N028, N058 in the arXiv text; N138, N233 as quoted on the sheets), and the votes in `catalog/recheck/`: panels 1 to 3 and 10 to 12, the panels of 29 December, reverse audits 1 to 3. On N138 and N233 there are only reverse audits; the status audits do not mention the four problems.

| Problem | Vote | Confidence | Class or part that is not covered (quotation) | Wording to change |
|---|---|---|---|---|
| N028 | **BACK TO HALF** | 75:25 | "all components of the m-linear Riesz transforms together, with different weights on the functions, if m = 2 and n ≥ 2 (the most usual bilinear case)"; "target exponents p ≤ 1, and matrix weights"; "classes of m-linear operators with cancellation, m ≥ 2" | "solved" → "partial", text below |
| N058 | **STAYS GREEN** | 65:35 | nothing in the printed sentence. Only words that we added: "a direct, non-geometric proof" (catalogue), "Direct proof" (title), for d ≥ 63 (integers s: d ≥ 65), s > 15, d−s > 15 | title and catalogue statement, text below |
| N138 | **STAYS GREEN** | 95:5 | none | none needed |
| N233 | **STAYS GREEN** | 95:5 | none | none needed |

## N028
**Question.** Section 14: "How much information will be lost on this way?" Open-ended, about an amount, for weighted inequalities and the operators A_{S,m}, all m. The source gives no target ("we prefer to abstain from discussing this issue").

| Class named in the source, on the sheet or in the catalogue | Covered? |
|---|---|
| all Calderón–Zygmund operators together, all m, all weights | yes, nothing is lost (known in substance) |
| m = 1, one or two weights | yes, up to refinements |
| m ≥ 2, weights on all functions, p > 1, against R₁⁽¹⁾, …, R₁⁽ᵐ⁾ (n ≥ 2) | yes, exact exponent |
| the same against all components R_j⁽ⁱ⁾ | in many cases; **no** for m = 2, n ≥ 2, different weights (1/6 to 1/5 for p = 2, p₁ = p₂ = 4) and for some p < 2 |
| the same against all normalized operators with cancellation ("cancellation", statement (a)) | **no**: upper bounds like those for m = 1 are on the sheet's list of open points |
| p ≤ 1 (statement (b): all 1 < p₁, …, p_m < ∞; Theorem 17.1 of the source: "Define p > 0") | **no**, except for all operators together |
| endpoint p = 1 for given operators; matrix weights (statement (a)) | **no** |

**Earlier objections.** Removed by theorems: "only m = 1" (panels 1 to 3) and the conditions of panels 10 and 11. Not removed: (M2) of panel 12 for m = 2, n ≥ 2; the sheet says so itself ("It is not removed for all components and different weights if m = 2 and n ≥ 2"). Not removed: "all normalized ones with cancellation, and by which power" (panel 3, similar panel 1); the panel of 29 December does not mention it. Not removed: p ≤ 1, which all three members of that panel name against their own vote. Their answer, that the gaps are small and belong to a list that we chose, is a vote, not a theorem (rule 9).

**A specialist** would call this a strong partial answer: its complete part was known in substance, and the first page says that "the most usual bilinear case" is open. Best argument for green: the source names no family, and for one natural family the exponent is exact for all m and all p > 1.

**Wording** (sheet, first page and "Our progress"; `our_status`). Old: "solved: an open-ended question, answered for target exponents p > 1." New: "partial: an open-ended question. For target exponents p > 1 it is answered against the natural families of m-linear Riesz transforms, except in the cases listed below; target exponents p ≤ 1, the endpoint p = 1 for given operators and matrix weights are not treated."

## N058
**Question.** Section 1.4: "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)" The target is precise: one of the two implications, for all non-atomic locally finite measures and all 0 < s < d.

| Class | Covered? |
|---|---|
| all measures, all 0 < s < d, both implications | yes, Theorem 5 |
| "without going through (iv)" | yes: neither (iv) nor a theorem that starts from (iv) is used |
| "direct" (title), "direct, non-geometric" (catalogue) | if d ≤ 62, s ≤ 15 or d−s ≤ 15 yes, without compactness (Theorems 1 to 3); for the other pairs no (proof by contradiction, limit planes). The words are ours; the authors call their own compactness argument "a new direct proof" |
| the Riesz transform alone; explicit constants | open for the other pairs; not asked, and named in the first lines |

**Earlier objections.** No proof for large d and s in the middle (three votes of 22 December, reverse audit 1): removed by Theorem 5. For s ∉ ℤ the middle quantity is comparable to the Wolff energy W (29 December): W ≤ C∫S_ν²dν by Theorem 3.1 of the source, and ∫S_ν²dν ≤ C sup_K∫|T_Kν|²dν by random signs. So *every* Q with Q ≤ C∫S_ν²dν and sup_K∫|T_Kν|²dν ≤ C(Q + Λ²ν(ℝᵈ)), that is, the middle quantity of any such proof, is comparable to W up to Λ²ν(ℝᵈ). Hence this cannot be the test for "going through (iv)"; the test is whether (iv) is used. (My remark; nobody else has read it.) For s < 1 Theorem 5 avoids the density of W, which occurs in the proof of Theorem 1. Planes occur for integers s; the source does not exclude them.

**A specialist** would say yes for integers s: no sums of β-numbers, no corona decomposition. For s ∉ ℤ and the other pairs the answer is formal, because the first half has the method of the source; so I am not above 65:35.

**Wording.** Title, new: "Square functions and singular integrals: a proof of the implications without the energy conditions". Catalogue P110-Q3, new: "give a proof of (iii)⇒(ii) or of (ii)⇒(i) in JNT's Theorem 1.3 that does not go through the energy characterization (iv)" (old: "give a direct, non-geometric proof … that avoids …"). With the old words the disk would claim too much.

## N138
**Question.** Page 107: the inequality ∫_I |Σ a_j e^{2πiλ_j t}| dt ≥ c Σ |a_j|/j holds for real λ_j with gaps ≥ 1 and a_j ∈ ℂ on intervals of length Δ > 1; "we do not know whether one can take Δ = 1". Yes or no; no conjecture.

**Classes.** All 1-separated real frequencies, all N, all a_j ∈ ℂ, length exactly 1, an absolute constant (source, sheet, catalogue P007-Q1): covered by the Main Theorem, the answer is no. Littlewood's case a_j = 1: covered, the answer is yes (Theorem A). The behaviour of the constants (second part of Question 2 in the survey of Jaming and Saba) and the good sets of frequencies: open, not in Nazarov's sentence, and named as open on the first page.

**In substance?** Yes: there is no positive constant at all, already for gaps between 1 and 2 and real coefficients. **Earlier objection** (reverse audit 2): "The inequality for all complex a_j" is missing. Removed by the Main Theorem. **A specialist** can read the proof on the sheet (two pages); I followed its main line without finding an error, but did not check every constant.

**Wording.** Nothing necessary. "Solved: the answer is no" is closer to the source than "disproved".

## N233
**Question.** Problem 5 of the page: for 1/2 < p < 1 and a random A ⊂ {1, …, n} with n^p elements, is there "a positive function F independent of n such that, with probability 0.99, for any trigonometric polynomial P with spectrum A and for any measurable subset E of I of positive measure" ∫_E|P|² ≥ F(|E|)∫_I|P|²? Yes or no.

**Classes.** All 1/2 < p < 1, ⌊n^p⌋ random elements, all polynomials, all measurable E (also chosen after A and P), F independent of n, probability at least 0.99 for every n: all covered by the theorem, for every p < 1. The true order of F: open, not asked, named in the first lines.

**Earlier objection** (reverse audit 3): "The bound for sets E chosen after the random spectrum" is missing. Removed by the theorem, word for word. **A specialist** would call the question answered: F is extremely small, but the source asks only for a positive function. The proof has 34 pages; I did not check it and rely on the audits named on the sheet.

**Wording.** Nothing necessary.
