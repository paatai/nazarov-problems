Curated by Paata Ivanisvili

# Constructor report A: Lebesgue constants of planar quasi-periodic sets (target `quasiperiodic-halos`, problem N223)

Written 21-22 December 2026 (Pacific time). Status: **PROVED** (Theorem 1 below, complete proof). For a Lipschitz profile F and a Diophantine vector theta the sets R_N = {k in Z^2 : {k.theta} < F(k/N)} have Lebesgue constants >= c (log N)^2.
Not claimed: the conjecture for general bounded sets, a uniform constant over F, dimension n >= 3 with (log N)^n. A conditional remark (Section 10) is separate and not part of the claims.

---

## 1. Claim (self-contained)

e(t) = exp(2 pi i t); {t} in [0,1) is the fractional part. For finite R in Z^2, ||R|| = int_{[0,1]^2} |sum_{k in R} e(k.xi)| dxi. F: R^2 -> [0,1] is Lipschitz, has compact support, and F = 1 on some disc D(z_0, r_0), r_0 > 0.
theta in R^2 is Diophantine: dist(l theta, Z^2) >= c_0 l^{-s} for all integers l >= 1, with c_0 > 0, s >= 0. R_N = {k in Z^2 : {k.theta} < F(k/N)}, N >= 1.

> **Theorem 1.** There are c > 0 and N_0, depending only on F, c_0 and s, such that ||R_N|| >= c (log N)^2 for all N >= N_0.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Theorem 1 | [proved], Sections 3-7 |
| Remark on Z^n, n >= 2: the bound c (log N)^2 | [proved, same argument with the listed changes], Section 8 |
| Growth of ||1-w_t|| for a trapezoid | [numerical], Section 8, not used |
| Superlogarithmic growth for general bounded W | [conditional on arXiv:2612.03970, Theorem 3.15], Section 10, not part of the claims |

## 3. Notation and tools

C, c > 0 denote constants depending only on F, c_0, s (or on the quantities named locally). Lambda = Lipschitz constant of F, WLOG Lambda >= 1; supp F in {|x| <= C_3}, C_3 >= 1; r_0 <= 1.
For finitely supported g: Z^d -> C put g^(xi) = sum_k g(k) e(k.xi) and ||g||_A = int_{[0,1]^d} |g^(xi)| dxi. So ||R|| = ||1_R||_A.
- (A1) ||conj(g)||_A = ||g||_A = ||e(k.eta) g||_A; and ||g||_A <= (sum |g(k)|^2)^{1/2} (Cauchy-Schwarz, Parseval).
- (A2) ||g h||_A <= ||g||_A ||h||_A (g^h^ is the convolution g^ * h^).
- (A3) *Restriction to a line.* Let k_0, v in Z^2, v != 0, and g_v(j) = g(k_0 + jv), j in Z. Then ||g_v||_A <= ||g||_A.
 *Proof.* g_v(j) = int g^(xi) e(-(k_0+jv).xi) dxi = int_T e(-j eta) dmu(eta), where mu is the image of the complex measure g^(xi)e(-k_0.xi) dxi under xi -> v.xi mod 1; its total variation is <= ||g||_A. The trigonometric polynomial p(eta) = sum_j g_v(j)e(j eta) has the same Fourier coefficients as mu, so mu = p deta and
 ||g_v||_A = ||p||_1 = ||mu||.
- *Erdos-Turan* (H. L. Montgomery, *Ten Lectures on the Interface Between Analytic Number Theory and Harmonic Analysis*, CBMS 84, 1994, Ch. 1): for a probability measure mu on T = [0,1) and an integer L >= 1, D(mu) := sup_I |mu(I)-|I|| <= C(1/L + sum_{l=1}^L (1/l)|int e(lt) dmu|), the supremum over intervals I in [0,1); C absolute.
- *Koksma*: |int f dmu - int_0^1 f| <= Var(f) D(mu) for real f of bounded variation on [0,1].
- [JKS] Ph. Jaming, K. Kellay, C. Saba, Math. Ann. 389 (2024), 1939-1961, Theorem 1.1(iii): if l_1 < ... < l_n are real, |l_j-l_k| >= |j-k|, a_k complex and T >= 72, then (1/T) int_{-T/2}^{T/2} |sum_k a_k e(l_k t)| dt >= (1/122) sum_{k=1}^n |a_k|/(k+1).

**Parameters.** eps = 1/(4(s+1)), h_0 = floor(N^{1/2}/8) (N >= 64), M = N^{eps/8}, L = N^{eps/4}, q = floor(N/L), delta = q/N; so 1/(2L) <= delta <= 1/L for N >= N_1.
nu_1 = the fourfold convolution of the uniform probability on {-h_0,...,h_0}; nu(h) = nu_1(h_1)nu_1(h_2), a probability on Z^2 with |h_i| <= 4h_0 <= N^{1/2}/2 on its support. nu^(xi) = sum_h nu(h)e(h.xi) = nu_1^(xi_1)nu_1^(xi_2) with nu_1^(eta) = (sin(pi(2h_0+1)eta)/((2h_0+1)sin(pi eta)))^4.
As |sin(pi eta)| >= 2 dist(eta,Z), |nu_1^(eta)| <= min(1, (4h_0 dist(eta,Z))^{-4}), and since dist(xi,Z^2) <= 2 max_i dist(xi_i,Z), |nu^(xi)| <= min(1, (2h_0 dist(xi,Z^2))^{-4}).  (3.1)

## 4. Averages along theta

For m >= 1 let P_m g(k) = sum_h nu(h) g(k-h) e(-m(k-h).theta).

**Lemma 1.** For N >= N_1 and all finitely supported g on Z^2: sum_{1 <= m <= M} ||P_m g||_A <= C ||g||_A.

*Proof.* (P_m g)^(xi) = nu^(xi) g^(xi - m theta), so ||P_m g||_A = int |g^(xi)| |nu^(xi + m theta)| dxi, and it suffices to bound sum_m |nu^(xi + m theta)| for fixed xi. For m < m' <= M, dist((m'-m)theta, Z^2) >= c_0 M^{-s} =: d_M, so the points xi + m theta are d_M-separated modulo Z^2, and at most
C(1 + r/d_M)^2 of them have distance <= r from Z^2. Since M^s <= N^{1/4} (eps s/8 <= 1/32), h_0 d_M >= 1 for N >= N_1. So at most C 4^i of the m have 2h_0 dist(xi + m theta, Z^2) <= 2^i (i >= 0), and by (3.1) sum_m |nu^(xi+m theta)| <= C + sum_{i>=1} C 4^i 2^{-4(i-1)} <= C. QED

**Lemma 2.** Let g = 1_{R_N}. For N >= N_1, all k in Z^2 and 1 <= m <= N^eps: |P_m g(k) - (1 - e(-m F(k/N)))/(2 pi i m)| <= C(1+m) N^{-eps}.

*Proof.* Fix k, put u = F(k/N) in [0,1] and, for h in supp nu, t_h = {(k-h).theta}. As m is an integer, g(k-h)e(-m(k-h).theta) = 1[t_h < F((k-h)/N)] e(-m t_h). Since |h| <= N^{1/2}, |F((k-h)/N) - u| <= Lambda N^{-1/2} =: w. So replacing F((k-h)/N) by u changes the indicator only when |t_h - u| <= w.
Let mu_k be the distribution of t_h under nu. Then P_m g(k) = int_0^1 1[t<u] e(-mt) dmu_k(t) + O(mu_k([u-w,u+w])), and mu_k([u-w,u+w]) <= 2w + D(mu_k). The real and imaginary parts of t -> 1[t<u]e(-mt) have variation <= 2 + 2 pi m on [0,1], and int_0^u e(-mt) dt = (1-e(-mu))/(2 pi i m). By Koksma the difference in the claim is
<= C(1+m)(D(mu_k) + N^{-1/2}). Finally int e(lt) dmu_k = sum_h nu(h)e(l(k-h).theta) has modulus |nu^(l theta)| <= (2h_0 dist(l theta,Z^2))^{-4} <= C (N^{1/2} l^{-s})^{-4} by (3.1) and the Diophantine condition. Erdos-Turan with L = floor(N^eps) gives
D(mu_k) <= C(N^{-eps} + sum_{l <= N^eps} (1/l) N^{-2} l^{4s}) <= C(N^{-eps} + N^{-2+4 eps s} log N) <= C N^{-eps}, because 4 eps s < 1. QED

## 5. Restriction to a line

Let j_2 in Z satisfy |q j_2/N - (z_0)_2| <= delta/2 (possible since the points q j_2/N, j_2 in Z, have spacing delta). Put y = q j_2/N and F_1(x) = F(x,y), x in R. F_1 maps to [0,1], is Lambda-Lipschitz, vanishes for |x| > C_3, and F_1 = 1 on the interval I_1 = [(z_0)_1 - r_0/2, (z_0)_1 + r_0/2] for N >= N_1
(for x in I_1, |(x,y)-z_0| <= ((r_0/2)^2 + (delta/2)^2)^{1/2} <= r_0). I_1 lies in [-C_3, C_3]. For real t let w_t(j) = e(t F_1(delta j)), j in Z; 1 - w_t has finite support.

**Lemma 3.** For N >= N_1 and 1 <= m <= M: ||P_m 1_{R_N}||_A >= (1/(2 pi m)) ||1-w_m||_A - C L^{1/2}(1+m)N^{-eps}.

*Proof.* Use (A3) with k_0 = (0, q j_2), v = (q,0): the restriction at j is P_m g(qj, q j_2), and (qj, q j_2)/N = (delta j, y). By Lemma 2 it equals (1 - e(-m F_1(delta j)))/(2 pi i m) + E_m(j) with |E_m(j)| <= C(1+m)N^{-eps}. E_m(j) = 0 if |delta j| > C_3+1: P_m g(k) != 0 requires k-h in R_N, |h| <= N^{1/2}, so |k| <= C_3 N + N^{1/2}.
So E_m has at most C/delta <= CL nonzero values, and ||E_m||_A <= C L^{1/2}(1+m)N^{-eps} by (A1). Finally ||(1-w_{-m})/(2 pi i m)||_A = ||1-w_m||_A/(2 pi m) by (A1). QED

Summing over 1 <= m <= M with Lemma 1: C ||R_N|| >= sum_{1 <= m <= M} ||1-w_m||_A/(2 pi m) - C L^{1/2} M^2 N^{-eps}, and L^{1/2}M^2N^{-eps} = N^{eps/8+eps/4-eps} -> 0.  (5.1)

## 6. Averages of ||1 - w_t|| over real t

**Proposition 4.** Let G: R -> [0,1] be Lipschitz with constant Lambda >= 1, supp G in [-C_3, C_3] (C_3 >= 1), and G = 1 on an interval I_1 of length l_1 > 0. For 0 < delta <= 1 let w_t(j) = e(t G(delta j)), j in Z. There are c_4 > 0, C_4, T_0 depending only on Lambda, C_3, l_1 such that for all a in R and all T with
T_0 <= T <= c_4 delta^{-3}: (1/T) int_a^{a+T} ||1-w_t||_A dt >= c_4 log T - C_4.

*Proof.* Constants C depend on Lambda, C_3, l_1.
*Step 1 (cut-off).* Let chi = eta_r * 1_{G >= 3/8}, where r = 1/(16 Lambda), eta_r(x) = r^{-1}eta(x/r), eta >= 0 smooth, supported in [-1,1], int eta = 1. Since G varies by at most 1/16 within distance r: chi is smooth, 0 <= chi <= 1, chi = 1 where G >= 1/2, chi = 0 where G <= 1/4, supp chi in [-C_3-1, C_3+1].
By Poisson summation sum_j chi(delta j)e(j eta) = delta^{-1} sum_{n in Z} chi^((eta+n)/delta) with chi^(y) = int chi(x)e(xy)dx, so ||chi(delta .)||_A <= int_R |chi^(y)| dy <= C (chi^ decays like y^{-2}). As chi(delta .)w_t = chi(delta .) - chi(delta .)(1-w_t), (A2) gives ||chi(delta .)w_t||_A <= C_6(1 + ||1-w_t||_A).  (6.1)
*Step 2 (separated phases).* Let D >= 1 be an integer with delta_0 := D delta <= 1, x_i = delta_0 i, W = {i in Z : chi(x_i) != 0}, n_1 := #W <= C/delta_0. Put sigma_0 = 1/(16(C_3+1)) and gamma = sigma_0 delta_0/(2n_1^2) >= c delta_0^3. For i != i' in W, the sigma in [0,sigma_0] with |G(x_i)-G(x_{i'}) - sigma(x_i-x_{i'})| < gamma
form an interval of length <= 2 gamma/delta_0; the fewer than n_1^2/2 pairs exclude a set of measure < sigma_0. So there is sigma in [0,sigma_0] such that the numbers f_i = G(x_i) - sigma x_i, i in W, satisfy |f_i-f_{i'}| >= gamma for i != i'.
Restricting chi(delta .)w_t to j = Di (A3) and multiplying by the character i -> e(-t sigma delta_0 i) (A1), we get, for every real t, ||chi(delta .)w_t||_A >= int_0^1 |sum_{i in W} chi(x_i) e(i eta) e(t f_i)| d eta.  (6.2)
*Step 3 (the largest phases).* If x_i in I_1, then f_i = 1 - sigma x_i >= 1 - sigma_0 C_3 >= 15/16. If i in W and chi(x_i) < 1, then G(x_i) < 1/2 and f_i < 1/2 + sigma_0(C_3+1) = 9/16. So, if n_2 = #{i : x_i in I_1} >= l_1/delta_0 - 1, the n_2 largest of the f_i (i in W) belong to indices with chi(x_i) = 1.
*Step 4.* Order W so that f_(1) > f_(2) > .... Then -f_(1) < -f_(2) < ... with |f_(k)-f_(l)| >= gamma |k-l|. Apply [JKS] to the frequencies -f_(k)/gamma and the coefficients conj(chi(x_(k)) e(i_(k) eta)); after the substitution t -> gamma t and a translation of the interval (which only changes the coefficients by unimodular factors) we get, for all a and T >= 72/gamma,
(1/T) int_a^{a+T} |sum_{i in W} chi(x_i)e(i eta)e(t f_i)| dt >= (1/122) sum_k chi(x_(k))/(k+1) >= (1/122) sum_{k=1}^{n_2} 1/(k+1) >= (1/122) log((n_2+2)/2).
Integrating over eta and using (6.1), (6.2): (1/T) int_a^{a+T} ||1-w_t||_A dt >= (1/(122 C_6)) log((n_2+2)/2) - 1 >= c log(1/delta_0) - C whenever T >= C_5 delta_0^{-3}, where C_5 is chosen such that C_5 delta_0^{-3} >= 72/gamma (possible because gamma >= c delta_0^3).
*Step 5.* Let 8C_5 <= T <= C_5 delta^{-3} and D = ceil(delta^{-1}(C_5/T)^{1/3}). As delta^{-1}(C_5/T)^{1/3} >= 1, delta_0 = D delta lies in [(C_5/T)^{1/3}, 2(C_5/T)^{1/3}], so delta_0 <= 1, T >= C_5 delta_0^{-3}, and log(1/delta_0) >= (1/3) log T - C. This proves the proposition with T_0 >= 8C_5 and c_4 <= C_5. QED

## 7. Integer times and the end of the proof of Theorem 1

**Lemma 5.** Let G, delta and w_t be as in Proposition 4. For real t and m = floor(t), ||1-w_t||_A <= C_7 (1 + ||1-w_m||_A), where C_7 depends only on Lambda and C_3.

*Proof.* With r = t - m in [0,1): 1 - w_t = (1-w_m) + (1-w_r) - (1-w_m)(1-w_r), because w_t = w_m w_r. All three functions have finite support, so by (A2) ||1-w_t||_A <= (1+||1-w_m||_A)(1+||1-w_r||_A). Now 1-w_r is the restriction to delta Z of u = 1 - e(rG), a Lipschitz function (constant 2 pi Lambda)
with |u| <= 2 and supp u in [-C_3,C_3]. By Poisson summation, ||1-w_r||_A <= int_R |u^(y)| dy <= (int (1+y^2)^{-1} dy)^{1/2} (int (1+y^2)|u^(y)|^2 dy)^{1/2} <= C ||u||_{H^1(R)} <= C(Lambda, C_3). QED

*Proof of Theorem 1.* Apply Proposition 4 and Lemma 5 to G = F_1, with l_1 = r_0 and delta = q/N; all constants depend only on F (not on N or on the height y of the line). Since delta <= 1/L, c_4 delta^{-3} >= c_4 N^{3 eps/4} >= M for N large. Let T = 2^i with T_0 <= T <= M/2. By Lemma 5 and Proposition 4 with a = T,
 sum_{m=T}^{2T-1} ||1-w_m||_A >= int_T^{2T} (C_7^{-1}||1-w_t||_A - 1) dt >= T (C_7^{-1}(c_4 log T - C_4) - 1) >= c T log T if T >= T_1 (a constant).
Hence sum_{m=T}^{2T-1} ||1-w_m||_A/m >= (c/2) log T. Summing over T = 2^i, log_2 T_1 <= i <= log_2(M/2), gives sum_{1<=m<=M} ||1-w_m||_A/m >= c sum_i i >= c (log M)^2 >= c (log N)^2 for N >= N_2. By (5.1), ||R_N|| = ||1_{R_N}||_A >= c (log N)^2 - o(1) >= c'(log N)^2 for N >= N_0. QED

## 8. Edge cases, sanity checks, remark

1. F Lipschitz, equal to 1 on a disc and with compact support, takes all values in [0,1]; the regions where 0 < F < 1 carry the quasi-periodic layers. Where F = 0 the set R_N is empty, and k with F(k/N) = 1 all belong to R_N.
2. The line of Section 5 is chosen inside the disc where F = 1; the interval I_1 is what makes many phases f_i large (Step 3). Without a set where F = 1 of positive length the argument needs changes.
3. sigma > 0 in Step 2 is needed: where F_1 is constant (for example on I_1) all phases t F_1(delta j) coincide.
4. Numerical check (evidence only): for the trapezoid G (G = 1 on [-1/2,1/2], linear to 0 at +-1), delta = 1/2000, the mean of ||1-w_t||_A over [T,2T] is 6.8, 8.7, 10.6, 11.8 for T = 4, 16, 64, 256, and 11.1, 11.2 for T = 1024, 4096. For T > 1/delta the phases on the linear pieces are close to characters on the grid; this agrees
 with the lower bound of Proposition 4, whose constant c_4 is small.
5. *Remark (dimension n >= 2).* For F: R^n -> [0,1] Lipschitz with compact support and F = 1 on a ball, and theta in R^n with dist(l theta, Z^n) >= c_0 l^{-s}, the same proof gives ||{k in Z^n : {k.theta} < F(k/N)}|| >= c (log N)^2 (norm = integral over [0,1]^n). Changes: nu_1 is an (n+2)-fold convolution, so (3.1) holds with
 exponent n+2 in place of 4; in Lemma 1 the count is C(1+r/d_M)^n and the sum over i converges since n+2 > n; in Lemma 2, sum_{l <= N^eps} (1/l)(N^{1/2}l^{-s})^{-(n+2)} <= C N^{-eps} with the same eps; the line of Section 5 is parallel to e_1. This is weaker than (log N)^n for n >= 3.

## 9. Match with the sheet

Verbatim ([Lif06, Section 4.2]): "... Nazarov brought our attention to the fact that these assumptions [convexity] seem to be unnatural and restrictive; his conjecture is that the only, in a sense, assumption should be the one that a ball is contained in a generating set." Precise restatement: L_N(W) >= c(W) ln^n N for bounded W in R^n
that contains a ball.
- *Answered:* nothing of the conjecture itself. Theorem 1 proves the bound of the conjectured order (n = 2) for a family of sets R_N that contain a fixed disc (dilated by N) and lie in the N-dilate of a fixed compact set: the quasi-periodic halos {k.theta} < F(k/N) with Lipschitz F. These are natural candidates for a counterexample
  to the uniform lattice form of the conjecture (R between the lattice points of ND and of N K, constant depending on D and K), because for such R the norm is a sum over m of norms of e(mF), and a single slowly growing sequence ||e(mF)||_A would give a counterexample. The sheet's item (iv) treats only concave profiles with
  alpha = (theta, theta^2), theta a cubic irrational.
- *Stays open:* the conjecture for general W, already for n = 2; halos with several frequencies, and profiles F_N that depend on N with growing Lipschitz constant.

## 10. Literature; conditional remark

Searched in the sweep (21 December 2026): arXiv "inverse Littlewood" 16, "Littlewood's problem" 7, "small spectral norm" 9, "Beurling-Helson" 13, all:Littlewood since 15 November 2026 61; zbMATH ti:"Lebesgue constants" ti:multiple 11, McGehee & Pigno 17; Crossref 14; MathOverflow 13; citing papers of Yudin 1979 (18), Yudin-Yudin
(22, 21), Konyagin-Skopina (8), Bloom-Green (4); about 30 web searches (English and Russian); listings of 15-21 December 2026.
- Known: for n = 1 the Littlewood conjecture (O. C. McGehee, L. Pigno, B. Smith; S. V. Konyagin, 1981), hence c log N for every R containing the lattice points of a disc of radius N; for convex sets V. A. Yudin, Mat. Zametki 25 (1979), 119-122; for polygons and further classes see the sheet.
- The sampling idea in Proposition 4 (restrict a function e(t phi) to a finite grid and apply [JKS] to the values of phi) is due to P. Ohrysko, "A proof of Kahane's conjecture in the Wiener algebra", arXiv:2610.14981 (10 October 2026, unrefereed; AI tools used for verification and editing, as disclosed), Theorem 1.2, where the
  function phi in A(T) is general; here the cut-off, the perturbation by sigma and the localization of the quasi-periodic set (Lemmas 1, 2) are added.
- Verdict: Theorem 1 NEW AS FAR AS WE CAN TELL.

*Conditional remark (not part of the claims).* If Theorem 3.15 of A. E. Alsalem, "A proof of the inverse and strong Littlewood conjectures", arXiv:2612.03970 (unrefereed, AI assistance disclosed), is correct, then L_N(W)/ln N -> infinity for every n >= 2 and every bounded W in R^n that contains a ball. Sketch: by restriction to Z^2 x {0},
let n = 2 and suppose ||R|| <= K log N, R = Z^2 n NW, where R contains a square Q of side cN and lies in [-CN,CN]^2. For large H, k -> k_1 + H k_2 is injective on R and preserves the norm in the limit (S. V. Konyagin, M. A. Skopina, Mat. Zametki 69:5 (2001)), so its image A in Z satisfies ||1_A||_A <= 2K log|A|.
The theorem (eta = 1/4) gives m = m(K) progressions with at most |A| terms whose signed sum equals 1_A outside a set E with |E| <= |A|^{1/4} <= C N^{1/2}. Consider the blocks jH + [-CN,CN] for the cN rows of Q. A progression with difference > 2CN meets each block in at most one point; one with difference <= 2CN meets at most one
block, if H > C N^3. A block that avoids E contains an interval of cN points where the sum is 1, so for cN > m it is met by a progression of small difference; different blocks need different ones. So cN - C N^{1/2} <= m(K), false for large N.

## 11. Where an auditor should attack

1. Lemma 2: the uniformity in k (discrepancy of the measures mu_k through nu^(l theta)), and that m is an integer.
2. Lemma 1: the separation of the points xi + m theta modulo Z^2 for m <= M, and (3.1).
3. (A3), the restriction to a line.
4. Proposition 4, Step 3 (the n_2 largest phases have chi = 1; this uses sigma <= sigma_0) and Step 4 (order, rescaling and translation in [JKS]).
5. The constants in Proposition 4 and Lemma 5 do not depend on the height y of the line, and the parameter choice in (5.1).

## 12. Proposed sheet text (LaTeX)

```latex
\textbf{Progress (after audit).} \emph{Quasi-periodic halos.} Let $F:\mathbb R^2\to[0,1]$ be Lipschitz with compact support and $F=1$ on some disc, and let $\theta\in\mathbb R^2$ be Diophantine, i.e.\ $\operatorname{dist}(l\theta,\mathbb Z^2)\ge c_0l^{-s}$ for $l\ge1$. Then the sets
$R_N=\{k\in\mathbb Z^2:\{k\cdot\theta\}<F(k/N)\}$ satisfy
\[
\int_{[0,1]^2}\Bigl|\sum_{k\in R_N}e^{2\pi ik\cdot\xi}\Bigr|\,d\xi\ \ge\ c\,(\log N)^2,\qquad N\ge N_0 .
\]
\emph{Proof in brief.} Averaging $1_{R_N}(k)e^{-2\pi imk\cdot\theta}$ over a box of side $N^{1/2}$ gives $(1-e^{-2\pi imF(k/N)})/(2\pi im)$ up to a power of $N$; since the points $m\theta$, $m\le N^c$, are separated, the sum over $m\le N^c$ of the norms of these averages is at most a constant times the norm of $1_{R_N}$. On a line through the
disc where $F=1$ the average over $t\in[T,2T]$ of $\|1-e^{2\pi itF}\|_{A(\mathbb Z)}$ is at least $c\log T$, by sampling on a coarse grid and the non-harmonic Littlewood inequality of Jaming, Kellay and Saba (an idea of Ohrysko). Summation over $m$ with weight $1/m$ gives $(\log N)^2$.
```

## Errata after the audit (21 December 2026, PT)

The text above is unchanged (its md5 was 2ec452046a035422d101fe1449aaec2f). F1-F6 are the fixes of `audit_hostile_A.md`, Section 6. They concern credits, the scope and the proposed sheet text; no statement and no proof changes. Section 12 is superseded by the sheet N223.

1. (F1, credit) *Section 10, second bullet.* Withdrawn: "here the cut-off, the perturbation by sigma and the localization of the quasi-periodic set (Lemmas 1, 2) are added". Correct is: Proposition 4 and Lemma 5 are Ohrysko's proof (arXiv:2610.14981v1, Lemmas 3.3, 3.4, 4.1, 4.2, Corollaries 3.2, 6.1), carried out on a grid with constants that depend only on Lambda, C_3 and l_1. The cut-off and the small linear perturbation are his. Added here: the localization of the quasi-periodic set (Lemmas 1-3).
2. (F2, credit) The non-harmonic inequality used in Step 4 is due to F. L. Nazarov, Algebra i Analiz 7 (1995), no. 2, 106-120 (with a constant for every T > 1, which suffices here); Jaming, Kellay and Saba have explicit constants.
3. (F3, scope) *Section 9.* The Diophantine condition is essential: for theta = 0 the set R_N consists of the lattice points of N{F > 0}, and {F > 0} can be any nonempty bounded open set, so for theta = 0 the statement would be the conjecture for all bounded open sets in the plane. Add "frequencies that are not Diophantine" to the open cases. Theorem 1 does not contain item (iv) of the sheet (arbitrary concave profiles, no Lipschitz bound). "A single slowly growing sequence ||e(mF)||_A" should read "averages of ||e(mF)||_A over m <= M that are o(log M)".
4. (F4) *Section 10, conditional remark.* Read "by restriction to a suitable coset of Z^2 x {0}" and "m = m(2K, 1/4)". The remark was already on the sheet, with a complete derivation.
5. (F5, literature) Relatives in dimension one: T. D. Wooley, J. Inst. Math. Jussieu 25 (2026), no. 5, 2919-2959, arXiv:2508.13384, Theorem 2.3 (Beatty sequences of finite Diophantine type: upper bound C (log N)^2); D. Chen, arXiv:2611.01494 (lower bound c (log N)^2 for one such sequence and infinitely many N).
6. (F6) *Section 12.* "up to a power of N" should read "up to an error O(N^{-c})"; "at least c log T" should read "at least c log T - C, for T <= N^c".
7. *A simpler proof.* `blind_reconstruction_A.md` proves Theorem 1 with the inequality of McGehee, Pigno and Smith for integer frequencies only, applied across the lattice lines in a direction w with w.theta close to an integer and then on each line. It gives a constant c that depends only on s. This is the proof on the sheet.
