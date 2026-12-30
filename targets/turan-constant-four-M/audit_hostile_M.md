Curated by Paata Ivanisvili

# N129, line M: hostile audit of Theorems W, M1–M5

Audited texts: n129_M_audit_version.md (md5 ed27c5af17ea4a8b9533de5bf0e0331a) and n129_M2_audit_version.md (md5 1e27d451d0295fe12bbcaf90a794c885; the diff is Section 9A, the statement of Theorem M5, the status line
and one sentence of Section 11, nothing else). Started 2026-12-30 02:57 Pacific, last change 04:04 Pacific. Not read: other reports on this target. Code: n129_M_audit_code/.

## 0. Verdicts

| claim | verdict | remark |
|---|---|---|
| Theorem W | VALID | rests on two published theorems; their statements cover the use made of them. Formula (3.1) is in addition proved here without them for d <= 2 (all k) and for one non-constant P_j (all k, d), and checked numerically |
| Lemma J (= Lemma 4.1) | VALID | |
| Proposition P | VALID | |
| Lemma 6.1 (doubling) | VALID | |
| Lemma C (= Lemma 6.2) | VALID | |
| Theorem M1 | VALID | |
| Theorem M2 | VALID | one word of the example after it is ambiguous (issue 3) |
| Theorem M3 | VALID | |
| Theorem M4 | VALID | one normalisation to be written (issue 4) |
| Lemma 9A.1 (= Lemma R) | VALID | |
| Theorem M5 | VALID | |

No fatal error and no gap was found. All issues in Section 2 are cosmetic. I tried to break: the hypotheses of the two black boxes (repeated zeros, complex zeros, imaginary exponents), (W) by random data, by maximisation and
by prescribed degenerate zeros, Lemma J by random data, the final inequality by hill climbing over sets and clusters, the order of the constants in M3, M4, M5, and the exponent and the constant 4 in every step.

What the theorems do NOT give: the constant 4 for all lists. The question of the sheet stays open (Section 4).

## 1. Table of steps

| step | what I checked | result |
|---|---|---|
| [MTV] Thm 7.1 | arXiv:0801.3120. Needs K_1..K_N distinct complex (here i mu_j, distinct), points b_s distinct complex, modules L_{lambda(s)}(b_s). No reality, no positivity. Repeated zeros: see issue 1 | covers the use |
| [KMT] Thm 2.5, 4.1 | arXiv:2405.20229v2: all h_i, z_i, t in C; E an eigenspace of B_h(z) in (C^N)^{tensor n}. Positivity enters only in their Thm 1.4, 6.4, not used here. Journal text (IMRN 2025, 15, rnaf235) not accessible, title and abstract agree | covers the use |
| (2.1), (2.2) | recomputed: f^lambda/\|lambda\|!, s_lambda(1^k), index convention m_l, tr(E_{ji}A) = A_{ij} | correct |
| Prop. 3.1 | recomputed; the vector v does not depend on t or x (all T_lambda(t) lie in one algebra); t != t_s is needed and assumed | correct |
| (W) | \|A - t_s\| for A normal = max_l\|x_l - t_s\|, product norm on the tensor product | correct |
| Lemma 4.1, step 1 | class function, sign and factor l! in (4.1), uses only x_k = b and x_j near a | correct |
| step 2 | polarisation, sum over sigma collapses to sigma = pi, orthogonality with the sign character, r <= k-1 | correct |
| step 3 | three alternating sums, Hadamard, norm p! of \|xi><eta\|, number of choices, sum over j, q | correct |
| Prop. P | Cramer, \|N(a)\| = prod\|a-t_s\| (a real, mu_j - c real), \|beta\|/m_s <= 2, x >= k-1 | correct |
| Lemma 6.1 | Poisson majorant, 4.21 < 5, Jensen (radii 2, 3), Harnack (5/4 < 2), int log(1+rho/\|a-x\|) | correct |
| Lemma 6.2 | reduction to t_s in I (also Re t outside I), s not in J, Polya 4(K/2)^{1/d} | correct |
| Thm M1 | measure count: (1-eta)delta > 2^{-1/d}(1-eta)delta; d = 0; k = 1; b end point | correct |
| Thm M2 | rho <= 1/4, A(1+2log(1/A)) <= 1.213, exponent 3(k-1), monotone in k, k' = 1 | correct |
| Thm M3 | scale by pigeonhole (k-1 gaps, k ranges), (8.1), Schwarz, Montgomery–Vaughan with 2pi/(RG), Nazarov on J_a, absorption 1/2, no circle in R(kappa), log R | correct |
| Thm M4 | b(zeta) by Laplace integral, \|b\| <= 11^n M, \|zeta-c_g\| >= 3n, Laurent tail, degree count, k' <= n'/16, absorption | correct |
| Lemma 9A.1 | cases g >= eps_1^2, g < eps_1^2; tau_2 of mass <= eps_1; 3/A = (3/4)4/A | correct |
| Thm M5 | A <= 4/delta_0, measure count, (1-c_0/2)/(1-c_0/8) <= 1-c_0/4, order rho then kappa_* | correct |

Order of the constants. M2: k, n, s, delta -> eps = eta -> A -> rho. M3: k, delta_0, eps -> eta -> theta -> kappa -> R -> i, G -> rho_0 -> r; kappa does not depend on R or G. M4: s_0, delta_0, eps -> kappa_0; then
K -> eps_1 -> kappa_1 -> n_0. M5: delta_0 -> c_0 -> eta, c_1; then s_0 -> rho -> kappa_*. All consistent; no constant depends on E, on q or on the fine structure of Lambda.

## 2. Issues (all cosmetic; the text of each fix is complete)

1. **Hypotheses of [MTV] (Section 2).** Say why the black box applies. Text: "The numbers h_j = i mu_j are distinct, as Theorem 7.1 of [MTV] requires. The zeros t_s may be complex and may coincide: the tensor factors that belong
to a zero b of multiplicity m form the evaluation module at b of the gl_k-module (C^k)^{tensor m}, which is a direct sum of modules L_lambda(b), |lambda| = m; so the eigenspace that Theorem 7.1(v) attaches to the local exponents of
V lies in (C^k)^{tensor d}. We may number the mu_j so that deg P_j is nonincreasing; another numbering conjugates all operators by a permutation matrix. No reality and no positivity is used."
2. **Credit (Section 2).** The operators T_lambda(u) and their generating function are due to A. Alexandrov, S. Leurent, Z. Tsuboi, A. Zabrodin, *The master T-operator for the Gaudin model and the KP hierarchy*, Nuclear Phys. B 883
(2014), 173-223, arXiv:1306.1111 ([ALTZ14] in [KMT]), equation (4.1). Add the citation.
3. **Example after Theorem M2.** "k clusters of any sizes" must mean k points. Text: "k frequencies with multiplicities of any sizes, with spread at most e^{o(n/k)}n/|I|, k = o(n)." For groups of different nearby frequencies one needs M4.
4. **Section 9, centres.** Text: "We replace each of the K intervals by its intersection with [-s_0n/2, s_0n/2]; it contains the same elements of Lambda, its length does not grow and its centre c_g satisfies |c_g| <= s_0n/2. A
frequency that lies in several intervals is given to one of them."
5. **Independence of the project's interval theorem.** Lemma 6.1 and Section 9 need it only with some absolute constant. With Turan's classical 4e: V = log M + 2S + 6nu, Z <= 5S + 15nu, and log 44 becomes log 112. Then W, M1–M5 depend
only on published theorems.
6. **Section 8, no cut.** Text: "If there is only one group (m = 1), then |q_1| = |q| <= 1 on E and (8.2) and the decoupling are not needed (A_k := 1)."
7. **Section 11, unbounded spread.** The sentence on the open lists is right for bounded normalised spread. Text: "For lists with spread > e^{o(n/k)}n/|I| the range n^{1/3} <~ k = o(n) is open as well." Also (i) there is superseded by
M5: for |E| >= delta_0|I| and multiplicities >= 1/kappa_* the exact constant 4 holds; for |E| -> 0 the term 3k log(1/delta) in M2 is not o(n) if k ~ n/M, so (i) needs |E| >= delta_0|I|.
8. **Section 10** (remarks 2 and 3, sketches and numerical examples) is not used in the proofs and was not audited.

## 3. The decisive points, own derivations

### 3.1 Formula (3.1), the only place where the black boxes enter

(a) *What is needed.* For every V there is one unit vector v with C(diag x)v = lambda(x)v, lambda(x) = kappa det f_i(x_j)/Delta(x), kappa = prod_{j<k}j!, for all real x. Then |lambda(x)| <= ||C(diag x)|| <= prod_s max_l|x_l-t_s| is
trivial, because A = U diag(x)U* is self-adjoint and tr(MA) is real. This is the only use of the reality of mu_j and x_l; the t_s are arbitrary.

(b) *Proof without the black boxes if only P_a is not constant (all k, d).* Let phi(mu) = int e^{i tr(MA)}dU = kappa det(e^{i mu_p x_q})/(Delta(i mu)Delta(x)). C(X) commutes with the diagonal torus, so it maps e_a^{tensor d} to a multiple
of itself, and the factor is int e^{i tr(MA)}prod_s(A_{aa}-t_s)dU = prod_s(-i d_a-t_s)phi (d_a = d/d mu_a). As (-i d_a)^m(e^{i mu_a x}/Delta(i mu)) is a polynomial of degree m in x times e^{i mu_a x}/Delta(i mu), this is
kappa det f_i(x_j)/Delta(x) with f_p = e^{i mu_p x} (p != a), f_a = R(x)e^{i mu_a x}, deg R = d. For X -> zI it tends to e^{i sum mu z}prod(z-t_s), so this is the Wronskian of the f_i. Every V of this kind occurs, because the
Wronskian polynomial is const * prod_{p != a}(D+i mu_a-i mu_p)R, an invertible map of R. Here (W) is even clearer: A_{aa} lies between min x_l and max x_l.

(c) *Proof without the black boxes for d = 2, deg P_a = deg P_b = 1 (all k).* On <e_a x e_b, e_b x e_a> the matrix of C(X) is ((D_1,N),(N,D_2)), D_1 = (-i d_a-t_1)(-i d_b-t_2)phi, D_2 = the same with t_1, t_2 exchanged,
N = int e^{i tr(MA)}A_{ab}A_{ba}dU = -(d_a phi-d_b phi)/(mu_a-mu_b) (second derivative of a spectral function). D_1-D_2 = i(t_2-t_1)(d_a-d_b)phi. So C(X) = (D_1+D_2)/2 + (d_a-d_b)phi * G with
G = ((i(t_2-t_1)/2, -1/(mu_a-mu_b)), (-1/(mu_a-mu_b), -i(t_2-t_1)/2)), which does not depend on X: the eigenvectors are the same for all X. The eigenvalues of G are +-g, g^2 = (mu_a-mu_b)^{-2}-(t_1-t_2)^2/4, and with
al = (t_1+t_2)/2 +- ig, be = (t_1+t_2)/2 -+ ig those of C(X) are ((-i d_a-al)(-i d_b-be)-(mu_a-mu_b)^{-2})phi. Insert phi: the cross term d_a d_b log Delta(i mu) = (mu_a-mu_b)^{-2} cancels, and what remains is
kappa det f_i(x_j)/Delta(x) with f_a = (x+i d_a log Delta(i mu)-al)e^{i mu_a x}, f_b likewise with be, f_p = e^{i mu_p x} (up to one constant). Checked to 1e-38 for k = 2,..,5 (elem_d2.py).
Every V with deg P_a = deg P_b = 1 occurs: with P_a = z-p, P_b = z-p', u = p+i d_a log Delta(i mu), u' = p'+i d_b log Delta(i mu) the Wronskian polynomial is (z-u)(z-u')-(mu_a-mu_b)^{-2}; so u+u' and uu' are given by t_1, t_2, and
the two orders of (u,u') are the two signs of g. Hence **(3.1) and (W) are proved without [MTV], [KMT] for d <= 2 and all k, and for all d, k if only one P_j is not constant.**

(d) *A structural check for all k, d.* C(X) commutes with the Gaudin Hamiltonians H_s = iM^{(s)} + sum_{r != s}P_{sr}/(t_s-t_r) (P_{sr} = flip, t_s different). Proof: the Haar measure is invariant under A -> e^{eZ}Ae^{-eZ}; put
Z = E_{ij}, multiply by E_{ji} in the slot s and sum: int e^{i tr(MA)}{ i[A^{(s)},M^{(s)}]prod_{r != s}(A^{(r)}-t_r) + sum_{r != s}[P_{sr},A^{(r)}]prod_{r' != r,s}(A^{(r')}-t_{r'}) }dU = 0. This is int e^{i tr(MA)}[tensor(A-t),H_s]dU,
because [(A^{(s)}-t_s)(A^{(r)}-t_r),P_{sr}] = (t_s-t_r)(A^{(s)}-A^{(r)})P_{sr} = (t_s-t_r)[P_{sr},A^{(r)}]. For generic data the H_s have a simple joint spectrum, so all C(X) have common eigenvectors which do not depend on X. The black boxes
are needed only for the statement that the eigenvalue is a determinant of a space V and that every V occurs. This statement was checked numerically for k = 2, d <= 4 and k = 3, d <= 3 (op_check.py, op_rep.py, also double, threefold
and fourfold zeros; defect <= 1e-9).

(e) *Tests of (W).* 57 590 random cases k = 2,3,4; maximisation over all parameters (the supremum 1 is approached only when all x_l come together); real, double, equal, clustered zeros with x_l at distance 1e-3 from them; degrees up to
20 (about 11 800 cases, largest ratio 0.992). No violation. The apparent violations of one run were traced to inexact fourfold zeros and disappear in 60 digits.

### 3.2 Lemma J: why the exponential loss does not appear

For k = 2 it is two lines: det(f(x);f(b)) = (b-x)lambda(x,b), so D_1 = beta lambda(a,b) and D_0 = -d/dx det(f(x);f(b))|_{x=a} = lambda(a,b)-beta d_x lambda(a,b). With A = xP+b(1-P), P = P^* a projection of rank one, d_x acts on
e^{i tr(MA)}prod(A-t_s) as i tr(MP), at most mu_*, and as sum_s P^{(s)}prod_{r != s}, of norm at most (sum 1/m_s)prod m_s. So |D_0| <= prod m_s(1+|beta|(mu_*+sum 1/m_s)) <= |beta|L prod m_s.
For k >= 3 one could extract the coefficient that belongs to D_l from the values at diagonal Y (multiply by the Vandermonde determinant, compare coefficients), but this gives an alternating sum with up to (k-1)! terms and
would lose the factor 1/(k-1-l)! which is needed below. The text avoids this: Phi(Y) = det(beta-Y)<C((a+Y)+(b))v,v> is a class function, Phi = sum c_lambda s_lambda, and |c_{(1^r)}| = l!|D_l|, r = k-1-l. I recomputed: Taylor at a gives Phi(diag y) =
prod_{j<k}j! sum_lambda s_lambda(y)B_lambda/prod m_p!; for (1^r) {m_p} = {0..k-1}\{l}, so the factor is l!. The mixed derivative along E_{i,pi(i)}, i <= r, of c_lambda s_lambda is c_lambda chi^lambda(pi), hence the alternating sum over
pi is r!c_{(1^r)}. Only r <= k-1 derivatives fall on the integrand, each costs one of beta^{-1}, mu_*, sum_s 1/m_s, and the alternating sums are bounded without a factorial loss: the weight of (j,q,p) is
r!/(r-j)! binom(r-j,q)^2 |beta|^{-j}mu_*^q(sum 1/m_s)^p, whose sum is at most (2mu_*+2sum 1/m_s+r/|beta|)^r. The factor 1/(k-1-l)! in the final bound is essential: it gives (ex/m)^m instead of x^m in Proposition P, and this is why
k log(n/k) and not k log n appears in M2 (needed for k = o(n), k > n/log n). Test: 16 000 cases, k = 2..5, quotient <= 1, equality for l = k-1.

### 3.3 Exponent and constant in M1, M2

Let I = [0,1], |q(b)| = max. The factor (|I|/|E|)^{...} comes from one place only: prod_s max(1,|b-t_s|/|a-t_s|) <= A^d with A = 4/((1-eta)delta), d = nu-k. The set of the a in I that violate it has measure < (1-eta)delta by
Polya's inequality for the REAL points t_s' (projection of t_s to I), because the factors with |b-t_s| <= |a-t_s| are not lost but estimated by |a-t_s| <= 1. The doubling condition removes a set of measure <= eta delta. So a point a in E
with both properties exists for EVERY measurable E with |E| = delta; nothing else about E is used (no gaps, no density). All other factors are exp(w) and (e(S+4nu)/((k-1)rho))^{k-1}, independent of E except through delta. So the
exponent is nu-k <= n-1, the constant is 4/(1-eta), and with eta = sqrt(k/n) the total loss is exp(3 sqrt(kn)+3k log(C_2(s+4)n/(k delta))) = e^{o(n)} exactly under the three conditions named after M2. The zeros t_s depend on q and on
the frequencies, but no property of them is used; hence the uniformity. The spread enters only through S rho log(e/rho) and S/rho.

### 3.4 M3, M4, M5: the critical places

*M3.* The danger is a circle: rho_0 depends on G, G on R, and R must satisfy (8.2): RG kappa rho_0 >= 2pi. With rho_0 = c eta delta/(kG log(ekG/(eta delta))) the scale G cancels except in the logarithm, and log(ekG/(eta delta)) <= k log R
for every possible G <= nR^{k-1}. So R = (C_4k^2n/(kappa eta delta))^2 works for all i at once; kappa depends on k, eta, delta only. The absorption: 4kappa sqrt(2k)(316/theta)^{k-1} = 1/2. The bound |q_g(a)| <= A_k holds on a set E_1 of measure
>= (1-eta/2)delta that is the same for all g, and M1 is applied to each q_g on E_1; the possible size e^{Ck^2} of the scales enters only to the power k-1, which gives k^3. Correct.

*M4, frequencies outside the K groups.* They are not moved. After the replacement the list Lambda' consists of the <= kappa_0n exceptional frequencies (kept as points) and of K points of multiplicity n_g+e; so Lambda' has at most
kappa_0n+K different elements and M2 applies with the loss exp(n[6 sqrt(kappa_0)+6kappa_0 log(C(s_0+4)/(kappa_0 delta_0))]). They cost nothing else, their position in the bounded spread is arbitrary. The price of the replacement is
the enlarged degree n' = n+Ke, i.e. (4/delta)^{Ke}; therefore eps_1 ~ eps/(K log(4/delta_0)) must be chosen before kappa_1, and the error T_n = exp(-n[eps_1 log(3/kappa_1)-C]) beats F <= e^{Cn} only because kappa_1 may
depend on K. The order "kappa_0, then K, then kappa_1" is the right one for atomic limits: choose finitely many atoms of mass > 1-kappa_0/2 first. A limit measure with infinitely many atoms is covered. A continuous part of mass
> kappa_0 is not.

*M5.* Lemma 9A.1 says that Polya's bound 4|I|/A cannot be attained up to 1-c_0 if A <= 4/delta_0. Own check of the reason: if the t_s are not near the end points, max(|a-t_s|,|b-t_s|) is smaller than |I| on average (gain e^{-g});
if they are, the set lies in two end pieces of total length about 2|I|/A. For Chebyshev zeros on an end interval and b = the other end the measure is at least (A/(A+1))^2 4|I|/A - o(1) as d -> infinity, so c_0 <= 1-(1+delta_0/4)^{-2}, and c_0 -> 0 as
delta_0 -> 0 is unavoidable. Test (lem9A.py, hill climbing over t_s, b; d = 4, 12): the
largest value of A|X|/(4|I|) found is 0.459, 0.621, 0.745, 0.849 for A = 2, 4, 8, 20. The gain is used once, in A, and all losses are made <= e^{c_1n/4} by rho and kappa_*. Correct.

### 3.5 Two free improvements (own remark; elementary, but not audited by anybody else)

Lemma 9A.1 also removes the factor e^{eps n} from M3 and M4 for |E| >= delta_0|I|.

*M3 with the exact constant 4.* For every k and delta_0 there is n_0 such that for n >= n_0, every list of n real numbers with at most k different elements (any spread) and |E| >= delta_0|I|: sup_I|q| <= (4|I|/|E|)^{n-1}sup_E|q|. (Also for
k <= c(delta_0)n^{1/3}.) Proof: let c_0 belong to delta_0/2 in Lemma 9A.1 and put eta = c_0/8 in Section 8. In "End" use M1 in the form of Section 9A on E_1, where |E_1| >= (1-eta/2)delta >= delta_0/2. The base is
(1-c_0/2)4/((1-eta)|E_1|) <= (1-c_0/2)/(1-3c_0/16) * 4/delta <= (1-5c_0/16)4/delta, because (1-5c_0/16)(1-3c_0/16) >= 1-c_0/2. The other factors are k A_k exp(C(k^2 log n+k^3 log(C/(eta delta_0)))), which is smaller than (1-5c_0/16)^{-(n-1)}
for large n.

*M4 with the exact constant 4.* Apply M5 (with s_0, delta_0) instead of M2 to q' in Section 9: kappa_0 = kappa_*/2, and eps_1 with K eps_1 log(4/delta_0) <= c/4. Then F = e^{-cn'}(4/delta)^{n'-1} <= C_K e^{-cn/2}(4/delta)^{n-1}, and M <= 2F.
So a sequence of lists with bounded normalised spread and atomic limit measures satisfies sup_I|q| <= (4|I|/|E|)^{n-1}sup_E|q| for |E| >= delta_0|I| and n >= n_0 (n_0 depends on the sequence and on delta_0).

## 4. What remains of N129; novelty and credit

**4.1 What remains.** The source asks for the best constant A in (*). For two intervals it is 4 (sheet). For measurable sets the question is whether limsup A_n^meas = 4 (known: between 4 and 21), and by the sheet it is enough to prove
(T4), sup_I|q| <= (4|I|/|E|)^{n-1}e^{o(n)}sup_E|q|, uniformly for ratios |E|/|I| in a fixed interval [delta_0,1]. The theorems W, M1–M5 do not answer this question; they settle it for lists with few different frequencies. Settled now:
(i) for all lists: very small ratios with 4+eta (sheet), ratios >= delta_1, sets with density >= 0.55 in all intervals of length >= r_2|I|, at most two intervals with |E| >= (3/4)|I| (statements of the C2 text, subject to its own
audit); (ii) for all sets E: lists whose gaps > 2.19/|I| have total length o(n/|I|), progressions, products of two-term factors (sheet); lists with spread <= s_0n/|I| and at most kappa_*(s_0,delta_0)n different frequencies (M5), k = o(n) different
frequencies and log(2+s) = o(n/k) (M2), k = o(n^{1/3}) without condition on the spread (M3), atomic limit distributions (M4). In particular the case that the sheet calls the simplest open one (two groups of about n/2 frequencies at a
distance comparable with n/|I|) is settled if the groups have diameter o(n/|I|). **Open:** (T4) for sets E with macroscopic gaps and intermediate ratio, and lists that have at the same time more than kappa_*n different frequencies, a
positive proportion of gaps > 2.19/|I|, and a limit distribution with a continuous part; the first test cases are a perturbed progression with step h, h|I| > 2.19, two such blocks at a distance ~ n/|I|, and random simple frequencies,
with E = two short intervals. There the loss (..)^{k-1} of Theorem W is itself exponential in n, and if
neighbouring frequencies are grouped, the components are exponential sums whose Wronskian has infinitely many zeros; so a new idea is needed. Also open: the technical range n^{1/3} <~ k = o(n) with
spread > e^{cn/k}n/|I|, and the exact values A_n^meas (n >= 3) and the question sup_n A_n^meas = 4, about which M1–M5 say nothing because they have a factor e^{o(n)} or need n >= n_0.

**4.2 Novelty and credit** (search of about 40 minutes). No statement with the constant 4 for exponential sums on measurable sets, for few different frequencies or in general, was found: Nazarov 1993 (316), Friedland–Yomdin 2013,
Friedland arXiv:2606.24823 (absolute constant, no sharpness claimed), Zhang arXiv:2607.10501 (intervals), Brudnyi 2001 (constants depending on k, m), Tijdeman 1971 and Balkema–Tijdeman 1973 (zeros and coefficients). The preprints of
December 2026 on clustered exponentials concern Gram operators, not this inequality. Theorem W was not found either. Its operator side (T_lambda, commutation, determinant structure) belongs to Alexandrov–Leurent–Tsuboi–Zabrodin,
Mukhin–Tarasov–Varchenko and Karp–Mukhin–Tarasov; new are the unitary integral (3.1), its norm bound and the use for a Remez inequality. A bound of det f_i(x_j) by |Delta(x)|/prod j! times sup|Wr| was asked for general smooth functions by
D. Serre (MathOverflow 277771, 2017). It is false in general (cosh, sinh), and so is (W) for real exponents: the reality of the frequencies is essential and is used exactly once, in |e^{i tr(MA)}| = 1.

## Appendix. Working log (Pacific time)
[03:04] Papers read: Karp-Mukhin-Tarasov arXiv v2 (Thm 2.5, Lemma 2.6, Cor. 2.7, Thm 4.1), Mukhin-Tarasov-Varchenko arXiv:0801.3120 (Thm 7.1). KMT Thm 2.5 is stated for all h_1..h_N, z_1..z_n in C; MTV Thm 7.1 needs DISTINCT K_1..K_N (true here: mu_j different) and distinct b_s with modules L_lambda(s)(b_s) (this covers repeated zeros). No reality or positivity is used in either statement.
[03:04] (W) tested with own code (w_test.py, w_opt.py): 57 590 random cases k = 2,3,4, degrees 0..3: largest ratio 1 - 7e-12 (k=2), 0.9999993 (k=3), 0.9999955 (k=4). Direct maximisation (BFGS over mu, coefficients, x; k = 2,3): the ratio tends to 1 only when all x_l come together, never above 1.
[03:08] Prescribed zeros (w_real.py; inverse Wronski problem solved by Newton, several V per t; x_l within 1e-3..1 of real t_s): t_s real / double / all equal / clustered / complex, k = 2,3,4: all ratios < 1. Two flagged values > 1 (fourfold zero, degrees (2,2)) are an artefact: the numerical V had its zeros 1e-3 away from t; with the true zeros the ratio is 0.77, and with exact fourfold zeros (all three types of V, 60 digits, 12 000 cases) it is < 1 (w_fourfold.py).
[03:08] Formula (3.1) checked with own spectral quadrature over the flag manifold (op_check.py), k = 2 (d = 2,3,4) and k = 3 (d = 2,3), complex t_s: ONE vector v satisfies C(diag x)v = lambda(x)v and C(diag y)v = lambda(y)v with lambda = prod j! det f_i(x_j)/Delta(x); defect 4e-16 .. 1e-9, second singular value > 0.1.
[03:15] (3.1) with repeated real zeros (op_rep.py): V=(z-t)V0 (k=2 double, k=3 threefold zero), V=(z-t)^2V0 (k=2 fourfold: the eigenspace has dimension 2, harmless), exponents (0,3): common vector exists, defect <= 2e-15.
[03:15] Lemma J = Lemma 4.1 tested (lemJ.py, 40 digits, 4 000 cases for each k = 2,3,4,5, degrees 0..3, frequencies and |beta| over 3 decades): largest quotient 1.0000 for l = k-1 (equality, as it must be), 0.9989 for k = 2, l = 0, and <= 0.50 for l < k-1, k >= 3. No violation. Proof read line by line: correct (own derivation in Section 3).
[03:15] Line-by-line reading of Sections 5-9 done once: no gap found so far; second reading and literature search next.
[03:16] Black boxes, details: (i) IMRN 2025, issue 15, rnaf235 (published 1 August 2025) exists, same title/abstract as arXiv v2; the theorem number 4.1 is that of arXiv v2 (journal text not accessible). (ii) Repeated zeros: (C^k)(b)^{tensor m} is the evaluation module of (C^k)^{tensor m}, hence a direct sum of L_lambda(b); so MTV Thm 7.1(v) for the modules tensor L_{lambda(s)}(b_s) gives an eigenspace inside (C^k)^{tensor d} for every V. (iii) For d = 1 and EVERY k formula (3.1) is elementary (derivative of the HCIZ formula in mu_j), own computation, see Section 3.
[03:16] Literature (web, 25 min so far): no statement with the constant 4 for exponential sums on measurable sets, none for few different frequencies (Friedland-Yomdin 2013, Friedland 2026, Zhang 2026, Brudnyi 2001, Erdelyi, Kroo looked at through search). Related: Alexandrov-Leurent-Tsuboi-Zabrodin (arXiv:1306.1111, master T-operator (4.1)) = origin of T_lambda, should be cited; MathOverflow 277771 (D. Serre 2017) asks for a bound of det f_i(x_j) by Vandermonde times sup|Wronskian| (false for general functions; (W) is a true version for real frequencies).
[03:25] New frozen version n129_M2_audit_version.md (md5 1e27d451d0295fe12bbcaf90a794c885): diff against the first version = Theorem M5 in Section 1, Section 9A (Lemma 9A.1 + proof of M5), status line, one sentence of Section 11. Nothing else changed.
[03:25] Second reading of Sections 5-9 with all constants recomputed: Prop. P, Lemmas 6.1, 6.2, Theorems M1, M2, M3, M4 correct. Checked numbers: (1/pi) int log(1+|t|)/(1+t^2) = 0.9297 < 1; log 4 + log(1+4 sqrt 2) + 0.93 = 4.21 < 5; 4e^{0.9297} = 10.14 < 11; A(1+2 log(1/A)) <= 1.213 < 1.3; e+1 = 3.72 < 4.
[03:26] (W) for large degrees (w_large.py): k=2 degrees (15,15),(20,8),(19,19), k=3 (8,8,8), k=4 (5,5,5,5), real/complex zeros near I, x_l near Re t_s: largest ratio 0.9918 (count corrected at the end of the run: about 11 800 cases).
[03:26] Direct test of the final inequality (growth_test.py: |E|K_E(b,b) with 1100 bits, n = 30, k = 2,3 clusters, E up to 3 intervals): the rate minus log(4/delta) is always negative.
[03:42] Hill climbing at fixed delta = 0.10, 0.25, 0.50 (growth_climb.py: 6 seeds x 4 starts, 2 or 3 clusters, E = up to 3 intervals, b free, n = 30, 3 200 bits): every run ends at the polynomial case (all frequencies equal, E = end interval of I, b = the other end): rate minus log(4/delta) = -0.0596, -0.1461, -0.3233, equal to the value for polynomials to all digits shown. So no example against M2, and a visible room at fixed delta (consistent with M5).
[03:42] First reading of Section 9A: Lemma 9A.1 and Theorem M5 correct (details in the table).
[03:44] Independent of the black boxes: (3.1) proved by hand for d <= 2 and all k, and for V with one non-constant P_j (all d, k); checked to 1e-38 for k = 2..5 (elem_d2.py). C(X) commutes with the Gaudin Hamiltonians for all k, d (hand proof, comm_check.py).
[03:44] Literature closed (about 40 min in total): Tijdeman 1971, Balkema-Tijdeman 1973 treat sums with multiplicities (zeros, coefficients), no constant 4, no measurable sets.
[04:04] Lemma 9A.1 tested numerically (lem9A.py, 3 seeds; the case A = 80, d = 12 was stopped): always below 1, largest 0.849 at A = 20. Report assembled.
