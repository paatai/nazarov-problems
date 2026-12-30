Curated by Paata Ivanisvili

# N130, constructor B (loss exp(C(ab)^{1/2})): hostile audit

Audited text: `n130_4B_audit_version.md` (md5 49726a9a8794435c8b5a3f5fbac7e218, checked). Claims: Theorems B, C, Corollary D.
Started: Wednesday 30 December 2026, 03:04 PT. Finished: Wednesday 30 December 2026, 03:29 PT.

## Verdict

| claim | verdict |
|---|---|
| Theorem C (clean corners, loss exp(-C_1(1+(ab)^{1/2}))) | **VALID** |
| Theorem B (both forms, (1+A(M))(1+B(M)) >= c_* log^2 M) | **VALID** |
| Corollary D (1/p + 1/q < 2) | **VALID** |
| Lemmas 1-4, 6, 9, Propositions 5, 7, 8 | VALID |

No fatal error and no error that has to be fixed in the statements or in the logic. One completion is recommended (a self-contained proof of the corona theorem that is used; the complete text is in 5.1 and 7.1), the other items in Section 7 are cosmetic. Questions (a), (b), (c) of the sheet stay open (Section 10).

## 0. What I read and what I did not read
* Read: the audited text, `blind_inputs/n130_4B_blind_statements.md`, `briefs/CHECK_BRIEF.md`, `briefs/OWN_VM_RULES.md`, the sheet `problems/N130-*/problem.tex`.
* The sheet in my checkout is newer than the task: it already contains Theorem B, calls it verified and gives an outline of the proof (which I read; it agrees with the audited text). The verdict below does not use this.
* Not opened: all other reports on this target, i.e. `targets/one-sided-distribution-4B/` (`AUDIT.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`) and in this folder `n130_B_*`, `n130_4B_blind_*`, `n130_AUDIT_paper_*`, `n130_U_*`; also not constructor A's text.
* After this verdict was saved (03:28 PT) I compared the audited text with the present `targets/one-sided-distribution-4B/constructor_B.md` (md5 f9ccc1c55b6bd5ac06c41a560e38f839). The statements and proofs of Theorems B, C and Corollary D (Sections 1-7) are the same up to inserted notes, so the verdict applies to it as well; different are the remark after Corollary D and parts of Sections 9 and 10. The notes mention results of another audit. The verdict was not changed; the credit in 7.6 I learned from there and checked in the source.

## 1. External input: the corona theorem (2.6)

**Source checked.** T. T. Trent, J. Funct. Anal. 189 (2002), 267-282, Theorem A (text read): if F = [f_ij] is an n x m matrix of functions of H^infinity(D), n <= m finite, eps^2 I <= F(z)F(z)^* <= I in D, 0 < eps^2 < 1/e, then T_F T_F^* >= { 2C eps^{-n-1} ln eps^{-2n} }^{-2} I on H^2, C = 2 e^{1/2} + 2 (2^{1/2}) e. So for n = 1 every Psi in H^2 is F v with ||v|| <= 2C eps^{-2} ln(eps^{-2}) ||Psi||, and 2C = 21.97. The author states that the bound does not depend on m and that m = infinity follows by a routine argument; for n = 1 it is Uchiyama's bound (preprint 1980).
* The quotation in (2.6) is correct: constant 22, the condition delta^2 < 1/e, *H^2 version* (this is what is used), independence of the number of functions. 22 d^{-2} log d^{-2} <= 17 d^{-3} holds because 44 (log x)/x <= 44/e = 16.2.
* delta^2 = (1/2)e^{-m/32} < 1/e holds for m >= 10 (0.3658 < 0.3679; tight but true).
* What is *not* in the printed theorem: infinitely many functions, a Hilbert space L^2(dL), the half-plane. This passage is only referred to ("(1.5) of constructor A's text").
* A *printed* theorem for countably many functions: R. G. Douglas, S. G. Krantz, E. T. Sawyer, S. Treil, B. D. Wick, A history of the corona problem (2014), Section 3.5, Theorem 5 (Rosenblum 1980; Tolokonnikov 1980/81), text read: if f_k in H^infinity(D), k in N, and delta <= (sum |f_k(z)|^2)^{1/2} <= 1 in D, then there are g_k in H^infinity with sum f_k g_k = 1 and (sum |g_k|^2)^{1/2} <= C delta^{-4}; Uchiyama (unpublished) has C delta^{-2} log(1/delta). With v_k = g_k Psi this gives the H^2 version. The exponent 4 is enough here with the same c_0 (end of 5.1).
* To be independent of all this I wrote a complete proof of what is needed (5.1), with the constant 18 delta^{-4}.

## 2. Table of steps, part 1 (Sections 2-4 of the text)

| step | what I checked | result |
|---|---|---|
| conventions, (2.1) | sign of frequencies / half-planes; f# = conj(f^), (f#)^ = conj(f); both equalities of (2.1) recomputed | correct |
| (2.2)-(2.5) | duality with H^2(C_+); Jensen with weight on B; modulus of the outer function, \|phi\| = exp(-m + m arg z/pi) | correct |
| (2.6) | source read, see Section 1; own proof 5.1 | correct; own proof makes it independent of the source |
| Lemma 1 | covering with overlap <= 2; tail sum 4c_d/pi + 16c_d/pi = 20c_d/pi = 0.0637 < 0.07; only intervals containing x_0 are used | correct |
| Lemma 2 | arcs near 0, infinity and near the end points of J (int A(r)dr/r < infinity gives r_n, R_n); w needs to be bounded only on the sector; vertex of the triangle is an interior point | correct |
| Lemma 3 | mean of log\|Q\| = 0, so q_0 = 1; measure of the image of Sigma' on the circle <= L\|Sigma'\|; \|Q\| <= e^{2 sigma m}; shifts u(x-kL), k >= 1, go to the *right*, so R_+ is preserved; Fejer means | correct |
| Lemma 4 | substitution s = kL; W(s) = sum of 1/k over r/2 <= k <= r is <= 1 for r < 2 and <= 2/r + log 2 for r >= 2; the bound holds for *every* z in C_+ (needed for the corona theorem) | correct |
| Prop. 5, Step 1 | identity (4.1); support of U_L g_b - g_b in e_L u R_+; norms 4e^{m/64}, 2e^{-63m/64}, 3e^{-63m/64} | correct |
| Prop. 5, Step 2 | F(z) in L^2(dL/L_0) is measurable in L ({(L,t): t in e_L} is a countable union of Borel sets), analytic, \|F\| <= 1; Markov: omega_z(e_L) <= 1/64 for at least half of the L; \|F\|^2 >= (1/2)e^{-m/32}; boundary values of v (H-valued H^2 function) | correct |
| Prop. 5, Step 3 | Fubini; for a.e. L the term with P_+G_L vanishes (no joint measurability of G_L is needed: the inequality is used for each fixed L); \|phi O_L\| <= e^{-m} on e_L u R_+; 49*9 = 441 | correct |
| Prop. 5, Step 4 | h = P_+(g phi) is tiny on R \ E' (also on R_+, because \|phi\| = e^{-m} there); \|1/phi\| <= e^{m/4} on the sector; exponent 0.93*15/16 - 1/4 = 0.6219 | correct |
| Prop. 5, degenerate cases | \|Sigma'\| = 0 or \|E'\| = 0; 0 not in U(E') is used only in Step 4 | correct |

## 3. Table of steps, part 2 (Sections 5-7 of the text)

| step | what I checked | result |
|---|---|---|
| Lemma 6 (transfer) | v = f 1_{x>0}, v^ in H^2(C_-), v^ = f^ - u^ is tiny on R_- \ Sigma; test functions psi on R_- have psi-check in H^2(C_-); contour xi = -s-is; harmonic measure 1/4 + 0.07; the translated Sigma may contain positive numbers (they lie in B anyway) | correct |
| Prop. 7, Steps 1, 2 | f_1 = f 1_{x>T'} + P_{<S}u'; f_1^ = f^ below S; P_{<S'}f_1 = P_{<S'}f; f_2^ = f^ 1_{(S',S)} below S; on x < T the term P_{<S'}f is small by the *second* half of S(T,S';m), Step 1 uses the *first* half of S(T',S;m) | correct (also checked in Z_N, error 7e-16) |
| Prop. 7, Steps 3-5 | U(E') in U(E); Prop. 5 with m - log 3 >= 10; P_{<S}(h 1_{x<T}) = -P_{<S}(h 1_{x>T}) and h = -P_{<S}u' for x > T; exponents 0.6 and 0.68*0.6 = 0.408 > 1/3; T' or S' = -infinity allowed | correct |
| Prop. 8 | smoothing depth eta = 20b: harmonic measure <= 2/(20 pi) = 0.032 < 0.05; growth 2 pi eta K_0 l = 800 pi b l = 2513 b l <= m/10; both end points of J are sparse, (d,infinity) costs <= 0.016; exponent 0.91*0.95 - 0.1 = 0.7645; (b) by symmetry, with a in place of b | correct |
| Lemma 9 | see 5.4; also simulated with exact arithmetic (3000 random sets on many scales, 3226 dense steps): no violation, N/(2a/alpha_0+1) <= 0.82 | correct |
| Theorem C, induction | see 5.5 | correct |
| Theorem C, choice of C_1 | 3^{-N-N'} >= exp(-1125(ab)^{1/2} - 2.2); M_* >= m_0 + 6*10^6 ab follows from M >= exp(C_1(1+(ab)^{1/2})) for C_1 large | correct |
| Theorem C, decomposition | all five assertions; in fact g = P_{>=S}(f 1_{x>T}), so even \|\|g\|\| <= 1 | correct |
| Theorem B, second form | see 5.6 | correct |
| Theorem B, first form | (1+a_k)(1+b_k) <= 2a_k b_k for large k; 2C_*^{-2} = (2/9)c_* < c_*/2; the case alpha_f + beta_f = 0 is included | correct |
| Corollary D | f* <= Phi (Phi decreasing); a_k = k^{1/p}, b_k = k^{1/q}, theta = (1/p+1/q)/2 < 1; Phi = +infinity near 0 does no harm | correct |

**Order of the constants (no circle):** c_d, c_e, K_0, c_0 (numbers) -> C (maximal theorem, corona) -> m_0 -> C_1 -> c_* = (4C_1)^{-2}, C_* = 12 C_1. None of them depends on f, E, Sigma, a, b, M.

## 4. The points that I was asked to attack, in short

1. *Corona theorem.* Quoted correctly (Trent 2002, Theorem A for one row, constant 2C = 21.97, H^2 version, independent of the number of functions). Infinitely many functions and the half-plane are "routine" in that source (a printed statement for countably many functions is given in Section 1); a complete proof with the bound 18 delta^{-4} is in 5.1 and suffices with the same c_0.
2. *Cutting at sparse points.* They exist in every interval of length 200a, for every E of measure at most a; at most 2a/alpha_0 + 1 pieces; |E_i||Sigma_j| <= alpha_0 beta_0 = c_0 for the scattered pieces, and the dense intervals are crossed without such a bound (5.4).
3. *Induction over the corners.* The loss is 3^{-(N+N')}, N+N' <= 1024(ab)^{1/2}+2: it is really the square root, because the depth of the recursion counts and not the number of corners (5.5).
4. *Unbounded pieces near -infinity.* No separate argument is needed: Prop. 5 assumes only finite measure, and the corners at -infinity are trivially clean (5.4, last item).
5. *Theorem C to Theorem B, Corollary D.* liminf, the choice a = 1+A(M), b = 1+B(M), and f not 0 are used correctly (5.6, Section 3).
6. *Examples.* No counterexample; all known examples have a product of order at least M (Section 6).

## 5. Decisive points, own derivations

### 5.1 The corona theorem with a power bound, any number of functions (own proof, replaces the quotation)

**Proposition Q.** Let H be a separable Hilbert space, a.b = sum a_k b_k in a fixed orthonormal basis, F: D -> H analytic, delta <= |F| <= 1. For every Psi in H^2(D) there is v in H^2(D;H) with F.v = Psi and ||v|| <= 18 delta^{-4} ||Psi||.

*Proof.* First let F, Psi be analytic near the closed disc. Put dmu = (2/pi) log(1/|z|) dA. Green: int_T u dm = u(0) + int_D (d dbar u) dmu.
(i) int |u'|^2 dmu <= ||u||^2 for analytic Hilbert space valued u (use |u|^2).
(ii) int |F'|^2 |u|^2 dmu <= 4||u||^2, since F' (x) u = (F (x) u)' - F (x) u' and (i) holds for F (x) u and for u.
Let Phi = conj(F)/|F|^2 and G = |F|^{-4} ( conj(F') (x) conj(F) - conj(F) (x) conj(F') ), an antisymmetric matrix (G_jk). Then:
* G F = dbar Phi (matrix times vector; direct computation), F.Phi = 1;
* |G| <= 2^{1/2} |F'| |F|^{-3} (Hilbert-Schmidt norm);
* the bracket in G is antiholomorphic, so dG = -2 |F|^{-2} (F'.conj(F)) G and |dG| <= 2 (2^{1/2}) |F'|^2 |F|^{-4}.

Let B_0 be a smooth antisymmetric solution of dbar B_0 = Psi G. For a matrix valued polynomial h with h(0) = 0,
int_T B_0.h dm = int_D d( Psi G.h ) dmu = int ( Psi' G.h + Psi (dG).h + Psi G.h' ) dmu.
By (i), (ii) and Cauchy-Schwarz the modulus is at most (2 + 8 delta^{-1} + 2) 2^{1/2} delta^{-3} ||Psi|| ||h|| <= 17 delta^{-4} ||Psi|| ||h||.
By duality there is A in H^2(D; Hilbert-Schmidt), which may be taken antisymmetric, with ||B_0 - A||_{L^2(T)} <= 17 delta^{-4} ||Psi||. Put B = B_0 - A and v = Psi Phi - B F. Then dbar v = Psi dbar Phi - Psi G F = 0, F.v = Psi - F.(BF) = Psi by antisymmetry, and ||v|| <= (delta^{-1} + 17 delta^{-4}) ||Psi||.
General F, Psi: apply this to F(rz), Psi(rz) and take a weak limit r -> 1 (F(rz) -> F(z) in norm, v_r(z) -> v(z) weakly). Half-plane: u -> pi^{-1/2} (z+i)^{-1} u((z-i)/(z+i)) is an isometry of H^2(D) onto H^2(C_+) which commutes with the multiplication by F. For H = L^2(dL/L_0) take a basis of real functions; then F.v = int F_L v_L dL/L_0. QED

**With this bound Proposition 5 stays true with the same c_0 = 2^{-16}.** delta^{-4} = 4 e^{m/16}, so K = 72 e^{4m/64}; Step 3 gives ||P_-(g phi)|| <= 648 e^{-59m/64}; Step 4 with lambda = 59m/64 gives the exponent 0.93*59/64 - 1/4 = 0.607 > 0.6. (Any power delta^{-k} with k <= 4.5 works without changing c_0; for larger k one makes c_0 smaller.) The condition delta^2 < 1/e is not needed here.

### 5.2 The one-shot step (Prop. 5): why the number of pieces and scales plays no role

Let g, E', Sigma', m be as in Prop. 5 and dist = distance to H^2(C_+) in L^2(R).
(1) For each period L in (L_0,2L_0), L_0 = c_0^{1/2}/|Sigma'|: G_L = U_L g has almost no negative frequencies, and g - P_+G_L is tiny outside of e_L u R_+. The function phi O_L is bounded by 1 and has modulus <= e^{-m} on e_L u R_+. So dist(phi O_L g) <= eps := 9e^{-63m/64}.
(2) For Psi in H^2(C_+), ||Psi|| <= 1, write Psi = int O_L v_L dL/L_0 (Prop. Q). Then |int phi g Psi dx| <= int |int phi O_L g v_L dx| dL/L_0 <= eps int ||v_L|| dL/L_0 <= eps K_delta. So dist(phi g) <= eps K_delta.
(3) The only place where E' enters K_delta is the lower bound for int |O_L(z)|^2 dL/L_0 at *every* z, and this uses only the mean value 2|E'|/L_0 <= 1/128 of omega_z(e_L). So the constant depends on |E'||Sigma'| only.
(4) The sharp cut at 0 costs e^{m/4} (free half-line seen from the ray) and e^{0.07 lambda} (E' seen from the ray). Total exponent 0.62.
I looked for a leak in (1): the shifts must go into the free half-line. They do (k >= 1). For a two-sided multiplier or for shifts to the left the argument would fail; for the text it is right.

### 5.3 The corner step (Prop. 7), own shorter derivation

Let u' = f 1_{x<T'}, v = P_{>=S'}(f - u'). Assume ||P_{<S}u'|| <= e^{-m} and ||1_{x<T} P_{<S'}f|| <= e^{-m}, T' < T, S' < S.
* Below S: v^ = 1_{(S',S)}(f^ - u'^), so v^ is <= e^{-M} + e^{-m} outside of Sigma' = Sigma n (S',S).
* On x < T: v = f 1_{(T',T)} - P_{<S'}f + P_{<S'}u', so v is <= e^{-M} + 2e^{-m} outside of E' = E n (T',T) (note ||P_{<S'}u'|| <= ||P_{<S}u'||).
* f - v = u' + P_{<S'}f - P_{<S'}u', so || P_{<S}(f 1_{x<T}) - P_{<S}(v 1_{x<T}) || <= 3e^{-m}.
* ||v|| <= 1. If |E'||Sigma'| <= c_0 and T is a sparse point of E, Prop. 5 for v gives ||P_{<S}(f 1_{x<T})|| <= Ce^{-0.6m}.
* If S is a sparse point of Sigma, Lemma 6 gives the second half, ||1_{x<T}P_{<S}f|| <= Ce^{-0.4m}.
So one step needs the *first* half of cleanness at (T',S) and the *second* half at (T,S'), and gives both halves at (T,S). The result agrees with the text; the function v is slightly different from f_2. (Checked numerically in Z_N: the inequality in the third item holds.)

### 5.4 The cutting of E and Sigma (Lemma 9)

* *Do sparse points exist?* U(E) is open, and each component J satisfies (1/100)|J| <= 2|E n J|, so |J| <= 200a. So every closed interval of length 200a contains a point outside of U(E). End points of components are such points. This holds for every measurable E of finite measure, also with infinitely many pieces.
* *How many pieces?* From T_i one goes left until the measure alpha_0 of E is used up (point tau). If tau is not sparse, one adds the two end points of its component (or one, if T_i is the right end point). The last new point is <= tau. So at most two new points per portion alpha_0, the portions are disjoint, and N <= 2a/alpha_0 + 1. No infinite chain is possible, because every portion has the full measure alpha_0 > 0.
* *Bound |E_i||Sigma_j| <= c_0.* Pieces of type (A) have |E_i| <= alpha_0 and |Sigma_j| <= beta_0, alpha_0 beta_0 = c_0. A piece of type (A) may contain whole components of U(E); this does no harm, because Prop. 7 needs only that the *right* end points T_i, S_j are sparse. Pieces of type (B) are crossed by Prop. 8, which needs m >= 3*10^4 b|J|, |J| <= 200a, and no smallness of |E n J|.
* *Unbounded pieces.* The last piece (-infinity,T_{N-1}) is of type (A): |E n (s,T_{N-1})| <= alpha_0 for all s. There u' = 0 and S(-infinity,S;m) is trivial; for i = N-1, j = N'-1 one has v = f and applies Prop. 5 to f itself. Prop. 5 assumes only finite measure, so accumulation of pieces at -infinity is covered.

### 5.5 The induction: is the loss really exp(-C(ab)^{1/2})?

Let m(i,j) be the best level m <= M with S(T_i,S_j;m). Props. 7, 8 say m(i,j) >= (1/3) min( m(i+1,j), m(i,j+1) ) for i < N, j < N', and m = M on the sides i = N, j = N'. So m(i,j) >= 3^{-l(i,j)} M, where l(i,j) = (N-i)+(N'-j)-1 is the length of the *longest path* from (i,j) to the two sides; the number of corners N N' ~ ab does not enter. The two predecessors are used at the same level 3^{1-n}M because both have the same n-1; this is where a loss exp(-C ab) could have been hidden, and it is not there. Depth: N + N' <= 2a/alpha_0 + 2b/beta_0 + 2, minimal under alpha_0 beta_0 = c_0 for alpha_0 = (c_0 a/b)^{1/2}, with the value 1024 (ab)^{1/2} + 2. The loss per step is the factor 3 (0.408 and 0.51 from Props. 7, 8 against 1/3, constants absorbed for m >= m_0). All levels stay >= M_* >= m_0 + 6*10^6 ab, as Props. 5, 7, 8 require. With only E cut (N' = 1, beta_0 = b) one gets 2ab/c_0 steps, i.e. Theorem U; so the square root comes from cutting both sets and from nothing else.

### 5.6 From Theorem C to Theorem B (own derivation, without the test functions kappa)

Let f be not 0, ||f|| <= 1, and (1+A(M_k))(1+B(M_k)) <= c_* log^2 M_k along M_k -> infinity, c_* = (4C_1)^{-2}. With a_k = 1+A(M_k), b_k = 1+B(M_k): the sets E_k, Sigma_k exist (alpha_f, beta_f are nonincreasing, the infimum is attained), a_k, b_k <= log^2 M_k because both are >= 1, C_1(1+(a_k b_k)^{1/2}) <= C_1 + (1/4) log M_k <= (1/2) log M_k once M_k >= e^{4C_1}. So Theorem C applies and M'_k >= M_k^{1/2}. With A_0 = 2000a_k + log M_k, B_0 = 2000b_k + log M_k one gets T_k, S_k -> -infinity, |T_k|, |S_k| <= 3000 log^2 M_k, and ||f - g_k|| -> 0.

Fix X > 0 and put y_k = 1/|S_k| -> 0. For |x| <= X the harmonic measure of (-infinity,T_k) at x + i y_k is at least (1/pi) arctan( y_k/(X+|T_k|) ) >= c/(|S_k|(X+|T_k|)) >= c_X / log^4 M_k. G_k = e^{-2 pi i S_k z} g_k is in H^2(C_+), |G_k| = |g_k| on R, and |g_k| = e^{2 pi |S_k| y}|G_k| at height y. Jensen's inequality (2.4) gives for |x| <= X

  |g_k(x+iy_k)| <= C e^{2 pi} |S_k|^{1/2} exp( - c_X M_k^{1/2} / log^4 M_k ) -> 0 uniformly.

On the other hand g_k(.+iy_k) -> f in L^2(R): the multiplier e^{-2 pi y_k xi} is at most e^{2 pi} on xi > S_k, it tends to 1 pointwise, g_k^ is supported there, and ||g_k^ - f^|| -> 0 (dominated convergence for f^). So f = 0 on (-X,X) for every X. Contradiction. QED

* liminf: "liminf < c_*" gives such a sequence M_k; nothing is needed for the other M.
* a, b: the addition of 1 is used twice: E_k exists with |E_k| <= a_k although A is an infimum, and a_k <= a_k b_k. That T_k -> -infinity comes from the term log M_k in A_0. If A(M) stays bounded (for example f = 0 on R_-), nothing changes.
* f not 0 is used only in the last line. The constant c_* does not depend on f; only the threshold M(f) does.

## 6. Attempts to refute: examples

The proof excludes a counterexample. As an independent test I looked at all examples that I know:

| example | A(M)B(M), or meas(E)meas(Sigma), at level M |
|---|---|
| Gaussians exp(-pi z x^2) | (M/pi) mod(z)/Re z, minimum M/pi. For z = 1: AB/M = 0.270, 0.312, 0.317, 0.3182 for M = 10, 10^2, 10^3, 10^4, and (1+A)(1+B)/log^2 M >= 1.3 there |
| extremal one-sided Morgan functions, exponents p, p' (sheet, item (ii)) | about M/b_2(p), which is >= M/pi |
| residual functions of item (i) of the sheet | at most M/(2 pi^2)(1+o(1)) along a sequence of M; the smallest value that I know |
| lattices sum_k e^{-pi d^2k^2} e^{-pi(x-k)^2/e^2} (many short intervals; computed with 89 to 2256 pieces) | M^2/4 while the pieces are disjoint; a lattice is *worse* than one interval |
| f in H^2, or f = 0 on R_- (one set is empty) | A(M)/M -> infinity, resp. B(M)/M -> infinity: log mod(f) is integrable for harmonic measure, so M omega_i({x<0: mod(f) <= e^{-M/2}}) -> 0 |
| one column (text, Section 9): a part of size e^{-M+L} is hidden in the quadrant | L^3/(2M^2). For a fixed f not 0 one needs L = M - O(1), so about M/2. Compatible with Prop. 5, where the loss is at most 0.4m |

None of them has a product of smaller order than M, which is far above c_* log^2 M (c_* = (4C_1)^{-2} with C_1 > 1000, so c_* < 10^{-7}).

**Numerical attacks** (`n130_4B_audit_hostile_code/`; true functions on R, namely the span of the first n Hermite functions, 260-320 bits; so an example found there would be a real one).
* *Prop. 5.* Largest coefficient of a Gaussian packet inside the quadrant x, xi < 0 under the hypotheses of Prop. 5, for E', Sigma' = 1 interval, 4 or 5 dyadic intervals, 8 lattice intervals, 8 random intervals, meas(E')meas(Sigma') from 0.01 to 2.56, n = 200 and 300, m from 5 to 40. Result: e^{-m+s} with s between -0.35 and 0.55, no growth in m. The proposition claims only e^{-0.6m}, and only for meas(E')meas(Sigma') <= 2^{-16}.
* *Search for good sets.* For given a, b the sets E, Sigma and the function (a part of fixed size at the corner, bounded norm) were optimized alternately, from an interval at 0, dyadic sets and random cells. For (a,b) = (0.6,0.6), (0.8,0.8), (1,1), (1.2,1.2), (1.6,1.6), (2.4,0.6) the best result was always the pair of intervals next to 0, with M = 3.7, 7.1, 11.6, 17.0, 32.0, 18.0, i.e. M/(2 pi^2 ab) = 0.52, 0.56, 0.59, 0.60, 0.63, 0.63. Every one of the 27 runs from the other starts ended with a smaller M.

So I found no example that contradicts (1+A(M))(1+B(M)) >= c log^2 M, and no example with a product of smaller order than M. This says nothing about whether log^2 M is sharp.

## 7. Issues

**Fatal: none. To be fixed (logic or statement of Theorems B, C, Corollary D): none.** The following items are cosmetic or completions.

**7.1 (completion, recommended) Corona theorem.** The theorem as printed in the quoted paper of Trent is for finitely many functions in the disc; the passage to L^2(dL) and to the half-plane is only referred to another file. *Complete text of the fix:* insert Proposition Q with its proof (5.1) instead of (2.6), and in the proof of Prop. 5 replace
* Step 2: "17 delta^{-3} <= 49 e^{3m/64}" by "18 delta^{-4} = 72 e^{m/16}" (delta^2 = (1/2)e^{-m/32}; the remark on delta^2 < 1/e can be deleted);
* Step 3: "49 e^{3m/64}" by "72 e^{m/16}" and "441 e^{-15m/16}" by "648 e^{-59m/64}";
* Step 4: "lambda = 15m/16" by "lambda = 59m/64", "441" by "648", and the last line by "since 0.93*59/64 - 1/4 > 0.607".
Nothing else changes (c_0, Prop. 7, Prop. 8, Theorem C are the same). Shorter alternative: quote the printed theorem for countably many functions (Section 1, bound C delta^{-4}) and add "take an orthonormal basis of L^2(dL/L_0), put v_k = g_k Psi, and use a conformal map"; then the numbers 72 and 648 become absolute constants C and the exponents are the same.

**7.2 (cosmetic) Remark after Corollary D (several dense intervals).** "E is the union of K components of U(E) and of a set of measure at most a_1" is not what is meant (a component of U(E) is much longer than the part of E in it). *Fix:* "Suppose that E is contained in the union of K components J_1,...,J_K of U(E) and of a set of measure at most a_1 (and similarly for Sigma). In Lemma 9 go from T_i to the left until either a part of E \ (J_1 u ... u J_K) of measure alpha_0 is used up, or the right end point of one of the J_k is reached; in the second case take the two end points of J_k as new points. So N <= 2a_1/alpha_0 + 2K + 1." With this the remark is correct; an interval contained in E lies in one component of U(E), so "E consists of K intervals" is the case a_1 = 0. (The present repository version has a different remark here, with the same words "is the union of"; the same correction applies.)

**7.3 (cosmetic) Section 9, first item.** "the product of the measures of the two one-sided exceptional sets is at least c log^2 M" is false as it stands if one of the sets is empty (f = 0 on R_-). *Fix:* "(1+|E|)(1+|Sigma|) >= c log^2 M".

**7.4 (cosmetic) Theorem C.** ||g|| <= 2 can be replaced by ||g|| <= 1, because g = P_{>=S}(f 1_{(T,infinity)}). Then h = f - g = P_{<S}f + P_{>=S}(f 1_{(-infinity,T)}).

**7.5 (cosmetic) Prop. 7** can be shortened with v = P_{>=S'}(f 1_{(T',infinity)}) in place of f_2, see 5.3; Step 4 of the text (the term h) is then not needed.

**7.6 (cosmetic) Credit in (2.6).** "qualitatively to M. Rosenblum (1980) and V. A. Tolokonnikov (1981)" is not accurate. *Fix:* "for countably many functions, with the bound C delta^{-4}, due to M. Rosenblum (1980) and V. A. Tolokonnikov (1980/81); with the bound C delta^{-2} log(1/delta) due to A. Uchiyama (1980, unpublished)".

**Remarks in Section 9 of the text (not used in the proofs).** I checked: the loss C kappa^{1/2} m for |E_i||Sigma_j| = kappa (rays at the angle kappa^{1/2}, sparse points of density kappa) and that (ab/kappa)^{1/2} kappa^{1/2} = (ab)^{1/2}, so a finer cutting gains nothing; the level L = (4M delta Y)^{1/2} and |E||Sigma| = L^3/(2M^2) in the one-column example (saddle point). They are correct as heuristics and are labelled as such.

## 8. The sheet states Theorem C in a stronger form (not in the audited text)

The sheet has T in [-A_0-17a,-A_0], S in [-B_0-17b,-B_0] for *all* A_0, B_0 >= 0. The audited text proves 200a, 200b and A_0 >= 2000a, B_0 >= 2000b. The difference matters only for the sheet, not for Theorem B and Corollary D. I checked the stronger form separately; it is true. The changes:
* Measure density only on the left: U^-(E) = {x : |E n (x-s,x)| > s/17 for some s > 0}. By the rising sun lemma |E n J| = |J|/17 for each component J, so |J| <= 17a. For x_0 outside of U^-(E) the set E n (-infinity,x_0) has harmonic measure at most (1/17)(1/pi+1/2) < 0.049 at x_0-s+is. Prop. 5, Lemma 6 and Prop. 7 use E, Sigma only on the left of the corner, so they hold with 0.049 in place of 0.07 (exponents 0.64, 0.70, 0.42).
* Dense step for J = (0,l), l <= 17a, S = 0 (coordinates of Prop. 8), without |J| <= |beta|/10: use the triangle over (-l,l) in place of the one over J. On (-l,0) the function wH = -e^{2 pi eta x} g^- is tiny. On the right side (from l to il) the harmonic measure of (E n J) u (l,infinity) is <= 0.049 + 1/4; on the left side (from -l to il) that of (0,infinity) is <= 1/2, and H is tiny on R_-. With |w| <= e^{2 pi eta 21 l} <= e^{m/10} one gets ||P_{<S}(f 1_J)|| <= C e^{-0.375m}, and after Lemma 6 e^{-0.26m}. So this step divides m by 4 in place of 3.

## 9. Novelty, credit, what was not checked

**Novelty and credit.** Short search (30 December 2026: one-sided Amrein-Berthier-Nazarov, decay in distribution on half-lines, papers after Kulikov-Nazarov-Sodin): only Nazarov's qualitative one-sided theorem (both sets of finite measure, 1993, section 2.5) was found; Kulikov-Nazarov-Sodin (arXiv 2306.14013, section 1.1) quote it as the known result of this kind, and Malman (arXiv 2310.20188) has decay of a tail, not in distribution. Theorem B contains Nazarov's theorem. The periodic multiplier is Nazarov's; the corona theorem with a power bound is due to Rosenblum, Tolokonnikov, Uchiyama (Trent for the published constant). New in this text: the two halves of S(T,S;m), the transfer lemma, the induction over corners.

**Not checked.** The original of Nazarov 1993 (I used the quotation on the sheet); the other text (constructor A) to which the audited text refers for motivation; the heuristic items of Section 9 of the text beyond what is said in Section 7; numerical values of the absolute constants (they are not claimed).

## 10. Which part of the questions (a), (b), (c) of the sheet does this answer?

None of the three as they are stated. The general request of the sheet ("prove a genuinely quantitative uniqueness theorem in this doubly one-sided setting"), and with it the question of the source ("what happens if the condition is one-sided for both f and f^?"), gets a partial answer without any hypothesis on the exceptional sets (Theorem U was the first one of this kind; this one is stronger). *Question (a)* asks for the factor e^{Cab}, i.e. roughly (1+A(M))(1+B(M)) >= cM; Theorem B gives exp(exp(C(ab)^{1/2})), i.e. c log^2 M. So only a weaker version of (a), with a doubly exponential weight, is proved; it improves the earlier exp(exp(Cab)) (c log M) and is still far from (a). *Questions (b) and (c)*: majorants e^{-Bx^p}, e^{-B'x^q} give only the upper bound A(M)B(M) <= C M^{1/p+1/q}, and this is always much larger than log^2 M. So Theorem B excludes no such pair, whatever the exponents and the constants B, B' are; (b) and (c) stay completely open. What is proved in their direction is Corollary D: the analogue of (c) for the majorants exp(-exp(eps x^p)), exp(-exp(eps x^q)), there with the weaker condition 1/p+1/q < 2 (so for p = q > 1), which contains the analogue of (b) for these majorants. A lower bound M^theta with some theta in (0,1) would be the first step towards (c); the method cannot give it, because every step divides M by a constant and at least 2(ab/c_0)^{1/2} steps are needed. No example is known that shows that log^2 M is sharp.
