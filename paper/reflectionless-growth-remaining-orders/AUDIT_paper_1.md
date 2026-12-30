Curated by Paata Ivanisvili

# Paper audit 1 of "Growth of reflectionless measures for Riesz transforms at all large radii, II: the remaining orders" (N055)

**Verdict: ACCEPT WITH FIXES** (no fatal issue, no major issue, 2 minor, 5 cosmetic). Read: main.tex md5 619cdf918bb30edbd2fe2f426d11ce3b (2244 lines), main.pdf md5 77f4f2ee6d1c24e5fb5a9815bb9bb2ed (48 pages), sheets problem.tex md5 6908b03ce2fdcd6e423cb4977c95e07e and problem_solved.tex md5 53d32f23cdedf85d54fc023ea6125c08. Started 30 December 2026, 06:06 PT; finished 06:51 PT. The report of auditor 2 was not read before this report was finished.

All proofs were read line by line and recomputed. The theorem is proved for every s in (1,d-1) and every d >= 3 (Part I for s < 3, this paper for s >= 3).

## Case table (written from Part I, Theorem 1.1, and from Theorems 9.1, 11.1, 16.1 of this paper)
Part I, Theorem 1.1: d >= 3, 1 < s < d-1, s != 3 and [ s <= 4, or s >= d-3, or d <= 11, or (s integer and (s = 5 or d <= 19)) ].
| order | dimensions | where | exponent |
|---|---|---|---|
| 1 < s <= 4/3 | d >= 3 | no such mu ([CI], Thm 1) | - |
| 4/3 < s < 3, s != 2 | all d > s+1 | Part I, Thm 1.1 (i) (s <= 4) | g_1(s) |
| s = 2 | all d >= 4 | Part I, Thm 1.1 (i) | 1+eps(d) |
| s = 3 | all d >= 5 | Part II, Thm 16.1 | 41/27 |
| 3 < s < 5, s != 4 | all d > s+1 | Part II, Thm 11.1 | (2s-1)/3 |
| s = 4 | all d >= 6 | Part II, Thm 9.1 | 2+eps_4 |
| s >= 5 integer | all d >= s+2 | Part II, Thm 9.1 | s/2+3/(s^2-7) |
| s > 5 not an integer | all d > s+1 | Part II, Thm 11.1 | s/2+3/(2(s-2)) |
Every s in (1,d-1), d >= 3, is in exactly one row. G(s) > s/2 in every row (checked: (2s-1)/3 > s/2 iff s > 2; the other two are s/2 + positive). The table is COMPLETE; the three theorems are VALID (see below).

## Table of the statements (numbers of the pdf)
| Statement | Verdict | Remark |
|---|---|---|
| Thm 1.1 | VALID | = Part I, Thm 1.1 (s < 3) + Thm 1.2 |
| Thm 1.2, Table 1 | VALID | Table 1: Issue 1 |
| (2.1)-(2.10) | VALID | 0 in supp mu: Issue 2 |
| Prop. 3.2, Lemma 3.3 | VALID | s = 3, D = 5 checked; reference: Issue 4 |
| Thm 4.1, Cor. 4.2, Remark 4.3 | VALID | Remark 4.3 compared with [CLL, Thm 1.1] |
| Lemmas 5.1, 5.2, 5.3, Prop. 5.4, Prop. 5.6 | VALID | STATUS 1 |
| Thm 6.1, Cor. 6.2, Lemma 6.3 | VALID | STATUS 2, 3; one hypothesis is not used |
| Prop. 7.2, Lemmas 7.3, 7.4 | VALID | Issue 3 (cut-off in Lemma 7.3) |
| Lemmas 8.1, 8.2 | VALID | STATUS 4 |
| Thm 9.1, Remark 9.2 | VALID | STATUS 5 |
| Prop. 10.1, Lemma 10.4, Cor. 10.5, Lemmas 10.6-10.11, Thm 10.12, Lemmas 10.13, 10.14 | VALID | |
| Thm 11.1, Remark 11.2 | VALID | STATUS 6 |
| Thm 12.1, Lemma 12.2, Thm 12.3, Lemmas 12.4, 12.5 | VALID | own programs |
| Lemma 13.1, Prop. 13.2, Lemmas 13.3, 13.4 | VALID | |
| Section 14 (proof of Thm 12.3), Lemma 15.1, Section 15 | VALID | |
| Thm 16.1, Prop. 16.2, Remark 16.3 | VALID | STATUS 8; Remark 16.3(b) confirmed numerically |

## Issues
**1 (minor). Table 1, line 124, row "3 < s < 5".** The column "larger value in some cases" is empty, but Part I proves the larger exponent g_1(s) for 3 < s < 11/3 and 4 < s < 13/3 if s >= d-3 or d <= 11 (s = 3.5: 2.094 > 2), and for s = 5 it has 8/3+eps(d) in all dimensions. The sheet says this correctly, the paper does not. In the row replace `$\frac{2s-1}3$&&Theorem~\ref{t:nonint}\\` (the row with `$3<s<5$, $s\ne4$`) by `$\frac{2s-1}3$&$g_1(s)$, see below&Theorem~\ref{t:nonint}\\`, and add after the table:
```latex
For $3<s<\frac{11}3$ and for $4<s<\frac{13}3$, if $s\ge d-3$ or $d\le11$, the first part gives the larger number $g_1(s)=\frac{3s+(s-1)u}{3+2u}$ with $u=3s-2\lceil s\rceil$ \cite[(1.2)]{I}. For $s=5$ it gives all exponents $g<\frac83+\eps(d)$ with some $\eps(d)>0$, in every dimension.
```
**2 (minor). Section 2.1, line 175.** The theorems speak of B(0,R) for every mu, but the proofs assume 0 in supp mu, and the reduction is not mentioned (Part I has it). After `and that $0\in E:=\supp\mu$.` add:
```latex
The last condition is no restriction: if $x_0\in\supp\mu$, then $\mu(B(x_0,R))\le\mu(B(0,R+|x_0|))$, and so a translation changes $\mu(B(0,R))$ only by a bounded shift of $R$.
```
**3 (cosmetic). Proof of Lemma 7.3, line 935.** `$\ph(x)=\min(1,(2-|x|)_+)$` has the closed ball of radius 2 as support; Corollary 4.2 asks for a compact support in Omega = B(0,2). Replace by `$\ph(x)=\min(1,(3-2|x|)_+)$`. Nothing else changes.
**4 (cosmetic). Lemma 3.3(b), line 282, and the bibliography.** [PG] and [SO] are in the list but are never cited. The first one is needed here: replace `(it is stated for $s>3$, but the proof uses only $s>2$)` by
```latex
(it is stated for $s>3$, but the proof uses only that $2<s<D-1$ and $s\ge D-3$; see \cite[Lemma~2.1]{I} and \cite[Lemma~14.4(b)]{PG})
```
and in the line before (16.1) replace `\cite[Theorem~4.1(b) and Corollary~4.9]{I}` by `\cite[Theorem~4.1(b) and Corollary~4.9]{I}; the second inequality rests on \cite[Theorem~1.3]{SO}`.
**5 (cosmetic). The 12 comment lines `% BLIND ...`** contain states of checks that are out of date. Delete them in the final version.
**6 (cosmetic). Both sheets, sentence under the table.** "for $s<3$ this is the number in the table" is false for s = 2 (the formula gives 8/7, the table 1+eps). Replace by `for $s<3$, $s\ne2$, this is the number in the table`.
**7 (cosmetic). Preamble.** 14 macros are not used (fB, cF, cT, cW, sF, sU, sT, kc, qt, Qt, nms, cS, cU, fA); delete them.

## Optional improvements (not needed)
1. Section 1.6: "With the constant 1 the bound mu(B(0,R)) >= R^s fails for small multiples of H^s on s-planes; so the last sentence of the question has to be read as mu(B(0,R)) >= c(mu) R^s." The sheet has this remark.
2. Theorem 6.1: the hypothesis 128 eps_a <= eps_2 is not used in the proof; it can be dropped here and in Section 9.2.
3. After (6.7): say that C_9 >= 4; this is used in Step 3 for |x_{V^perp}-b_V| <= w.
4. Theorem 1.2: "with an absolute constant eps_4 > 0 that is not explicit".
5. Remark 16.3(b): in my computation the maximum of (right side) - (left side) of (12.3) is -0.48 for m = 1/4, -0.07 for m = 0.27 and +0.03 for m = 0.275.

## The eight points of STATUS.md
1. Prop. 5.6: right; it is used with q_1 = F(0)_V in (6.4), with F(0) in Lemma 8.2, in Section 9.2, regime (D), and in Section 11, and with F(0)_{L_1} in Section 9.2, regime (F); in all cases (5.4) and T^eps <= r_- were checked. 2. Thm 6.1: right, (6.1) checked in both applications. 3. Step 3: right (scaling, (6.9), J_f, order C_3, Lambda, T). 4. One lemma for all s > 3: right. 5. eps_4 depends on beta(5,4) only. 6. Section 10 is valid for every non-integer s > 3. 7. Lemma 3.3: right; in Omega_eps only an upper bound is needed. 8. Prop. 16.2: right.

## Sheets
Both sheets agree with the paper and with Part I (table, exponents, formula with u = 3s-2 ceil(s), steps 1 to 6, open points). The quotation of Question 10.4 was compared with arXiv:1507.08329, Section 10: verbatim. The answer is described correctly: yes with some eps(d,s) > 0; the last sentence of the question (eps = s/2) is named as open in the header, in the text and in the list of open points. Only Issue 6. The two sheets differ only in the places that depend on the state of the checks.

## Introduction, credits, formal points
Every sentence of the abstract and of Section 1 follows from the theorems (except Table 1, Issue 1). The description of Part I (all s < 3, s = 4, 5, non-integers with s < 4 or s >= d-3 or d <= 11, integers != 3 with s >= d-3 or d <= 19) is exact. Credits compared with the sources: Jaye-Nazarov II (arXiv version), Chen-Liu-Liu (arXiv:2609.32179, Theorem 1.1: orthogonal energy), Rodiac (arXiv:1504.07457), the preprint [RUR] (Sections 4 to 6, test field of the type height times cut-off: correct). Not opened: Eilertsen, Caffarelli-Chan-Vasseur, Di Castro-Kuusi-Palatucci, Jaye-Nazarov I, the journal versions. Companion papers compared: [I] (Thm 1.2, Lemmas 2.1, 3.1, 3.2, 4.5, 4.7, 4.10, 9.2, Props 4.4, 4.8, 4.11, 7.1, 9.4, Thm 4.1, Cor. 4.9, (9.1)-(9.4)), [CI] (Lemmas 3.2, 4.1, 6.1, 6.2, Prop. 6.3, (6.4)), [AD] (Thm 1.3(a), Cor. 3.6), [PG] (Section 14).
First page and pdfauthor "Curated by Paata Ivanisvili": yes. Sentence in the acknowledgments: present. No undefined references or citations (199 labels, no "??" in the pdf). No other product names, no e-mail addresses.

## Programs
The programs of the paper (check_counts.py, check_radial_lemma.py) run without an error; I read them, they check what they claim. My programs (folder n055_AUDIT_paper_II_1_code): check_radial.py (Section 12), remark163b.py (maximum of the difference of the two sides of (12.3) over discretized data; it is a test of Lemma 12.5 that does not use the proof), refs.py (labels and citations).

## Log of the sections (line by line; every constant recomputed)
- Section 1: statements consistent with Part I (md5 74e3eeea...). One omission in Table 1 (Issue 1).
- Section 2: (2.1)-(2.10) recomputed: VALID.
- Section 3 (Lemma 3.3, Prop. 3.2, Steps 0-6): VALID. Checked against Part I, Prop. 4.4, 4.8, 4.11, 7.1, Lemmas 3.2, 4.5, 4.7, 4.10. Exponents: b = 2-2e, c_0 = 2e, Lambda >= 2s+4, Lambda_1 = 3s (final exponent 2s-Lambda_1 = -s), beta = gamma.
- Section 4 (Thm 4.1, Cor. 4.2): VALID. zeta = min(beta/8, 1/16, c_0/(8(C_0+1))) is enough in (T3) (2 C_0 zeta <= c_0/4) and at the end (2 zeta < beta).
- Section 5: VALID. Lemma 5.1 (Gaussian identity), Lemma 5.2 ((a): exponent 1+delta, (d): exponent delta), Lemma 5.3, Prop. 5.4 (log exponent 8n_0+8 is generous), Prop. 5.6 (NEW general form, STATUS item 1): all exponents recomputed: 5/32 >= 1/8, 7/32 >= 1/5, 1/8-1/90 > 1/9, 1/5-1/90 > 1/7; Lambda > 8(2s+2+C_3)/eps is enough; the recursion needs 8^j r <= r_+/8 for j < J, which is r <= 8^{-J} r_+; the terms with g(8^j r) are absorbed because J is fixed. (5.8) (energy bound) is right.
- Section 6 (Thm 6.1, Cor. 6.2, Lemma 6.3, (6.6), Steps 1-3): VALID. STATUS items 2 and 3 checked: scaling of nu (c rho_0^s = 1/(varpi r), G, U_2 = p/(varpi r rho_0), factor rho_0/(varpi r) at J_f), J_f <= C T^{eps_7/8} {r^{-2} int f p + varpi int f} from D_f, order C_3 -> Lambda -> T, exponents 2(s-1) eps_7 - (s+1) eps_2 < -2 eps_7. The numbers: theta_0 2^18 = 1/2, 2^{7-48} <= theta_0^2/8, 3/2 theta_2 - theta_0^2/16 = theta_0^2/32. The hypothesis 128 eps_a <= eps_2 is not used anywhere (harmless; see the optional list).
- Section 7 (Prop. 7.2, Lemmas 7.3, 7.4): VALID; the use of Part I, Theorem 1.2 for n = s (k = n, A = 1-beta, kappa_- = -b, -b > -2, -b > 1-s) is correct. One cosmetic point: the cut-off (2-|x|)_+ has support = closed ball, which is not contained in Omega = B(0,2) (Issue 3).
- Section 8 (Lemmas 8.1, 8.2): VALID. STATUS item 4: [AD, Thm 1.3(a), Cor. 3.6] is stated for 0 < kappa <= 4, kappa < s-1, all d, constant eta(s,kappa): the field with kappa = s-1-2 delta is allowed for 3 < s <= 5. Exponents 1-kappa+(kappa+s-1)/2 = A recomputed.
- Section 9 (Thm 9.1): VALID. (6.1) checked in regime (F) with eps_a = 6 eps_1, eps_b = eps_2 = 2^{10} eps_1, C_V = C(d,s), S = a_2 T/a, varpi/S = a/T: 128*6 = 768 <= 1024, 6 <= 512, 4 eps_b = 2^{12} eps_1 <= eps_*; second condition from F(0)_{N_1} = -D b_1. Flatness over L_2 at r in [h_2,t_2]: T^{2^{12} eps_1} t_2^2/S <= T^{-2^{12} eps_1} r. (9.9) and the count recomputed: s(s^2-7)+6, 3s+9, G(5) = 8/3, s = 4: 2 + 4c_1/(5+2c_1). STATUS item 5: c_1 = beta(5,4)/2 depends on (n,s) = (5,4) only, so epsilon_4 is absolute.
- Section 10, first part (Section 10.2-10.3, Lemma 10.4, Cor. 10.5): VALID. Recomputed: c_s, e_m R^{m+1-gamma}; admissible with lambda = gamma - alpha_3; (10.6)-(10.8) incl. S_i with weight 2^{l(s+1)}; Lambda = 3s/zeta + s + 2; T_0 of Cor. 4.2 depends on rho_u, not on i.
- Section 10.4 (improvement of the distances, Lemma 10.6, Steps 1-5): VALID. Recomputed: identity for V^2, (F_n)_perp, bound for Q_n, equation for u (order 1+gamma, 1+alpha_2+m < s+2), the algebraic identity in (i), (10.14)-(10.17) with S_i, W_i, Lambda = 2s/zeta+s+3, end (alpha_1 < alpha_2). C_7 depends only on |B|, no circle.
- Section 10.5-10.6 (Lemmas 10.7 to 10.11): VALID. [I, Prop. 7.1] on R^m with kappa_- = -b, kappa_e = -2 gamma - eps: all hypotheses recomputed (needs eps < 2e). No circle: A_2, lambda_0 depend on (s, eta) only, then Lambda_0, then delta_1, i_2, N, then omega_0, T_2. Exponents of l in the energy bound cancel: m+1-gamma+2 gamma-(s+1) = 0; constant 2^{3s+3} < 2^{3s+4}.
- Section 10.7 (Thm 10.12): VALID; constants in the order C_0', c_1, delta_1, N_1, c_2 = c_0/(6 N_1), delta_2, N_2, N_3, omega_0, T_0; 2T^{-c_0/(2N_1)} <= T^{-2c_2}; second regime: (1+alpha_2)/4 <= 1/2.
- Section 10.8, Lemma 10.13: VALID (tail (10.21), masses, energies with A_0' = 2^{2s+10} C_* A_0^2, c >= r^{1/2} gives r^{gamma/2+alpha_3/4} -> 0).
- Section 10.8, Lemma 10.14 (crossing the integer m): VALID. Compared with [CI, Lemmas 3.2, 6.1, 6.2, Prop. 6.3] and [I, Prop. 4.4, Lemma 4.5(i), Prop. 7.1]: the lower bound for the multipliers is uniform near kappa = -2 gamma (only the closure in {1 < s_- <= s_+ < n, s_+ - s_- < 2} is needed, sigma may be an integer), the point mass is excluded by hypothesis 3, the plane by Lemma 10.13; b_1 = b < 2 - kappa_e; exponents: c_6/2 + c_5 <= 3 alpha_3/16.
- Section 11 (Thm 11.1): VALID; also for 3 < s < 5 (STATUS item 6): everything in Section 10 is written for m = floor(s) >= 3. (11.1) and the count recomputed: A = (s-3)/2 gives s/2 + 3/(2(s-2)), A -> 1 gives (2s-1)/3; G(s) < s - A - 1/4 holds for 3 < s < 5 if delta < 1/12.
- Section 12 (Lemmas 12.2, 12.4, 12.5): VALID. Independent program `n055_AUDIT_paper_II_1_code/check_radial.py`: Lemma 12.4(b) on 20,000 random configurations (largest relative excess 3e-28, i.e. equality cases), zeta(a) by quadrature and by the series (agree to 8 digits; all 10 values of Table 2 are correct roundings up), c_1 > 5.12, c_2 = 71/16, A(0.2), A(0.15), A(0.1), A(0), the three energies in Step 6 and 3/16. All partial integrations in Steps 0-4 recomputed by hand (boundary terms, jumps of Y, factor 1/2 on the diagonal).
- Section 13 (Lemma 13.1, Prop. 13.2, Lemmas 13.3, 13.4): VALID. Recomputed: T:DX, coefficient of h, h', k in I, [h+H]/(2 Lambda_*), errors R^{-3/2}, (1)-(3) of Lemma 13.3, div S.
- Section 14 (proof of Thm 12.3): VALID. Recomputed: normalization, 4^{9/4} < 40, (14.5) with S_1^3 <= 4(sigma^3+sigma^3), N_1 <= C/Lambda^2, the C^1 function in Lemma 13.4, (a)-(c), uniform smallness at a -> 0.
- Section 15 (Lemma 15.1, choice of (q_j,R_j), limit): VALID. nu belongs to L_4 for s = 3 (n = 4 = s+1, D = 5) with zeta = 1-A; D_q(1) <= 2.85 + o(1) <= 6; exponents j^{-3/4}, j^{-3/2}; (16/3) p(2r).
- Section 16 (Thm 16.1, Prop. 16.2): VALID. STATUS item 8: Lemma 7.4 with n = 4 (s = 3) and lambda = 3/4 gives (i), (ii) (with A = 1-beta) and, by [I, Cor. 4.9] and U_r[chi_R mu_j](x) = F_j^{-1} U_{r r_j}[chi_{R r_j} mu](r_j x), (iii). References to [I]: (9.1) = lowerD, (9.2) = thinness, (9.4) = E(t_3), Lemma 9.2, Prop. 9.4 are correct; the hypothesis on g is used there only for t < T^{5/6} (5/3 > 41/27). Count in (D): 27 tau >= 17+10x; in (F): l <= (8/27)(1-x): both give 41/27 + 13x/27. Remark 16.3(a): (17-9 lambda_1)/(9-3 lambda_1) recomputed in both regimes (for lambda_1 >= 1/2).
- Lemma 3.3(b) for s = 3, D = 5: [I, Lemma 4.10] rests on [PG, Lemma 14.4(a)] (kappa <= 4; there 1 < s < d-1 only) and on the phase lemma [I, Lemma 2.1] (condition s <= 5): both hold for (D,s) = (5,3). So the sentence "the proof uses only s > 2" is correct.
