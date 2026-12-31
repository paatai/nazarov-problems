Curated by Paata Ivanisvili

# Audit record: growth of reflectionless measures at all large radii (N055, Question 10.4 of Jaye and Nazarov)

Written by the integrator. Version 1 (non-integer s < 3): 30 December 2026, 02:24 PT, published (commit 28b99712a). Version 2.0: 30 December 2026, 04:34 PT. It contains only results that have passed a hostile audit and a blind reconstruction. A further text (H3: non-integer s > 4 under (C), and a theorem on planes) has passed its hostile audit; its blind reconstruction is not finished, and it is not contained in this version.

## 1. Claims

Setting: 1 < s < d−1; μ ≠ 0 is a measure on ℝ^d with μ(B(x,r)) ≤ Λr^s for all balls, reflectionless for the s-Riesz transform. The question: is there ε > 0 with μ(B(0,R)) ≥ R^(s/2+ε) for all sufficiently large R?

(P): s ≤ 3, or s ≥ d−3, or d ≤ 11. (C): s ≤ 5, or s ≥ d−3, or d ≤ 19 (d ≤ 15 in the texts R2, R3; see Section 5, item 4).

| Text | Range | Growth faster than R^g for every g below |
|---|---|---|
| G | non-integer 4/3 < s < 3 | g_1(s) |
| G2 | s = 2, d ≥ 4 | 1+ε(d) |
| R2 | non-integer s with (P) | g_1(s) = [3s+u(s−1)]/(3+2u), u = 3s−2⌈s⌉ |
| H2 | 3 < s < 4; s = 4, d ≥ 6 | (2s−1)/3; 2+ε(d) |
| R3 | integers s ≥ 5 with (C) | 2(s−1)/3 |

Together: the answer to the question is yes for all s ∈ (1,d−1) with s ≠ 3 and [s ≤ 4, or s ≥ d−3, or d ≤ 11, or s an integer and (s = 5 or d ≤ 19)].

## 2. Texts

| Text | md5 as audited | md5 in this folder (with a dated note at the head) |
|---|---|---|
| `constructor_G.md` | b310cdc00297e49d5ea6b9a956a3f375 | 0c056871496609d14a59353618c0489b |
| `constructor_G2.md` | 9fc37ad2fd35cfe27cd51574486eba4e | a8e4b0de144c20e7f2240fd98193133e |
| `constructor_R.md` | 697cb1d951c54cafed18528270e910a2 | 21ee32380012c117ea5bc2c44bf989b6 |
| `constructor_R2.md` | 264b6e9ddf6c841eccaff883733eb34e | 2143402aacbb46c6f31797dff7b2f27f |
| `constructor_H2.md` | 32bfd8e0f1022b0103bcebbffcda5de7 | d03aa0db16394224eb1472baab4cf1d7 |
| `constructor_R3.md` | d72fddf1113ea6479caa2e7d55634e59 | 6fa02bc3c79295ed9e008407f3312309 |

`constructor_R.md` (non-integer 4 < s < 5 with (P)) is contained in R2; it is kept because R2 and the blind reports refer to it.

## 3. Verdicts

| Claim | Hostile audit | Blind reconstruction | Integrator |
|---|---|---|---|
| G: non-integer s < 3 | VALID after F1 | PROVED (level 1) | derived again in the form of the paper |
| G2: s = 2 | VALID after F1 | PROVED (level 2; second blind reader. A first blind reader had proved Steps 1–3 and reduced the theorem to Step 4) | derived again in the form of the paper |
| R2, Section 2 (form with one centre) | VALID | PROVED, for the larger range d ≤ 19 | derived again; in the paper as a limit of `paper/reflectionless-growth`, Section 14 |
| R2: non-integer s with (P) | VALID WITH FIXES (one sentence for s ≤ 4/3, one credit) | PROVED, under a weaker condition | read; the paper has the exponent (2s−1)/3 in place of g_1(s) for s > 13/3 (Section 5, item 9) |
| H2(a): 3 < s < 4 | VALID (six cosmetic points, one credit) | PROVED | derived again in the form of the paper |
| H2(b): s = 4 | VALID | PROVED | derived again in the form of the paper |
| H2, Theorem 4.3 (small gain) | VALID | PROVED, for 3 < s < 5 | replaced by a shorter proof |
| R3: integers s ≥ 5 | VALID (six cosmetic points, one credit) | PROVED, with d ≤ 19; also s = 3 with the exponent 4/3 | derived again in the form of the paper |
| R1: 4 < s < 5 with (P) | VALID | PROVED | read |

Files: `audit_hostile_*.md`, `blind_reconstruction_*.md`, `blind_statements_*.md`, programs in the folders `code_*` and `n055_*_code`.

*Independence.* The hostile auditor of G wrote H and H2. The nearly flat cluster and one lemma of G come from H, and the small gain in G2 adapts a theorem from there. The hostile auditors and the blind reconstructors of R2, H2 and R3 had no part in these texts. The integrator had no part in the constructions.

## 3a. Paper audits

Two independent auditors read the draft of version 2 (47 pages, md5 53bb060f…) and derived every statement again: ACCEPT WITH FIXES, only minor points (`paper/reflectionless-growth-all-radii/AUDIT_paper_1.md`, `AUDIT_paper_2.md`; fixes in `REVISIONS.md`). They examined in particular the points in Section 5 below, which are not in the audited constructor texts, and found them correct.

## 4. Corrections required by the audits, and where they were made

The constructor texts are unchanged; their heads carry a dated note. The paper contains the proofs with all fixes.

| | Correction | Where |
|---|---|---|
| G, F1–F5; G2, F1–F7 | see version 1 of this record; F1 of G2: a > 0 for integer s needs a reason | paper: the iteration of Lemma 6.1 of G is not used any more; a > 0 by Proposition 10.2 of Jaye and Nazarov (Section 3.1) |
| R2, issue 1 | for s ≤ 4/3 there is nothing to prove; s > 4/3 is assumed | paper, Theorem 6.3; sheet, first theorem |
| R2 issue 2, H2 C7, R3 C1 | credit: Eilertsen, J. Funct. Anal. 185 (2001), 342–366, for the form with one centre (s ≤ 5 or s ≥ d−3) | paper, before the proof of Lemma 4.10; sheet, step 1 and "Novelty and credit" |
| H2 C1, C2, C3; R3 C3 | small corrections in the mean estimate and in the estimate at one centre | paper, Proposition 4.8 and Proposition 4.11, written anew |
| H2 C4; R3 C7 | Lemma 6.1 of G only in corrected form | not used any more |
| H2 C5 | factor in the definition of the thickness | paper: new choice of h in the proof of Theorem 6.3 |
| H2 C6; R3 C5 | uniformity of the multipliers for negative κ | paper, Lemma 4.5(i) and Proposition 4.4, with the weight min(u,1/u)^ϑ |
| R3 C2 | a > 0; the potential bound without Theorem Q | paper, Section 3.1 and Lemma 5.1 |
| R3 C4, C6 | range of (2−b)/2; a logarithm | do not occur in the paper |

*Version 1 of the paper (published):* the reference for the elementary inequality for shells is (2.6) in `paper/reflectionless-cubic-identity`, not (2.7). Corrected in version 2.

## 5. What the paper does differently from the audited texts

These points were written by the integrator. The auditors of the constructor texts have not seen them; both paper auditors have checked them.

1. *One density theorem* (Theorem 4.1) for all cases. The mean estimate is proved once for the square function (s = 2, 3) and for the form with two kernels (s > 3).
2. *The small gain* (Theorem 12.1 of G2, Theorem 4.3 of H2, Theorem 3.2 of R3) follows from an elementary lemma of half a page (Lemma 4.12): weighted summation over the scales and summation by parts.
3. *Field on the support and thinness* (Section 5) use only the pointwise bound of the density theorem, at all centres. One barrier function suffices; there is no iteration and no loss of powers of T on the first level. For s < 3 this is the form of the blind reconstruction of G.
4. *Condition (C) with d ≤ 19.* It is used only through Lemma 2.1, and this is proved in `paper/reflectionless-growth`, Lemma 14.7. The hostile audit and the blind reconstruction of R2 say the same.
5. *One blow-up proposition* (Proposition 6.1) for both levels, and one formula g(s,A) = [s+A(s−1)]/(1+2A) for all non-integer s. For A = (3s−2k)/3 this is g_1(s), for A = 1 it is (2s−1)/3.
6. *One Liouville theorem* (Theorem 1.2) for k−1 < s ≤ k, with an energy bound for one exponent.
7. *Integers:* the exponent is G_s+ε for every integer s ≥ 2, with G_2 = 1, G_3 = 4/3, G_s = 2(s−1)/3. For s = 3 the exponent 4/3 is confirmed by the blind reconstruction of R3; the additional ε for s = 3 and s ≥ 5 is only in the paper.
8. For non-integer s > 3 in the range of the paper the exponent b = s−⌈s⌉+1 is used in the form with two kernels. With this b planes of dimension ⌊s⌋ do not satisfy the hypotheses of the Liouville theorem, and one proof covers all these s.
9. For non-integer s > 13/3 with (P) the exponent is (2s−1)/3. The blind reconstruction of R2 gives the answer yes with the smaller exponent g_1(s). The larger exponent rests on the two paper audits (and, for 3 < s < 4, on both checks of H2).

## 6. What this answers, and what it does not

- The first form of Question 10.4 is answered (yes) for all s ∈ (1,d−1) with s ≠ 3 and [s ≤ 4, or s ≥ d−3, or d ≤ 11, or s an integer and (s = 5 or d ≤ 19)]. For d ≤ 11 only s = 3 is left. For d = 3 and d = 4 this is the whole range of the question.
- Not answered: s = 3 for d ≥ 5 (the exponent is 4/3 and a little more; needed is more than 3/2); non-integer s ∈ (4,d−3) for d ≥ 12; integers s ∈ (5,d−3) for d ≥ 20.
- Not answered: the strong form ε = s/2, for every s for which a nonzero measure exists. For s = 2 and s = 4 the number ε(d) is not explicit.
- The radius from which on the bound holds depends on μ. The question allows this.
- For non-integer s no nonzero reflectionless measure of this kind is known (problem N052). If there is none for some s, the theorem is empty for this s.

## 7. Novelty and credit

Searches of 29 and 30 December 2026 (constructors, all hostile auditors) found no result on Question 10.4 for all large radii apart from the texts of this project. Known neighbours: Proposition 3.3 of Jaye and Nazarov (nonexistence in ℝ^k for k−1 < s < k); arXiv:2609.32179, which assumes a lower bound for the growth. The cubic identity and the removal of small scales are from `paper/reflectionless-cubic-identity`; the trace argument for the smallest eigenvalues and the form with one centre for κ < s−1 from `paper/reflectionless-growth`; the inequality for square functions from `paper/reflectionless-growth-small-order`. Eilertsen (2001): positivity of the form with one centre. Calderón (1965): commutators; the paper gives an elementary proof of the case that is needed. Córdoba and Córdoba (2004): the pointwise inequality for fractional Laplacians.

## 8. Not checked

The proofs in [JN18] behind the facts on reflectionless measures. The numerical statements on d ≥ 20 are not proofs. No human referee has read the texts; all checks were made by automated readers.

## 9. Recorded

30 December 2026, 04:48 PT. Version 2.0 was published in commit e24283e60 (04:39 PT). Entered: `problems.yaml` (N055), `catalog/openness/B_riesz.md` (P104-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`, and the dated notes of `INTEGRATION.md`, part (f), in the four companion papers. N055 stays **partial**, literature status STILL OPEN; no count changed. *(Added later on 30 December 2026, 07:57 PT: the remaining orders are settled, the answer is yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not, see `targets/riesz-growth-remaining-orders/AUDIT.md`. N055 is **solved**; the strong form ε = s/2 is open.)*

*A text that is named but not stored (added 31 December 2026, 13:35 PT).* `constructor_H.md` (md5 e96fbc03e26ae5dff7270cbc139609ab), called [H] in `constructor_H2.md` and named in G and G2, was an earlier attempt that did not reach its goal. No proof here depends on it. Its Lemma H1 is proved in `constructor_G.md` (Lemma 6.1), its Theorem H7 in `constructor_G2.md` (Theorem 12.1); the auditor of G2 also read Section 6 of [H], with Theorem H7, and found it valid with two small corrections. The other claims of [H] had no second reader and are not used. (Theorem H4 of `constructor_H3.md`, which is used, is a different statement.)
