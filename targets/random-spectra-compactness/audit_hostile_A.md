Curated by Paata Ivanisvili

# N233, route A: hostile audit of `targets/random-spectra-compactness/constructor_A.md`

Auditor A. Started Tuesday 29 December 2026, 17:15 PT. Text audited: md5 1fc4070de930daa402249d265071c1e5 (the file named in MAIN_READY.txt).
Not read: constructor_B.md, blind_statements_B.md, any other audit or blind file on this target.

**Status: complete; verdict VALID for Theorems 1, 2, 3 (details below).**

## 0. Verdicts

| claim | verdict |
|---|---|
| **Theorem 1** (answer YES for every p < 1; all P, all E, F independent of n, probability -> 1; also for every n at each fixed confidence level) | **VALID** |
| **Theorem 2** (compactness: fewer than M eigenvalues >= delta for all phi in C_eps) | **VALID** |
| **Theorem 3** (dimension bound, all Z with mu(Z) >= m simultaneously) | **VALID** |
| Lemma 1 / Appendix A (Lambda(q), q = min{3,1+1/p}, probability >= 1-2/n) | VALID (known) |
| Lemmas 2, 3, 4 (rows, components, prediction) | VALID |
| Lemmas 5, 6, 7, 8, 9 | VALID |
| Lemmas 10, 11, 12, 13 and 6.7 | VALID |
| Lemmas 14, 15, 16, Proposition 17, Section 8 | VALID |
| remark "(Struct) is true" (Section 9) | not audited, not used |

No fatal error and no gap found; no mathematical fix is needed. Eight cosmetic or optional points in Section 2 (the only one that should be done before publication: credit to Mikheev, I1). Quoted and not proved in the text: only Nazarov's form of Turan's lemma.

*Not checked:* the original papers of Nazarov (1993), Bourgain, Talagrand (I used the statements as quoted in this project; Bourgain's and Talagrand's theorems are not needed, because Appendix A is complete), the remark on (Struct), the compilation of the LaTeX text in Section 12 (its mathematical content agrees with the proof).

## 1. Table: step - what I checked - result

(first pass; second pass with own derivations and computer tests in Sections 3, 4)

| step | what I checked | result |
|---|---|---|
| (3.0) | uniform N-subset, N = floor(n^p): prod (N-i)/(n-i) <= (N/n)^k <= n^{-(1-p)k}; cases Y empty, #Y > N, Y not in [n] | correct |
| q = min{3,1+1/p} | 2 < q < 2/p, q <= 3, q* = q/(q-2) >= 3 for every p in (0,1) | correct |
| vector form of Lambda(q) | triangle inequality in L^{q/2} (q/2 >= 1) | correct |
| Lemma 2 | E X >= delta_1 m_0 N; collision probability <= (N^2/2) eps_0^2/delta_1 = delta_1/2; #K >= delta_1 N/4 >= (m_0+2)(m_0^2+1); greedy choice; exponent m_0+(m_0+2)-2(m_0+2) = -2. Uncountably many (p_r), but one finite union of events | correct |
| Lemma 3 | covering of the big components by J < K_1 disjoint v-sets gives <= J v^2 N_1^{v-1} elements; exponent N_1+K_1-(1+theta_1)K_1 <= -1 | correct |
| Lemma 4 | number of (S,lambda,pi,nu) with #S = s: n^s n^s n n = n^{2s+2}; e#Q/w <= (e/3)n^theta because w >= 3n^{-theta}z^2 4^nu >= 3n^{-theta}#Q; probability n^{theta w-2theta(s+w)} <= n^{-theta w} <= n^{-theta C_p s} = n^{-5s}; sum n^{2-3s} <= 2/n; passage from 2^{-nu} to t: factor 4, 3*4 = 12; range of t: 2^{-nu} in [n^{-3}/2,B] | correct |
| Lemma 5 | g = M^{-1/2}(u_1..u_M), sum_a |<g_a,u>|^2 = |u|^2/M; discretization error <= 1/(4M^2)+n^{-3} <= 1/M^2; levels 0 <= l < 4log_2 n; (4.1), (4.2), 3/M <= delta/2 | correct |
| (4.3), (4.4) | diagonal term of (4.2) gives |f_b|^2 <= 4/M; sum_l w_l = 2 sum p_l <= 4 | correct |
| Lemma 6 | F_I additive, ||F_I||_q^2 <= C^2 |I|; dyadic decomposition of [0,t); C_* = 2C^2(sum 2^{-nu(1/2-1/q)})^2 depends on q, C only (not on M) | correct |
| Section 5, maximizer | weak-* compactness of C_eps, lower semicontinuity of int phi^2 omega (omega in L^1), strict concavity (omega >= 1): exactly one maximizer, a function of (g,omega,eps) only | correct |
| Lemma 7 | exact second order expansion, (5.1), (5.2) recomputed | correct |
| 6.1, omega_l, (6.1) | omega_l increasing, determined by the levels < l; telescoping sum finite, X_j = 0 if A_j is empty | correct |
| Lemma 8 | (5.2) with (g,omega) = (|f_{<l_1}|^2,omega_{l_1}), (g',omega') = (|f_S|^2,omega_l); 4uv|D| <= D^2u^2/2+8v^2, 2v^2|D| <= 4v^2, total 24 int v^2; int v^2 <= (i_0+1)p^#; (b) 2+48(i_0+1) <= 50(i_0+1), (a) 2+96 = 98 <= 100. No Lambda(q), so the bound holds for every code | correct |
| 6.2, (6.2) | S_{l,k+1} = S_{l,k} u D_{l,k}; (5.1) with omega = omega' = omega_l inside a level, monotonicity of Psi in omega at the change of level; start Psi(0,1) = 0; holds for every value of the labels, then expectation | correct |
| Lemma 9 | decomposition h = h_1+...+h_6 recomputed; E_k zeta_b^2 = (1/r)(1-1/r); E|sum_{b!=b'} zeta zeta' rho e|^2 <= (2/r^2) sum |rho|^2; powers of r: h_1: 12p_l/(rK); h_3+h_5: 192p_l/(KM); h_4: 6p_l/K^2+12p_l/(KM); h_2: p_l^{q/2}K^{-q/4}r^{-q/4}, sum over r K^{1-q/2}; h_6: p_l^{q/2}r^{1-q}/K | correct |
| (6.3) | E_k|f_D|^2 = p(R)(1/r-1/r^2)+|f_R|^2/r^2; phi_{l,k} is a function of D_{l,1..k-1}; |phi^(0)| <= eps; sum_k 2/r_k <= Lambda_K; Far_j does not depend on the labels | correct |
| 6.5 codes, first kind | X_j is a function of (f_a)_{a in A_{<=j}} and j (and of eps, M) only: levels, f_{<i} (i <= j+1), omega_j, omega_{j+1}, phi_j, phi_{j+1}; norm <= 200^{1/2} < 15 for every code | correct |
| Lemma 10 | t_j in [n^{-3},1]; #W_j; sum_j w_j^{1/2}x_j <= (4*200)^{1/2}; the small coefficients: <= 3log_2 n+1 dyadic classes, each class by (3.2) | correct |
| Lemma 11 | own computation below (Section 3) | correct |
| 6.6 codes, second kind | Y'' is a function of (S_c, f on S_c, two flags, l): A_{<l_1} = elements of S_c of level < l_1, S', S'' from the flags, N_j n S' = elements of S' of level < j; N, R, k and the labels are not needed; norm <= 2^{1/2}(1/kappa+1) <= 3/kappa for every code | correct |
| Lemma 12 | (i), (ii), (iii) recomputed; Markov three times 1/4; Lemma 2 applied to p_r = |phi'^(r)|^2, phi' in C_eps | correct |
| Lemma 13 | #S_c <= 2^l(2^{-i_0}w_{l_1-1}+16 kappa p_l^#); W in R, R disjoint from S; three sums; sum_{l: A_l nonempty} 2^{-l} <= 16/M | correct |
| 6.7 | C_1,...,C_8, C_* depend on p, q, C only (not on M, eps, K, i_0, kappa, delta_1); order K, i_0, kappa, delta_1, eps, M, n consistent; total < 4 delta_0 + o(1) < 5 delta_0 | correct |
| Section 7, Turan | E' = {x in E : |P|^2 <= (2/mu(E)) int_E |P|^2} has measure >= mu(E)/2; T_N(x) = (x/2)(x/(2c_0))^{2N-2} is increasing; (7.1): mu{psi >= m/2} >= m/2 | correct |
| Section 7, splitting of 1_Z | #Q_0 <= 1+eps^{-2}; Bohr set B = -B, mu(B) >= b_0 by pigeonhole (arc length <= eps/2); H^ = (1_B^/mu(B))^2 in [0,1], sum H^ = 1/mu(B), H^ >= (1-eps/2)^2 >= 1-eps on Q_0; so |phi_3^| <= eps everywhere and +-phi_3 in C_eps; int |phi_2|^{q*} <= b_0^{2-q*} eta_2/b_0; Hoelder exponents 1/q*+2/q = 1 | correct |
| Section 7, subspace | fewer than M eigenvalues >= c_1/8 of the matrix of -phi_3; clusters have <= v_0 elements; phi_1^(a-a') = 0 between different clusters (a-a' is not 0 and not in Q); 7/8-1/8-1/8 = 5/8; eps, M, b_0, eta_2, N_1, C_flat depend on p, C, m only, Z is arbitrary | correct |
| 8.1 | P(A_n not in G_n) <= 2/n + sum_{i<=j} pi_i(n) <= 2/n+1/j for n(j) <= n < n(j+1); second form for all n by finite dimension for n < n_1 | correct |
| 8.2 | bounded n_i: finitely many sets A', compactness in L^2_{A'}, |P| > 0 a.e. | correct |
| 8.3, Lemma 14 | diagonal choice along J_k; i >= k in I_k gives empty intersection; mu(Z) = alpha | correct |
| 8.3(b), (8.1) | f = 0 on Z depends on classes only; unions; increasing limits by (8.1); needs one constant C for all A_i, which the definition of G_n gives | correct |
| Lemma 15 | for a given Z with mu(Z) > 0 one j with 1/j < mu(Z) is enough; n_i >= n(j) for almost all i, because n_i -> infinity | correct |
| Lemma 16, Proposition 17 | Z[tau_t V] = Z[V]-t; dimension increases strictly, finite by Lemma 15; intermediate values of b_i on the connected circle: value c' = min{kappa, mu(Z)(1-mu(Z))/2} is reached for almost all i | correct |
| Appendix A, (A.1), Lemma A | second derivative <= 3||h||_4^2; number of histories (4nJ)^k <= n^{3k}; decrease eps_j^2/12 per step; 36*9 C', 108*4/3 = 144 | correct |
| Appendix A, Lemma 1 | t F(t) <= (sum_{A_n}|g_t^|^2)^{1/2}; F(t) <= 4C_A^2 t^{-4}+2C_A n^{-c} t^{-2}; |f| <= n^{p/2}; exponent p(q-2)/2 <= (1-p)/2 < c = 3(1-p)/4 | correct |

### The eight points of Section 11 of the text, one by one

1. *Lemma 4, codes.* Correct. Number of codes n^{2s+1}, thresholds <= n, probability <= n^{-5s}, sum <= 2/n. X_j and Y'' are functions of the code alone (3.1); the predicted elements that are counted lie outside S (A_{>j+i_0} resp. R_{l,k}); C_eps does not depend on A_n and is fixed before n.
2. *(5.1), (6.2), weights.* Correct. omega_l = 1+max_{j<=l}|f_{<j}|^2 is constant inside a level and increases with l; Psi decreases when the weight increases; the inequality holds for every value of the labels, the left side does not contain them. Tested by computer (tests 2 and 7), also in a case where both sides are of order 1.
3. *Lemma 9.* Correct. The labels of A_l given D_1,...,D_{k-1} are uniform on {k,...,K}, so P(b in D) = 1/r; f_S and phi_{l,k} are functions of D_1,...,D_{k-1}. Exponents: the factor p(R)^{q/4} has mean <= (r p_l/K)^{q/4}, so the sum over r is K^{-q/4} sum r^{-q/4} ~ K^{1-q/2}, which tends to 0 because q > 2. (With p_l^{q/4} instead one gets sum r^{-q/2} = O(1): not small. The author's remark is right.)
4. *Lemma 8.* Correct, only (5.2), omega_{l_1} >= u^2 and 0 <= omega_l-omega_{l_1} <= 2uv+v^2 are used.
5. *Lemma 11.* Correct; the estimate is unbiased only with the correction term.
6. *Lemma 12(iii).* Correct; independence of S' and S'' and phi' in C_eps are used exactly as stated.
7. *Order of the parameters.* K, i_0, kappa, delta_1, eps, M, then n. Correct (3.4 and test 5).
8. *Section 8.* Correct. G_n contains the condition for j as soon as n >= n(j); n_i -> infinity; for a given Z one j is enough (3.5).

## 2. Issues (fatal / to be fixed / cosmetic), with complete fixes

**Fatal: none. To be fixed (mathematics): none.** Cosmetic or optional:

- **I1 (credit; please add).** Mikheev's theorem is missing in Section 10 and in the proposed sheet text. Text: "For a single Lambda(q) set Lambda, q > 2, and a single set E of positive measure the inequality int_E|f|^2 >= c int|f|^2 (f with spectrum in Lambda) is Mikheev's theorem (Mat. Sb. 98 (1975)); Fournier (Colloq. Math. 51 (1987)) and Hare (Colloq. Math. 56 (1988)) extended it to uniformizable Lambda(2) sets. There c depends on E and on Lambda. New here is that c depends only on mu(E) and p, for all E and all n at once." (The three references are already on the sheet N127.)
- **I2 (wording).** Section 9 says that (Struct) "is true and has a short proof". This is only a sketch, it is not used, and I did not audit it. It should not go to the sheet or to a paper as a result without a written proof.
- **I3 (notation).** p is the exponent, but p(S), p_l, p_l^#, p_r are other quantities; N is #A_n in (3.0), another number in Lemma 2 and a set in 6.6; kappa and kappa_k (8.4), theta and theta_1, F (the function of Theorem 1) and F_I, F(t) are different things. For a paper: write m(S), m_l for the masses, D for the set N of 6.6, and other letters in Lemma 2 and in 8.4. No misuse of a symbol found.
- **I4 (one sentence more in Lemma 4).** "As Q is contained in [n] minus S, #(S u W) = s+w; if #Q < w the event is empty." In 6.5 the parameter K is listed among the data of Z_c; it does not occur in Z_c.
- **I5 (one sentence more in 6.6).** "S_c n A_{<l_1} = A_{<l_1}, and all elements of S' u S'' have level >= l_1; so A_{<l_1}, S', S'' can be read off from the code."
- **I6 (optional, a stronger statement at no cost).** The probability 1-eta_n can be taken as 1-n^{-B} for every fixed B (with F depending on p and B), see 3.6 (complete proof there).
- **I7 (optional).** The case p = 1/2 is also new (there the multiplicities of the differences are not bounded with high probability); the text speaks only of p < 1/2 as known.
- **I8 (wording in Section 3).** "With polynomial failure probability it is Corollary 1.2 of the preprint" should be "it follows from Corollary 1.2": that corollary is about ceil(n^{2/q}) elements, and A_n is distributed like a uniformly random floor(n^p)-subset of such a set (p < 2/q). The proof in Appendix A is complete and does not need it.

## 3. The points that decide the validity (own derivations)

**3.1 Prediction (Lemma 4) and what "determined by the code" means.** Fix n and a *deterministic* map c -> Z_c, c = (S,lambda,pi), S a subset of [n]. For a threshold t put Q_c = {b in [n] minus S: |Z_c^(b)| >= t}; Q_c is a deterministic set with at most ||Z_c||^2/t^2 elements, and P(S in A_n, #(A_n n Q_c) >= w) <= C(#Q_c,w) n^{-(1-p)(s+w)}. If w >= 3n^{-theta}#Q_c, then C(#Q_c,w) <= n^{theta w}, so the probability is <= n^{-theta w}; with w >= 10s/(1-p) this is <= n^{-5s}, and there are only n^{2s+1} codes with #S = s and at most n dyadic thresholds. So the lemma is a plain first moment bound; it is true for *any* deterministic family (Z_c). The only thing that can go wrong is that the functions used later depend on A_n in another way than through the code. I went through all of them:
 - C_eps is given by conditions on all r in Z, so it does not depend on A_n; eps, K, i_0, kappa, M are fixed before n.
 - first kind: X_j = phi_{j+1}f_{<=j}-phi_j f_{<j}. The levels are read off from |f_a|; f_{<i} for i <= j+1, the weights omega_j, omega_{j+1} (maxima over the levels below) and the two maximizers are functions of f restricted to A_{<=j}. The elements of A_n above level j do not enter. (The weight omega_l is the maximum over the *past* levels only; with the full maximal function omega_infinity in place of omega_l the argument would break down here.)
 - second kind: Y'' = phi'f''-phi_{l_1}f_{<l_1}. From (S_c,f|S_c,flags,l) one recovers A_{<l_1} = {level < l_1}, S', S'', all g_{N_j} (N_j n S' = {a in S': level < j}), omega', phi', f''. The set N, the labels and k are not needed. The same code cannot come from two different data, because S', S'' contain only elements of level >= l_1.
 - (3.2) is used for the b in A_{>j+i_0}, disjoint from S = A_{<=j}, and for the b in R_{l,k}, disjoint from S_{l,k}, which contains S_c. Correct in both cases.
 - the bounds ||Z_c|| <= 15, <= 3/kappa hold for every code (Lemma 8 and the trivial bound do not use the Lambda(q) property of A).
 - the values f_a lie in a set of at most #N_M(4log_2 n+2) <= n/4 vectors; this is why f is discretized in Lemma 5.

**3.2 Why the first order terms are summable (Lemmas 8, 10).** Let u = |f_{<l}|, v = |f_{A_l}|, D = phi_{l+1}-phi_l. The strong concavity with the weight omega_l >= u^2 gives int D^2 u^2 <= int D^2 omega_l <= int |D|(4uv+2v^2) and hence int D^2u^2 <= 24*2 int v^2 = 48p_l; so ||X_l||^2 <= 2p_l+96p_l. The price of the weight is only int omega_infinity <= 1+C_* (Lemma 6). For a deeper level, |f_b|^2 <= 2^{-(j+i_0+1)}, while at most C_p#A_{<=j}+o(2^j) <= 2^{j+1}C_pw_j+o(2^j) elements b of A_n above level j have |X_j^(b)| >= n^{-theta/4}2^{-j/2}. Cauchy-Schwarz: sum over these b of |f_b||X_j^(b)| <= 2^{-i_0/2}(C_pw_j)^{1/2}x_j + small, and sum_j w_j^{1/2}x_j <= (4*200)^{1/2}. No factor log n is lost. The other b give o(1). Correct.

**3.3 The near levels (Lemmas 11, 12, 13).** Inside a window of i_0+1 levels the code S itself is useless: it has about 2^l elements, so it may predict about C_p2^l elements of A_l, and Cauchy-Schwarz gives no small factor. A code with << 2^l elements is needed. The text takes A_{<l_1} (at most 2^{l-i_0}w elements) and two independent samples S', S'' of density kappa of N = S minus A_{<l_1}.
 - g_N is an *unbiased* estimate of |f_S|^2: E'|f_{<l_1}+kappa^{-1}f_{S'}|^2 = |f_S|^2+(kappa^{-1}-1)p(N), and the correction (kappa^{-2}-kappa^{-1})p(S') has the mean (kappa^{-1}-1)p(N). For the variance: the three centred sums have pairwise independent or uncorrelated coefficients, so int E'(...)^2 is <= 3[(4/kappa)+(2/kappa^2)] sum_{a in T, c != a}|rho(a,c)|^2 + (3/kappa) sum_{a in T}|f_a|^4, and sum_c|rho(a,c)|^2 <= (4/M)|f_a|^2. This is where the averaging over M eigenvectors is used; for M = 1 the estimate would be false (the sample of one polynomial does not determine |f|^2). So 84 kappa^{-2}M^{-1}p(T) is right.
 - The same estimate for the i_0 functions g_{N_j} that enter omega'; e is a sum of i_0+1 errors, factor (i_0+1)^2 in tau. Correct.
 - (ii): int D^2 omega_l <= int |D|e and omega_l >= 1 give int D^2 omega_l <= int e^2. To pass from D to D f_S one needs |f_S|^2 <= 2 omega_l + 2|f_{S minus A_{<l}}|^2 and the L^{q/2} bound for the second term; this costs only the power 1/q*. Correct. (Here the Lambda(q) property of A is used for S inside A.)
 - (iii): f''-f_S = sum_{a in N}(xi''_a/kappa-1)f_a e_a, phi' is a function of S' only. The mean of |(phi'(f''-f_S))^(b)|^2 over S'' is <= kappa^{-1} sum_{a in N}|f_a|^2|phi'^(b-a)|^2. Summed over all b in Z this is not small; summed over b in A it is, by Lemma 2 applied to p_r = |phi'^(r)|^2 (sum <= 1, maximum <= eps^2 <= eps_0^2 because phi' is in C_eps). This is the only place (apart from r = 0) where the smallness of the Fourier coefficients is used. The at most m_0-1 bad a have |f_a|^2 <= 2^{i_0-l}, and sum_l (p_l 2^{-l})^{1/2} <= (2*16/M)^{1/2}: harmless, because M is chosen after m_0, i_0, kappa. Correct.
 - The order of the estimates in Lemma 13 is right: on W (at most C_p#S_c+... elements) the *true* coefficients of Y are used with ||Y||_2^2 <= 50(i_0+1)p^#; outside W the coefficients of Y'' are < t; the rest is Y-Y'' on R, in l^2(A).

**3.4 The final contradiction.** Lower bound: J(t phi;|f|^2,omega_infinity) >= t delta/2 - t^2(1+C_*)/2 with t = delta/(2(1+C_*)), value delta^2/(8(1+C_*)), independent of eps, M, n. Upper bound (6.4): every term is made small by one parameter chosen after all the parameters in its coefficient: K (second order terms, zero order term (1+log K)/K), i_0 (coefficient log K), kappa (log K, i_0), delta_1 (log K, i_0, kappa), eps (delta_1), M (all). C_1, ..., C_8, C_* do not contain M: Lemma 6 and (3.1) hold for C^M-valued f with the same constant. The cardinality of the net N_M enters only through "n large". So there is no circularity.

**3.5 Section 8 (every Z, uniformity in E and P).** Own version. Let G_n be the family of 8.1. Suppose (A_i,P_i,E_i), A_i in G_{n_i}, mu(E_i) >= m, ||P_i||_2 = 1, int_{E_i}|P_i|^2 -> 0. If n_i stays bounded along a subsequence, one finite-dimensional space L^2_{A'} contains a limit P != 0 with int_{E_i}|P|^2 -> 0; impossible, since mu{|P|^2 <= s} -> 0 as s -> 0. So n_i -> infinity. For internal sets Z = (Z_i), mu(Z) > 0, let V(Z) be the space of all bounded sequences f = (f_i), f_i in L^2_{A_i}, modulo null sequences, with lim int_{Z_i}|f_i|^2 = 0.
 - *dim V(Z) < infinity for every Z with mu(Z) > 0:* take one j with 1/j < mu(Z). For almost all i: mu(Z_i) >= 1/j and n_i >= n(j), so A_i has the property of Theorem 3 for m = 1/j, for *every* set of measure >= 1/j, in particular for Z_i. If D^{(j)}+1 orthonormal elements of V(Z) existed, their i-th components would span for almost all i a space of dimension D^{(j)}+1 on which int_{Z_i}|g|^2 <= (c^{(j)}/2)||g||^2, and it meets L_i in a nonzero vector. Contradiction. (Z_i may depend on A_i in any way. This is where Theorem 3 "for all Z simultaneously" is needed.)
 - *Small shifts:* V(Z n (Z-t)) contains V(Z)+tau_tV(Z). If V(E) != {0}, choose shifts with loss of measure <= 2^{-k-2}mu(E) that enlarge V as long as possible. All sets that occur have measure >= mu(E)/2. If this never stopped, the intersection Z_infinity (Lemma 14) would have dim V(Z_infinity) = infinity. When it stops, the largest zero set Z of V is invariant under all shifts with loss <= kappa_k; but b_i(s) = mu(Z_i minus (Z_i-s)) is continuous on the connected circle, vanishes at 0 and has the mean mu(Z_i)(1-mu(Z_i)), so for almost all i it takes the value c' = min{kappa_k, mu(Z)(1-mu(Z))/2} > 0. Contradiction, because 0 < mu(Z) < 1 when V(Z) != {0} (by (8.1), which needs the same Lambda(q) constant C for all A_i).
 - *Quantifiers:* F(m) is the infimum over all n, all A in G_n, all P in L^2_A, ||P||_2 = 1, and all E with mu(E) >= m. The argument shows F(m) > 0 for every m in (0,1]. On the event {A_n in G_n}, whose probability tends to 1, the inequality holds for all P and all E at once. For the level 0.99: choose n_1 with P(A_n not in G_n) <= 0.01 for n >= n_1; so the answer "for all large n" has the same F = F_p, and for n < n_1 one takes the minimum with a positive number (finite dimension). Correct.

**3.6 By-product (not claimed in the text; optional): polynomial failure probability.** *For all p in (0,1) and B >= 1 there are F = F_{p,B}: (0,1] -> (0,infinity) and n_* such that for every n >= n_*, with probability at least 1-n^{-B}, int_E|P|^2 >= F(mu(E)) int|P|^2 for all P with spectrum in A_n and all E of positive measure.* (With a smaller F this holds for every n, by finite dimension for n < n_*.) So "eta_n -> 0" can be replaced by eta_n = n^{-B}. In particular (B = 2, Borel-Cantelli), whatever the joint distribution of A_1, A_2, ... is, almost surely the inequality holds for all n >= n_0(omega) with one F.
Proof. We may assume that B is an integer. Put b = B+1. Only the counts in Lemmas 1-4 change:
 - Lemma 4 with C_p = (10+2b)/(1-p): then theta C_p = 5+b, a pair (c,nu) with #S = s fails with probability <= n^{-(5+b)s}, the sum is sum_{s>=1} n^{2s+2-(5+b)s} <= 2n^{-1-b}.
 - Lemma 2 with L = m_0+b disjoint sets B_k in place of m_0+2, N = ceil(4L(m_0^2+1)/delta_1), eps_0 = delta_1/N: n^{m_0}(2n)^L 2^{m_0L} n^{-2L} <= C'n^{m_0-L} = C'n^{-b}.
 - Lemma 3 with K_1 = ceil((N_1+b)/theta_1): the bound is C''n^{N_1-theta_1K_1} <= C''n^{-b}.
 - Lemma A with C' = (6+b)/(1-p-c): a pair (H,j), H of length k, fails with probability <= n^{-(6+b)(k+1)}, the sum over k is <= 2n^{-5-b}; so Lemma 1 holds with probability >= 1-2n^{-b} and another C_0 = C_0(p,b).
In Sections 6 and 7 the constant C_p is now C_{p,b} and the constants C_i depend on b as well; nothing else changes. The exceptional event of Theorem 2 lies in the complement of Omega_n, that of Theorem 3 in this event and the exceptional event of Lemma 3. So for m = 1/j the probability in Theorem 3 is <= C^{(j)}n^{-b} for n >= n^{(j)}. In 8.1 choose n(1) < n(2) < ... with n(j) >= max_{i<=j} n^{(i)}, n(j) >= n_0 and n(j) >= 2+sum_{i<=j}C^{(i)}. For n(j) <= n < n(j+1) then P(A_n not in G_n) <= (2+sum_{i<=j}C^{(i)})n^{-b} <= n^{1-b} = n^{-B}. The rest of Section 8 works for every choice of the sequence n(j), because it uses only that n(j) is finite for each j. QED
(The price is paid by F: with probability about n^{2-(1-p)L} the set A_n contains a progression of length L, so F_{p,B}(x) must decay at least like x^{2L-1} for all L < (2+B)/(1-p), up to end points.)

## 4. Attempts to refute (examples, small cases by computer)

*Model for the tests.* The group Z_L with normalized counting measure, L > 2n, instead of T (all identities and inequalities of Sections 4-6 have the same proof there); C_eps = all real phi on Z_L with |phi| <= 1, |phi^(r)| <= eps for all r; the maximizer phi[g,omega] is computed by an alternating projection method with exact projections. Programs: `n233_audit_A_code/` next to this file (potential.py, basic.py: tests 1, 2; moments.py: 3; appA.py: 4; constants.py: 5; altmax.py: 6; planted.py: 7; zyg.py: 8; sampling.py: 10). They are evidence only; no verdict rests on them.

1. (5.1), (5.2): 200 random cases (L = 15..60, eps = 1, 0.5, 0.2, 0.1, 0.05, random g, h, omega, omega'): LHS-RHS always negative (max -0.0018 and -0.018).
2. Lemma 8, (6.2): 60 random vector polynomials f with several levels, random labels, K = 2..4, i_0 = 1..3, eps between 0.05 and 1: (6.2) holds for every labelling tested (max of LHS-RHS = -0.0057); the largest quotients in Lemma 8 are 0.95 (bound 100) and 0.47 (bound 50); h = h_1+...+h_6 with error 6e-15.
3. Expectations by complete enumeration of all label patterns (200 cases): the bounds for h_3, h_4, h_5, the formula for E_k h in 6.4, Lemma 11 and the bound in Lemma 12(iii) hold (largest quotients 0.56, 0.88, 0.16, exact, 0.033, 0.95 = 1-kappa).
4. (A.1): 200,000 random cases, also h close to a negative multiple of v: max of (LHS-RHS)/||h||_4^2 = -0.03. The greedy procedure of Lemma A (30 runs, n = 64): every step lowers P(v) by at least eps_j^2/12, P(v) >= 0, sum n_j eps_j^2 <= 1.7 (bound 6), sum eps_j^2 k_j <= 2.3 (bound 8), both inclusions for I(H_j,j) hold.
5. *Order of the parameters (6.7).* I wrote every constant C_1, C_5, C_7, C_8, C_* explicitly from the proofs and computed K, i_0, kappa, delta_1, m_0, eps, M one after the other, each one from the previous ones only (four examples: p = 0.5, 0.55, 0.75, 0.9 with some C, delta; for p closer to 1 the numbers leave the range of floating point numbers). The procedure ends each time, and the right side of (6.4) without o(1) is at most 0.65 of the lower bound (6.5). Typical size: p = 0.75, C = 3, delta = 0.01: i_0 = 110, log10 M about 300. So there is no circular choice.
6. *Direct search for a counterexample to Theorem 2.* For random A in {1,...,n}, #A = floor(n^p), I looked by alternating maximization (eigenvectors / best phi in C_eps, eps = 0.1) for phi with a large mean of the M largest eigenvalues of (phi^(b-a)). p = 0.6: for n = 512, 2048, 8192 the best values found are M=1: 0.78, 0.75, 0.72; M=4: 0.53, 0.53, 0.46; M=8: 0.43, 0.40, 0.39; M=16: 0.28, 0.31, 0.29; M=32: 0.24, 0.22, 0.19. p = 0.75: M=1: 0.89, 0.85, 0.82; M=8: 0.66, 0.62, 0.55; M=32: 0.43, 0.45, 0.42. So they decrease with M (roughly like a constant times M^{-0.4}) and do not grow with n, as Theorem 2 says. (Lower bounds only; evidence, not proof.)
7. *A case in which Psi is not small.* To see whether a term is missing in (6.2), (6.3) I planted a structure for which the conclusion of Theorem 2 is false: A = S+B, |S| = 12, |B| = M = 6, f = M^{-1/2}(e_b v)_{b in B}, v flat on S, so |f|^2 = |v|^2 (L = 607, eps = 0.2). Then Psi (weight 1) = 0.48, and the right side of (6.2) is 0.42 (first order) + 0.10 (second order, K = 60; it was 0.24 for K = 6), and the bound (6.3) for the first order part is 0.67. So the inequalities are nearly sharp here, the second order part tends to 0 with K, and all of Psi is carried by the first order terms sum |f_b||(phi f_S)^(b)|, i.e. by predicted elements, exactly as the proof says. For A_n such a set with |B| > C_p is excluded by Lemma 4: a sample of density kappa of S+B predicts about |B| times its own number of elements.
8. *Direct search for a counterexample to Theorem 1* (alternating minimization over P with spectrum in a random A and over sublevel sets E of measure m; 30-40 starts, among them the binomial polynomials on the longest progressions; three random A for each n). p = 0.6, m = 1/2, n = 64, 256, 1024, 4096: smallest quotients found 1.7e-2, 1.1e-2, 2.2e-3, 1.0e-2; the small value belongs to a set A that contains a progression of length 5. p = 0.6, m = 0.3, n = 256, ..., 16384: 2.7e-4, 1.8e-5, 9.2e-5, 1.8e-5; p = 0.7, m = 1/2, n = 64, ..., 4096: 2.3e-3, 2.0e-4, 2.0e-4, 8.6e-5. The values follow the length of the longest progression in A (bounded by 2/(1-p) with high probability), not n. No sign of a counterexample.
9. *Where the proof must break, and does.* p = 1: C_p = 10/(1-p) and all exponents blow up (and the statement is false). More generally, if #A_n = n^{p_n} with p_n -> 1, then A_n contains progressions of every fixed length, and no F exists (item (ii) of the sheet); so "p < 1 fixed" is the right range. S+B with |B| <= 1/(1-p) does occur in A_n; then M must be larger than about 1/(1-p), which agrees with the choice kappa << 1/C_p, M >> kappa^{-2}. For a disconnected group (Walsh functions) Theorem 1 is false (1+w vanishes on a half); there Turan's lemma and Step 3 of Proposition 17 fail, while Sections 3-6 use only characters. All this is consistent.
10. *Sampling step with true maximizers* (40 random cases, several levels, i_0 = 2, kappa between 0.15 and 0.5, eps = 1, 0.3, 0.1): |g_N-|f_S|^2|+|omega'-omega_l| <= e pointwise, omega' >= 1, int D^2 omega_l <= int |D|e and int D^2 omega_l <= int e^2 (largest quotient 0.12), and the splitting of int D^2|f_S|^2 in Lemma 12(ii) hold in all cases.

## 5. Does the theorem answer the question of the sheet?

Yes, exactly as it is asked, and with the answer YES. The question (Nazarov's problem 5; "Precise restatement" of the sheet): 1/2 < p < 1, A_n a uniformly random set of floor(n^p) elements of {1,...,n}; is there F: (0,2pi] -> (0,infinity), independent of n, such that for all large n, with probability at least 0.99, int_E|P|^2 >= F(|E|) int|P|^2 for *all* P with spectrum in A_n and *all* measurable E with |E| > 0? Theorem 1 gives one F = F_p (take F_p(|E|/2pi)) for every p in (0,1), with probability 1-eta_n -> 1, so >= 0.99 for all large n; with a possibly smaller F_{p,0.01} it holds for every n. The probability is outside "for all P, for all E"; E may depend on A_n and on P. The range p < 1 cannot be extended (p = 1: Fejer kernels; #A_n = n^{p_n} with p_n -> 1: long progressions). *Still open:* an explicit F and its true decay as mu(E) -> 0 (the sheet has the upper bound F(x) <= gamma x^{2l-1}, l = ceil(2/(1-p))-1) and the deterministic problems N127 and N132, to which the method does not apply because it uses the first moment bound (3.0).

## 6. Novelty and credit

Short search on 29 December 2026 (web and arXiv: random sparse spectrum, random Lambda(q) sets and all sets of positive measure, uniform strict 2-associatedness, Kislyakov's and Nazarov's questions, universal Riesz sequences of exponentials): nothing on the random model with arbitrary small sets E, except the pages of this project. So Theorems 1-3 are new as far as I can tell. Nearest known results: Mikheev 1975, Fournier 1987, Hare 1988 (one Lambda(q) set, one set E, no uniformity in E; see also the introduction of Londner-Olevskii, arXiv:1404.1796); Nazarov 1993, Theorem 3.6 (uniform bound for bounded multiplicity of differences, so p < 1/2); arXiv:2502.13786 and 2509.05185 (random spectra, but only sets E of large measure, by Hoelder and Bourgain's theorem). Lemma 1 is Bourgain's theorem (Acta Math. 162 (1989)) below the critical exponent; the proof in Appendix A is that of Burstein, Iosevich and Krause (arXiv:2609.12566v1; I compared it with their Sections 2.1-2.5: same potential, same histories, exponent r = 4), and the text says so. Lemma 6 is the argument of Christ and Kiselev. The scheme of Section 8 is due to Zygmund and Nazarov. The new ideas are the averaging over M eigenvectors, the weighted potential whose maximizers depend only on the past, and the first moment bound for elements predicted by a (sampled) subset of A_n itself.

# Log
- Tuesday 29 December 2026, 17:15 PT: files read once completely; skeleton saved.
- 17:21 PT: first pass of Sections 3-5 entered (no error found so far).
- 17:22 PT: first pass of Section 6 entered (no error found so far); next: computer tests, own derivations, Sections 7, 8, Appendix A.
- 17:24 PT: tests 1-3 of Section 4 entered.
- 17:25 PT: tests 4, 5 entered.
- 17:28 PT: first pass of Sections 7, 8, Appendix A entered (no error found so far). Next: second pass with own derivations of the deciding points; search for counterexamples; literature.
- 17:31 PT: test 6 entered; literature search begun (Mikheev 1975, Hare 1988, preprint of Burstein-Iosevich-Krause read).
- 17:38 PT: Section 3, points 3.1, 3.2 written (second pass, no error found).
- 17:39 PT: points 3.3, 3.4 written.
- 17:54 PT: tests 7, 8 and consistency check 9 entered.
- 17:55 PT: points 3.5, 3.6 written.
- 17:56 PT: Section 2 (issues) written.
- 17:57 PT: answers to the eight points of Section 11 entered.
- 17:57 PT: Sections 0, 5, 6 written; next: one more cold reading of the text and of this report.
- 17:59 PT: 3.6 replaced by a stronger statement (failure probability n^{-B} for all measures at once; the earlier version of 3.6 had claimed that no rate is available for all m at once, which was too pessimistic); I6 and Section 5 adapted.
- 17:59 PT: programs copied to the folder n233_audit_A_code; one sentence (Borel-Cantelli) added to 3.6.
- 18:00 PT: I8 and the list of things not checked added.
- 18:00 PT: test 10 added.
- 18:00 PT: last cold reading of 6.6, 6.7 (as typed) and of this report; no change of the verdicts. Report closed.
