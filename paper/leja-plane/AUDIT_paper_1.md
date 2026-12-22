Curated by Paata Ivanisvili

# Paper audit 1 — `paper/leja-plane` (problem N162)

- Audited: `main.tex`, draft 1, md5 9768b8df218b76df8e8c6421f9f3c640 (15 pages); unchanged at the end of the audit.
- Audit: 22 December 2026, 06:59–07:17 PT. The other auditor's files were not opened.
- Fixes: `code_audit1/fixes.diff` (`patch -p1` inside the paper folder), tested on a copy: 15 pages, no overfull boxes, no undefined references.

## 1. Verdict: ACCEPT WITH FIXES
FATAL 0, MAJOR 1 (one sentence of credit), MINOR 7. No mathematical error was found. All proofs in the paper are complete and correct as printed.

## 2. The proofs, line by line
| Statement | Proof in the paper |
|---|---|
| Section 2: (P1)–(P3), Lemmas 2.1, 2.2, (2.1)–(2.4) | complete and correct |
| Theorem 3, (1.6): Lemma 3.1, (3.3), averages over windows that end at n | complete and correct; C depends only on A, b, τ, c |
| Theorem 3, (1.7): circles, energy, Cauchy–Schwarz | complete and correct |
| Theorem 4 and the remark after it | complete and correct |
| Propositions 5 and 6 | complete and correct |
| Theorem 2: Lemmas 4.1–4.3, Section 4.3, the examples | complete and correct |
| Theorem 1: Lemmas 5.1–5.7, Proposition 7, Sections 5.7 and 5.8 | complete and correct |

Theorem 2 for turning at most π/4 had one proof and one check before (`targets/leja-complex-3/AUDIT.md`, "There is no second independent proof"). This audit is a second reading of that proof, independent of the first one. The points that needed most care:
- *Lemma 4.3.* For |x| > |Q| the point Q lies between 0 and x. All directions of x−p, p ∈ [P,Q], and of Q−P lie in Ψ, so (Q−P)²/(x−p)² has argument at most π/2, and log|x−p| is concave on the segment. Then |x−Z| ≤ |x| follows from (4.1) in the form ψ_P ≤ ψ_Q ≤ ψ, and from |Q−Z| ≤ |Q|. The angle π/4 is needed: a local search finds a violation already at turning 0.27π.
- *The law of the reference point.* When P_s is replaced by x_j, the new probability of x_j is α_s + β_s(α_{s+1}−α_s)/β_s = α_{s+1}. The sequence of pairs does not depend on the random choices, so only the marginal laws are needed, and e_j is computed with them.
- *Constants.* 1/e < 2.76·(2/15); 0.217·e^{e^{2/15}} = 0.680; 4T^{3.76} ≤ 4(D/Δ)^{7.52}; S ≤ 1 + 15 log(D/Δ) for every choice, also if Q_* = x_q.
- *Section 5.* In Lemma 5.6 (rules (S4) and (U)) and Lemma 5.7 (case |ξ*| < d/16: b is never replaced) the bookkeeping of the references is right. The expectation of each term is the cost of the node, and S ≤ E holds for every path, so one path satisfies both bounds in (5.7), as required by fix F1 of `leja-complex-2`. Fix F2 of that audit (the case m = 0 in (b), ℓ > 0 only for τ < 1) is also included.
- *Proof of Theorem 1, Case 2.* For a node x_j in 𝔻, x_k ∈ 𝔻, ρ(x_k,x_j) ≥ τ; the harmonic measure of {δ < s} is at most 2n⁴s; the term with log|u−x_k| has the right sign.

## 3. Findings
Line numbers refer to the audited `main.tex`. Every replacement text is in `fixes.diff`.

**MAJOR**
1. *Credit (line 147).* "As far as we know, Theorems 1–4 are new, apart from the special cases just mentioned (for Theorem 1, τ = 1 with a starting point on the circle …)". This is not true for Theorem 1. The cited paper [9] of this project contains the case K = 𝕋 for every τ (Theorem B(ii)). It also contains the case τ = 1 with a starting point in 𝔻, with an exponent that depends on the starting point (Theorem C). Theorem 1 answers Problem 10.4 of [9]. Moreover (5.9) with k = 0 gives |∏_{1≤j<n}(x_0−x_j)| ≥ n^{−C}, which answers the second question of Problem 10.5 there. New text: these cases are named.

**MINOR**
2. *Credit (line 150).* The random choice between the two references is the probabilistic form of the average in [AN]; Pouchol, arXiv:2607.01836v2, Section 3.1, introduced this form. Andrievskii and Nazarov use a weighted geometric mean over all strategies. (Fix F1 of the audit of `leja-complex-3`, part A2.)
3. *Attribution (line 145).* "Steinerberger showed that on the circle the averages of log‖w_n‖ over n ≤ N are O(log N)": this is a step in the proof of his Theorem 2, whose statement is about discrepancy. New text says this.
4. *Open question (d) (line 162).* The answer is known for circles ([9], Proposition 7.4), and the two questions are Problems 10.2 and 10.3 of [9]. For convex arcs of turning at most π/4 the answer is Theorem 2, even without the separation of x_1, …, x_{q−1}. The text now says this.
5. *Attribution (line 318).* The words "for Leja points" should apply to both claims (Pritsker, Corollaries 2.3 and 2.5, treat Leja points, τ = 1); his bound (2.5) holds for g > 1/n.
6. *Notation (lines 624 and 628).* κ is the exponent of (1.3), and Section 5 uses λ from (1.3); so the number log(20/19) should have another name (κ_0).
7. *Redundant condition (line 645).* n_0² ≥ 2e²/τ follows from n_0 ≥ max(4, 4e²/τ).
8. *Reference (line 698).* Version 2 of [Po] should be named, since the paper refers to numbers of that version.

*Not in the diff:* nothing stronger than the text was found that is worth a change. The constants 8 and 15 in (1.5) can be improved, but the paper rightly does not try this.

## 4. Credits and sources
| Source | Claim in the paper | Checked in | Result |
|---|---|---|---|
| Andrievskii–Nazarov, arXiv:2111.04607 | (1.3) with κ, λ; quotation from Section 2; I_τ is (3.1); Lemma 1; Key Lemma 2 (no separation for x_q); Elementary Inequality 1 = (F1) | full text | correct |
| Pouchol, arXiv:2607.01836v2 | O(n^{1+γ}), γ ≈ 0.6304, for finite unions of intervals, τ = 1; lim sup Λ_n(W_n/n)^{1/2} ≥ 2^{−1/2}; formula (12) | full text | correct (finding 2) |
| Pritsker, arXiv:1307.6076 | Theorem 2.2, (2.5), (2.6), Corollaries 2.3 and 2.5; Hölder condition for uniformly perfect sets | full text | correct (finding 5) |
| Carleson–Totik 2004 | Theorem 1.7 (b ⟹ a for every compact set), pp. 562–563 with Pommerenke's capacity density | full text | correct |
| Steinerberger, arXiv:2006.10708 | averages of log‖w_n‖ | full text | in a proof (finding 3) |
| Irigoyen, arXiv:1411.5527; Ounaïes, arXiv:1607.02006 | bounds for the disc; images under exterior maps | full text | correct |
| Chui–Zhong, arXiv:2209.04550 | order log² n (numerical) | full text | correct |
| Totik 2023 | Λ_n^{1/n} → 1 for every τ and every K of positive capacity | abstract | correct |
| Calvi–Phung 2011, Chkifa 2013 | O(n log n); 2n | statements in Ounaïes and Irigoyen | correct |
| Taylor–Totik 2010, Götz 2001, Siciak 1967, Saff–Totik | | not opened; earlier checks of this project | — |

Bibliographic data checked with Crossref (Carleson–Totik with the text of the paper). arXiv searches (22 December 2026): no newer work on Lebesgue constants of Leja points in the plane.

## 5. Numerical tests (`code_audit1/`, own programs; evidence only)
- `check_convex.py`: Lemmas 4.2 and 4.3 on random convex polygonal arcs (346,621 triples; the largest value of log(left/right) is 0 up to rounding); a local search for the worst case of Lemma 4.3 at turning π/4 and 0.27π. The strategy of Section 4.3 with exact expectations on 4,000 sequences: E log Π ≤ log(4T^{3.76}) and the bound for S hold. I_τ computed by dynamic programming over all choices is below (1.5).
- `check_disc.py`: (F1)–(F6) on 400,000 samples each; the angles in Lemma 5.5 (minimum 0.232 for (U), required more than π/100); the costs in Lemma 5.6 with the new reference at the unfavourable end of its interval (log R > log(20/19)); the sum of Φ over kept nodes that are hyperbolically separated over 50 dyadic scales (sum of the positive parts at most 0.63).
- `check_lebesgue.py`: random τ-Leja sequences of the closed disc, τ = 0.5 and 0.1, with nodes inside and random starts: log Λ_n/log n at most 2.42, decreasing in n (n ≤ 256). Boundary of a square (not covered by Theorem 2): log Λ_n/log n ≤ 0.86 and β_n ≤ 4.2 for n ≤ 512, in agreement with open question (a).

## 6. Form
Author line, pdfauthor and Acknowledgments sentence as required. Abstract and introduction claim nothing beyond the theorems, apart from finding 1. The abstract states Theorem 4 correctly ("most of the fundamental Lagrange polynomials"), and the paper says that Theorem 4 gives no new bound for Λ_n. Built with pdflatex: 15 pages, no warnings.
