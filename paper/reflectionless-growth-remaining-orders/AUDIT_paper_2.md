Curated by Paata Ivanisvili

# N055, paper "Growth of reflectionless measures for Riesz transforms at all large radii, II: the remaining orders": paper audit, auditor 2 of 2

**Verdict: ACCEPT WITH FIXES. No fatal issue, no major issue; 3 minor and 5 cosmetic issues.** Every fix is a replacement of a sentence; no statement of a theorem and no exponent changes.
main.tex read: md5 619cdf918bb30edbd2fe2f426d11ce3b (all sections, in the order 16, 12-15, 11, 9, 7-8, 3, 4, 5, 6, 10, 1-2; Section 14 twice). Time: started 6:07 AM, finished 6:38 AM PT, December 30, 2026. Not read: the report of the other auditor.
"Correct" below means: recomputed line by line by me. The eight points in STATUS.md were attacked first in every section; all of them hold.

# Table of statements
| statement | verdict | remark |
|---|---|---|
| Theorems 1.1, 1.2, Table 1 | VALID | own case table below; one omission in Table 1 (issue 4) |
| Lemma 3.3, Prop. 3.2 | VALID | STATUS point 7 |
| Theorem 4.1, Cor. 4.2 | VALID | |
| Lemmas 5.1-5.3, Prop. 5.4, Prop. 5.6, (5.8) | VALID | STATUS point 1; for all 1 < s < d-1 |
| Theorem 6.1, Cor. 6.2, Lemma 6.3 | VALID | STATUS points 2, 3 |
| Lemma 7.3 | VALID WITH FIX | issue 3 (cut-off functions) |
| Prop. 7.2, Lemma 7.4 | VALID | n = s, s+1 and n = k |
| Lemmas 8.1, 8.2 | VALID | STATUS point 4; the virial inequality is used as stated in [AD] |
| Theorem 9.1 | VALID | STATUS point 5; epsilon_4 = 4c_1/(5+2c_1), c_1 = beta(5,4)/2, does not depend on d |
| Prop. 10.1, Lemma 10.4, Cor. 10.5, Lemmas 10.6-10.11, Theorem 10.12, Lemmas 10.13, 10.14 | VALID | order of the constants checked, no circle |
| Theorem 11.1 | VALID | STATUS point 6 (3 < s < 5 included) |
| Theorems 12.1, 12.3, Lemmas 12.2, 12.4, 12.5, Table 2 | VALID | numbers recomputed with my own program |
| Lemma 13.1, Prop. 13.2, Lemmas 13.3, 13.4 | VALID | |
| Section 14 ((14.1)-(14.8)), Lemma 15.1, Section 15 | VALID | |
| Theorem 16.1, Prop. 16.2 | VALID | STATUS point 8 |
| Remarks 9.2, 11.2, 16.3 | VALID | the bound 7/9 and the formula (17-9 lambda_1)/(9-3 lambda_1) recomputed |

**The joins of the source texts.** H4/R4b -> Section 6 (one theorem for two levels, data (6.1) verified in Section 9.2); R4 -> Section 5 (general far field); H4/H5 -> Sections 4, 7 (weights; n = 3, 4, s, s+1, k); H5 -> Section 10 uses Section 7 only for the basic example; S3 -> Sections 12-15 use only Prop. 3.2 from Part A, with constants that do not depend on C_0 and A; R7 -> Section 16 uses the effective far field and the flat scales of Part I, Section 9, with exponents 2eps_1 in place of 4eps_1. All of them fit.

# Case table: all orders 1 < s < d-1 (my own)
Part I = version 2.0, md5 74e3eeea12806fe4ce572afa1c6fcc71 (its Theorem 1.1 read; hypotheses (i) s <= 4 or s >= d-3 or d <= 11, s not 3; (ii) integer, s = 5 or d <= 19).

| order | dimensions with s < d-1 | proof | conditions left over | exponent > s/2 ? |
|---|---|---|---|---|
| 1 < s <= 4/3 | d >= 3 | no nonzero measure, [CI, Th. 1] via Part I | none | empty |
| 4/3 < s < 2 | d >= 3 | Part I Th. 1.1(i) (s <= 4) | none | yes (iff s < 8/3) |
| s = 2 | d >= 4 | Part I Th. 1.1(i) | none | yes, 1+eps(d) |
| 2 < s < 3 | d >= 4 | Part I Th. 1.1(i) | none | yes (iff s < 4) |
| s = 3 | d >= 5 | Part II Th. 16.1 | none | 41/27 = 3/2+1/54 |
| 3 < s < 4, 4 < s < 5 | all d > s+1 | Part II Th. 11.1 | none | (2s-1)/3, iff s > 2 |
| s = 4 | d >= 6 | Part II Th. 9.1 | none | 2+eps_4 |
| s = 5, 6, 7, ... | d >= s+2 | Part II Th. 9.1 | none | s/2+3/(s^2-7) |
| s > 5 not an integer | all d > s+1 | Part II Th. 11.1 | none | s/2+3/(2(s-2)) |

The rows cover (1,d-1) for every d >= 3 without a gap; only s < 3 is taken from Part I. At s = 5 the formulas for integers and for s < 5 give 8/3 and 3 (both > 5/2); no order is claimed twice with different values.

# Issues
Every old text below was searched by program: it occurs exactly once in main.tex (in each of the two sheets, in the yaml file, respectively).

**1. Minor (wording). Abstract, line 77, and Section 12.1, line 1635.** Both sentences state Theorem 12.1 without its hypotheses at small scales ((ii) with A < 1 and the finite square function (iii)). Without them the statement is not proved. Section 1.3 has it right.
Replace
```latex
For $s=3$ the new tool is a theorem on $\R^4$: a measure on which the $3$-Riesz transform vanishes in the weak sense and whose density decays like $R^{-3/4}$ at infinity is zero.
```
by
```latex
For $s=3$ the new tool is a theorem on $\R^4$: a measure that satisfies a mild condition at small scales, on which the $3$-Riesz transform vanishes in the weak sense and whose density decays like $R^{-3/4}$ at infinity, is zero.
```
Replace
```latex
It says that the density of a measure on $\R^4$ with vanishing $3$-Riesz transform cannot decay like $R^{-3/4}$, or faster, at infinity.
```
by
```latex
It says that the density of a nonzero measure on $\R^4$ with vanishing $3$-Riesz transform cannot decay like $R^{-3/4}$, or faster, at infinity, if the measure satisfies a mild condition at small scales.
```

**2. Minor (wording on the source). Section 1.5, line 157.** Read literally, with constant 1, the bound mu(B(0,R)) >= R^s is false for integers s (take c H^s on an s-plane with small c), so it is not "open"; see SCOPE_Q10.4.md, Section 3, item 1. The sheet says this correctly.
Replace
```latex
The last sentence of the question, $\eps=\frac s2$, is open for all $s$ for which there is a nonzero measure of this kind. For integers $s$ the measures $c\,\cH^s$ on $s$-planes are of this kind.
```
by
```latex
The last sentence of the question asks for $\eps=\frac s2$. For integers $s$ the measures $c\,\cH^s$ on $s$-planes, $c>0$, are of this kind; so it has to be read as $\mu(B(0,R))\ge c(\mu)R^s$ for all large $R$ with some $c(\mu)>0$. In this form it is open for all $s$ for which there is a nonzero measure of this kind.
```

**3. Minor (a formal gap, no change of any estimate). Proof of Lemma 7.3, lines 935 and 930, and Section 2.2, line 200.** Cor. 4.2 needs a function with compact support in the open set Omega, and (7.3) for 2 rho is known for fields with support in the open ball B(0,4 rho). The support of min(1,(2-|x|)_+) is the closed ball of radius 2, and a function that is 1 on B(0,2 rho) and has the Lipschitz constant 1/(2 rho) can vanish only off B(0,4 rho). The first place is C2 in CORRECTIONS_for_merge.md; the other two are not on that list. The third one is harmless in all applications.
Replace
```latex
with $\Omega=B(0,2)$ and $\ph(x)=\min(1,(2-|x|)_+)$
```
by
```latex
with $\Omega=B(0,2)$ and $\ph(x)=\min(1,(3-2|x|)_+)$
```
Replace
```latex
that is $1$ on $B(0,2\rho)$ and $0$ off $B(0,4\rho)$, with the Lipschitz constant $\frac1{2\rho}$.
```
by
```latex
that is $1$ on $B(0,2\rho)$ and $0$ off $B(0,3\rho)$, with the Lipschitz constant $\frac1\rho$.
```
Replace
```latex
Let $v$ be a unit vector, $B(z,2\rho)\subset B(0,\frac T{16})$, and let $f$
```
by
```latex
Let $v$ be a unit vector, $|z|+2\rho<\frac T{16}$, and let $f$
```

**4. Cosmetic. Table 1, row 3 < s < 5.** The larger exponents of Part I for 3 < s < 11/3 and 4 < s < 13/3 (s >= d-3 or d <= 11) are missing. The text C1 in CORRECTIONS_for_merge.md is correct (checked with exact arithmetic for about 1500 values of s); use it.

**5. Cosmetic. Bibliography.** [PG] and [SO] are not cited in the text.
Replace
```latex
We also do not know the best exponents for which Theorem~\ref{t:new} is true.
```
by
```latex
We also do not know the best exponents for which Theorem~\ref{t:new} is true. Along a sequence of radii larger exponents are known \cite{CI,PG,AD,SO}.
```

**6. Cosmetic. Both sheets, "Main ideas", item 2.** Item 2 calls a small D on the k-plane an advantage in step 6, and item 6 calls it the worst case.
Replace
```latex
If it is very small, the far field varies very little on the cluster, and this is an advantage in step~6.
```
by
```latex
If it is very small, the far field varies very little on the cluster, and the density can be estimated already at a larger scale; this is the worst case in step~6.
```

**7. Cosmetic. Both sheets, item 4.** The same omission as in issue 1.
Replace
```latex
For $s=3$ one needs also a theorem on $\R^4$: a measure whose $3$-Riesz transform vanishes on it and whose density is at most $Cr^{-3/4}$ at infinity is zero.
```
by
```latex
For $s=3$ one needs also a theorem on $\R^4$: a measure whose $3$-Riesz transform vanishes on it and whose density is at most $Cr^{-3/4}$ at infinity is zero, if it satisfies in addition a mild condition at small scales.
```

**8. Cosmetic. N055_fields.yaml, our_status.** There is no explicit measure in the proof with which the density is compared; for integers s the first plane has the dimension s+1; Part I does not contain s = 3 in low dimensions.
Replace
> so the density of μ cannot grow too fast towards small scales, and it stays above the density of an explicit measure on the subspace. Together these bounds contradict a small mass.

by
> so the density of μ cannot grow too fast towards small scales; a positive form with one fixed centre bounds it from below. Together these bounds contradict a small mass.
Replace
> lies in a thin neighbourhood of a linear subspace of dimension ⌈s⌉ (for integers s there is a second level)

by
> lies in a thin neighbourhood of a plane of dimension ⌊s⌋ + 1 (for integers s there is a second level, with a plane of dimension s)

Replace "and all s in low dimension or codimension" by "and all s ≠ 3 in low dimension or codimension".

# Optional improvements (not needed for acceptance)
1. *O1 of CORRECTIONS_for_merge.md (kappa = (s+1)/2 for s >= 7).* I checked it: Lemma 8.1 goes through for every kappa in (0,s-1) for which Corollary 3.6 of [AD] holds for positive measures (psi mu is positive); A = (s+1)/4 >= 1; Lemma 8.2 needs G(s) < (3s-2)/4, true; (9.9) uses only A >= 1; the counts s/2+(s^2-5s-2)/(2s(s+5)) and s/2+(s-1)/(2(s+3)) and the positive coefficients of x were confirmed with exact arithmetic (integers 7 to 59, 437 rational s). The list of places to change is complete. It uses [AD, Theorem 1.3(b)], whose proof I did not audit. The gain is large for large s, so I would take it, as a separate small change after the merge.
2. *Section 6.4.* c_0 is the level of Psi, and at the same time the name of the exponent of flatness in Corollary 4.2, which is applied in Step 3. Rename the level, for example `c_\ast`.
3. *Section 6.4, Step 3.* Add: "The numbers $\zeta$, $C_1$ and $T_0$ of Corollary~\ref{c:W} depend here only on $d$, $s$ and $\eps_7$, not on $\Lambda$; so $\sigma$ does not depend on $\Lambda$."
4. *Section 10.3, after the definition.* Add: "We use the notation $\nu^{x,r,c}$ also for measures that are not in $\cR$." (It is used in Lemmas 10.9, 10.10 and 10.13 for limit measures.)
5. *Section 10.6, first lines.* Add: "None of the numbers $c_m$, $C_m$, $\eta$, $A_2$, $\lambda_0$, $C_*$ depends on $\Lambda_0$." This is the point where a reader looks for a circle.
6. *N_1* is a subspace in Sections 6 and 9 and two different numbers in Section 10 (Lemma 10.9; proof of Theorem 10.12). A different letter for the numbers would help.

# Sheets (problem.tex md5 6908b03ce2fdcd6e423cb4977c95e07e, problem_solved.tex md5 53d32f23cdedf85d54fc023ea6125c08)
- Statement: verbatim text of Question 10.4 agrees with SCOPE_Q10.4.md; precise restatement and the remark on the constant for epsilon = s/2 are right.
- Theorem and table: same statement as Theorem 1.1; all g(s) recomputed, also the formula with u = 3s-2*ceil(s) (it gives the rows 4/3 < s < 2 and 2 < s < 3) and g = (s+A(s-1))/(1+2A) in item 6. "II, I" / "I, II" in the last column agrees with my case table.
- problem_solved.tex: "solved, in the form with some epsilon > 0; the strong form is open" is the right label for the question as printed. It may be used only when the blind reconstructions for s = 3 (S3) and for non-integer s in (5,d-3), d >= 20 (H5) are finished: its "Checks" line says so for every case.
- problem.tex: the excepted orders (s = 3; s in (5,d-3) for d >= 20) and "b = 4/3 for s = 3" agree with CASE_TABLE.md and Part I.
- Issues 6 and 7 (cosmetic) concern both files; issue 8 the yaml text. The two sheets differ only in the four places named in SHEET_READY.txt.

# Formal points
- main.pdf: 48 pages, first page "Curated by Paata Ivanisvili", pdfauthor the same, no undefined reference, no double label, no e-mail address; no name of a company or product outside the acknowledgment sentence "The proofs in this paper were generated using Grok Bot using Grok Build.", which is there.
- problem.pdf, problem_solved.pdf: 7 pages each, author line and pdfauthor correct, no undefined reference.
- code/check_counts.py and code/check_radial_lemma.py run and agree with the text.
- I could not compile (no LaTeX here); braces and dollar signs of all replacement texts are balanced.
- The comment lines "% BLIND" (12 places) are not printed; delete them at the end (C4).

# Sources
Opened and compared: Part I (Sections 1-4, 7.1, 9), [CI] (Lemmas 3.1, 3.2, 6.1, 6.2, Prop. 6.3), [AD] (Theorem 1.3(a), Cor. 3.6), [PG] (Section 14); arXiv records of [CLL] and [Rod] (title and authors agree). Not opened: the text of [RUR] (the page behind the DOI refuses programs), [CCV], [DKP], [Eil], [JN18], [JN19] (no proof step of Part II rests on these directly, except through Part I).

# What was checked, section by section
**Abstract, Section 1, Table 1.** All values of G(s) recomputed; "larger value in some cases" agrees with Part I, Table 1. Wording on the question: verbatim, "except for its last sentence" is right.
**Section 16.** (16.1) = Part I Th. 4.1(b) and Cor. 4.9 with b = 0; (9.1), (9.2), (9.4), Lemma 9.2, Prop. 9.4 quoted correctly; t < T^{5/6} from 5/3 > 41/27. Regime (D): 27 tau >= 17+10x; regime (F): 3 tau_2 >= 2+x+3l/8, l <= 8(1-x)/27; both give 41/27+13x/27: recomputed by hand and by check_counts.py. Order eps_* -> eps_1 -> sigma: correct (13 eps_1 <= eps_* needed for h_2 <= t_2').
**Section 15.** Lemma 15.1: antisymmetrization, constants (2B+1)B^2 and -(2B+1)^2|c-c'|^2: correct. Choice of (q_j,R_j): at most C(1+log j) steps, |q^i| <= ijR^i: correct. Bounds for nu_j, D_q(1) <= 6, passage to the limit in (i), the four hypotheses of Lemma 15.1 with an absolute B, (12.1) for the limit [theta <= (16/3)p(2r)]: correct. Depends on Prop. 3.2 for s = 3, n = 4 with constants that do not depend on C_0, A.
**Section 14 (recomputed twice).** Normalization, (14.3), bound for sigma (epsilon <= 1/20), doubling 4^{9/4} < 40, (14.6) with the exact minimum -(1/4)|c-c'|^2 S_1^3, N_1, N_2 (Lemma 13.4 with a C^1 function of (v(y),y)), N_3, the estimate (a)-(c) for Q(y), the limit epsilon -> 0 including mass at radius 1: correct.
**Section 13.** (13.1)-(13.3), kernel K_r (int phi_r = 1), Lemma 13.1, Prop. 13.2 (coefficient by coefficient; boundary terms), Lemma 13.3 (1)-(3), Lemma 13.4 (Newton's theorem for K*omega): correct.
**Section 12.** Lemma 12.2, Lemma 12.4 (all identities for phi, k, phi_-, a^2S), Lemma 12.5 Steps 0-7: every constant recomputed (c_1 > 5.12, c_2 = 71/16, E_in >= 1.006, 1.641, 2.984, 3/4; A(0.2), A(0.15), A(0.1), A(0) = 2.1920, 2.4233, 2.6513, 3.0973). Table 2 recomputed by quadrature from the definition of S (own program, 25 digits): all ten values correct as upper bounds. Lemma 12.4(b) tested at 400000 random pairs: no violation.
**Section 11.** (11.1), G(s) < s-A-1/4 (s > 2.75 resp. s > 3.2), h_1 = 1 excluded, count with coefficient (s+1)/(1+2A)-1 >= 0 of x (2A <= s): correct, given Prop. 5.6, Cor. 6.2, Prop. 10.1, Lemma 8.1.
**Section 9.** Flatness exponents (9.2)->eps_1-flat [needs r <= T^{1-5eps_1/2}, r >= T^{4eps_1-1}t^2], effective far field (9.3), regimes, (9.4): S = t_3^{s+2}/t_2^{s+1}; h_2 with 2^12+1 <= 2^13; 2^13 eps_1 < eps_*/2; (9.9) in both regimes; count: 3s+3+2B = s^2-7, (s+1)(s^2+s-8)-2(s^2-7) = s(s^2-7)+6; s = 4: 2+4c_1/(5+2c_1): all recomputed, correct, given the results of Sections 3-8.
**Section 8.** A = (s+1-kappa)/2 >= 1, kappa <= 4, kappa < s-1; algebra of psi(x)psi(y)(Y(x)-Y(y)); V <= C{..}R^A V^{1/2}+CR^{2A}F(4R)^2; Lemma 8.2: eps_0(s-A) < 1/4: correct, given the virial inequality of [AD] (checked below) and Prop. 5.6.
**Section 7.** Lemma 7.4: choice of r_j, J_j -> oo, scaling of the equation (r_j^s F_j^2), nu not 0 in both cases (1/16, 1/32, 1/8 D_T(0,8r)): correct. Prop. 7.2: hypotheses of [I, Th. 1.2] with k = n = s, A = 1-beta, kappa_- = -b hold (b < 2, b < s-1). Lemma 7.3: (7.6) with radius 2rho, scaling nu_{j,rho}: correct, given Cor. 4.2 and Prop. 3.2.
**Section 2.** (2.3)-(2.10) compared with [I, Section 3]: same definitions; (2.6), (2.8), (2.10) recomputed: correct.
**Section 3.** D = floor(s)+2: n <= D-1, D-3 <= s < D-1 correct. Lemma 3.3 (STATUS point 7): convergence of J, H, Omega under mollification (doubling of G, 2s+kappa+theta < 2D): correct. Prop. 3.2: Step 0 (S^2 <= C'(R^2+RS)), Step 1 (2e_1 <= zeta/2), Step 2 (b_1 = 2-2e_1 is allowed in [I, Prop. 7.1]; the extra term -chi Q adds a constant to N), Step 3 ([I, Prop. 4.8] with T = infinity: index j, absorption with Gamma = 8^{2Lambda+s+1}), Step 4 (exponent 2s-Lambda_1 = -s), Step 5 (summation by parts), Step 6: all recomputed, correct. Quotations of [I, Prop. 4.4, Lemma 4.5(i), Lemma 4.7(c), Prop. 4.8, Prop. 4.11] agree with the source. The constants C, beta depend only on n, s.
**Outside quotations, first part.** [AD, Theorem 1.3(a), Corollary 3.6]: opened; numbers and statement as quoted; the proof for kappa = 4 (r_n >= gamma/lambda) recomputed; no restriction on d. [I, Lemma 4.10] for s = 3, D = 5: the sentence "stated for s > 3, but the proof uses only s > 2" is correct; [PG, Lemma 14.4(a), (b)] apply, and for s = 3 the phase of the limit form is Arg Gamma(5/2+i eta) - Arg Gamma(3/2+i eta) = arctan(2 eta/3) < pi/2, the limit at infinity is 2 sigma = 3 > 0.
**Section 4.** Theorem 4.1: choice of r_j (4.3); (T1)-(T4) with all exponents [2C_0 zeta <= c_0/4]; the scaling of N_N (factor u_j) and of J (factor phi(x_j)^2 u_j r_j^{-2}); (4.7)-(4.10); the limit of the field (three groups of pairs); lambda in L_n with a_1 = 1-2zeta, contradiction with Prop. 3.2 because 2zeta < beta: recomputed, correct. Corollary 4.2: identity (4.1), (W4) <= 8T^{-c_0}N: correct. The remark on the unit of length: correct (zeta does not depend on it).
**Section 5 (STATUS point 1).** Lemma 5.1 (Gaussian identity, both error bounds), Lemma 5.2 [(a) exponents -(1+delta), +(1+delta); (c) partition of unity, brace; (d) exponents +-delta], Lemma 5.3 [1-gamma+(s-1) = 1+2delta; -2delta-gamma = 1-s], Prop. 5.4 (bad scales, runs, number of steps), Prop. 5.6: recomputed, correct. In the recursion the exponents are: P(r): -1/4+1/32+1/16 = -5/32 < -1/8; r g(r): -1/4+1/32 = -7/32 < -1/5; with the factor T^{eps/90}: -1/8+1/90 < -1/9 and -1/5+1/90 < -1/7; J steps stay below r_+/8; T_0 does not depend on q_1, g, r_+-, r. (5.8) and its use in Lemma 8.2, in regime (D) (g = f, C_g = 64) and in regime (F) (r_+ = min(r_*, 2^{-12}T)) are correct. Correct for all 1 < s < d-1.
**Section 6 (STATUS points 2, 3).** Application of Prop. 5.6 with q_1 = F(0)_V, g = C_V varpi r, r_- = T^{eps_2/2} t_varpi (>= T^eps, since t_varpi >= 1): correct. Rough localization (finitely many steps, then the induction M_i <= T^{-Lambda_0/2} 2^{-2s^2 i}): correct. Lemma 6.3 (i)-(iii): correct; (s-1)(eps_*-eps_b) >= eps_b holds because s > 3. (6.6) implies (6.2): 4*2^{16}*2^{-19} = 1/2. Step 1: 3/32-2/32 = 1/32; 2^{-41} <= 2^{-38}/8; c_0 >= 13/16 theta_0^2 w^2. Step 2: exponents (s-1)eps_7-8(s+1)eps_7 <= -eps_7. Step 3: scaling of nu, G bounded, (6.10), the bound of J_f by D_f [q'^2 = (Lambda/4) g'/(z-c_0/2)], (rho_0/(varpi r)) J_f <= int f(1+p/(varpi r rho_0)): correct. The order of the numbers is C_3, then Lambda, then sigma, then T; the constants of Cor. 4.2 depend on C_0(s) and eps_7/3 only, not on Lambda.
**Section 9.2 (data (6.1) in regime (F), STATUS point 5).** eps_a = 6eps_1, eps_b = eps_2 = 2^{10}eps_1: 768 <= 1024, 6 <= 512, 2^{12}eps_1 <= eps_*: all conditions hold; t_varpi = t_2, varpi/S = a/T; the three conditions in (6.1) recomputed. c_1 = beta(5,4)/2 for s = 4 is an absolute constant.
**Section 10, first part.** (10.1), admissible sequences satisfy the hypotheses of Lemma 7.3 (n = k): correct. Exponents m+alpha_3 = s-lambda, m+1-gamma+2alpha_3 = s+1-2lambda with lambda = gamma-alpha_3: correct. Lemma 10.4: (10.6) with the distances 2^{-l-3}rho, (10.7), N <= C{4^i Z_i+(1+S_i)M_i} (this needs the weight 2^{l(s+1)} in S_i), (10.8), Lambda zeta/s >= 3: correct. Cor. 10.5: correct. Lemma 10.6, Steps 1-3: identity for V^2, (10.11) with exponents -1-gamma+alpha_3 and -1-gamma+alpha_2+alpha_3, V <= C omega_n, (10.10), (10.12), the equation with D of order 1+gamma, growth 1+alpha_2 < 2: correct.
**Section 10, second part.** Lemma 10.6, Step 4: (10.13), the identity in (i), (10.14), threshold |x-z|^2 <= eta 2^{-l-6}/C_6, (10.15), coercivity with tau_0^{m-s-1}, (10.16)-(10.17), Lambda zeta/s >= 2; Step 5 (alpha_1 < alpha_2): correct. Section 10.5: M is contained in L_k and in L_m (s-1 < m); Lemma 10.7 = [I, Prop. 7.1] with n = m, kappa_- = -b, kappa_e = -2gamma-eps: all hypotheses checked (gamma+e < 1-eps/2); Lemma 10.8 (entropy; Z(t) <= C t^{-eps/4}; the factor of log(1/t_0) is C(m) eps); Lemma 10.9; Lemma 10.10 (G1)-(G3): correct. A_2 and lambda_0 depend only on s and eta, c_m and C_m only on m: so Lambda_0 may be chosen after them.
**Section 10, third part.** Lemma 10.11: number of bad scales (alpha_1/64 N -> alpha_1/32 i), (A), (B) [masses; energies: the exponent of l is 2gamma-(s+1)+(m+1-gamma) = 0, constant 2^{3s+3}; tail: (1+gamma-alpha_3)/alpha_2 >= 2], (C), Omega_i <= omega_n/2: correct. Theorem 10.12: c_0/(2N_1) = 3c_2, order N_1 -> c_2 -> delta_2 -> N_3, both regimes with one and the same T: correct. Lemma 10.13: exponents, 9*2^{m+2} < 2^{2s+10}, tail, flatness with c_0 = eps/2: correct. Lemma 10.14: Step 1 (sigma -> m; the point mass is excluded because sigma-c_5 > 0), (n1)-(n3), nu-bad pairs (0 < 2+kappa+2c_5 < 4), Step 4 (f and chi; sigma+c_5 <= m+alpha_3/2), order A_0, A_0', delta_3, (delta_4, K_1), (N, eta_0, c_6), r_4: correct. In [I, Prop. 7.1] the choice b_1 = b is allowed (b < 2+2gamma-c_6), and Step 1 of [I, Prop. 4.4] does not need that sigma is not an integer. So Prop. 10.1 holds. [CI] Lemmas 6.1, 6.2, Prop. 6.3 and (6.4) are quoted correctly.
**Prop. 16.2 (STATUS point 8).** Sections 4 and 7 are stated for s >= 3, n = 3 and n = 4 are allowed; (a): lambda = 3/4, (ii) of Theorem 12.1 from (7.5) with A = 1-beta, (iii) from (16.1) [the scaling gives (E(R r_j)/F_j)^3 R^3 and E(R r_j) <= 2 R^{-3/4} F_j], Fatou; (b) = second case of Prop. 7.2 with [I, Theorem 1.2], k = s = 3. Flat scales: h_1 = T^{2eps_1-1}t^2 and r <= T^{1-2eps_1} are sufficient. Correct. [CI, Lemma 3.2 (square functions)] needs only the mean value condition for sigma; it holds also for sigma = m.
**The integrator's list CORRECTIONS_for_merge.md (6:27 AM PT) was read after my own reading of all sections.** C1 (larger exponents of Part I for 3<s<11/3, 4<s<13/3): correct [for u = 3 the formula gives (2s-1)/3, and it decreases in u]. C2 (support in a closed ball): correct, and I had not noted it as an issue; the same remark applies to two more places, see issue 3. O1 is discussed under "Optional improvements".
