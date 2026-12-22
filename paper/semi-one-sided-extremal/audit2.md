Curated by Paata Ivanisvili

# Paper audit 2 — `paper/semi-one-sided-extremal`

**Object:** `main.tex`, md5 e5b3421d9b5d2718e24f0cbd5873a8e8 (14 pages), the same at the start and at the end. Tuesday 22 December 2026, PT: start 13:37, final 13:50. `audit1.md` was not opened before this report was final.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 6

Every statement is correct as printed, and every proof is complete. The fixes concern the literature (M1, M2) and wording (M3–M6). They are in `code_audit2/fixes.diff` (for `patch -p1` in the paper folder; compiles without warnings, 14 pages). `code_audit2/optional.diff` contains a stronger form of Theorem 2(b); it needs your decision, see Section 4.

## 1. Proofs, line by line

| Part | What I checked | Result |
|---|---|---|
| Quotations from [P] | Propositions 1.1, 8.1(c), Theorem H, Remark 12.1(c), Section 11 of version 4, compared with the text; hypotheses and constants | correct |
| Theorem 1, Lemma 3.1 | moduli of δ_μ on F and off F, coefficient at N, the case ρ = 1, constants C₁ and ϑ, 48 log(4√2) | correct |
| Lemmas 2.1, 2.2 | Herglotz; Gram determinants; D(K∪{0}) = D(K−1); telescoping | correct |
| Lemma 2.3, 2.4 | both signs of ε; direction Mσ − μ; (2.2); r = ¼ | correct |
| Theorem 2 | majorants; the case K = {2}; averaging over ω^d = 1 | correct |
| Theorem 3(a), (b) | right derivative of the maximum, M = 0, passage to the integral; zeros of V² − \|v\|² | correct |
| Theorem 3(c) | the two derivatives at r = 1; (5.4), although ω is not integrable at 0; comparison with J₀; cot(π/2U) ≥ U/2 | correct |
| Corollary 1.1 | the elementary fact on upper left derivatives; both conditions of (a); (b) with β = 1/(4C) | correct |
| Theorem 4, Corollary 1.2 | (G1)–(G3); Lemmas 6.1, 6.2; x_i ≤ g_j for i ≤ j − R; at most R factors E remain | correct |
| Theorem 5 | (7.1)–(7.3), where the inner product depends on a; last zero argument; Q(a) and its sign | correct |
| Propositions 1.3, 1.4 | (8.1); (a) by hand, (b)–(d) with the program of the paper (same output) and the data in the text | correct |

*Own tests* (`code_audit2/check_paper.py`, evidence only): random measures for Lemma 2.2(c), (1.4), (2.1), Theorem 2, Conjecture 1, Lemmas 6.1 and 6.2, Theorems 4 and 5; Theorem 3(a) for K = {3} and {2,3} by maximization over three atoms. No violation. In 400 random sets K ⊂ {1,…,7} the condition \|q_i(a)\| ≤ 1 of Theorem 5 was always satisfied.

## 2. Issues

**M1 (missing literature on inequality (1.3)).** D. L. Stupin, *The sharp estimates of all initial Taylor coefficients in the Krzyż's problem* (Tver 2010, 52–60; arXiv:1104.3984), Theorem 2: if f(0) = e^{−t}, then \|a_n\| ≤ 2te^{−t} for n ≤ 2/t + 1. This is stronger than (1.3) when (k−1)log(1/\|a₀\|) ≤ 2. So Conjecture 1 was known for K = {k} and μ(𝕋) ≤ 2/(k−1). I read the proof and checked it (his determinants are exact in my program). The paper has to say this in Section 1.2, in the novelty statement and in Section 9. Theorem 2(b) is new for μ(𝕋) > 2, as far as I know. None of the earlier reports mentions this paper.

**M2 (Section 1.8, finitely many atoms).** S. M. Instanes, A. Llinares and D. Vukotić (arXiv:2610.23817, October 2026, unrefereed), Theorem 4: extremal functions of general holomorphic functionals of a₀,…,a_n have at most n atoms. The cost is not holomorphic, so Theorem 3(b) is not contained in it, but it has to be cited.

**M3 (abstract).** "Up to positive constant factors these are the analytic functions without zeros that are bounded by 1" is false for u(0) not positive, for example u = −1. Delete "positive". (Section 1.2 has the correct form.)

**M4 (Section 1.7).** "All other results use the Gram determinants" is not true for Theorem 2.

**M5 (proof of Proposition 1.4(b)).** The equation for t_j has up to three solutions in (0,2π) for the same j. Add that t_j lies in the interval on which the left side increases; this is what the program does.

**M6 (`code/verify_examples.py`, line 2).** The comment names "Proposition 8.1"; it is Proposition 1.4. (Not in the diff. The md5 in `STATUS.md` changes.)

## 3. Credit, record, style

*Bibliography:* all twelve DOI compared with Crossref, the three arXiv numbers with arXiv: correct. *Read by me:* [P], Stupin, and of arXiv:2610.23817 the introduction and Section 2. *Only abstracts or secondary sources:* [AM], [LZ], [Zh]; [KS] in part. *Not opened:* [Bo1], [Bo2], [Da], [Fr], [HSZ], [MS], [MSUV], [Nk], [PIK], [Ro]. Two web searches on (1.3) and on extremal prediction errors found nothing else.

*Record:* no statement goes beyond the sheet N134 and the audit records, except the points listed in `STATUS.md`. For those (identity (1.4), direct proof of Theorem 5) the proofs in the paper are complete. House style is respected.

## 4. Optional: Conjecture 1 for K = {k}, k ≤ 7 (`optional.diff`, after `fixes.diff`)

`STATUS.md` lists this result as left out, because only its author had checked it (`targets/semi-one-sided-5/audit_hostile_A.md`, Proposition A). I checked the proof line by line: it is correct. Two additions make it independent of a computer:
* the matrix Q is positive definite because Qx > 0 for the vectors x = (1,…,1) for k ≤ 5, (2,2,1,1,1) for k = 6 and (42,33,20,10,4,1) for k = 7, and its entries off the diagonal are negative;
* the identity for Hilbert space vectors is verified by comparison of coefficients.

Consequences: Theorem 2(b) holds for k ≤ 7 instead of k = 2, with the cases of equality; inequality (1.3) is open only for k ≥ 8 (and (k−1)log(1/\|a₀\|) > 2). The text adds one page. *State of the checks:* two complete readings (author and I), no blind reconstruction. For k = 8 the matrix is not positive, so the method stops there.
