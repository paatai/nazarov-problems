Curated by Paata Ivanisvili

# N028, paper "Multilinear sparse operators and multilinear Riesz transforms with different weights": paper audit 1

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 2, cosmetic 3 (paper) and 1 (sheet). All theorems, propositions and lemmas are true as printed, and their proofs are complete.

Read: `main.tex`, version 0.4, md5 c14e48111f676bf84d4f62ddff938e4b, 37 pages, every line. Started Tuesday, 29 December 2026, 22:07 PT; final version 22:58 PT. `n028_dw_AUDIT_paper_2.md`, the hostile audit and the blind reconstruction of this part were not used; I saw only their verdict lines, when I voted on the status of N028.

**The upper bound in Theorem 3 (Claim 7).** I derived every step of Section 6 again and found no gap. The three inequalities (C1)–(C3) are proved by the programs in `code/`; I read them, ran them again and compared W, b_n and D_n with own programs that use other methods. Independently of the proof I tested the conclusion of Lemma 6.3 (sign of ΔH, sign of −∂_tH, boundary values) and the inequality of Lemma 6.1 numerically.

**What only the integrator had read** (STATUS.md, items 2, 4, 5): the first power of the logarithm in Theorems 1(b), 2(a) and 3, Corollary 4, Sections 1.4–1.6 and Appendix A. Correct, apart from the credit in M1.

## 1. Table of statements (in the order of the paper)

| Statement | Verdict | What was checked |
|---|---|---|
| (2.1)–(2.5), symmetric form | VALID | exponents, duality of X_l, x_Q ≥ 1, (2.5) derived again |
| (2.6), (2.7), kernels 𝒦^{ik}_j | VALID | signs for i, k ≤ m, k = M, i = M; absolute convergence |
| Lemma 2.1 (random signs) | VALID | mean over signs, sign of the kernel, restriction to R, Hölder in 𝔼 (1/p_i+1/p_k ≤ 1), Khintchine, case of infinite norms |
| Section 2.3, thin families | VALID | number Λ/η+1 of families |
| Lemma 2.2 (stopping cubes) | VALID | martingale, factor 2 in both directions, φ ≥ c_q |
| Lemma 2.3 (decay) | VALID | exponents κ_l, sum over generations |
| Lemma 2.4 = Theorem 1(d) | VALID | product of the M inequalities gives x_{q*}x_q^m |
| Lemma 2.5 (dilated cubes) | VALID | U ⊂ P_R′; (2.10); at most k+4 sizes; case Û = P_0; every pair counted once |
| Lemma 2.6 (good cubes) | VALID | (G1), (G2), choice of κ_1, K_0 |
| Lemmas 3.2, 3.3 (spread with constant B) | VALID | A_k = CB^{1/2}N; e = m+Σ_{k∈I}1/p_k |
| Lemma 3.4, classes | VALID | |
| (3.5) unbalanced cubes | VALID | Hellinger bound, 𝒰_{g,k} is k-spread and i-spread, both signs in H_R |
| (3.6) visible cubes | VALID | square function for p_k ≥ 2 and p_k < 2; 2(m−β_i) ≥ m+1/p_i |
| Lemma 3.5, (3.7) hidden cubes | VALID | order of parameters, both distances, V, weak type bound |
| Proposition 3.1 = Theorem 1(a), (b) | VALID | also the new logarithm: B^{1/2} for hidden cubes, B^{1/2+1/m} for unbalanced ones |
| Proposition 4.1 = Theorem 1(c) | VALID | weights and exponents, characteristic in the cases (a)–(c), all terms A, B1–B3, choice of C_0; translation to i_0, zero of the kernels at u = e_2 |
| Lemma 5.1 (split cubes) | VALID | the constant of the Carleson family does not depend on ς |
| Section 5.3, types of cubes | VALID | geometry of Q_R, Q_R^1; near/far; the three cases are complete, (β) with I^c = ∅ does not occur |
| Proposition 5.2 = Theorem 2(a) | VALID | factor B is not changed in the induction; k = i in (β); e ≥ ψ for p_min ≥ 2 and p_min < 2; choice of C_3 |
| Remark 5.3 | VALID | |
| Proposition 5.4 = Theorem 2(b) | VALID | tree, (N1)–(N3), Schur test, (5.10), (5.11), terms (a)–(f), cancellation, characteristic, sparse family |
| (6.1), Property (E_i) | VALID | |
| Lemma 6.1 (logarithmic inequality) | VALID | ∂̄Φ = −(i/2)ΔH, orientation in Green's formula, sign of the arg terms, Fatou |
| Lemma 6.2 = (E_M), m ≥ 2 | VALID | c_m, C_*, boundary terms, difference of the truncations |
| Lemma 6.3 = (E_1), (E_2), m = 2 | VALID, given (C1)–(C3) | symmetrization, Π, Σ, (6.3), b_0 = 1, (6.7), Mehler's formula (6.8), equation for J_n, the bracket, (6.9), limits t → 0 |
| Lemma 6.4 (field) | VALID | c_6, c_7, C_8 do not depend on ϑ; lower bound for μ; Step 5 with Γ first |
| Lemma 6.5 (good and split) | VALID | |
| (6.13) (two or more spread functions), (6.14) (one) | VALID | improved exponent m+p_l−1; first and second kind; i sees every l in the second kind |
| Theorem 3 | VALID, given (C1)–(C3) | both inequalities; ψ_0, 3+2/p_i ≥ ψ_2 |
| Section 7.1 = Theorem 2(c), ψ_1 = m−1+p_min | VALID | every use of P ≥ 2 and of χ = J^{1/2} in Section 5.4 checked again |
| Proposition 7.1 = Theorem 2(c), ψ_1 = 2m−1+2/p_max | VALID | terms (a)–(f), expansion in S_j, Δ_j, martingale part, exponents of J, L |
| Corollary 4 | VALID | also 1 < Λ < 2; both numbers ψ_1 for m = 2, p_min > 2 |
| Appendix A, formulas | VALID | D(ρ), (A.1), bound (s)_n/n! of the coefficients, tail for z ≥ 200 |
| (C1), (C3) | VALID | programs run again (same output); own values of b_n by a contour integral, own grid values of D_n (minimum of D_n/(9/10)^n: 0.0009) |
| (C2) | VALID | c2.cpp read line by line (derivatives, S_yy, S_yq, S_qq, tails, rounding, target) and run again: 736 076 cells, no failure; own values of W by contour integrals and by the recursion agree to 2·10^{-14}; own grid minimum 0.02541 at (0.42, 0) |

## 2. Numerical tests (own programs)

- The formula for G, (6.3) and the symmetrization of the kernel: checked with 40 digits (derivatives: 20 digits).
- Lemma 6.3 for 40 random discrete measures ν: ΔH ≥ 0 at 480 points; s divided by the right side of (E1) with c_1 = 1/(2√π) is at least 0.032 (needed: 0.005); V at t = 10^{-4} agrees with the original kernels αK^{13}+β(K^{12}−K^{13}) up to a relative error of 2·10^{-6}.
- Lemma 6.1 for i = 1, m = 2 and for i = M, m = 2, 3, with 210 choices of ν, v_0, interval and h each: left side minus right side is at least 2.2·h.

- Exponents: for 124 692 random rational choices of (m; p_1, …, p_m), m = 2, …, 5, all relations between γ_1, ψ, ψ_1, ψ_2, e and the powers of J in Propositions 4.1, 5.4, 7.1 were tested in exact arithmetic; no contradiction.
- Circle |y| = 6/5: min |√Π| = 0.2515, max |Π| = 7.4, max |Σ| = 3.293, max |Θ| = 3.46. The printed bounds are true.

## 3. Issues

Fatal: none. Major: none.

**M1 (minor, credit). Section 1.4, "This project", line 216.** "New are the symmetric form of the problem with m+1 different weights, …" is not right. This form is in the source itself: Lerner and Nazarov, Sections 14, 16, 17, have the multilinear form Σ|Q|∏(f_iw_i)_Q^{r_i}, the relation ∏w_i^{q_i} ≡ 1, the joint characteristic of m+1 weights, and w_{m+1} = v. Li, Moen and Sun, Lemma 3.1, state the symmetry of the characteristic. Replace the sentence by:

```latex
The symmetric form of the problem with $m+1$ different weights is that of Lerner and Nazarov \cite[Sections~14, 16 and~17]{LN}; see also \cite[Lemma~3.1]{LMS}. New are the notion of spread functions with the induction in Section~\ref{s:all}, the logarithmic inequality in Section~\ref{s:line}, and all exponents for different weights.
```

In Section 1.5, line 219, begin with `As in \cite[Section~17]{LN} put $M=m+1$, …`.

**M2 (minor, a missing line of proof). Section 6.2, before (6.5), line 1152.** The bound |√Π| ≥ 0.18 on |y| = 6/5 is stated without a reason. The bound (6.5), and with it (C3) for n > 200 and the tails in Appendix A, rest on it. Replace the sentence "On $|y|=\frac65$ we have … hence $|\Theta|\le55$." by:

```latex
On $|y|=\frac65$ we have $|4\Pi|^2=230.4\,c^2-437.76\,c+208\ge0.06$ with $c=\cos\arg y$, hence $|\sqrt\Pi|\ge0.18$; moreover $|\Pi|\le7.4$, $|\Sigma|\le3.3$ and $|\Sigma|^{-2}=|3-2y-2\sqrt\Pi|/|1-y^2|\le24.7$, hence $|\Theta|\le55$.
```

**C1 (cosmetic). Section 1.3, line 203.** "if two of the w_i are constant, then nothing is lost [ML, Theorem 1]": that theorem is for m ≥ 3. Write `(\cite[Theorem~1]{ML} for $m\ge3$; for $m=2$ all weights are constant then)`.

**C2 (cosmetic). Section 6.4, before (6.13), line 1315.** τ_R has a new meaning here. Write `Then $c/a\le\prod_kt_k(R)^{\beta_k}\le\tau_R^{m+p_l\beta_l}$, where $\tau_R$ is now the largest of the numbers $t_l(R)^{1/p_l}$ and $t_k(R)^{\beta_k}$, $k\in I$; and $p_l\beta_l=p_l-1$.`

**C3 (cosmetic). Section 5.** The letter ς is the side ratio in Section 5.1 and 5.3 and a sign in Sections 2, 3 and 5.4; in Section 5.3 both meanings occur in one sentence (ς′ and ςℓ(R)). Use another letter for the ratio, for instance `\varsigma` → `\varepsilon_1` in Sections 5.1, 5.3 and 6.4.

## 4. Sheet N028 (md5 486f25c29db936432cde68585a00e935), parts on different weights

The first page, Theorem t:diff and the outline of its proof agree with the paper; I found no false sentence.

**S1 (cosmetic).** The sheet has weaker logarithms than the paper: the square in t:diff(a), and "an additional factor C(log(e+[w⃗]))^m" in (b), (c), (d). The paper proves the first power in all cases. Change both after the audits.

## 5. Optional improvements

1. Lemma 2.2: say that these are the principal cubes of Muckenhoupt and Wheeden.
2. Section 2.4: Lerner and Nazarov, Remark 3.2, give the factor 3 instead of 6.
3. Section 8, item 1: "is subharmonic only for q ≥ (n−1)/n" → "is in general subharmonic only for …".
4. Remark 6.6: name the statement, `\cite[Corollary~2]{LL}`.

## 6. Sources

Opened and compared (statement, hypotheses, number): Lerner–Nazarov (quotation in Section 14 verbatim; 2.1, 3.1, 3.2, 6.6, 13.2, 14, 16, 17.1); Li–Moen–Sun v4 (1.4, 3.1, 3.2, Section 4 for m = 2); Kakaroumpas–Nieraeth v1 (6.13, 6.19; their characteristic is [w⃗]^{1/p}, so the power 2p is right); Cao v2 (1.4); Nieraeth (Theorem A); the project's papers MSR (Theorems 1, 2, Sections 1.4, 7, 8), LL (Theorem 1, Corollary 2), the text ML (Theorem 1), and the titles of SIL and OW.

Not opened by me: Lerner–Ombrosi–Pérez–Torres–Trujillo-González, both papers of Grafakos and Torres, Meskhi, Burkholder, Lerner 2013, Conde-Alonso–Rey, the papers with mixed bounds, Lacey–Sawyer–Uriarte-Tuero, Reguera–Scurry, Stein–Weiss. One web search for the exponents of the paper found nothing.
