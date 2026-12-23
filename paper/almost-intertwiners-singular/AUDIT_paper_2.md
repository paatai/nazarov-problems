Curated by Paata Ivanisvili

# Paper audit 2 — paper/almost-intertwiners-singular (problem N013)

21 December 2026, 16:25–17:10 PT.

- Audited file: `main.tex`, md5 d0117cdd08a26747b1792b7209e00f81 (676 lines, 14 pages); the same md5 at the start and at the end.
- Fixes: `code_audit2/fixes.diff` (14 replacements for 9 issues; `patch -p1` inside the paper folder). Tested on a copy: three runs, no warnings, no overfull or underfull boxes, 15 pages.
- The other audit was not opened. The reports in the target folder were searched only after the check of the proofs, to see whether they settle questions (3) and (4); they list both as open.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 9.

All theorems are correct as printed and all proofs are complete. The nine issues concern credits, missing references and wording.

Beyond the draft: the gluing theorem of the paper, with a small extension, also answers the open questions (3) and (4) of Section 1.5. Theorem 2 holds for every r ≥ 3, and the measure can be a Rajchman measure. Section 7 contains a complete proof. It has not been checked by anybody else, so it is not in `fixes.diff`.

| Item | Verdict |
|---|---|
| Section 2, blocks | correct |
| (3.1)–(3.4), scales and constants | correct, all re-derived |
| Theorem 4 (a), (b), Steps 1–5 | correct, complete |
| Lemma 3.1; Theorem 4 (c), (d), Steps 6–10 | correct, complete |
| Lemma 3.2, Lemma 3.3 (rank) | correct |
| Lemma 4.1, matrix (4.2), Theorem 1 | correct; checked in exact arithmetic |
| Section 4.3, Remark 4.2 (X = I, rank ≤ 6) | correct |
| Lemma 5.1, Theorem 2 | correct |
| Remark 5.2 (Abel means), Corollary 3 | correct |
| Proposition A.1 (rank one) | correct; credits incomplete (m7) |
| Hypotheses in the introduction, sharpness, abstract | correct; nothing goes beyond the theorems |
| Citations | statements, numbers and pages confirmed in the opened sources (Section 6); two titles to correct (m9) |
| Missing literature | four works (m6, m7, m8) |

## 2. Line-by-line check of Sections 3–5

I re-derived every estimate before I looked at any numerical output.

**(3.4).** L_kη_k ≤ 2^{−k}ℓ_{k−1}/(cL_k) gives the first two bounds. The third is the square of (3.3). It gives L_kℓ_k ≤ 4^{−k}ℓ_j² for k > j, so s_j ≤ ℓ_j²/3.

**Step 1.** The error of the product β_i·(γ_i(ω′)−γ_i(ω)) is |u_i′|·2η_jL_j + |β_i||u_i| ≤ t_j + 2t_j. The terms of δ with k > j give 2(m+1)t_j, so the total is (5m+2)t_j. The terms with β_{i,j} cancel exactly, because β_{i,j}(ω) = β_{i,j}(ω′). In (3.10): |u| ≤ 2ℓ_j² + (2L_jℓ_j)² ≤ 6L_j²ℓ_j², and L_j³ℓ_j ≤ 1/c² ≤ 1/1600.

**Step 2.** The total length of the covering intervals is (8/3)4^{−j}. Full support of 𝖯 holds because every digit has positive mass.

**Steps 3–5.** In (3.11) the coefficient is 2(5m+2)/(20(m+1)) ≤ 1/2, and 12/c² ≤ 0.0075; so the bound 2^{−j} holds. Σ_a M(a,b) = 0 gives X_jE_{j−1} = 0, and Σ_b M(a,b) = 0 gives E_{j−1}X_j = 0, as printed. The restricted kernels of R converge in Hilbert–Schmidt norm, so X^{(n)} → X strongly and the kernels of the commutators converge in L²(𝖯×𝖯).

**Step 6.** The factor w_j^{−1} in Ξ_j is cancelled by the probability w_j that the first j−1 digits agree. The factors for k > j give τ_j(n), which is even in n.

**Steps 7–8.** |y| ≥ ℓ_j/(2L_j) needs 4L_jℓ_j ≤ 1, and 4/c ≤ 1/10. T_{j+1} ≥ 2^j/ℓ_j² is correct. For k < j the bound is (4π/c²)·2^{−j}·ℓ_{j−1}²/ℓ_k ≤ 2^{−j}. So (3.19) holds for all N ≥ T_1, not only for N = ρ/ℓ_j; Theorem 2 needs this.

**Steps 9–10.** The interchange of the average with the infinite sum is legitimate for fixed N (strong convergence). 1−τ_j(n) ≤ 2n²s_j² ≤ 2ρ²ℓ_j².

**Lemma 3.2.** The minors have rows ω^a and columns ω^b with the same base point, and the continuity argument covers this case. **Lemma 3.3.** The rank is p+(r−p), because both systems of functions are independent.

**Section 4.** All identities hold. The signs are right: −(i/ρ)·(−i)(S(ρ)²−S(0)²) = −S(ρ)²/ρ, S(π/6)² = 3/4, S(π/3) = 0. In Remark 4.2 the conjugation, the adjoint relation (weak limits pass to adjoints) and the O(s²) argument are correct.

**Section 5.** The operator form (5.3) has the right diagonal: the identity has the kernel n·δ_{ab}. For n = 2 the block is zero, which is allowed. F(x) = 2xe^x for x < 0 and the estimate in (c), uniform in N and ℓ, are correct. h(1) = 0.32332, h(2) = 0.38095.

**Appendix A.** All four parts are correct. In (d) the function χ_1(z)χ_2(ξ)/(z−ξ) is smooth on 𝕋², so its Fourier series converges absolutely.

## 3. Introduction, sharpness, abstract

- *Rank ≤ 2.* Bessonov's Theorem 1 is stated for two singular unitary operators U_1, U_2 (not only for U_1 = U_2), for rank ≤ 2 and for every s-regular summation method. So rank 3 is the first rank where the conjecture can fail, and the word "settles" is justified.
- *The conjecture* is quoted word for word from Bessonov–Kapustin, p. 2. Kapustin's Conjecture 1.2 has one operator U, finite rank "or trace class etc.", and Abel means, as the paper says.
- *Rank two.* Kapustin's main theorem (2012) is stated for Abel means of UⁿU_*^{−n}. Adjoints and the Hardy–Littlewood theorem give the form in the paper.
- *Theorem B* agrees with the source (function γ there, φ here), with the same convention for the kernel. The rank-two remark, the question about spans (p. 4) and the Rajchman expectation (p. 4) are reported correctly.
- *Fejér formula (Section 1.4).* The exact identity is A_N^−(X) − A_N^+(X) = [kernel −z̄F_N(z/z′)κ(z,z′)] + (X − U^NXU^{−N})/N. So the bound 2‖X‖/N is right.
- *Corollary 3* answers the question about spans only for the constructed measure and for finite sums; the paper says so.

## 4. Issues and replacements

The old texts occur exactly once in `main.tex`. Longer new texts are given in full in `fixes.diff`.

**m1 (MINOR), Section 1.2.** Kapustin's Theorem 7.1 (2010) states existence only.
- Old: `This is due to Kapustin \cite{K05}, \cite[Theorem~7.1]{K11}; in Appendix~\ref{s:rankone} we give a short proof.`
- New: `The existence is due to Kapustin \cite{K05}, \cite[Theorem~7.1]{K11}, and the equality is contained in Theorem~\ref{thm:Be} below; in Appendix~\ref{s:rankone} we give a short proof of both.`

**m2 (MINOR), before the Conjecture.** "It" refers to the wrong noun.
- Old: `In \cite[Conjecture~1.2]{K11} it is stated for the case $U_1=U_2$`
- New: `In \cite[Conjecture~1.2]{K11} the conjecture is stated for the case $U_1=U_2$`

**m3 (MINOR), Section 1.4.** The diagonal is a null set of μ×μ, so "vanishes on the diagonal" needs a meaning.
- Old: `If $\mu$ is singular and $XU-UX$ has finite rank, then $\kappa$ vanishes on the diagonal \cite[Theorem~6.1]{K11}.`
- New: `If $\mu$ is singular and $XU-UX$ has finite rank, so that $\kappa(z,z')=\sum_ku_k(z)v_k(z')$ is a finite sum, then $\kappa$ vanishes on the diagonal: $\sum_ku_kv_k=0$ $\mu$-almost everywhere \cite[Theorem~6.1]{K11}.`

**m4 (MINOR), Section 1.5, question (2).** The question goes back to Kapustin 2010, p. 50. Two replacements:
- Add after `and $K$ has finite rank?`: `Kapustin \cite[p.~50]{K11} expected that they are equal whenever both exist.`
- Old: `and the numbering of the Russian originals of \cite{K11} and \cite{K12}.)` New: `and those of the Russian originals of \cite{K11} and \cite{K12}.)`

**m5 (MINOR), Section 1.5, question (4).** The reader will ask whether the measure of Theorem 1 is a Rajchman measure. It is not.
- Add at the end of the item: `The measure $\mu$ in our proof of Theorem~\ref{thm:main} is not a Rajchman measure: for $n_j=12N_1N_2\cdots N_j$ the numbers $n_j\ell_k$ with $k\le j$ are multiples of $2\pi$, and $n_j\sum_{k>j}\ell_k\to0$, so that $\int z^{n_j}\,d\mu\to1$.`
- Reason: n_jℓ_k = 2πN_1⋯N_j/N_k, D ⊂ ℤ, and n_js_j ≤ (π²/3)N_1⋯N_{j−1}/N_j → 0, because N_j ≥ 4^jN_{j−1}².

**m6 (MINOR), end of Section 1.5.** Known positive information for higher rank is missing. Kapustin 2013 treats rank two by truncated Toeplitz operators. Kapustin 2015, Theorem 1.1, characterizes the Hilbert–Schmidt operators that are commutators XU−UX. Two sentences are added after `remains open.`

**m7 (MINOR), Appendix A, first paragraph.** Two credits are missing. The mutual singularity in part (a) is assertion 4) of the main theorem of Kapustin 2005. The proof of part (c), by a weak limit point that intertwines mutually singular parts, is the argument of Kapustin 2013, Lemma 5.1, where it is given for every bounded X.
- Old: `The singularity in part (a) of the following proposition is the case of one term in \cite[Theorem~6.1]{K11}.`
- New: `The mutual singularity in part (a) of the following proposition is assertion~4) of the main theorem of \cite{K05}; it is also the case of one term in \cite[Theorem~6.1]{K11}.`
- Add after `\cite[Theorem~5.1]{K11}.`: `In that case the averages tend to zero for every bounded operator $X$ \cite[Lemma~5.1]{K13}, and our proof of (c) uses the argument of that lemma.`

**m8 (MINOR), after Proposition A.1.** Nazarov and Volberg stress rank one, and two results on it are missing. Poltoratski 2000, Theorem 1: two singular cyclic unitary operators with mutually singular spectral measures and spectrum 𝕋 are unitarily equivalent up to rank one. So X can be unitary while W = 0. Gamal′ 2020 describes operators that intertwine a singular unitary operator with a rank-one perturbation of another one. Three sentences are added after the sentence that cites Hytönen.

**m9 (MINOR), bibliography.** Published titles: "Boundary values of Cauchy type integrals" (K05) and "Averaged wave operators on singular spectrum" (K12). New entries for m6–m8: Gamal′, Kapustin 2013, Kapustin 2015, Poltoratski.

## 5. Computer checks (own programs, kept only in /tmp)

- *Four-point block*, exact rational arithmetic: matrix (4.2), all row and column sums zero, rank 3, Lemma 4.1(c) as a symbolic identity, limits −9/(2π) and 0; ‖M_*‖ = 5.1352.
- *Cauchy blocks*, n = 2, 3, 4, 5, 8, 13, 30, 40 digits: formula for M, balance, norm 1−1/(n−1), (5.2). Every single block has rank 3 (n ≥ 3).
- *Theorem 4*, 420 digits, three levels, scales at the boundary of (3.3), everything computed from the printed definitions:
  - four-point blocks (64 points): (3.9)–(3.11) hold; ‖X‖ = 5.1352; rank of κ exactly 3; the ratio of A_N^−−A_N^+ to U^{−1} is −1.43239449 at N_2 and N_3, and 0 up to 10^{−22} at 2N_2 and 2N_3;
  - blocks with 2, 5, 9 points (Theorem 2): rank exactly 4;
  - (3.7) agrees up to 10^{−12} or better for j = 2, 3, for all tested N between 0.05/ℓ_j and 10⁶/ℓ_j, for both signs and for random functions f, g of the first digit.
- *Lemma 5.1(c)*: the supremum over N is about 1/n for n = 5, …, 1280.
- *Fejér formula, Remark 4.2*: residuals of size 10^{−15} on random finite models. *m5*: 1−∫z^{n_j}dμ < 10^{−39} for j ≤ 6.

## 6. Citations and literature

*Opened:* Bessonov and Bessonov–Kapustin (arXiv, complete); Kapustin 2010 (Russian original: 1.1, 1.2, 5.1, 6.1, 7.1, 7.2, p. 50); Kapustin 2012 (Russian original: introduction, main theorem); Kapustin 2005 (main theorem); Kapustin 2013 (Section 5; the text I had omits the display of Lemma 5.1, its content is clear from the proof and from the sentence before it); Kapustin 2015 (Theorem 1.1); Poltoratski 2000 (Theorem 1); Gamal′ (arXiv); Nazarov–Volberg (archived preprint, Section 7, item 1: the quotation is exact, and the sentence after it is reported correctly).
*Not opened:* Wiener, Hardy, and the three papers on the two-weight Hilbert transform; they are cited only for well-known facts.
*Data* of all journal entries were compared with Crossref; the arXiv numbers are correct.

*Search for earlier work:* works that cite the papers of Kapustin and Bessonov (OpenAlex), arXiv, zbMATH, Crossref and web searches for averaged wave operators, singular spectrum, finite rank commutators, Clark measures and rank-one perturbations. No work after 2015 treats the conjecture. I found no earlier counterexample and no earlier example of one-sided convergence. Tiedra de Aldecoa (J. Funct. Anal. 2020), Liaw–Treil, Baranov–Bessonov–Kapustin, Kapustin–Poltoratski and Yafaev's book are related, but the paper does not need them.

*Writing and house rules:* author line, acknowledgment sentence and metadata are as required. The macros `\one` and `\supp` are not used (harmless).

## 7. Supplement: open questions (3) and (4) can be answered

**Theorem S.** There are a Borel probability measure μ on 𝕋 that is singular with respect to the Lebesgue measure and satisfies ∫zⁿdμ → 0 as |n| → ∞, and integers N_1 < N_2 < ⋯, such that for every r ≥ 3 there is a bounded operator X on L²(μ) with rank(XU−UX) = r and, in the weak operator topology,

A_N^+(X) → 0, A_{N_j}^−(X) → −e^{−2}U^{−1}, A_{4N_j}^−(X) → 0.

*Consequences.* Theorem 2 holds for every r ≥ 3; by Theorem A this is sharp. The stronger conjecture of Bessonov and Kapustin for Rajchman measures is false for every rank r ≥ 3, also with averaging.

*Status.* Complete proof below, tested numerically, read by nobody else. By the rules of the project it needs a hostile audit and a blind reconstruction before the paper may state it.

**Step A: Theorem 4 for almost balanced blocks.** Replace "balanced" by d_j := ‖M_j1‖ + ‖M_j^*1‖ ≤ 2^{−j} (norms of L²(ν_j)). Then Theorem 4 holds with ‖X‖ ≤ Λ+2. The changes in the proof:
- |e_j(0)| = |(M_j1,1)| ≤ 2^{−j}. So the second bound in (3.2) is 2^{−j} + 2L_j²|x|, and the first bound in (3.17) is 2^{−j} + 2L_j²Nℓ_j. The right-hand side of (3.19) becomes (j(N)+1)2^{−j(N)}.
- Step 4: if f depends on the first j−1 digits only, then (X_jf)(ω′) = −ie^{−iθ_j(ω′)}f(ω′)(M_j1)(ω′_j). So ‖X_jE_{j−1}‖ ≤ ‖M_j1‖, and for the adjoint in the same way ‖E_{j−1}X_j‖ ≤ ‖M_j^*1‖. Hence X_j = Π_jX_jΠ_j + Z_j with Z_j = E_{j−1}X_jΠ_j + X_jE_{j−1} and ‖Z_j‖ ≤ 2^{−j}. The sum of the first terms converges strongly with norm at most Λ, and ΣZ_j converges in norm.
- Nothing else uses (2.2).

**Step B: the limit.** Let λ have the density p(b) = (2/π)b²(1+b²)^{−2} on ℝ, and let v(b) = ((b+i)/(b−i))², w(b) = 1/b. Then |v| = 1, p ≤ 1/(2π), ∫w²dλ = 1, ∫w dλ = 0 and v̄p = (2/π)b²(b+i)^{−4}. By residues:
- F(x) := ∫v̄(b)e^{ixb}dλ(b) = 0 for x ≥ 0, and F(x) = (2/3)(x³+6x²+6x)e^x for x < 0; in particular ∫v dλ = 0;
- H(x) := ∫w(b)e^{−ixb}dλ(b) = −ixe^{−|x|}, and ∫e^{itb}dλ(b) = (1−|t|)e^{−|t|}.

So FH = 0 on [0,∞), and F(−x)H(−x) = −(2i/3)(x⁴−6x³+6x²)e^{−2x} for x ≥ 0. The mean of this function over [0,ρ] is −(i/3)ρ²(4−ρ)e^{−2ρ}, which is −ie^{−2} for ρ = 1 and 0 for ρ = 4.

**Step C: the points.** There are ε_n → 0 such that for every large n there is a set D of n points whose uniform probability measure ν has the following properties. Here F_ν and H_ν are the integrals of Step B with ν instead of λ.
1. n^{−1} ≤ |a| ≤ n² for a ∈ D, and |a−b| ≥ n^{−3} for a ≠ b in D.
2. ∫w²dν ≤ 2, |∫w dν| ≤ n^{−1/3}, |∫v dν| ≤ n^{−1/3}.
3. |∫e^{ita}dν(a) − (1−t)e^{−t}| ≤ n^{−1/8} for 0 ≤ t ≤ exp(√n).
4. ν(I) ≤ λ(I) + ε_n for every interval I.
5. |F_ν(x)−F(x)| + |H_ν(x)−H(x)| ≤ ε_n for |x| ≤ 1/ε_n.

Proof. Take n independent points with the law λ. The probability of each property tends to 1:
- (1) λ(|a| < 1/n) = O(n^{−3}), λ(|a| > n²) = O(n^{−2}), and P(|a−b| < n^{−3}) = O(n^{−3}) for two points, since p is bounded; there are n points and fewer than n² pairs.
- (2) The means are 1, 0, 0. Use the weak law of large numbers for w², and Chebyshev's inequality for w and v (both have second moment 1).
- (3) For fixed t the probability of a deviation of at least ½n^{−1/8} is at most 4exp(−cn^{3/4}), by Hoeffding's inequality. On a net of step n^{−3} there are O(n³exp(√n)) points. Between them the two functions change by at most n^{−1} and 2n^{−3}, by (1) and because the derivative of (1−t)e^{−t} is at most 2.
- (4) is the Glivenko–Cantelli theorem.
- (5) is the law of large numbers at finitely many x, together with |H_ν(x)−H_ν(x′)| ≤ |x−x′| (because |w(a)a| = 1) and |F_ν(x)−F_ν(x′)| ≤ ∫min(2,|x−x′||a|)dν(a).

**Step D: the blocks.** Let m = 1, B(a) = a·v̄(a), G(a) = 1/a, Δ = 0 on D. Then κ(a,b) = (a−b)v̄(a)/b, so M(a,b) = v̄(a)w(b) for a ≠ b. On L²(ν) this is M = (·,v)w − n^{−1}T, where Tf = v̄wf. Hence:
- ‖M‖ ≤ √2 + n^{−1}·n ≤ 3;
- M1 = (∫v̄dν)w − n^{−1}v̄w and M^*1 = (∫w dν)v − n^{−1}vw, so the defect is at most 6n^{−1/3};
- |e(x) − F_ν(x)H_ν(x)| ≤ 2/n and |H_ν| ≤ 2.

As in Lemma 5.1(c), with (4) and p ≤ 1/(2π): if 0 < ℓ ≤ 1/(2max|a|), N ≥ 1 and Q ≥ 1, then (1/N)Σ_{k<N}|F_ν(kℓ)|² ≤ sup_{[0,Q]}|F_ν|² + ε_n + (π+1)Q^{−1/2}. So the supremum over ℓ and N tends to 0 as n → ∞, by (5).

**Step E: the construction.** Let n_j = n_0·100^j, and let 𝔟_j be a block of Step D with n_j points. Then (3.1) holds with L_j = n_j³. Let ℓ_j = 1/N_j, where N_j is the smallest integer that satisfies (3.3) (here c = 40, N_0 = 1). Then N_j ≤ 2c²4^jn_j^{12}n_1⋯n_{j−1}N_{j−1}², and by induction log N_j ≤ C(1+log n_0)2^j with an absolute constant C. So for large n_0 we have for all j ≥ 1: d_j ≤ 2^{−j} and (j+1)N_{j+1} ≤ exp(√n_j). Let μ and X be the measure and the operator from Theorem 4 (Step A).
- *Future.* |a_j^+(N)| ≤ 2((1/N)Σ_{n<N}|F_{ν_j}(nℓ_j)|²)^{1/2} + 2/n_j → 0 uniformly in N. By (3.7), A_N^+(X) → 0.
- *Past.* By (3.8) with ρ = 1 and ρ = 4, and by (5) and Step B, the limits are −i·(−ie^{−2})U^{−1} = −e^{−2}U^{−1} and 0.
- *Rank.* The rank is at most m+2 = 3. It is not at most 2, by Theorem A. For r > 3 use Lemma 3.3.
- *Fourier coefficients.* ∫zⁿdμ = Π_k∫e^{inℓ_ka}dν_k(a). For n ≥ N_1 choose j with jN_j ≤ n < (j+1)N_{j+1}. The factor with k = j has t = n/N_j ∈ [j, exp(√n_j)], so by (3) its modulus is at most n_j^{−1/8} + je^{−j} → 0. ∎

*Remark.* If only question (3) is of interest, no randomness is needed: take for D the points with λ((−∞,b_k)) = (k−½)/n, n even. Then ∫w dν = 0, ∫w²dν ≤ 3 and the defect tends to 0.

*Tests.* Quantile points, n = 1280: defect 0.0015, averages of |e| in the future at most 0.001. Glued model in 300 digits (2 and 60 points): ‖X‖ = 0.846, rank of κ exactly 3; ratio of A_N^+ to U^{−1} between 0.00003 and 0.0013 at six values of N; ratio of A_N^− to U^{−1} equal to −0.1357 at N_2 (limit −e^{−2} = −0.1353) and −0.0004 at 4N_2 (limit 0). Glued model with 2 and 150 points, random on the second scale: rank exactly 3, ratios −0.136−0.036i at N_2 and 0.001−0.003i at 4N_2, future ratios at most 0.03; the deviations have the expected order n^{−1/2}. Random points: sup_{t≥12}|∫e^{ita}dν| = 0.21, 0.062, 0.020 for n = 200, 2000, 20000, on a grid up to t ≈ 10^{10}.

*What it would change in the paper.* Theorem S contains Theorem 2 for every r ≥ 3 and, up to the constant, Theorem 1. Question (3) disappears, question (4) becomes a result (then the addition m5 is not needed), and the sentences "We do not know whether they exist in rank three" and "for every r ≥ 4 it may happen" have to be changed. A complete LaTeX version (abstract, introduction, Step A in Section 3, new Section 5) is ready as a patch on top of `fixes.diff`: `/tmp/almost-intertwiners-singular-paper-audit2/fix/option_theoremS.diff`, md5 bf4e6b57060347466ab7452343259bdb; it compiles without warnings (16 pages). It is kept outside the repository, because it must not be applied before Theorem S has been checked.
