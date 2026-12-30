Curated by Paata Ivanisvili

# N130: hostile audit of constructor_6.md and constructor_7.md (Theorems S, T, V, W, Corollary U)

Audited files: `n130_67_audit_version/constructor_6.md` = [C6] (md5 47acd51d8ba1cc2622c330e89f8eefa2), `n130_67_audit_version/constructor_7.md` = [C7] (md5 191cdd3b493e04c51ac1acd5838c8cb6), checksums verified. External facts taken as audited: [C3] = `n130_C3_audit_version.md` (Theorem J, proof of Theorem K), Theorem 1 of `one-sided-distribution-3` (with N134). No other report on [C6], [C7] was read.
Hostile auditor, 30 December 2026, started 14:09 PT, finished 14:54 PT. Status: FINAL.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| [C6] Lemma 1 (small spectrum, small far out, hence small on a half-line) | **VALID**; also in the form with (-Z, infinity) used in [C7] |
| [C6] Lemmas 2, 3 (columns are polynomials in nu for far rows), Lemma 6 (sampling) | **VALID** |
| [C6] Propositions 4, 5, 7, 8 | **VALID** |
| [C6] Theorem S | **VALID WITH FIXES** (one wrong number in Step 3, F1; one line) |
| [C6] Theorem T, Corollary U | **VALID**, given Theorem S, Theorem J, Theorem 1 (N134) |
| [C7] Lemmas 2-6, Propositions 7-12 | **VALID** |
| [C7] Theorem V | **VALID** (independent of N134) |
| [C7] Theorem W | **VALID WITH FIXES** (lambda > 1 is not covered by the proof, F2; one line), given Theorem 1 (N134) |

No gap and no circular argument was found; no counterexample in three numerical models (5.4). All fixes are written out in Section 6. Section 7 contains strengthenings with proofs (mine, not audited): the condition on X can be dropped in all theorems (7.2, 7.3); in Theorem W the bound M^{1/4} can be replaced by M/log^6 M if the number of pieces, K and 1/lambda are bounded (E1).

## 1. Order of the constants, uniformity

**[C6].** sigma -> delta (absolute, from [C3]), delta' = delta/20 -> Lambda = 120 pi e^{91} sigma -> R_1 in [3 sigma/delta', 6 sigma/delta'] -> C_3 = 14 Lambda sigma/delta' -> c_*(sigma) = min(1/(440 C_3), 1/(20800 sigma^2)) -> c(sigma) = c_*(2 sigma)/2 -> M_0(sigma) -> then M, r_0 >= M^3, f, E, Sigma, X. k = ceil(M/30), n = ceil(2M) depend on M only. No constant depends on nu, D, r_0, X or f.
**[C7].** delta' = e^{-130}, A' = e^{120} (absolute) -> Lambda, C_3 -> c(sigma) = 1/(2*10^6 C_3) -> M_0(sigma) -> M -> lambda, R >= (M/lambda)^4, b = 64N/lambda, X. The factors C_M are powers of M. The width b cancels in every estimate: norm(Phi)^2 b <= N^2 in Lemma 3, b * b^{-1/2} * b^{-1/2} in Prop. 12(ii), b*lambda = 64N in Lemma 2(b). So C_M does not depend on lambda, b, R, X.
I checked every numerical inequality of both texts with 60 digits (sigma = 1, 3; M = 10^4, 10^5). All hold. The tight ones: Prop. 5: 20(Y+1)mu = 0.0455M <= M/20; Prop. 7 of [C6]: 0.0338M <= M/20; Prop. 8 of [C7]: 0.027M <= M/30 and M/25 - 0.405M = -0.365M; (5.2): kappa log(10/A') = -1.177M; Lambda_2 = e^{0.0244M}; (4.04e)^k < 11^k.

## 2. Answers to the eight questions of the task

1. *Uniformity in nu and D.* Correct, see Section 1. The sums over nu and D are always sums of squares over disjoint cells (each integer lies in at most 4 of the sets J_D and in one of the node intervals [R_1 D, 2R_1 D)); so no factor "number of cells" or "number of scales" appears.
2. *From L^2 on a half-line to smaller sets; Lemma 1.* [C6] uses no pointwise bound at all: Lemma 1 goes from L^2(Y,inf) to L^2(-1,inf), then the squares are summed with Hoelder's exponents 10 and 10/9. [C7] goes, for fixed t, L^1 -> L^2 (Lemma 5, factor mu^{1/2}) -> Lemma 1 -> L^1 on (-10D, C_3 D) (Cauchy-Schwarz, factor ((C_3+10)D)^{1/2}); the product of the two factors is <= M^{1/2}, because mu <= 2700cM/D. Independent of D.
   Lemma 1 with "mu = measure of a hull" occurs once (Prop. 7 of [C6], full cells): mu <= 2.2 sigma M/D, but there Y = Y_4 = D/(1300 sigma), so 20(Y+1)mu <= M/20. Correct.
3. *Polynomials in nu.* The degree is < k = ceil(M/30), the error e^{-3M} for y >= Lambda nu, the cost of the interpolation 11^k <= e^{0.08M+3}. The coefficients do not depend on y; this is where e(nu mu) = 1 (a lattice for both sets) is used, and nowhere else.
4. *Exceptional cells.* In a full cell only the *short* lags are rebuilt from non-full neighbours (Lemma 6), with the same frequencies y >= Y_4; then Lemma 1 on the hull gives all y >= -1. #H <= 1/(8V) is exactly c_* D/M <= D/(20800 sigma^2 M). Correct.
5. *Sums over all D, condition on X.* X enters [C6] only in the O-term of Prop. 7 (at most log_2 X + 3 scales, factor e^{M/200} against e^{-4M}) and in Theorem J (log_2((X+2)/R) <= e^{M/200}+1 <= e^{m/50}, m = M/3). In [C7]: number of telescoping steps <= e^{M/300} and number of blocks <= e^{M/390}, against e^{-0.24M} and e^{-0.04M}. Correct.
6. *Limit M -> infinity.* Correct: norm(9F_M - f) <= C(two tails beyond r_0 >= M^3) -> 0; b >= log M -> infinity and M'/b -> infinity. Written out in Section 7, Lemma E.
7. *Lags in Theorem V.* A window of the width b = 64N/lambda meets at most b/lambda + 2 <= 1300M/lambda^2 clusters; every pair (x,y) of one cluster gives a lag in Q-Q; so the lag set of the window has the measure <= 1350cM/abs(t). Correct. Pairs from different clusters are cut off by the transform of the bump (at most e^{-8M} in L^1(dt ds)), for all real s.
8. *Circularity.* None. [C6]: Lemma 1; 2 -> 3 -> Prop. 4 -> 5; 6 -> 7 -> 8 -> S (Prop. 8 twice, one after the other) -> T -> U. [C7]: 2 -> 3 -> 4 -> 6 -> 7 -> 8 -> (5.2) -> 9 -> 10 -> 11 -> 12 -> V -> W.

## 3. [C6], step by step

| Step | What I checked | Result |
|---|---|---|
| LB, (1.1) | [D/2,4D] with cells is covered by 5 dyadic blocks from [-D/2,-D/4] to [-8D,-4D]; 5c^2/8 < c^2 | correct |
| Cut-off, (2.1) | transform of the convolution; tail (2/(pi n)) pi^{-n}; L^1 norm C log M; X_D is a multiplier in the lag u, so it commutes with sums over columns with coefficients independent of y | correct |
| (2.3) | needs abs(x) >= nu - 1/2 >= r_0; sigma M/nu <= sigma/(2M^2) | correct |
| Lemma 1 | W(t) = e(Yt)(g - N)(t); omega(u) <= mu/(pi eta) = 1/10; Jensen on G and on its complement; 2 pi eta = 20 mu; the case N = 0 off G gives W = 0 | correct |
| Lemma 2 | xi in Sigma, abs(xi+y) <= M^2 gives abs(xi) >= y/2 >= r_0; e(-nu xi) = e(-nu v); (iii) contains all xi > 0, because y > M^2; Parseval on the circle | correct |
| Lemma 3 | 2 pi nu V_y <= k e^{-91} Lambda nu/y; k^k/k! <= e^k; number of nu is y/Lambda, norm(h_y)_1^2 <= (4 sigma M/y) norm(h_y)^2, so y cancels | correct |
| Prop. 4 | X' = R_1 D is an integer; kq >= X'-k; nodes different; (5.1), (5.2) with D/q <= 2k; nodes and nu are <= Y_2/Lambda; X_D a_E(x_j) = 0 because 0.35 delta' M/D < S_1/(2D); Y_3 <= C_3 D | correct |
| Prop. 5 | epsilon_nu <= B_nu; sum B^2 <= 4; Hoelder; e^{0.1M-1.62M} | correct |
| Lemma 6 | spectrum of g in [-V,V]; 4V < 1; sum over H cap J <= 1/2 of the total; e^{-2n} <= e^{-4M}; extension by Riesz gives T independent of h, hence of y | correct (extremal constant computed in 4 cases: 0.38-0.42 of 8V) |
| Prop. 7 | J in J_D; J \ H in Q_D; V_y <= V for y >= Y_4 >= 2r_0; the identity for a_E - L_nu; number of nu times 8V <= 1; O-term e^{-4M} per scale | correct |
| Prop. 8 | w = 1 on G_nu; g_nu lives on abs(x+nu) <= 1/4, distances >= 1/2; kernel of theta^2(D_x); almost orthogonality with M^2 neighbours: (2M^2+1)*2e^{-1.2M}; norms 1+4 <= 9 | correct |
| S, Steps 1, 2 | c(sigma) = c_*(2sigma)/2 <= c_*(sigma)/2; threshold c_*(2sigma)M_1 = 1.16 c(sigma) M; abs(x)abs(x+nu) <= 3S_1 <= sigma M on the new intervals; 0.58^2 = 0.3364 >= 1/3 | correct |
| S, Step 3 | NL(M/3,R): lag <= 4 delta' M/nu = delta M/(5nu) < delta m/abs(x). For y outside of C_nu the text says abs(x-y) >= 1/2; true is >= 1/2 - S_1/D | **F1**, harmless |
| S, end | 4 blocks, 8c_* delta' <= 1; M/18 >= M/20; R <= 41600 sigma r_0 | correct |
| T | R <= C r_0 <= M'^{kappa+1}; product <= 4M/log^6 M; J = O(log M) | correct (Lemma E) |
| U | blocks i-2,...,i+2: 5K/(i-2) <= c^2; near part K + K log(4 log_2 M) + K <= log M | correct |

## 4. [C7], step by step

| Step | What I checked | Result |
|---|---|---|
| SC | clusters are equivalence classes for abs(x) >= R/8 + lambda: diameter <= sigma M/abs(x) <= lambda/4 (needs R >= (M/lambda)^4 only), distance of two clusters >= lambda. Q-Q may be non-measurable for a measurable Q | correct with F3 (cosmetic) |
| Bumps | norm(q_0) >= 1; decay of q^ and its derivative; int over abs(u) >= N is <= 3 pi^{-20M} | correct |
| Lemma 2 | (a) b abs(u) >= 2^{l-1}b^2 on the l-th shell; (b) (pi b)^{1/2} (lambda/4)^{1/2} 8^{-(N-2)} C_M, and b lambda = 64N, so no power of 1/lambda is lost | correct |
| (3.1), symmetry | recomputed; checked numerically on a random function (relative error <= 10^{-11}) | correct |
| Lemma 3 | norm(Phi) (2^{l+3}b)^{1/2} <= C_M 2^{l/2}; shells sum | correct |
| (3.2), (3.3) | x in the window, y in the same cluster but possibly outside of the window; lags <= 1.05 sigma M/abs(t); 1300 clusters * c lambda^2/(abs(t)-b/2) | correct |
| Lemma 4 | f = f1_E + nu + f_+; all pairs with abs(x-y) >= lambda/2 are seen by the cut kernel only, and pairs of one cluster not at all | correct, for **all** real s |
| Lemma 5 | trivial: abs(alpha) <= norm(A)_1 pointwise | correct |
| Lemma 6 | both representations hold on O; 2.1 pi sigma M/Lambda <= k e^{-91}; the integral over abs(t) <= abs(s)/Lambda cancels 1/abs(s) | correct |
| Prop. 7 | nodes in [-2X',-X']; (4.2); X_D A_{t'} = 0 at the nodes; (4.1) | correct |
| Prop. 8 | Section 2, item 2; Hoelder with 11/20 + 9/20 = 1; e^{0.04M-0.405M} | correct |
| (5.1), (5.2) | type 2 pi S_1/D_i; Cauchy on abs(zeta) = A' D_i; valid also for 0 < s <= 10D_i | correct |
| Prop. 9 | beta^{i-1}, beta^i, beta have the same moments of order < kappa; abs(beta^i) <= Lambda_2, int abs(beta^i) <= 11^kappa D_n; the error of a step is absolute, no factor per step; end: A_t = 0 if 2D_i >= X+b | correct |
| Prop. 10 | 66^kappa e^{-0.2M} kappa <= e^{-0.158M+...}; the factor D from the s-integral cancels 1/D | correct |
| Prop. 11 | identity recomputed and checked numerically (10^{-9}); shift abs(v)/b <= lambda/64 for abs(v) <= N; Lemma 4 for all real v | correct |
| Prop. 12 | sum of the chi_n is a_p, so clusters that cross -2D_n make no problem; lambda D >= M^4; b cancels | correct |
| V | Steps 1-4 of [C3], Section 7, repeated with b, lambda/2: R/4 - b > lambda, supports as there; level e^{-M}+4e^{-0.03M} | correct |
| W | see F2; (1+4+1.45 M^{1/2})+1 <= 6+2M^{1/2} = J; J a_1 b_1 log^2 = O(M^{3/4} log^3 M) | correct with F2 |

## 5. The points that decide the validity; attempts to refute

**5.1 (own derivation, [C6]).** Fix D. For a row y >= 2 Lambda R_1 D =: Y_2 all columns x <= 2R_1 D satisfy a(x,y) = P_y(x) + r(x,y), deg P_y < k, because the row -y of f^ is supported at -mu+v with abs(v) <= 2 sigma M/y, and e(-x(-mu+v)) = e(-xv) for integers x, mu. Lagrange interpolation from nodes x_j in [R_1D, 2R_1D) gives, for y >= Y_2, a(nu,y) = sum l_j(nu) a(x_j,y) + O(11^k r), with l_j(nu) *independent of y*.
Apply the multiplier X_D (it kills the lags below S_1/(2D)) in y: the node columns have only lags <= 1.05 sigma M/(R_1D) < S_1/(2D) and disappear; the smooth cut-off needs a margin 2nD/S_1 = O(D/delta') in y, not more. So the long lags of a(nu,.) are e^{-0.9M} on y >= C_3D, C_3 ~ sigma^2/delta'.
The long lags of a_E(nu,.) have a spectrum of measure mu = abs(E cap C_nu). Seen from the height 10 mu/pi above the lag axis this set has harmonic measure <= 1/10; going up costs exp(20(Y+1)mu). So e^{-0.9M} becomes e^{-0.75M} for all y >= -1, if C_3 D mu is a small multiple of M. This is the only place where "not full" is used. The error is absolute and is added over cells and scales.

**5.2 (own derivation, [C7]).** Replace a(nu,y) by the energy density K(t,s), computed once by the clusters of E (exact for all real s, spectrum in s of measure <= cM/abs(t)), once by the clusters of Sigma (for all real t). The same three steps give: for t in T_i, K(t,.) is on (-infinity, 10D_i] equal in L^1 to an entire function of type 2 pi delta' M/D_i, up to e^{-0.3M}.
So on X_n x X_n the functional (beta,tau) -> int int beta tau K may be moved outwards: beta^i, tau^i have the same moments of order < kappa as beta, tau; the replacement at the scale i is made against the *original* moments, with an error Lambda_2^2 e^{-0.3M}. Nothing is multiplied from scale to scale. Beyond X the density vanishes. Hence K is e^{-0.2M} on the diagonal blocks, and by the small type on all rows abs(s) <= 10D_n. This is exactly where a constant loss at every scale (critical chain) is excluded.

**5.3 What would break the proof.** (a) If the smallness of the long lags were known only on (Y, SY) and not on (Y, infinity), Lemma 1 would be false: for E cap C_nu = n equal pieces with a period h, the functions with spectrum in this set are almost periodic with the period 1/h. The proofs have the full half-line: Lemmas 2, 3 hold for *all* y >= Lambda nu, and Lemma 4 of [C7] for all s <= -R/4. (b) In [C6] the two base lattices must be dual to each other: with other bases the coefficients l_j(nu) would depend on y. [C7] avoids this by the energy density.

**5.4 Attempts to refute (small computations, double precision or 60 digits).**
* *Lemma 1.* Extremal problem for G = 1, 2, 4 intervals, mu(Y+1) <= 1, eps = 10^{-4},...,10^{-16}: the supremum stays below the bound by a factor 10 to 10^8.
* *Self-similar chain on Z x Z.* Content nu^{-3/2} psi(mu/nu) (a constant loss at every scale, that is, a critical chain); psi and s^{-3/2} psi(1/s) have spectra in G, abs(G) = cM, up to e^{-M} on 1/S <= s <= S. Free choice of the pieces (random search with improvement). With c = 0.005 and 4 pieces log sup = -7.5, -10.6, -13.4 for M = 10, 16, 22; the adversary puts the pieces close to 0, critical lags do not help him.
  Periodic sets with 33 pieces (c = 0.005, hull 0.2M): log sup = -2.5 for all M if S = 4 (below the period), but -7.7, -13.0, -18.1 for M = 8, 14, 20 if S = 32. This confirms 5.3(a).
* *Lattice model without self-similarity.* Unknown content p(nu,mu), 1 <= nu, mu <= 72, zero beyond; every row and every column is the restriction of a function with spectrum in G/nu (G/mu), the positive rows are free; total error e^{-M}. Norm of p on the block [18,72]^2, M = 6, 9, 12: log sup = -4.8, -6.1, -7.3 (abs(G) = 0.02M, one interval); -5.3, -7.3, -9.0 (0.02M, critical lags 0.1M); -3.6, -4.8, -6.0 (0.02M, 11 pieces). For G = the comb interval of length 1.15M/pi (block 48): -0.4, no decay.
  Even the length 0.4M/pi gives no decay (-1.7, -1.6, -1.5, -1.4 for M = 4, 6, 8, 10), and the length 0.06M gives almost none. So "full" has to mean a small multiple of M/D, much less than the M/(pi D) of a comb, as the text says [numerical].
  With lag sets chosen independently in every row and column by a greedy adversary (block [15,60]^2, M = 6, 9, 12): -5.4, -7.7, -10.3 for abs(G) = 0.02M and -4.2, -6.3, -8.0 for 0.05M; with all lags up to 0.2M allowed: -0.4, no decay.
* *Examples.* (1) (x^2-(2pi)^{-2}d^2/dx^2)^{-s} sum delta_n: all cells are full, so 3. of LB fails, and 3. of SC fails by the factor M. (2) Regularized comb with the envelope e^{-pi eps^2 x^2}: long lags occur only at the scales D ~ M^{1/2}/eps, where all cells are full; there the conclusion of Prop. 5 would be false. So the hypothesis is needed exactly where the proof uses it.
  (3) Functions with a nontrivial far part under SC exist: sum c_j phi_j(x+x_j) e(K_j x), phi_j on an interval of length c lambda^2/(2x_j), K_j so large that there are no negative frequencies. By Lemma 1 they have no frequencies in [0,10D] either, as Prop. 10 says. No contradiction.
  (4) Gaussian: abs(E)abs(Sigma) is about M/pi, there is no far part, and the product condition of Theorem T fails only by a power of log M. So Theorem T cannot be improved beyond logarithms.

## 6. Issues with the complete text of every fix

| No. | Place | Kind |
|---|---|---|
| F1 | [C6], proof of Theorem S, Step 3 | to be fixed (one wrong number, no consequence) |
| F2 | [C7], Theorem W | to be fixed (case lambda > 1) |
| F3 | [C7], SC 3 | cosmetic (measurability) |
| F4 | [C7], Theorem W, third condition | to be fixed (interpretation: long chains) |
| F5 | both texts, bound for log_2 X | to be fixed (interpretation: heavy tails) |
| F6 | small points | cosmetic |

**F1.** Text: "If y is not in C_nu, then |x-y| >= 1/2 > m^3/|x|, since |x| >= 2D_0 >= M^3." Since x need not be -nu, the first inequality is wrong by S_1/D. *Replace by:* "If y is not in C_nu, then |y+nu| >= 1/2 and |x+nu| <= S_1/D <= 1/4, so |x-y| >= 1/4 > m^3/|x|, because m = M/3 and |x| >= 2D_0 >= 10400 sigma r_0 >= 10^4 M^3. For Sigma' the same holds with 0.58 S_1 in place of S_1."

**F2.** SC requires lambda <= 1, Theorem W allows every lambda >= M^{-1/20}. *Add at the beginning of Section 9:* "We may assume lambda <= 1. Indeed, let lambda > 1. For large M and |x| >= r_0 we have sigma M/|x| < 1 < lambda, so by the first hypothesis no point y of the set satisfies sigma M/|x| < |x-y| < lambda. Hence the first hypothesis and all clusters Q(x) remain the same if lambda is replaced by 1."

**F3.** For a measurable Q the set Q-Q need not be measurable. *Add to SC:* "Here Q-Q may be replaced by the smaller set {u : |Q cap (Q+u)| > 0}. It is open, because u -> |Q cap (Q+u)| is continuous, and it is symmetric. Only this set is used: in (3.2) alpha_t(u) = 0 if |Q cap (Q-u)| = 0 for all clusters Q of the window." So E and Sigma may be changed on null sets.

**F4.** If the mass is K/i in all blocks i <= e^{M/400}, then |E| is about KM/400, and the third condition fails. So Theorem W as it stands covers only chains with at most exp(c M^{1/8}/K) scales. Only the near part is used. *Replace the third condition by* "(1+|E cap (-16 r_0,0)|)(1+|Sigma cap (-16 r_0,0)|) <= M^{1/4}". The proof does not change: E_0 and Sigma_0 lie in (-2R,0) = (-16 r_0,0). Then chains with e^{M/400} scales are covered.

**F5.** log_2 X <= e^{M/200} (or e^{M/400}) means: the L^2 norm of f on (-infinity,-X), and that of f^, is O((log X)^{-200}) (or (log X)^{-400}) along the sequence. So the headings "critical dense chains do not exist near a lattice" and "arbitrary bases" are not literally true for functions with heavier tails. *Fix:* mention this condition in the headings, or drop it: by 7.2 and 7.3 below Theorems S, T, V, W and Corollary U hold for all E, Sigma in R_- without any condition on X.

**F6 (cosmetic).** (a) [C6], proof of Theorem S: "M_0(sigma)" has to be so large that Prop. 8 can be used with (sigma, M) and with (2 sigma, 0.58M), and Theorem J with M/3. (b) [C7], Theorem V: q is in C^{N-2}, so a is in C^{N-1}, N = ceil(20M), not in C^infinity; nothing else is used. (c) [C6], *Invariance*: a translation or modulation moves the half-lines by a bounded amount; the interval between 0 and the new end point has to be added to E or Sigma. (d) Letters with two meanings: in [C6] n (number of factors; index of a_n), q (integer in Prop. 4, function in Lemma 6); in [C7] nu, kappa, T.
(e) [C6], Remark 1 of Section 10 (base (1/q)Z) is a sketch; it is plausible (e(nu mu/q^2) is constant on the classes of nu modulo q^2 up to a factor that depends on mu only), but it is not used and not checked here.

## 7. Strengthenings with proofs (mine, not audited)

**7.1. Lemma E (common end of the proofs of Theorems T and W).** *Let f in L^2(R), 0 < c_2 < 1, gamma > 0. Suppose that for a sequence M -> infinity there are R = R_M >= 1 and F_M with the level c_2 M with sets E_M, Sigma_M in (-2R,0), such that F_M -> gamma f in L^2 and (1+log R)(1+|E_M|)(1+|Sigma_M|) <= M/log^4 M. Then f = 0.*
*Proof.* Let M' = c_2 M, a = 1+|E_M|, b = |Sigma_M|+log M, J = 3+2 log R. Since a >= 1, at most 1+log_2(2R) integers i >= 0 satisfy 2^i a < 2R, so (T1) of Theorem 1 holds. J <= 3(1+log R) <= 3M/log^4 M, so J log(2+M') <= c_0 M' for large M. As b <= (1+|Sigma_M|)(1+log M), J a b log^2(2+M') <= 3(1+log M) log^2(2+M') M/log^4 M <= 7M/log M <= c_0 M'.
Theorem 1 gives w_M with 1-e^{-c_1M'} <= w_M <= 1 on |x| <= c_1M'/b and int_{-b}^b |(w_M F_M)^|^2 <= e^{-2c_1M'}. Here b >= log M -> infinity and M'/b -> infinity. So w_M F_M -> gamma f in L^2, and f^ = 0 on every bounded interval. []

*Consequences.* (i) Theorem T: the hypotheses r_0 <= M^kappa and "<= M/log^6 M" may be replaced by (1+log r_0)(1+|E cap (-Cr_0,0)|)(1+|Sigma cap (-Cr_0,0)|) <= c M/log^4 M with a small c = c(sigma). (ii) Theorem W: SC(M,R,sigma,lambda,c(sigma)) for a sequence M -> infinity and (1+log R)(1+|E cap (-2R,0)|)(1+|Sigma cap (-2R,0)|) <= M/log^4 M imply f = 0.

(iii) **Corollary E1 (regular critical dense chains, full strength).** *Let sigma, K, n >= 1, 0 < lambda <= 1 be fixed and f in L^2(R). Suppose that for a sequence M -> infinity f has the level M with sets E, Sigma such that, with r = (M/lambda)^4, for all x in E (and for all x in Sigma) with |x| >= r: |x-y| <= sigma M/|x| or |x-y| >= lambda for all y in the same set; the cluster Q(x) is a union of at most n intervals of total length <= K/(|x| log|x|); and (1+|E cap (-16r,0)|)(1+|Sigma cap (-16r,0)|) <= M/log^6 M. Then f = 0.*
*Proof.* Put R = 8r. |Q-Q| <= 2nK/(|x| log|x|) <= c(sigma) lambda^2/|x| as soon as log|x| >= 2nK/(c(sigma)lambda^2), which holds for |x| >= r and large M. So SC(M,R,sigma,lambda,c(sigma)) holds (the condition on X is removed in 7.2), and 1+log R <= 5 log M. Use (ii). []
So for a chain with |E cap [-2^{i+1},-2^i]| <= K/i (then |E cap (-16r,0)| = O(log log M)) the product may be anything up to M/log^6 M, not only M^{1/4}. The power 1/4 in Theorem W is the price for r_0 = exp(M^{1/2}), that is, for K, n, 1/lambda growing like powers of M.

**7.2. [C7] without the condition on X.** *Theorems V and W hold for all E, Sigma in R_- (X = infinity allowed), even with the level M/20.*
*Proof.* Lemmas 2-6 and Propositions 7, 8 do not use X. Let e_i be the integral of |K-A_t|+|X_{D_i}A_t| over t in T_i, s <= 10D_i, plus the same with (E,t) and (Sigma,s) exchanged, and m_i = int_{T_i} mu_t dt + int_{T_i} mu'_s ds. A point is in at most four T_i, so sum e_i <= e^{-0.29M}, sum m_i <= C_M.
*Prop. 9.* The proof gives |beta^i|, |tau^i| <= Lambda_2 2^{-(i-n)}. So a step at the scale i costs at most 6 Lambda_2^2 4^{-(i-n)}(e_i + e^{-1.1M}m_i) (one density contributes 2^{-(i-n)}; the other one too, or D_n/D_i does), and |I(beta^i,tau^i)| <= Lambda_2^2 4^{-(i-n)} C_M -> 0 by Lemma 3(a). Hence |int int beta tau K| <= eta_n := 12 Lambda_2^2 sum_{i>=n} 4^{-(i-n)}(e_i + e^{-1.1M}m_i), and sum_n eta_n <= e^{-0.23M}.
*Props. 10, 11.* The proof of Prop. 10 gives int_{X_n} int_{|s|<=10D_n} |A_t| <= C kappa 66^kappa (e^{-1.1M}m_n + eta_n + e_n) =: a_n, sum a_n <= e^{-0.18M}, for each pair (Phi,Phi'), uniformly. So g_n := int_{X_n} int_{|xi|<=8D_n} G(t,xi) satisfies sum g_n <= C_M e^{-0.18M} + C_M e^{-10M} (sum over n first, then the integral over v).
*Prop. 12.* Let w_n = chi_n f 1_E. Parts (i), (ii) of the proof give sum_n int_{|xi|<=7D_n} |w_n^|^2 <= C_M sum g_n + (C_M e^{-10M} + 2e^{-2M}) <= e^{-0.17M}, because sum ||w_n||^2 <= 1 and int int G <= 1. The supports of w_n and w_{n'}, n' >= n+2, have a distance >= 2D_n - b >= R. Take k >= 0 with int k = 1, k^(x) = 0 for |x| >= R, int_{|xi|>=R/2} k <= e^{-2M} (possible, since R^2 >= M^8), and phi = 2*1_{[-3.5R,3.5R]}*k; so phi >= 1 on [-3R,3R], phi <= 2, phi <= 2e^{-2M} outside of [-4R,4R].
Then int phi w_n^ conj(w_{n'}^) = 0 for |n-n'| >= 2. Treat even and odd n separately: int_{-3R}^{3R} |sum_n w_n^|^2 <= 4 sum_n int_{-4R}^{4R} |w_n^|^2 + 4e^{-2M} <= 5e^{-0.17M}, and [-4R,4R] is contained in [-7D_n,7D_n]. So Prop. 12 holds with e^{-0.08M}, and the proof of Theorem V gives the level e^{-M}+4e^{-0.08M} <= e^{-M/20}. []

**7.3. [C6] without the condition on X.** *Theorems S, T and Corollary U hold for all E, Sigma in R_-, if Theorem J holds without its condition 4.* The latter is statement A1 (with a complete proof) in `n130_C3_audit_hostile.md`, Section 3; I went through that proof and found it correct (local masses N_i, nu_i with at most 5 overlaps; factors 4^{-(i-n)} from |beta^i| <= Lambda 2^{-(i-n)}; blocks n, n' >= n+2 orthogonal).
*Proof.* Otherwise X is used only for the O-term in Prop. 7(b). There let E_nu(v) = 1 - sum_{nu'} T_nu(nu') e(-(nu'-nu)v), so the O-term is int h_y(v) e(-nu v) E_nu(v) dv. By Lemma 6 (for all h) ||E_nu||_{L^2(-V,V)} <= e^{-2M}(8V)^{1/2}. Since |nu'-nu| <= M/V and sum |T_nu| <= (8V(2M/V+1))^{1/2}, |E_nu(z)| <= e^{47M} for |z| <= e^2 V.
So on [-V,V] E_nu differs from its Taylor polynomial P of degree < d = 30M by at most 2e^{-2d+47M} <= e^{-12M}, and sup_{[-V,V]} |P| <= d(2V)^{-1/2} ||P||_{L^2(-V,V)} (Legendre expansion). Hence sup_{[-V,V]} |E_nu| <= 4d e^{-2M} + e^{-12M} <= e^{-1.9M}.
As h_y lives on [-V_y,V_y], V_y = V Y_4/y, the O-term is at most e^{-1.9M}(2V_y)^{1/2}||h_y||. There are at most 1/(8V) values of nu, so the sum of the squares is at most e^{-3.8M}(Y_4(D)/(4y))||h_y||^2; the sum over all D = 2^i with Y_4(D) <= y is at most e^{-3.8M}||h_y||^2, and the integral over y is <= C e^{-3.8M}. No number of scales appears. []

## 8. The question of the sheet; novelty; what was not checked

**(1) Does this answer the question?** No. Questions (a), (b), (c) of the sheet stay open for general sets. What is new: a chain with a constant loss at every scale, the simplest scenario in which the bound (1+A)(1+B) >= c log^2 M would be sharp, is excluded in two situations where critical distances are allowed at *all* scales: near a pair of dual lattices with few full cells (T, U), and on an arbitrary base with separated clusters whose difference sets are small (V, W).
In the contrapositive form: if f is not 0, M is large, the parts of E and Sigma beyond M^3 lie within sigma M/|x| of Z, and (1+|E cap (-CM^3,0)|)(1+|Sigma cap (-CM^3,0)|) <= M/log^6 M, then there is a D = 2^i >= M^3 such that more than cD/M cells C_nu, nu in [D/2,4D], are full for E or for Sigma (with the condition on X, or by 7.3 without it); so one of the two sets has measure >= c^2 there.
Still open: many full cells at some scales; clusters longer than sigma M/|x|; distances between sigma M/|x| and lambda (no gap); irregular distribution of the mass on a base that is not a lattice. S and V do not depend on N134; T, U, W do.

**(2) Novelty and credit (short search, 30 December 2026).** I found no theorem on two half-lines of this type. Neighbours that should be quoted: Nazarov 1993, Section 2.5 (two half-lines, finite measure); Shubin, Vakilian, Wolff, Geom. Funct. Anal. 8 (1998), 932-964, and Kovrizhkin, Int. Math. Res. Not. 2003 (thin sets, *two-sided*); a preprint of September 2026 on thin sets of density 1/2 (arXiv 2609.13958, two-sided); a preprint of November 2026 (arXiv 2611.00744): crystalline measures with finite lower density on one half-line are finite sums of lattice combs (exact and discrete).
*Remark for the paper.* Condition 3. of SC implies that the far parts of E and Sigma are epsilon-thin in the sense of Shubin, Vakilian and Wolff with epsilon = c lambda^2: an interval of length 2/|x| meets at most one cluster Q, and |Q| <= |Q-Q| <= c lambda^2/|x|. So for conditions on the whole line and sets that are thin everywhere the conclusion f = 0 is their theorem. New in Theorem V is that nothing is known about f and f^ on the positive half-lines. Condition 3. of LB is thinness at the longer scale M/|x|, which belongs to the level e^{-M}; intervals of the length c M/|x| are allowed.

**(3) Not checked.** The proofs of Theorem J, of Theorem 1 of `one-sided-distribution-3` and of N134 (taken as audited; of [C3] I repeated only Steps 1-4 of Section 7 and the statement A1 of its audit). Sections 10 of both texts (remarks, sketches) are not used and were only read. The numerical models in 5.4 are illustrations, not proofs. Section 7 of this report needs its own check before it is used.
