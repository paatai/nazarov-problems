Curated by Paata Ivanisvili

# Strict re-reading, reader 8 (31 December 2026): N105, N053, N233, N234

Started 05:13 PT, finished 05:17 PT. Repository at 15d3af6b5. The other strict reports were not opened.

| Problem | Vote | Confidence | Class or part that is not covered (quotation) | Wording to change |
|---|---|---|---|---|
| N105 | **BACK TO HALF** | 70:30 | n ≥ 2 by transport and not by localization (source: "Instead, here we apply the Lovász–Simonovits localization lemma") | first line and `our_status`, new text below |
| N053 | **STAYS GREEN** | 94:6 | none (open and not asked: the real kernel Re(z̄/z²), measures without the lower bound) | only `catalog/openness/B_riesz.md`, one word (below) |
| N233 | **STAYS GREEN** | 96:4 | none (open and not asked: the true order of F) | only the status line in `catalog/openness/W001_unsolved_page.md` (below) |
| N234 | **STAYS GREEN** | 96:4 | none (open and not asked: the best power of the measure, complex exponents) | none |

## N105: BACK TO HALF (70:30)
**Printed question** (yes/no, on a method): it is "not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one. Instead, here we apply the Lovász–Simonovits localization lemma".

| Named | Covered by |
|---|---|
| "even in dimension one", all κ-concave measures, −∞ < κ ≤ 1 | Theorem on the increasing map: complete, without localization |
| all n ("even" implies them; the statement on the sheet is for K ⊂ ℝⁿ) | Theorem on Monge's map: a plan exists, for all κ ≤ 1 and all Borel sets; but "for n ≥ 2 the proof is also a localization argument" (sheet) |
| Knothe map ("for example a Knothe-type triangular map") | negative theorem; only an example in the restatement, so not decisive |

**Earlier objection.** Three readers (22 December) voted partial because for n ≥ 2 the proof is the method that the source sets against transference plans. The three readers of 29 December voted green (2/3, 70:30, 65:35), but none of them says that a theorem removes this reason: A and C write "No", B writes "For proofs no". They set it aside because the source does not print the condition "without localization". Reader B: "A green disk now would be a change of reading, not of mathematics." `STATE.md` calls the change "a decision on the reading of the source …, not a new theorem". This is the case that rule 9 describes: outvoted, not removed. N104 was similar on 30 December: a question about a method, voted green 3 to 0, and set back by the review for the reason of the earlier votes for partial; it became green again only by a new theorem.
**A specialist who comes new** would accept n = 1 at once. For n ≥ 2 he would say that these are Klartag's needles, and Tsuji (2021), on this very inequality, counts them as "the localization method". The sheet says itself that such a reader "will say: solved for n = 1, open for n ≥ 2". I could not defend a plain green against him.
**Against my vote:** "suitable" excludes no plan, L¹ transport is often called a transport proof (reader B quotes Cavalletti and Mondino on a problem of Villani), and the only named case is settled completely.
**Missing for green:** for n ≥ 2 a proof by a plan that does not split μ into measures on segments.
**First line if half:** "Partial: yes in dimension one, the case that the source names, by the increasing map and without localization (new). For n ≥ 2 the sharp inequality follows from Monge's map for the cost |x−y|, but this proof works on Klartag's needles and is a localization argument, the method that the source uses instead of transference plans; a proof for n ≥ 2 without needles is open."

## N053: STAYS GREEN (94:6)
**Printed question** (request for an example; I read the passage on arXiv, 1307.3678, p. 2): "it would be of interest to construct an AD-regular measure supported on an unrectifiable set for which the conclusion of Theorem 1.1 holds. We have not been able to construct such a measure (yet)."

| Named | Covered by |
|---|---|
| kernel z̄/z², all AD-regular measures of dimension 1 in the plane | Main theorem: T_K bounded on L²(μ) if and only if μ is uniformly rectifiable; no further hypothesis |
| "the conclusion of Theorem 1.1": T_μ(1) bounded off the support | Corollary K, second part |
| "unrectifiable set" (sheet and catalogue: "purely unrectifiable") | Corollary K, for both meanings of the word |

**Is "no such measure exists" an answer?** Yes: it excludes the wanted object completely, and the source gives no other target. The source claims nothing, so "solved, answer no" is right, not "disproved".
**Earlier objections.** The only reason for partial was that the general AD-regular case was missing (audit of 22 December: "There is no (or: there is a) non-flat AD-regular measure that is reflectionless … and has constant density h"). The Main theorem removes it. No vote was overruled.
**Further questions** (real part of the kernel, other k_t, lower density only almost everywhere, higher dimensions) are named on the sheet, the real part already in its first lines. None is in the printed sentence. The source mentions the weaker density condition only for the theorem of Huovinen.
**Wording.** The statement line of P094-Q1 in `B_riesz.md` still says "(equivalently ‖T_μ1‖ < ∞ off the support)". For a fixed measure this is false (length on a segment); the sheet has it right. New: "or, which is a stronger condition, for which ‖T_μ1‖_{L^∞(ℂ∖supp μ)} < ∞".
**Disclosure.** I was one of the blind readers of this theorem. So my vote says nothing new about the proof; it is only about the scope.

## N233: STAYS GREEN (96:4)
**Printed question** (precise, yes/no; I read the archived page, capture of 28 August 2008; the quotation on the sheet is exact, and there is no further condition): is there "a positive function F independent of n such that, with probability 0.99, for any trigonometric polynomial P with spectrum A and for any measurable subset E of I of positive measure" ∫_E|P|² ≥ F(|E|)∫_I|P|²?

| Named | Covered by the theorem on the sheet |
|---|---|
| 1/2 < p < 1 | every p < 1 |
| random A ⊂ {1,…,n} with n^p elements | uniformly random sets with ⌊n^p⌋ elements, also independent selectors |
| "independent of n", "probability 0.99" | one F(p) for probability → 1; another F(p) for probability ≥ 0.99 and every n |
| "any trigonometric polynomial", "any measurable subset E" | all at once; E may depend on A and on P; no restriction on the number of terms |

**Earlier objections.** The reasons for partial were "the bound for sets E chosen after the random spectrum" (audit of 22 December) and "polynomials with more terms" (29 December, 17:53 PT). Both are removed by the theorem itself. No vote was overruled.
**A specialist** would find every quantifier of the question in the theorem. That F is extremely small does not matter: the question asks only for a positive F, and the first lines say that the true order is not known.
**Wording.** The status line of W001-Q5 says only "STILL OPEN"; the line of W001-Q6 also names the answer. New: "STILL OPEN in the literature; solved by this project (the answer is yes), since 2026-12-29; see the last line of this block."

## N234: STAYS GREEN (96:4)
**Printed question** (precise, yes/no; same archived page, quotation exact): "Does there exist a function B(x) tending to 0 as x tends to 0 such that for any exponential polynomial …, which is a linear combination of n arbitrary purely imaginary exponents", the maximum of |P| over I∖E is "at least e^{−B(|E|)n+o(n)} times the maximum over the entire I"?

| Named | Covered by the theorem on the sheet |
|---|---|
| "arbitrary purely imaginary exponents", "linear combination" | all real frequencies, all complex coefficients, no condition on the spread |
| "measurable subset of I of very small measure" | all measurable E ⊂ [0,1]; explicit for \|E\| ≤ 1/10, with Nazarov's lemma for larger E |
| B(0+) = 0, one B for all n and P; o(n) allowed | B(x) = C/log(1/x) for all n ≥ 1, without the term o(n), so more than was asked |

**Earlier objection:** "a central estimate for exceptional sets that reach the ends of the window" (audit of 22 December, called equivalent to the question). It is removed by the theorem, which has no condition on E. No vote was overruled.
**Not named in the question:** the right power of x, the linear rate at the centre, complex exponents. The first is on page 1, the others are in the open list. Nazarov's remark of 1995 asks for a "good estimate" for sets close to I; that is another source, and the sheet says that the rate there is not reached.
**A specialist** may say that √x is the expected rate. The question asks only for B → 0, and the sheet says that the best power is open.

## Remark
For N053, N233 and N234 the reason for the green disk is a new theorem that contains the printed question with all its quantifiers. For N105 it is a new reading of an old theorem. That is the difference between my votes. I noticed no mathematical error; I did not check proofs.
