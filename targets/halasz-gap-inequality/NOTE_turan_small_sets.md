Curated by Paata Ivanisvili

# Note for the recorder of N234: the paper `turan-small-sets` is corrected (22 December 2026)

Written with the paper update `catalog/recheck/paper_credit_updates_D.md`. No other file of this folder was changed.

1. **What the paper says now.** `paper/turan-small-sets/` is version 2.1 (30 pp.; md5 in its `STATUS.md`). Propositions 10.2 and 10.3 have no hypothesis any more; they rest on Theorem 1 of Halász (1983), with the constants that are on the sheet:
   - 10.2 (i): E in [1−δ, 1] or in [0, δ], δ ≤ 1/2: 30n² exp(6n√(δ/(1−δ))); (ii) E in [a, a+δ], δ ≤ 1/3: 30n² exp(6n√(2δ/(1−δ))). So B(x) = 6√(2x/(1−x)) and ε_n = log(30n²) for intervals E.
   - 10.3: E a union of at most m intervals, |E| ≤ x, η = 3(4x)^{1/m} ≤ 1/4: 30n² exp(6√η n), B(x) = 6√3 (4x)^{1/(2m)}, ε_n = log(30n²).
   This is the form that was checked in `audit_hostile_A.md`, Section 8. Proposition 10.1 (frequencies in a lattice) stays conditional.
2. **Two places of the sheet N234 are outdated by this:** the last sentence of item (vi), in brackets ("In the paper this is Proposition 10.3, stated there under the hypothesis ..."), and the line "Paper: ... version 2, 30 pp." The answer for N234 on this class is: yes for unions of at most m intervals, m fixed.
3. **Halász's theorem.** I read the statement in the publisher's version (pp. 259 and 260), not the proof. A footnote on p. 260 says that for values on two intervals "it was only shown by the author that Turán type inequalities hold without any condition on λ_j".
4. **Lorch and Russell, part II, read in full (second check of the proof for real frequencies).** Theorem 1 is correct as printed, given their Lemma 1 (Lachance, Saff, Varga, Math. Z. 168 (1979), 105–116, not read). Theorem 2 follows from it without Remark (b): with m₁ = na/d > 0 take the integer m = ⌈m₁⌉ − 1; then all integers from m+1 to m+kn lie in [m₁, m₁+kn], and 2^{−m−1} ≥ 2^{−m₁−1}. In (14) the condition min Re α_j = 0 belongs to exp(α_j t), not to exp(iα_j t); for real frequencies this makes no difference. Corollary 2.1 with k₀ = 2, n₀ = 1, d = 1 holds for 0 < a < 1.40 and gives |f(0)| ≤ 3.77 (n/√a)^{1/2} exp(3.282 n√a) max_{[a,a+1]}|f|. This agrees with the numbers 3.8 and 3.29 in `audit_hostile_A.md`.
5. **Done** (01:41 PT, 22 December 2026): the two places in item 2 are corrected on the sheet N234.
