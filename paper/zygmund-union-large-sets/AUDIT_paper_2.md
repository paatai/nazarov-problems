Curated by Paata Ivanisvili

# Paper audit 2 of `paper/zygmund-union-large-sets` (draft 1)

**FINAL, 10:27 PT**, 22 December 2026 (started 10:10 PT). Audited file: `main.tex`, md5 `4f13929eb173be7f6bd3c7a1c800023d` (18 pages), unchanged during the audit.

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 7. All fixes are in `code_audit2/fixes.diff` (tested: applies with `patch -p1`, compiles, 18 pages, no warnings).

I read every statement and every proof line by line and found no gap. No theorem and no proof changes.

## 1. Statements

"Earlier" is what `STATUS.md` and the records of the two targets say about earlier checks.

| Statement | Earlier | My result |
|---|---|---|
| Theorem 1, first statement; Corollary 2; Lemma 2.1 | two checks | correct, proof complete |
| Theorem 1, bound (1.3) (Section 2.3) | dependence on J, R, s never checked | **correct, proof complete**; Lemma 2.2 agrees with the source |
| Section 2.4 (example on T × Z/J) | two checks | correct |
| Theorem 3 (a), (b), (c) | two checks | correct, proof complete |
| Theorem 7, Lemmas 4.1–4.4, Proposition 4.5 (new form) | scheme checked, this version not | **correct, proof complete** (F4: one half-sentence) |
| Theorem 4 (a) | two checks | correct, proof complete |
| Theorem 4 (b), (c) without N_{j+1} ≥ (2D+2)N_j; Remark 5.3 | one check and the recorder | **correct, proof complete** |
| Corollary 6 | two checks | correct, proof complete |
| Corollary 8; second restriction in Section 6 | two checks | correct; the quoted Theorem 5 of [Iv2] has these hypotheses and this exponent |
| Theorem 5 and Section 7 (Lemmas 7.1–7.4, (L1)–(L4), Cases 1, 2a, 2b) | author only | **correct, proof complete** |

## 2. Fixes (all MINOR)

- **F1 (Section 1.6, "One spectrum"; credit).** The text mentions better bounds than (1.2) only under additional hypotheses. Without any further hypothesis Kovrizhkin, J. Math. Anal. Appl. 288 (2003), Lemma 1, has a logarithm in place of the ε: C(E,Λ) ≤ (CR/μ(E))^{(CR/μ(E))²}, C absolute (with a sketch of the proof). I compared this with the text; his constant N counts pairs k ≠ l with λ_k−λ_l in an interval of length 1, so N ≤ 2R(Λ) for integers. One sentence and one reference are added.
- **F2 (Section 1.4).** "different powers of 10 ... with N_j = 10^j": the power 10^0 = 1 is not one of the N_j, j ≥ 1. New: "different terms of the sequence N_j = 10^j".
- **F3 (Section 5, (5.1)).** The inequality needs f ≠ 0.
- **F4 (Proposition 4.5(ii)).** χ_1 contains the term 6u, so the functions χ_s are bounded by a power C'u^{c'} only on bounded intervals. For u ≥ 1 the bound is trivial if C' ≥ 1; this is now said.
- **F5 (Section 1.6).** The theorem of Saucedo and Tikhonov is for positive frequencies (their Theorem 1.4).
- **F6 (Section 1.1).** "Λ(4)-set" is explained at its first use.
- **F7 (Section 1.4).** "If the numbers N_j divide each other" becomes "If each N_j divides N_{j+1}".

## 3. Points that I recomputed

*Section 2.* The number of eigenvalues above η is at most (R/4)/η² = 4R/s²; dim W ≤ dim V because no g ≠ 0 in W is orthogonal to V. Step 1: g(0) = 0 since E_k ⊂ E, and ∫g ≥ m'κ ≥ c. Step 2: for the largest index k with |a_k| ≥ (N+1)^{−1/2}ρ^k one has |a_i| ≤ ρ^{i−k}|a_k| for i > k; the case k = 0 is impossible for small ρ. Section 2.3: ψ is the same function for E and for its complement; kt < σ gives μ(E∖E') < Nν_0 = s/4; ν_0/2 = s/(8N); with X = 2JR/s: N ≤ 2X/s ≤ X², L ≤ 9N/s, so log(2Y^L) ≤ C N²s^{−1}log X ≤ 16C J²R²s^{−5}log X.

*Section 3.* (a): if both pairs of an edge are internal, all three numbers lie in the set that contains r_v; at most R' such edges at v. (c): r_v − s_i + s_j ≠ 0 is a difference of two elements of G.

*Section 4.* Lemma 4.2: e^{−4} ≤ ½, 2e ≤ 6, 2√2 ≤ 3; the trace of the quadratic form in g is σ². Proposition 4.5: a set S with |S| ≤ s that meets all s groups has exactly one element in each; so the parts F_S with |S| < s, which are arbitrary, do not contribute to Δ. This is what Section 7 needs. Theorem 7: the case τ < ε^{1/2} loses ε^{1/4}, harmless.

*Section 5.* Proposition 5.2: the phase error is at most dD/(2(ρ−1)), hence (πdD/((ρ−1)ε))² in (5.2). (5.4): 1/(γ(n_J−1)) ≥ 2. (b): the logarithm of the required ratio is at most C(d,D,m)J^d, and only here log(N_{j+1}/N_j)/j^d → ∞ is used. (c): n_J ≤ Ct^{d/(d+κ)}.

*Section 7.* (L3) is the place where divisibility is essential: digits below −A are read off modulo N_{q+1}. Lemma 7.4, Step 1: the sum over η is orthogonal with respect to φ, only η = 0 can carry d digits inside the window, and this finite-dimensional part tends to 0. Step 2: a character that takes at most m values on U_m for every pair would give subgroups of infinite index covering U_m; (L1) is used here and for the rank. Case 1: distances of clusters exceed R_n ≥ ℓ, so different clusters lie in different blocks; s ≥ 2 because the mass with a gap > R_n stays ≥ L/2. Case 2a: a block has at most W_n possible first positions. Case 2b: the tail condition on α_n(A) holds because the first position l of such a k satisfies |l| > A − dr; the law of the central part does not depend on x because k·N = q_a(k)P for its terms; {G = w} has positive measure by the portmanteau theorem. There is no circularity: Lemma 7.4 does not use (7.5).

## 4. References

*Texts opened:* Nazarov 1993 (Theorem 1.4 with the constant 14; (3.1); the quotation, word for word; Theorem 3.6; Corollary 3.5' and the definition of the class before it, including τ ≤ 1); Audenaert, (5) and the reference to p. 217, Problem 22 of Horn–Johnson; Fournier, Section 1, Remark 5; Kovrizhkin, both papers of 2003; Sartori, Theorem 4.3; Saucedo–Tikhonov, Theorem 1.4; Zelenov 2021, Remarks 1–4; Hare, Theorems A, B; the companion papers [Iv1] (Theorems 1.1–1.3, Corollary 1.4, Lemma 2.2) and [Iv2] (Theorem 5). All are quoted correctly, apart from F1 and F5.
*Bibliographic data* of all entries except [HJ], [N93], [Zyg] and the companion papers agree with Crossref.
*Not opened:* [Ull] (the publisher refused access), [Fav], [CW], [CTV], [Wei], [HJ]. For [Ull], [Fav], [CW] I rely on the comparison recorded in `targets/union-two-spectra-2/`.
*Own search* (three web searches, six arXiv listings sorted by date, 10:20 PT): nothing that contains Theorems 1, 3, 4, 5 or 7. The claims of novelty are fair.

## 5. Form

Author line and pdfauthor are right. The disclosure sentence stands exactly once, in the unnumbered Acknowledgments. No internal words, no other names. Abstract and introduction claim nothing beyond the theorems; it is said three times that the question is open for μ(E) ≤ ½. All 18 references are cited.

## 6. For the merge

The sheet N132 says under "What remains open" that there is no verified proof for a fixed ratio N_{j+1}/N_j, and mentions the statement for N_j | N_{j+1} as "checked by nobody else". If Theorem 5 stays in the final paper, this passage has to be changed: the proof is complete in the paper and was read line by line for the paper audits; it was not reconstructed independently.

## 7. Numerics (`code_audit2/checks.py`, `checks.txt`; evidence only)

Lemma 7.1 (20000 exact cases), Lemma 7.3 and Lemma 5.1 (exact rational arithmetic): no violation. Theorem 7 and Theorem 5 (N_j = 4^{j−1}, D = 1, d = 2, the smallest admissible ratio): for four families and n up to 48 the measure of {|f| ≤ u‖f‖}, u = 0.1, 0.03, 0.01, stays bounded in n. For Σ_{i<j}z_iz_j it grows slowly with n towards its limit 1−e^{−√2u} (n = 4000: 0.1323, limit 0.1319). Fourth moments: ‖f‖_4/‖f‖ ≤ 1.88, limit 15^{1/4} = 1.97.

## 8. Record

Read besides the paper: `STATUS.md`, both `AUDIT.md` of the targets, the sheet N132, and, after the check of Section 7 was finished, the credit paragraph and the beginning of supplement S3 in `targets/union-two-spectra-2/audit_hostile_A.md`. The files of the other paper audit were not opened. No git command that writes.
