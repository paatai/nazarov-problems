Curated by Paata Ivanisvili

# Audit record: growth of reflectionless measures at all large radii (N055, Question 10.4 of Jaye and Nazarov)

Written by the integrator, 30 December 2026, last change 02:18 PT.

## 1. Claims

Setting: 1 < s < d−1; μ ≠ 0 is a measure on ℝ^d with μ(B(x,r)) ≤ Λr^s for all balls, reflectionless for the s-Riesz transform. The question: is there ε > 0 with μ(B(0,R)) ≥ R^(s/2+ε) for all sufficiently large R?

- **Theorem G** (non-integer s, 4/3 < s < 3, d > s+1; the constructor states it for s ≥ 3/2): R^(−g)μ(B(0,R)) → ∞ for every g < g_1(s), with g_1(s) = (3s²−4s+4)/(6s−5) for s < 2 and g_1(s) = (s²−2s+2)/(2s−3) for 2 < s < 3. Since g_1(s) > s/2, the answer is yes for these s.
- **Proposition 7.1** (a Liouville theorem on ℝ^k, k−1 < s < k). **Proposition 6.3** (the inner cluster is thin).

## 2. Texts and verdicts

| Text | md5 |
|---|---|
| `constructor_G.md` as audited | b310cdc00297e49d5ea6b9a956a3f375 |
| `constructor_G.md` in this folder (six dated notes, text unchanged) | 0c056871496609d14a59353618c0489b |
| `blind_statements_G.md` | 96b440b763573c9dc3351637397bda9d |
| `audit_hostile_G.md` | 9f9b7545639d9cdd71ef3ab745056ab5 |
| `blind_reconstruction_G.md` | 0650bc46b2c761d5158c961cf5ad502e |

| Claim | Hostile audit | Blind reconstruction (level 1) | Integrator |
|---|---|---|---|
| Theorem G | VALID after F1 | PROVED, for all non-integer s in (4/3, 3) | both proofs read; the constructor's proof and the proof in the paper derived step by step: correct |
| Proposition 7.1 (Liouville) | VALID | PROVED, with another proof | the same |
| Proposition 6.3 (thinness) | VALID | PROVED, with a better result: thickness Ct²/T, no loss of powers of T | the same |
| Remark 9.1 (3 < s < 11/3 and 4 < s < 13/3, d ≤ 11) | VALID | not part of the blind statements | correct; the conditions were checked again for the proof in the paper |

*Independence.* The hostile auditor wrote another text on the same problem (`constructor_H.md`); the idea that the inner cluster is nearly flat and Lemma 6.1 of `constructor_G.md` come from there. The blind reader saw only the statements and the allowed text `targets/reflectionless-square-function/constructor_A.md`, and found a different proof of this part. The integrator had no part in the constructions. In the blind report the integrator derived again the parts that the paper uses (B7, C3, C4 and the scheme of C5, C6); the other parts (B1 to B6, C1) were read once.

## 3. Corrections required by the audit, and where they were made

| | Correction | Where |
|---|---|---|
| F1 | Lemma 6.1: the induction hypothesis must be m_l ≤ δ_0 2^(−2sl) for l ≥ 0 | note in `constructor_G.md`; the paper does not use this lemma |
| F2 | credit: for A = 0 the Liouville theorem is Proposition 3.3 of Jaye and Nazarov, J. Eur. Math. Soc. 21 (2019) | note; paper, after Theorem 1.3; sheet, paragraph "Novelty and credit" |
| F3 | the range 4/3 < s < 3 | note; paper, Theorem 1.1; sheet |
| F4 | χ is the cut-off on ℝ^(d−k) | note; paper, Section 7 |
| F5 | (8.1) with 4.2(b) at the radius 2ρr_j | note; paper, Section 7 |

## 4. The proof in the paper

The paper joins the two proofs and takes the shorter one for each part.
1. Section 3, cubic estimate at every radius: `constructor_G.md`, Section 4. It has no loss, unlike Proposition C1 of the blind report. It is used for every centre.
2. Section 4, bounds for the density and for the far field on the support (Lemmas 4.1, 4.3), and Section 5, thinness with one barrier function: blind report, C2 to C4. No gap in the spectrum of the far-field matrix, no iteration in the radius and no small powers of T are needed.
3. Section 6, Liouville theorem: positivity, coercivity, commutator and regularity from `constructor_G.md`, 7.1 to 7.6. The end is the maximum principle of the blind report, B7, in the notation of the heat flow (Lemma 6.8). So the end point (7.7) and the limit in 7.8 are not needed. For s < k − 1/2 no regularity beyond the hypothesis is needed (Remark 6.9).
4. Section 7: compactness as in both texts. Since the far field is small on the support, the limit equation has no constant vector.

## 5. What this answers, and what it does not

- The answer to the question, in its first form, is yes for all non-integer s in (1,3) with s < d−1, in every dimension. For d = 3 no other s exist.
- Not answered: the integers s ≥ 2; non-integer s > 3 in general; the strong form ε = s/2 for every s for which a nonzero measure exists.
- For non-integer s no nonzero reflectionless measure of this kind is known (problem N052). If there is none, Theorem G is empty.

## 6. Novelty

Searches of 29 and 30 December 2026 (constructor, hostile auditor) found no result on Question 10.4 for all large radii apart from the texts of this project. Known neighbours: Proposition 3.3 of Jaye and Nazarov (nonexistence in ℝ^k for k−1 < s < k); arXiv:2609.32179, which assumes a lower bound for the growth. The cubic identity and the removal of small scales are from `paper/reflectionless-cubic-identity`; the trace argument for the k+1 smallest eigenvalues from `paper/reflectionless-growth`; the pointwise inequality in the maximum principle goes back to A. Córdoba and D. Córdoba (2004).
