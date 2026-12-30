Curated by Paata Ivanisvili

# N028, second part (constructor_A2.md): hostile audit

Target: targets/sparse-information-loss-5/constructor_A2.md, md5 af538a486fa1a83abbbf6b4660fe3648 (checked). Started: Tue Dec 29 07:12:53 PM PST 2026.
Notation of the target. [A] = constructor_A.md of the same folder (audited first part).

## 0. Verdicts

| claim | verdict |
|---|---|
| Theorem 1 (m-linear L log L theorem, n = 1) | VALID |
| Corollary 1 (packing, n = 1, all 1 < p < infinity) | VALID |
| Theorem 2, upper bounds (n = 1, p < 2) | VALID (with Prop. 1, 3(a), 4(a), (b), (2.4), (2.7), 2.2 of [A], which I derived again for p < 2) |
| Theorem 2, sharpness of gamma and beta | VALID (examples 7.1-7.8 of [A], derived again for p < 2; lower bounds up to logarithms, so the infima are exact) |
| Theorem 3 (all n, porous families), Lemma 2 | VALID (a weaker hypothesis is enough, Section 6 below) |

No fatal issue and no step that needs a repair; five cosmetic points (Section 5). The points that decide the validity are written out in Section 3, the answers to the five questions of the task in Section 4.

## 1. Log of the steps


### Log 1 (Tue Dec 29 07:16:13 PM PST 2026): first complete reading

Read: the target, [A], the sheet (Theorem t:diag and its open list), BRIEF.md. First line-by-line pass over Sections 2-5 of the target found no fatal error. Details follow. Points that I still want to test independently: (2.6) symbolically; (2.4), (2.8), (2.9), Theorem 1 and Corollary 1 numerically; the inputs from [A] for p < 2 (Prop. 1, 3(a), 4(a),(b)); the examples 7.1-7.8 of [A] for p < 2; the source.

### Log 2 (Tue Dec 29 07:18:44 PM PST 2026): the source and the definitions (point 1 of the task)

Source: Lerner-Nazarov, arXiv:1508.05639, read in the PDF.
* Definition 13.1: A_{S,m}[f_1,...,f_m] = sum_{Q in S} prod_i (f_i)_Q chi_Q for a Carleson family S of cubes of any dyadic lattice. Same as in the target, [A] and the sheet.
* Section 14 (p. 42) contains only the informal question. It fixes no norm. Section 17 fixes the setting L^{p_1}(v_1) x ... x L^{p_m}(v_m) -> L^p(v), 1/p = sum 1/p_i, v = prod v_i^{p/p_i}, and the characteristic (Thm 17.1) sup_Q <v>_Q prod <v_i^{-p_i'/p_i}>_Q^{p/p_i'} (usually written [v]_{A_P}).
  For v_i = w, p_i = r = mp this gives v = w and <w>_Q <sigma>_Q^{mp/r'} = <w>_Q <sigma>_Q^{r-1}, since mp/r' = r-1. So the target uses the diagonal case of Section 17 and its characteristic is the one of the source. In the source p <= 1 is allowed for m >= 2; the target treats 1 < p < infinity only (stated correctly).
* Sheet, Theorem t:diag: same norms, same N_2, same [w]_{A_{mp}}. "Exact exponent" = the infimum of the exponents gamma with ||A_{S,m}|| <= C[w]^gamma N_2 for all w and all Lambda-Carleson S; the same for the power of N_2. The target proves the upper bounds without logarithms and the lower bounds with logarithms; this gives the exact infimum, and the infimum is attained.
* p < 2 in the audited first part: Theorem 2 of [A] = part (c) of the sheet theorem covers p < 2 completely only for mp >= 2+p'. In the other cases it leaves the gap between 1/(2mp+p-2) and 1/(2mp-2). So the target treats a case that was really open there; for mp >= 2+p' it adds nothing for the exponent of [w]. For the power of the norm [A] (remark after Prop. 4) had 1+1/(m-1+p') only for p' <= m, and 1+1/(2m-1) otherwise; the target closes this for all p < 2.

### Log 3 (Tue Dec 29 07:21:26 PM PST 2026): Section 2 (Theorem 1), independent checks

Hand derivation of every formula of 2.1-2.7 (details in the table in Section 2 of this report): all correct. Programs:
* identity_check.py: (2.1), (2.5), (2.6) hold identically (U, h arbitrary functions, Phi a generic cubic polynomial, so all second order jets are free); the two sides of (2.6) differ exactly by -d_t(sh Q Phi_P) - d_x(sh Q Phi_V), i.e. by the boundary term E_1. (2.10) holds. Exponent identity 1/p - kappa(mp-1)/p = kappa/2 holds.
* thm1_check.py (m = 2, closed formulas for step functions): Q >= 0; p/P^{1/2} <= 0.40; the contour identity (1/m) iint F^{1/m-1}Q = oint F^{1/m}dz is confirmed (error 1e-4); the quotients of (2.4), (2.8), (2.9) by B_eps stay bounded for Cantor densities with 1-4 generations. Second formula for Q that I used: rho^{-m+1} is harmonic in R^{m+1}, so Q = sum_{i != j} iint d_{y_i}d_{y_j} rho^{-m+1} prod f; for m = 2 this is 2 iint f'(y_1)f'(y_2)/rho >= 0, a positive definite form. It agrees with (2.2).
* thm1_adversary.py: maximization of int_I f log(e+f/<f>) / (int_{I*}|R(f,f)|^{1/2} + 0.05 int f) over all step functions with N = 16, 32, 64, 128 cells: maxima 0.633, 0.648, 0.668, 0.682, always attained by one single cell (a point mass, for which both sides grow like log N). No sign of a counterexample.

### Log 4 (Tue Dec 29 07:24:43 PM PST 2026): inputs from [A] for p < 2 and the examples

I derived again, for the full range 1 < p < infinity and with special attention to p < 2: Lemma 1(i)-(iii), Lemma 3 (both cases p >= r', p < r'), (3.1)-(3.6), (C1), Prop. 3(a), Lemma 5, (3.8), Prop. 4(a), (b), (2.7), Prop. 1. No step uses p >= 2. All correct.
Third example (7.8 of [A], p <= 2): derived again completely (characteristic, sparse form, cases (a)-(d) for the operators). Correct; exponents: [w] ~ J^{(2mp+p-2)/2} L^{r-1}, ||T|| <= C(JL)^m, ||A|| >= c J^{m+1/2} L^{m-1/p}. First example (7.1)-(7.7) for p < 2 (s = p', chi = J^{1/p'}): the main term uses (sum q^2)^{p/2} <= sum q^p and J^{1/p} chi^m = J chi^{m-1}; correct.
Program example_p_less_2.py: discrete model of 7.8, m = 2, n = 1, p = 1.15, 1.5, 1.9, J = 2,...,8, norms by a monotone power iteration: ||T||/J^{1/p-1/2} stays constant (5.43-5.53, 5.35-5.61, 5.65-6.14), the sparse form is J^{1/p}, the quotient divided by J^{1/2} is constant (0.18, 0.18, 0.16-0.18). This agrees with the claimed loss J^{1/2} ~ [w]^{1/(2mp+p-2)} for p near 1, in the middle and near 2.

### Log 5 (Tue Dec 29 07:28:17 PM PST 2026): Theorem 1 for larger m; first literature search

* thm1_general_m.py (heat formula, any m). Contour identity confirmed for m = 3, 4, 6 (relative error 3e-4), Q >= 0, sup p/P^{1/m} <= 0.91. Adversarial maximization for m = 2, 3, 5, 8 with N = 16, 32, 64 cells: the maximum is always reached by one cell (point mass), where both sides are ~ log N. So no counterexample for larger m either.
* Web search (four queries: L log L for m-linear Riesz transforms of one nonnegative function; lower bounds for multilinear Riesz transforms by sparse operators; converse sparse bounds): no source for Theorem 1, Corollary 1 or the exponents gamma, beta. Found: Stein's note (Studia Math. 32, 1969, Theorem 2) is a periodic statement for n >= 1; the local form for m = 1 (f >= 0 and all Riesz transforms integrable in a ball imply f in L log L in smaller balls) is attributed to Stein in Jodeit-Kenig-Shaw, Indiana Univ. Math. J. 32 (1983), 859-877 (Introduction); they also show that for f >= 0 on the whole space the conclusion holds on the same ball (Section 2, Theorems (1), (3)). This paper should be cited next to Theorem 1 (cosmetic).

### Log 6 (Tue Dec 29 07:29:42 PM PST 2026): is porosity necessary in Theorem 3? (numerical search, evidence only)

dim2_nonporous_search.py: n = 2, m = 2, 4, 8, step functions f >= 0 on an N x N grid (N = 8, 16, 32), maximization of int_I f log(e+f/<f>) / (int_{I*}|grad U_f|^{1/m} + 0.05 int f). All runs (random, checkerboard and stripe starting points, i.e. also densities spread densely) end at a single cell; the maximal quotients are those of a point mass (1.12-1.23, 1.32-1.48, 1.07-1.33). So I found no counterexample without porosity. The target does not claim that porosity is necessary, and I do not know a counterexample.

---

## 2. Table: step - what I checked - result

| step | what I checked | result |
|---|---|---|
| Setting | R^{(i)}, N_2, [w]_{A_{mp}}, A_{S,m}, Carleson; comparison with source and sheet | same objects (Log 2) |
| (2.1) | P = -U_t > 0, V = -U_x, signs | correct (also symbolically) |
| Lemma 1(a) | subordination formula (exponent (m+1)/2, needs m >= 2), g_tt = g_s, boundary terms for s -> 0 (t > 0) and s -> infinity | correct; second proof: Q = sum_{i != j} iint d_i d_j rho^{-m+1} prod f |
| Lemma 1(b) | derivatives of t rho^{-m-1}, (x-y_i) rho^{-m-1} | correct |
| Lemma 1(c) | the powers of t and 2^k; convergence needs 1/m < 1 | correct |
| Lemma 1(d) | rho >= c max_i >= c prod_i^{1/m}; values at t = 2 | correct |
| 2.2 | int_{-2}^2 dx/(t+abs(x-y)) <= C(1+log(e/t)); choice of a_-, a_+ depends on f but not on eps | correct |
| 2.3, (2.4) | dbar F = -iQ/2; dbar F^{1/m} = -(i/2m)F^{1/m-1}Q; Stokes; real part >= sin(pi/2m)abs(F)^{1/m-1} | correct |
| (2.5), (2.6) | all terms, cancellation of Phi_{PV} and Q^2, sign and size of E_1 | correct (symbolic check) |
| (2.7) | Green with s = t - eps; lower side gives + int H(x,eps) | correct |
| 2.5, (2.8) | sign of Q Phi_P >= 0 (dropped), s abs(P_t) Q abs(F)^{1/m-2} <= C abs(F)^{1/m-1}Q, E_1, E_2 | correct |
| 2.6, (2.9) | H >= -Cp from Lemma 1(c); log abs(F) harmonic in (P,V); absorption leaves the factor m-1 >= 1; the absorbed integral is finite on the closed domain; boundary terms p log^+(abs(F)^{1/m}/p) <= abs(F)^{1/m} | correct |
| 2.7 | sides x = a_pm: p <= 1/(pi t); limit eps -> 0 (P is the Poisson extension of f x ... x f in R^{m+1}_+ at (x,...,x); V: uniform Coifman-Meyer/Grafakos-Torres bounds L^m x ... x L^m -> L^1, target exponent 1 > 1/m) | correct |
| (3.1) | Hoelder with 1 = w^{1/r}sigma^{1/r'}, r/m = p, power N^{1/m} | correct |
| Cor. 1, Step 1 | E_R disjoint; dyadic L log L on S; change of <sigma>_S to <sigma>_{S*} costs sigma(S*)/(2e); truncation {sigma <= K} | correct; no doubling of sigma used |
| Cor. 1, Step 2 | x in S_l, y_i in L_k, l < k: 2^{-l-1} <= x-y_i <= 2^{1-l}, one sign; sum over k > 2+N^{1/m} converges since r' > 1 | correct |
| Cor. 1, Step 3 | dyadic R in [0,1/2): R = L_k (k >= 1) or R in S_k (k >= 2); S_k* in Q; overlap <= 3 | correct |
| N >= c | [A, (2.7)] with two components; the norms of R^{(1)}, R^{(2)} agree by symmetry | correct |
| Th. 2, upper bounds | [A] 2.2, Prop. 1, 3(a), 4(a), (b) hold for all 1 < p < infinity; case M <= [w]^kappa / M > [w]^kappa; 1-kappa(mp-1) = p kappa/2 | correct |
| Th. 2, sharpness | [A] 7.1-7.8 for p < 2, n = 1, derived again; families are 2-Carleson in one dyadic lattice | correct (Log 4) |
| comparison of the maxima | 1/(mp+p') >= 1/(2mp+p-2) iff mp+p-2 >= p'; 1/(m-1+p') >= 1/(2m) iff p' <= m+1 | correct |
| Def. porous | inherited by subfamilies; the examples are porous (the smaller cubes of Q_I lie in two balls of radius C(n) lambda l_k) | correct |
| Lemma 2 | Delta U >= c M(x) on the gap (boundary terms in s vanish because f = 0 near x), abs(D^2U) <= CM, M(x) ~ M(x_0), divergence theorem | correct |
| Th. 3 | k_0 = ceil(J/4) >= 2; sigma(O_{k_0}) >= sigma(Q)/4 uses that J is the supremum; f = 0 on S_R for R in G_k, k < k_0; S_R disjoint; sum over k_0-1 >= J/8 generations | correct; "1/2-thin" is not needed |

**Order of the constants.** Theorem 1: m -> all C, c; then f (normalized) -> a_-, a_+; then eps -> 0. Corollary 1: C(m) of Theorem 1, then C(m,p); then S, Q; then K -> infinity. Theorem 2: eta(n,m,p) from [A, Lemma 3] -> at most Lambda/eta+1 thin subfamilies -> C(m,p,Lambda). Theorem 3: theta -> A = 2 sqrt(n)/theta -> c(n,m,A) of Lemma 2 -> C. No circular choice.

**Degenerate cases.** f = 0 in Theorem 1 (then <f> = 0; the statement is trivial if 0 log(e+0/0) is read as 0). N < infinity because w in A_r; N >= c > 0. Infinite families: monotone convergence, all constants do not depend on the finite subfamily. Q with no cube of S inside: trivial.

### Log 7 (Tue Dec 29 07:31:27 PM PST 2026): second test for the case without porosity (evidence only)

onestep_torus.py: the periodic one-step functional of Section 6 of the target, G(f,V_0) = mean Re(f^m+i|V_0+v|)^{1/m} - Re(1+i|V_0|)^{1/m}, minimized over ALL step functions f >= 0 on a 10 x 10 grid of the 2-torus (the target tested only few Fourier modes), m = 2, 4, 8, |V_0| = 0, 0.3, 0.6, 1, 1.7, 3, 8. G was positive in all runs. min G/entropy: 0.37-0.47 for |V_0| <= 3 (exceptions: 0.29 for m = 4, |V_0| = 3; and for m = 2, V_0 = 0 the run on the 10 x 10 grid stopped near f = 1 with 0.23, a quadrature error, see the end of this paragraph; with an 8 x 8 grid and finer quadrature the minimum is 0.37-0.39, at one cell); for |V_0| = 8 it is 0.14 (m = 2), 0.09 (m = 4), which is the expected decay |V_0|^{1/m-1} that also occurs for n = 1. For V_0 = 0, m = 2 and small steps f = 1+eps phi the expansion Re(f^2+i|v|)^{1/2} = f+|v|^2/8+..., v = 2 eps R phi, gives G/entropy -> 1; the program (coarse quadrature of the logarithmic singularities of v) gives 0.86, 0.95, 0.98 with 2, 4, 8 nodes per cell, so it underestimates the quotient and the test is on the safe side there. So no "trap" was found for n = 2.

---

## 3. The points that decide the validity (own derivations)

**D1. Theorem 1.** F = P+iV with P > 0 is not analytic, but dbar F = -iQ/2 with Q >= 0. For q = 1/m the function F^q is defined, dbar F^q = -(i q/2)F^{q-1}Q, and Stokes gives
 q iint_Omega F^{q-1}Q = oint F^q dz.
Since |arg F^{q-1}| < (1-q)pi/2, the real part of the left side is >= q sin(q pi/2) iint |F|^{q-1}Q. So iint|F|^{q-1}Q <= C B. This is the only place where the sign of Q and n = 1 enter.
Let D = iint s|grad p|^2/p. With H = p log(|F|/p^m) >= -Cp:
 m D = iint s(2 grad p . grad log|F| + p Laplace log|F|) - iint s Laplace H.
(i) |2 grad p . grad log|F|| <= |grad p|^2/p + p|grad F|^2/|F|^2, and p <= C|F|^q, so the second part is C|F|^{q-2}|grad F|^2, whose integral with s is <= CB by (2.8). (ii) log|F| is harmonic as a function of (P,V); so in iint sp Laplace log|F| only terms Q x (first derivatives) remain, each <= CQp/|F| <= C|F|^{q-1}Q. (iii) - int H(x,eps)dx <= C int p. Hence (m-1)D <= CB. The step needs m > 1 only for the convenient absorption (for m = 1 split differently). Then int p log p(x,eps)dx = D + boundary terms.
I looked for a hidden loss at the lateral sides: f does not vanish at x = a_pm, so p can be as large as 1/t there; the choice of a_pm by (2.3) controls int p log(e/t)dt and int|F|^q dt, and every boundary term is one of these two. The top side is harmless. No boundary term is taken on t = eps except int H and int |F|^q, because s = 0 there. This is complete.

**D2. From Theorem 1 to the exact exponents (n = 1, p < 2).** Let r = mp, M = m_sigma(S), N = N_2(w).
*Packing.* For f = sigma 1_E (truncated), ||f||_{L^r(w)}^r <= sigma(E), and 1 = w^{1/r}sigma^{1/r'} gives int_I|R(f,...,f)|^{1/m} <= (int|R(f,...,f)|^p w)^{1/r} sigma(I)^{1/r'} <= N^{1/m}sigma(E)^{1/r}sigma(I)^{1/r'}. With Theorem 1 on the interiors S_k and the direct estimate for the intervals L_k that touch an end point: M <= CN^{1/m}. Here only N = ||R^{(1)}|| enters, and no doubling property of sigma.
*The two testing constants.* tau_1 <= C min(NM^{1/2}, ([w]M)^{1/p}) and tau_2 <= C[w]^a N^{1-a}, a = 1/(m(p-1)+1), are valid for all 1 < p < infinity (Log 4), and [w] <= CN^p.
 - tau_2/N <= C([w]/N)^a <= C[w]^{a/p'} = C[w]^{1/(mp+p')}, and tau_2 <= CN^{1+(p-1)a} = CN^{1+1/(m-1+p')}.
 - tau_1/N <= C min(M^{1/2}, [w]^{1/p}M^{1/p}/N) with N >= cM^m: the two bounds M^{1/2} and [w]^{1/p}M^{1/p-m} cross at M = [w]^{2/(2mp+p-2)}, so tau_1/N <= C[w]^{1/(2mp+p-2)}; and tau_1 <= CNM^{1/2} <= CN^{1+1/(2m)}.
*The examples saturate every inequality (powers of J; L = log J ignored).*

| | [w] | N | M or a_R | sparse norm | check |
|---|---|---|---|---|---|
| 7.1-7.7, chi = J^{1/p'} | chi^{mp+p'} | chi^{m-1+p'} | - | chi^{m+p'} | [w] = N^p, since p(m-1+p') = mp+p'; [w]^a N^{1-a} = chi^{m+p'} |
| 7.8 | J^{(2mp+p-2)/2} | J^m | M = J = N^{1/m} | J^{m+1/2} | NM^{1/2} = J^{m+1/2}; ([w]M)^{1/p} = J^{(2mp+p)/(2p)} = J^{m+1/2} |

So the first loss is chi = [w]^{1/(mp+p')} = N^{1/(m-1+p')}, the second one J^{1/2} = [w]^{1/(2mp+p-2)} = N^{1/(2m)}. The second example also shows that the power 1/m in Corollary 1 cannot be lowered (p <= 2).
*Every size.* J is an arbitrary integer; [w_J] and [w_{J+1}] are comparable. In 7.8 cJ^m <= N_2(w_J) <= C(J log J)^m (lower bound: m_sigma(S) >= cJ, since sum_I sigma(D_I) >= cJ sigma(D_0), D_0 the largest ball, and Corollary 1 gives N >= c m_sigma(S)^m). In 7.1-7.7 N_2(w_J) >= c[w_J]^{1/p} >= c chi^{m-1+p'} by [w] <= CN^p. So for every large size of [w], and for every large size of N up to a power of a logarithm, there is an example with the stated loss up to logarithms. The parameters m, p enter only through constants (C_2, L = C_2 log J).

**D3. Theorem 3.** Let J = m_sigma(S) >= 8. Porosity is used once: S_R (side >= theta l(R)) is free of the later generations, so f = sigma 1_{O_{k_0}} vanishes on S_R for every R of the generations k < k_0. On such a gap Delta U_f = c int(m(m-1)u^{m-2}|grad u|^2 + u^m/(2s))s^{-1/2}ds >= c M(x) > 0, so grad U_f, a multiple of T(f), cannot be small on the whole gap, whatever the contributions of far masses are. This gives int_{S_R}|T(f)|^{1/m} >= c int_R f, and the k_0-1 >= J/8 generations add up because the S_R are disjoint. The factor sigma(O_{k_0}) >= sigma(Q)/4 is needed to come back from sigma(O)^{1/r'} to sigma(Q)^{1/r'}; it is correct since J is the supremum over all Q.

---

## 4. Answers to the five points of the task

1. *Definitions.* The norms, N_2, the characteristic and A_{S,m} are those of the sheet; they are the diagonal case v_i = w, p_i = mp of Section 17 of the source. "Exact" means: the infimum of the admissible exponents; it is attained in the upper bounds. The case p < 2 was not completely excluded from the first part: for mp >= 2+p' the exponent of [w] was already known there, and for p' <= m the power of the norm (note that mp >= 2+p' implies p' < m, because (2+p')/p > p' for p < 2). New for n = 1: all p < 2 with mp < 2+p' (for m = 2: all p < 2) for the exponent, and p' > m for the power of the norm.
2. *Reduction and admissibility.* The reduction (duality, two testing conditions, packing constant m_sigma) is valid for all 1 < p < infinity. The extremal families {Q_I} are 2-Carleson subfamilies of one of 3^n dyadic lattices (so 1/2-sparse): the cubes Q_I, Q_I' of two sets I, I' that are not nested are disjoint, and the smaller ones cover at most sum 2^i 6^n lambda^{in} <= 1 times |Q_I|.
3. *Sharpness.* Yes, for every large size of [w] and of N (up to powers of log), see D2. No parameter leaves the range of validity: for m -> infinity or p -> 1 only the constants change. The logarithms are present only in the lower bounds; whether the pure powers are attained is not claimed.
4. *Porous families.* The definition is used in exactly one step (existence of S_R, D3). It passes to subfamilies, which is needed for the splitting into thin families. The target gives no counterexample without porosity and does not claim that the hypothesis is necessary; for n = 1 it is not (Corollary 1). Without porosity the gap lemma has nothing to act on if every subcube of side theta l(R) contains smaller cubes of the family; the mass of a large child is then not seen from gaps of comparable size. My searches (Logs 6, 7) found no counterexample for n = 2. So for n >= 2 the non-porous case is open in both directions.
5. *End points.* p -> 2: gamma -> max(1/(2m+2), 1/(4m)) = 1/(2m+2), beta -> 1+1/(m+1); these are the values of the first part at p = 2. p -> 1: gamma -> 1/(2m-1), beta -> 1+1/(2m). The change of the dominant example is at (m+1)p = 2+p' for the exponent of [w] (m = 2: p = 1+3^{-1/2} = 1.577...) and at p = 1+1/m for the power of the norm. For m = 1 the same formula gives 1/(3p-2), the known exponent of the Hilbert transform for p <= 2. For p >= 2 Corollary 1 gives nothing better than the first part, since 2mp+p-2 >= mp+2 for mp+p >= 4. No contradiction with any known case.

## 5. Issues

No fatal issue. No step has to be repaired. Cosmetic points, with complete text:

* C1 (Theorem 1). Add: "If f = 0 a.e., both sides are 0." (The quotient f/<f>_{I*} is then not defined.)
* C2 (literature for m = 1). Stein's Theorem 2 (1969) is a periodic statement. Add: "The local form for m = 1, with a larger ball on the right side, is due to Stein; see M. Jodeit, C. E. Kenig, R. K. Shaw, Indiana Univ. Math. J. 32 (1983), 859-877, where it is also shown that for f >= 0 on the whole space the conclusion holds on the same ball."
* C3 (Theorem 3). "1/2-thin" is not used: a theta-porous family satisfies the claim as it stands. Suggested: "let S be finite and theta-porous". (Thinness is needed only in [A, Prop. 4].)
* C4 (Section 10, text for the sheet). Write "on the line" after "The new tool is an m-linear version of the theorem of Zygmund and Stein", and state the range 1 < p < infinity for the target exponent (p <= 1 is not treated).
* C5 (Section 1). "[A] answers this for p < 2 if mp >= 2+p'" refers to the exponent of [w]; for the power of the norm the first part has the exact value for p' <= m.

### Log 8 (Tue Dec 29 07:35:29 PM PST 2026): quoted theorems

Grafakos-Torres (Adv. Math. 165, author's preprint read): Theorem 3(iii) gives L^{p_1} x ... x L^{p_m} -> L^p for all p_j > 1, 1/m <= p < infinity; so p_j = m, p = 1 (used in 2.7) is covered, with a constant that depends only on the kernel constants and one known bound. Correct quotation. Cao, arXiv:2610.35364, Theorem 1.4 and Lemma 5.16 read again: qualitative equivalence, no exponents. Stein 1969, Theorem 2: periodic, all n. Stein-Weiss exponent (n-1)/n for gradients in R^{n+1}: correct.

### Log 9 (Tue Dec 29 07:37:30 PM PST 2026): the first example of [A] for p < 2, line by line

7.1: masses of w_0 (levels k <= J-2: C 2^{-k}/J; level J-1: C 2^{-J}; core 2^{-J} per ball), symmetry (7.2), sigma(B_I)^{1/r'} by (r-1)r' = r. 7.2: (N1)-(N3) for the four kinds of neighbours (I and (I,+-,3); (I,s,a) and (I,s,a+1); (I,s,L) and Is), the case nu = nu(x) and nu' = nu(x) in the separation lemma. 7.3: Schur test (rows 2^{-in/2+2i/L}, columns bounded), (7.8): (JL)^{1/p}(JL)^{1-1/p} = JL. 7.4(a)-(e), with chi <= J in (b), (d); (6.8): exponent (r-1)(n-(n+1/2)) = -(r-1)/2 < 0. 7.5: remainder J^{1-1/p}(JL)^{1/p}chi^{m-1}; main term by Burkholder in L^p(w) and (sum q^2)^{p/2} <= sum q^p, so (JL)^{1/p}chi^m = L^{1/p}J chi^{m-1}, chi = J^{1/p'}. 7.6: ratio of consecutive levels in (7.10) is (2 lambda^n)^{r'}; K_Q <= CJL chi^r. 7.7: norm of f <= 1, averages >= cL^{1/r}chi. All correct for p < 2 and n = 1 (D_I are intervals). Lemma 5 of [A] (cubes that split) also checked again: 5/32 <= 1/4, factor 4^n(1-eps_1) >= 3.

---

## 6. Remark of the auditor to Theorem 3 (optional; one proof, not needed for the validity)

The hypothesis can be weakened, and this shows what porosity really does. Call a family S in D *locally theta-porous* if for every R in S and every maximal R' in S with R' strictly inside R there is S_0 in D, S_0 in R, disjoint from all R'' in S, R'' strictly inside R, with l(R')+dist(S_0,R') <= l(S_0)/theta. **Theorem 3 holds for locally theta-porous families** (C depends on n, m, p, theta).
*Proof.* Take Q, J, k_0, O_k, f as in the target. Let R in G_k, k < k_0. The maximal R' (these are the cubes of G_{k+1} in R) cover O_{k_0} n R. Let S_1, S_2, ... be the maximal ones among the cubes S_0(R'); they are disjoint and lie in E_R = R minus the smaller cubes, so f = 0 on S_i. If S_0(R') is contained in S_i, then l(R')+dist(S_i,R') <= l(S_i)/theta, so R' lies in B(x_i, A l(S_i)/2), x_i the centre of S_i, A = A(n,theta). Lemma 2 gives int_{S_i}|T(f)|^{1/m} >= c int f over the union of these R'. Add over i: int_{E_R}|T(f)|^{1/m} >= c int_R f. The sets E_R are disjoint; the rest of the proof is unchanged.
*Subfamilies.* Let S' be a subfamily, R in S', R' maximal in S' strictly inside R. Let R_1 be the smallest cube of S that strictly contains R'; R_1 is in R, and R' is maximal in S inside R_1. The cube S_0 for the pair (R_1,R') works for (R,R'): if R'' in S', R'' strictly inside R, meets S_0, then R'' is strictly inside R_1 (impossible, S_0 is disjoint from it) or contains R_1, which contradicts the maximality of R' in S'. So the splitting into thin families is allowed, and the two bounds of Theorem 2 follow for these families too. QED
*Examples.* theta-porous implies locally c(n)theta-porous. If the maximal smaller cubes of R form a fine checkerboard of step 2^{-j}l(R), the family is not theta-porous for theta > 2^{1-j}, but it is locally c(n)-porous for every j. So the sentence "only families whose small cubes are spread densely in the large ones are not covered" can be sharpened: not covered are only families with cubes R' that have no gap of comparable size near them, for instance if R is filled in many stages by cubes of many different sizes. There one needs a lower bound for one step with an arbitrary background field V_0 (Section 6 of the target); the gap lemma cannot give it.

---

## 7. The question of the sheet

The source asks informally how much information is lost when m-linear Calderon-Zygmund operators are replaced by the sparse operators A_{S,m}. The target answers one precise version: all m functions carry the same weight, the comparison is with all components of the m-linear Riesz transforms, 1 < p < 2. On the line the answer is now complete for 1 < p < infinity (together with the first part): the largest loss is [w]^{1/(mp+2)} for p >= 2 and [w]^{max(1/(mp+p'),1/(2mp+p-2))} for p < 2, and the sparse norm can be as large as N^{1+1/(m+1)}, resp. N^{1+max(1/(m-1+p'),1/(2m))}, not larger (upper bounds without logarithms, examples up to logarithms). Item "the exponent in Theorem t:diag(c) if mp < 2+p'" of the open list of the sheet is closed for n = 1 and, for n >= 2, for porous families. Still open: n >= 2, p < 2, mp < 2+p' for general families; different weights for the functions (the main open case of the sheet, not touched here); target exponents p <= 1; the logarithms; the loss against the single component R_1^{(1)}. So the label "partial" of the sheet does not change.

## 8. Novelty and credit

Short search (29 December 2026, six web queries; I read only the statements and introductions of the papers of Cao, Kakaroumpas-Nieraeth, Nieraeth, Grafakos-Torres, Grafakos-Soria, Jodeit-Kenig-Shaw, Stein): I found no source for Theorem 1, for the packing bound of Corollary 1, or for the exponents gamma and beta. Known ingredients: subordination and the heat formula, Stein-Weiss systems and the L log L theorem of Zygmund and Stein (m = 1), multilinear Calderon-Zygmund theory (Grafakos-Torres), the reduction and the examples of the first part. The idea that carries Theorem 1 (the defect of the Cauchy-Riemann equations of -grad U has a sign, so F^{1/m} gives an area integral with a sign although 1/m < 1) is new as far as I can tell. A theorem of this kind may exist in the literature on compensated compactness (Mueller's L log L theorem for nonnegative Jacobians is of a similar type, by another method); I did not find a statement that contains Theorem 1.

## 9. What was not checked

Parts of [A] that the target does not use (family (M1), p >= 2, general kernels with common zeros). Section 7 of the target (heuristic, not claimed). The numerical statements of Section 6 were only compared with my own runs (consistent). I did not open the blind reconstruction, the audit of the first part or the notes of constructor B.

Finished: Tue Dec 29 07:38:53 PM PST 2026. Programs: n028_A2_audit_code/ (identity_check.py, thm1_check.py, thm1_adversary.py, thm1_general_m.py, example_p_less_2.py, dim2_nonporous_search.py, onestep_torus.py).
