Curated by Paata Ivanisvili

# N138, hostile audit A of constructor_A.md (critical length Delta = 1 in the McGehee-Pigno-Smith / Nazarov L1 inequality)

Started: Tuesday 29 December 2026, 17:25 PT; finished: 17:55 PT (clock of the terminal).
Audited file: EX/targets/mps-critical-length-2/constructor_A.md, md5 93612267b785957e40a9d2c489f321f6 (= the md5 in MAIN_READY.txt).
Statements: blind_statements_A.md, md5 023ff3df0b29d59fadb18c42eb5d7f29. No other report on this target was read.
In the tables abs(x) is the modulus of x, W = sum abs(a)/rank, M = sum_{k<=K} 1/n_k.

## 0. Verdicts

| claim | verdict |
|---|---|
| Lemma 1, Lemma 2 (1)-(4) | VALID |
| Claim 1 (Theorem 1, first part: quotient <= eps at Delta = 1) | VALID |
| Claim 2 (rate C (log log N)^{-1/6} for every N >= 20) | VALID |
| Claim 3 (Cor 2(a), (b): real coefficients; rational frequencies) | VALID |
| Claim 4 (Cor 2(c): c(Delta) <= C (log log 1/(Delta-1))^{-1/6}, so c(Delta) -> 0) | VALID |
| "Full answer to the question of the sheet: no" (Section 7) | VALID, word by word (Section 1) |
| proposed sheet text (Section 10) | VALID WITH FIXES (F1, status line only) |

Main result of the attack: I found no gap. The three decisive points (end estimate uniform in k, W >= M/8, mean square in the middle) were derived again in a different way
(Section 2, P1-P3). No positive theorem of the sheet or of the two papers is contradicted (Section 4). The smallness of the quotient cannot be seen numerically,
because it needs N doubly exponential in about 10^4; this is predicted by the theory and is not an objection (Section 3, item 5).

## 1. The statement against the source and the sheet

| item | source (N95, p. 107, quoted on the sheet) | sheet, "Precise restatement" | Theorem 1 of the target | same? |
|---|---|---|---|---|
| interval | [-Delta/2, Delta/2], question for Delta = 1 | [-1/2, 1/2] | (-1/2, 1/2), proof on (0,1) after tau = t + 1/2 | yes |
| separation | lambda_{j+1} - lambda_j >= 1, real | the same | the same; the gaps used are 1 and 2 - alpha/k | yes |
| ranks | sum_{j=1}^N abs(a_j)/j, lambda_1 < lambda_2 < ... | the same | rank in the whole set Lambda, from 1 | yes |
| coefficients | a_j in C | a_j in C | complex; real by Cor. 2(a) | yes |
| constant | depends on Delta only, so absolute for Delta = 1 | absolute c > 0 | for every eps > 0 a finite sum with quotient <= eps | yes, exact negation |

The shift tau = t + 1/2 multiplies a_j by e(-lambda_j/2), so abs(a_j) and the ranks do not change. The negation of
"there is c > 0 such that for all N, lambda, a ..." is exactly "for every eps > 0 there are N, lambda, a with quotient <= eps".
Nothing is lost by finite N: the source has finite sums. (I also considered the weaker reading "for every fixed sequence
lambda_1 < lambda_2 < ... there is a constant c(lambda)"; it is answered by the same construction, see Remark R2 in Section 6.)

I also read the author's English TeX file of the paper (web archive of the author's page, `Published/smith.tex`, lines 73-93). Verbatim:
"We are going to show that the same inequality is true for arbitrary exponential polynomial p(t) = sum_{j=1}^N a_j e^{2 pi i lambda_j t} with real
exponents lambda_j in R satisfying lambda_{j+1} - lambda_j >= 1 if we replace the integral over [-1/2,1/2] by that over I = [-Delta/2, Delta/2] with
any Delta > 1, the constant c in the right hand part depending on Delta only (unfortunately I don't know whether it is possible to take Delta = 1)";
the inequality referred to is int_{-1/2}^{1/2} abs(sum a_j e^{2 pi i m_j t}) dt >= c sum_{j=1}^N abs(a_j)/j (a_j in C). This agrees with the sheet in
all five points of the table. The Russian
print, p. 107, was read too (journal page, scanned text): "... а интеграл по отрезку [-1/2, 1/2] заменен на интеграл по отрезку I = [-Delta/2, Delta/2] с
произвольным Delta > 1, причем константа в правой части зависит лишь от Delta. (К сожалению, нам неизвестно, можно ли взять Delta = 1)."

## 2. Line-by-line check of the proof

Every line was re-derived by hand; the numbers are my own.

| step | what I checked | result |
|---|---|---|
| D_n | c_i > 0 for 0 <= i <= 4n-4, sum c_i = D_n(0) = n^4/n^3 = n; abs(D_n) = n^{-3} (sin pi n y / sin pi y)^4, even, 1-periodic, <= n | ok |
| Lemma 1(a) | number of quadruples = sum_{abs(m)<n} (n-abs(m))^2 = n^2 + (n-1)n(2n-1)/3 = (2n^3+n)/3 <= n^3 for all n >= 1; second bound from sup times L1 norm | ok |
| Lemma 1(b) | abs(sin n x) <= n abs(sin x); first piece pi n^4/(2n^2), second (1/8)(n^2/2) = n^2/16; sum/n^3 = 1.6333/n < 2/n; doubled by symmetry. For n = 1, 2 the cut 1/n is >= 1/2: harmless (only the first piece occurs) | ok |
| Lemma 1(c) | 2 n^{-3} int_eta^infty (2y)^{-4} dy = 2 n^{-3}/(48 eta^3) = 1/(24 n^3 eta^3) | ok |
| Lemma 2(1) | (i+1)P - (iP+L-1) = P-L+1 = 2-a >= 3/2; all gaps are 1 or 2-a; number (4n-3)L; moduli add up to L sum c_i = nL | ok |
| Lemma 2(2) | P(1-tau)+eta = (L+1)-a+2eta-(P tau+eta) = (L+1)-(P tau+eta) because 2 eta = a; L+1 is an integer; D_n even in modulus; E_L(1-tau) = conj E_L(tau) | ok |
| Lemma 2(3), first interval | abs(E_L) <= L <= P since P >= L+1/2; y = P tau+eta runs over (eta, eta+1/2), inside (eta, 1-eta) iff eta <= 1/4 iff a <= 1/2; d tau = dy/P cancels the factor P; result 1/(24 (n eta)^3) = 1/(3 (na)^3) | ok |
| Lemma 2(3), sine bound | L tau = P tau-(1-a)tau = y-eta-(1-a)tau exactly; abs(sin(A-B)) <= abs(sin A)+abs(sin B) <= abs(sin A)+abs(B), B = pi(eta+(1-a)tau) >= 0; divided by sin pi tau >= 2 tau on (0,1/2] | ok |
| sum over U_m | on U_m: 1/(2 tau) <= P/(2m-1); y runs over one full period; int <= (4/n + pi eta)/(2m-1) + pi/(2P). Covering: m_0 > P delta-1/2, so (m_0+1/2)/P > delta; 2m_0-1 <= 2P delta <= P <= L+1; sum 1/(2m-1) <= 1+(1/2)log(2m_0-1); 1 <= log(L+1) because L >= 2 | ok |
| (3), constants | delta: pi/2; 1/L: pi/4; a log: 3pi/4; (log)/n: 6; (na)^{-3}: 1/3; all <= 8. The logarithm is multiplied by a + 1/n only | ok |
| (4) | sin pi tau >= sin pi delta >= 2 delta on [delta, 1-delta]; [eta, P+eta] is covered by L+1 periods, (L+1)/P <= 6/5; (4/3) n/(4 delta^2) = n/(3 delta^2) | ok |

| step (Section 4 of the target) | what I checked | result |
|---|---|---|
| hypotheses of Lemma 2 for each k | L_k = 2^k >= 2, a_k = alpha/k in (0,1/2], n_k >= k/alpha^2 >= 4 | ok |
| shifts R_k | the frequencies of the k-th summand are R_k+iP_k+l; smallest R_k (i=l=0), largest R_k+(4n_k-4)P_k+L_k-1 = R_{k+1}-1; so the gap between two blocks is exactly 1, the blocks are disjoint, Lambda is 1-separated | ok |
| M | k/alpha^2 <= n_k <= k/alpha^2+1 <= 2k/alpha^2; M >= (alpha^2/2) sum 1/k >= (alpha^2/2) log K | ok |
| ranks | n_j is nondecreasing, sum_{j<=k} (4n_j-3)2^j <= 4n_k 2^{k+1} = 8 n_k L_k; block k has modulus sum n_k^{-1} n_k L_k = L_k; so W >= sum_k L_k/(8 n_k L_k) = M/8 | ok |
| ends | triangle inequality first, then (2),(3) for each block: factor 2*8 = 16; 2^k+1 <= 4^k gives log <= 1.387k; (7/5)(alpha+alpha^2) <= 2.1 alpha; n_k a_k >= 1/alpha; sum n_k^{-1}2^{-k} <= alpha^2 <= 2M/log K; total 16M(delta+4alpha+2/log K) | ok |
| middle | the mean over signs of the square is the sum of the squares for every tau; sum n_k^{-2} n_k/(3 delta^2) = M/(3 delta^2); one sign choice is at most the mean; Cauchy-Schwarz on an interval of length < 1 | ok |
| the sign choice | sigma is chosen only for the middle; the bound for the ends holds for all sigma, so there is no conflict | ok |
| conclusion | 8*16 = 128; 8/(delta M^{1/2}) <= 8 sqrt2/(delta alpha (log K)^{1/2}), 11.32 <= 12 | ok |
| order of the choices | eps, then alpha and delta with 128(delta+4alpha) <= eps/2, then K, then sigma. M depends on alpha and K only and tends to infinity with K for fixed alpha | ok |

| step (rest of Section 4, Section 5) | what I checked | result |
|---|---|---|
| rate | alpha = delta = (1/2)(log K)^{-1/6} < 1/2 since log 3 > 1; quotient <= (320+48)(log K)^{-1/6} + 256/log K <= 624 (log K)^{-1/6} | ok |
| number of elements | <= 8 n_K 2^K <= 16 K alpha^{-2} 2^K = 64 K (log K)^{1/3} 2^K <= 2^{C'K} | ok |
| every N >= 20 | log log 20 = 1.097 > 0; largest K with 2^{C'K} <= N gives log K >= c log log N if K >= 3; for smaller N one frequency has quotient exactly 1, so C >= (log log 2^{3C'})^{1/6} is enough; frequencies added above Lambda with coefficient 0 change neither side | ok |
| Cor 2(a) | conj(conj(omega) a e(-lambda t)) = conj(conj(omega) a) e(lambda t), so f_omega has the coefficients Re(conj(omega) a_j); (-1/2,1/2) is symmetric; the mean of abs(Re) is 2/pi; the chosen omega has a right-hand side >= (2/pi) W > 0, so f_omega is not 0 | ok |
| Cor 2(b) | alpha rational makes a_k, P_k, R_k and all frequencies rational; alpha is fixed before K, so nothing else changes | ok (for Claim 1 as stated; for the rate see F2) |
| Cor 2(c) | sum of the moduli = sum 2^k = 2^{K+1}-2; extra measure Delta-1 <= 2^{-K-1}, extra integral <= 1; 1/W <= 8/M <= 16/(alpha^2 log K) = 64 (log K)^{-2/3}; Delta-1 <= 1/100 gives K >= 5; log K >= c log log(1/(Delta-1)) | ok |
| same centre | (-Delta/2, Delta/2) in t is (0,1) enlarged by (Delta-1)/2 on both sides in tau; the frequencies stay 1-separated, so the example is admissible for c(Delta) | ok |

Order of all choices in Claim 2 and 4: N (or Delta) -> K -> alpha = delta -> n_k, a_k, P_k, R_k -> sigma. No circular dependence. Degenerate cases: n = 1
gives D_1 = 1 (one run), harmless and never used, since n_k >= 4; delta < 1/(2P) makes the second part of (3) empty, covered by m_0 = 0.

### The three points that decide the validity (own derivation)

**(P1) Near the ends every block is small, uniformly in k.** Second derivation of Lemma 2(3), with another partition. Let y = P tau + eta = m + s with an integer
m and abs(s) <= 1/2. Since P = L + 1 - a, L tau = P tau - (1-a) tau = m + s - eta - (1-a) tau, so abs(sin pi L tau) <= pi (abs(s) + eta + tau), and
abs(E_L(tau)) <= (pi/2)[(abs(s)+eta)/tau + 1] on (0,1/2].
- m = 0: s runs over (eta, 1/2] only, because tau > 0. Here abs(E_L) <= L <= P, and the contribution is <= int_eta^{1/2} abs(D_n) <= 1/(48 (n eta)^3).
  This is the only place where a peak of height nL could be seen; it sits at s = 0, that is, at tau = -eta/P < 0, outside of the interval.
- m >= 1: tau >= (m-1/2-eta)/P >= (m-3/4)/P and d tau = ds/P, so the contribution is <= (pi/2)[(int abs(D_n) abs(s) ds + eta)/(m-3/4) + 1/P], and
  int abs(D_n) abs(s) ds <= (1/2) int abs(D_n) abs(sin pi s) ds <= 2/n by Lemma 1(b). The sum over 1 <= m <= P delta + 3/4 is
  <= (pi/2)[(2/n + a/2)(4 + log(4P)) + delta + 1/P].
So int_0^delta abs(g) <= C[delta + 1/L + (a+1/n) log(L+1) + (na)^{-3}]. For L = 2^k, a = alpha/k, n >= k/alpha^2 this is <= C(delta + 2^{-k} + alpha). The
right end follows from the symmetry (2). For a = 0 the peak m = 0 would lie at the end point itself, and then int_0^delta abs(g_k) >= c for every k on
the different scales 2^{-k}: these pieces cannot cancel, in agreement with the theorem of McGehee, Pigno and Smith for integers.

**(P2) The right-hand side.** Block k has the modulus sum n_k^{-1} L_k sum_i c_i = L_k, and all its ranks are <= sum_{j<=k} 4 n_j 2^j <= 8 n_k L_k. So
it contributes >= 1/(8 n_k), and W >= M/8. The constant is realistic: for large k the exact contribution is about 0.168/n_k.

**(P3) The middle.** On [delta, 1-delta], abs(E_L) <= 1/(2 delta) and int_0^1 abs(D_n(P tau + eta))^2 <= (6/5) n, hence
int abs(g_k/n_k)^2 <= 1/(3 delta^2 n_k). Independent signs give the mean square <= M/(3 delta^2), so the L1 norm on the middle is O(M^{1/2}/delta), while W >= M/8.
As n_k is about k/alpha^2, M is about alpha^2 log K and tends to infinity. This is the whole gain: M^{1/2} against M.

(P1)-(P3) use nothing about the size of the numbers R_k, so the exact position of the blocks is irrelevant for the upper bound; it matters only for the
1-separation and the ranks.

## 3. Numerical tests (own code, folder EX/n138_audit_hostile_A_code)

1. `lemma_tests.py`: Lemma 1 for n = 1,...,200 and Lemma 2 for 140 triples (L, n, a), L = 2,...,512, n = 1,...,64, a = 0.5, 0.25, 0.1, 0.02,
   delta = 0.003,...,0.5. Largest quotient (left side)/(right side): Lemma 1(b) 0.16, 1(c) 0.31; first interval 0.16; pointwise bound
   for E_L 0.64; single intervals U_m 0.40; (3) 0.053; (4) 0.11. (2) holds up to 5e-10. Lemma 2(1) was checked with exact rational
   numbers in 48 cases. All inequalities hold.
2. `construction_test.py`: the whole set Lambda as an explicit sorted list of exact rational numbers, (alpha, K) = (1/2, 3..7), (1/4, 3..5),
   (1/6, 4), up to 23,846 frequencies. Confirmed: all gaps are in {1} and {2-a_k}, all numbers different, rank <= 8 n_k L_k, W >= M/8
   (true value W/M = 0.42-0.55), the direct sum over the list agrees with the product formula (error < 3e-11), the bounds for the ends, for the
   mean over all signs of the middle L2 norm, and for the best sign choice hold.
   The quotient itself is not small for such K (the task says so, and it is no contradiction): 1.18, 1.25, 1.31, 1.36, 1.39 for alpha = 1/2, K = 3,...,7.
3. `uniform_in_k.py`, the crux of (3) (is the logarithm really multiplied by a + 1/n only?). Integral of abs(g_k) over (0, 0.02) with
   L = 2^k, a = alpha/k, n = ceil(k/alpha^2):

   | k | 4 | 6 | 8 | 10 | 12 | 14 |
   |---|---|---|---|---|---|---|
   | alpha = 1/2 | 0.0010 | 0.0394 | 0.0617 | 0.0740 | 0.0833 | 0.0901 |
   | alpha = 1/4 | 0.0001 | 0.0241 | 0.0367 | 0.0430 | 0.0477 | 0.0512 |
   | a = 1/2, n = 16 fixed (not the construction) | 0.0000 | 0.2042 | 0.4173 | 0.6198 | 0.8303 | - |

   With a_k = alpha/k the values level off, and they become smaller with alpha; with a fixed jump they grow by the constant amount 0.10 per
   doubling of L, that is, like log L. This is exactly what Lemma 2(3) says, and it shows that a_k -> 0 is really used.
4. `compatibility.py`, see Section 4.
5. `large_K.py`, the true construction (true shifts R_k, L_k = 2^k) for alpha = 1/2 and K up to 100,000: stratified Monte Carlo in tau with exact binary digits,
   mean over the signs, 56,000 samples (statistical error about 0.01). For K = 3 and 7 a run with 320,000 samples agrees with the quadrature (1.184, 1.395).

   | K | 10 | 100 | 1000 | 10^4 | 10^5 |
   |---|---|---|---|---|---|
   | M | 0.732 | 1.297 | 1.871 | 2.447 | 3.023 |
   | mean of int abs(f)/W | 1.46 | 1.83 | 1.98 | 2.05 | 2.07 |
   | sum_k int abs(g_k)/n_k / W (no cancellation) | 1.67 | 2.45 | 2.98 | 3.35 | 3.63 |
   | part of the ends (delta = 0.02), no cancellation | 0.06 | 0.34 | 0.56 | 0.71 | 0.83 |

   Honest reading: these quotients are NOT small and do not decrease in this range. That is what the theory predicts: with the true constants
   (int sinc^4 = 2/3, int sinc^8 = 0.479, lim W_k n_k = 0.1683) I get for large K
     quotient <= about 7.9 delta + 2.75 alpha + 4.12/M^{1/2},  M about alpha^2 log K.
   For alpha = 1/2 the first two terms are 1.5, so no small value can be expected for any K; by this formula a quotient below 1/2 needs log K of the order
   3*10^4 (with alpha about 0.09), that is, N doubly exponential in 10^4. So the smallness cannot be seen numerically; it rests on the proof. What the data do confirm is each ingredient separately: between K = 10^4 and 10^5
   the increments per unit of M are 0.1682 for W (predicted 0.1683) and 0.260 for the ends (predicted 0.258); for alpha = 0.2 (K up to 10^4) the ends give 0.116
   (predicted 0.119), so the ends do become small with alpha, uniformly in K; and for alpha = 1/2 the cancellation factor (line 2)/(line 3) falls from 0.88 to 0.57.

## 4. Compatibility with the positive theorems (sheet and both papers)

Data of the example: Q = 2 (all gaps are 1 or 2-a_k < 2, so lambda_j - lambda_1 <= 2(j-1)); runs of 2^k elements; jumps a_k = alpha/k; in block k the
residues are -i a_k, i <= 4n_k-4, that is, at least 6 turns around the circle. No theorem is contradicted.

| theorem | why there is no contradiction |
|---|---|
| A = Thm 1.7, (a)-(c), Littlewood's case | on (-1/2,1/2) block k has the coefficients e(R_k/2)(-1)^{i(L_k+1)+l} c_i/n_k (checked exactly): real up to one unimodular factor, both signs; such arguments lie in no arc shorter than pi |
| B = Thm 1.1 | the last block gives A <= [n/(3 rho^2)]/[nL/4] = 4/(3 rho^2 L), L = 2^K, so the lower bound c_0 (rho A)^{3/2} is at most C 2^{-3K/4}, far below (log K)^{-1/6} |
| (B1)-(B3), Cor 1.3, 1.6(b) | (B1) needs R_0 > 2^K, because a run of 2^K consecutive elements must not fill the interval; (B2) the same after removal of a fixed number of runs; (B3) needs D^+ < 1, but D^+ = 1 for the union over all K. The constants depend on these data |
| (B4), Cor 1.2 | c_1 (Delta-1)^3 <= c(Delta) <= C (log log 1/(Delta-1))^{-1/6}: consistent |
| C, D = Thm 1.5, Cor 1.6 | for every theta there are 2^K consecutive elements outside theta+Z with all gaps 1, also after removal of K' runs (K large); with K_0 = 2^{K+1}, eta = 1/2 the hypothesis holds, so c(K_0,1/2) <= C (log log K_0)^{-1/6} must tend to 0, as the paper says |
| E = Thm 1.9, Prop chain | the hypothesis holds with Q = 2 and kappa = alpha^2/(16K), because L_k/rank >= 1/(8n_k). So E does apply and gives quotient >= c(2,kappa) > 0; hence c(2,kappa) <= C (log 1/kappa)^{-1/6}. The constant of the proof deteriorates much faster for kappa -> 0 (it contains products over all junctions in one octave, about 1/kappa of them): consistent |
| F = Thm 1.11, Prop arc | the residues of block 1 alone cover the circle: (4n_1-4)a_1 >= 4/alpha - 4 alpha >= 6; F needs an arc < 1/2 |
| (i), Ingham | c(Delta) -> 0 is Cor 2(c); quotient >= 1/(2H_N) and abs(a_j) <= 2 int abs(f) hold (tested: 0.22 and 0.25 of the bound) |
| (ii), (iii) | only upper bounds, or a statement on one method |
| (iv), (v), Cor E | many runs (313 for alpha = 1/2, K = 6); tested: the sum over every run is < 0.0003 of the bound 260.1 int abs(f) |
| (vi), Thm G, H, Cor I | the junctions are fast: a_k = alpha/k > 0.001 log(1+1/l), except possibly at ranks l < 0.001/alpha in block 1; their number is about 2K^2/alpha^2 |
| (G1) | the real example gives C_R = 0 as well |
| (G2) | needs tau != 0; its constant c(1+2 abs(tau))/2 tends to 0 for tau -> 0 by Cor 2(c), as it must |
| (G3) | in a run the phase (-1)^l e(l tau) stays in an arc < pi only for abs(tau) >= 1/2 - 1/L |
| (G4), tau = +-1/2 | the phases are e(i a_k/2), more than 3 turns in block 1 |

Test of the bookkeeping by Nazarov's own theorem: for Delta > 1 the quotient must be bounded below, so the missing mass has to sit just outside (0,1). It
does: for alpha = 1/2, K = 6 the integral over the interval of length Delta divided by W is 1.36, 1.88, 1.97, 2.50, 3.22, 3.74 for
Delta = 1, 1+1/128, 1.01, 1.05, 1.2, 1.5 (the peaks at -a_k/(2P_k) and 1+a_k/(2P_k)).

## 5. Literature (searched 29 December 2026)

Read in the TeX sources of arXiv:
- Jaming-Saba, survey, arXiv:2311.17714, Section 5: "it is tempting to conjecture that T > 1 is requested (as observed by Nazarov, his proof requires
  this)"; Question 2: "Is the condition T > 1 necessary in Nazarov's Theorem. If yes, what is the right behaviour of the constants." The printed version
  (Adv. Pure Appl. Math. 15, no. 3) adds: "On the other hand, Ingham's L1-inequality is valid for T = 1, so that the same might be true in Nazarov's result."
- Jaming-Kellay-Saba, arXiv:2303.10919, introduction: "the question of the validity of this result when T = 1 is open".
- Jaming-Kellay-Saba-Wang, arXiv:2409.07093, after Theorem 1.4: "Also its validity for T = 1/gamma is an open question."
So the case is open in all three, in the form that Theorem 1 of the target decides (gaps >= gamma, T = 1/gamma, weights 1/(k+1), which are equivalent to
1/k up to the factor 2).

Later work. I went through the lists of OpenAlex for the three papers (9, 12 and 4 citing entries) by title and opened those that could treat the case:
C. Saba, thesis 2024 ("the problem is still open for T = 1. Furthermore, its not clear that Ingham's counter-example for the L2-case can be used"); Y. Wang, thesis
2025 ("its validity for T = 2 pi/gamma remains an open question"); Haak-Jaming-Wang-Wang, arXiv:2603.15193 (curved Ingham inequalities) and two papers that cite it
(arXiv:2608.04357, 2610.39475); Ohrysko, arXiv:2610.14981 (uses the inequality for T >= 72 only); Buffe-Duca-Robert, arXiv:2611.33122; Arefev-Semenov, arXiv:2610.06114
(L2 only). Also the December 2026 papers on the Littlewood problem (arXiv:2612.03970, 2612.11148, 2612.39753; integer frequencies). None of them settles
T = 1. A conference abstract of 2024 (Saba, CIRM): "It is unknown if the condition T > 1 is necessary." Searches in arXiv and on the web (non-harmonic, separated or real
frequencies, L1, critical length, counterexample, McGehee-Pigno-Smith, Ingham; English and Russian) gave no counterexample and no positive answer. MathSciNet and
the citation list of zbMATH were not available to me.
Result: open in the literature; NEW AS FAR AS I CAN TELL.

## 6. Issues, fixes, remarks

No fatal issue. No fix is needed for the validity of Claims 1-4. The following concerns the text around the proof.

| no. | place | kind | text |
|---|---|---|---|
| F1 | Section 10, first line of the proposed sheet text | to be fixed | "Literature status: SOLVED" is wrong in the terms of this project: that field describes the literature, where the case is open (Section 5). Write: "\textbf{Literature status:} STILL OPEN (see Section~\ref{sec:prev}): no answer for $\Delta=1$ was found in the literature." The result belongs into the line "Our progress" and into the new theorem; whether the problem is called solved is decided by the readers. The preamble needs \newtheorem*{theoremG}{Theorem G}; the name is easily confused with the items (G1)-(G5) of the same sheet, another letter would be better. The mathematics of the proposed text (statement and idea of the proof) is correct. |
| F2 | Cor 2(b) | optional completion | As claimed (rational frequencies in Claim 1) the proof is complete. For the rate as well: let alpha be a rational number with (1/4)(log K)^{-1/6} <= alpha <= (1/2)(log K)^{-1/6} and delta = (1/2)(log K)^{-1/6}. The quotient is <= 320 (log K)^{-1/6} + 256/log K + 96 (log K)^{-1/6}. Real coefficients and rational frequencies are possible at the same time, since (a) does not change the frequencies. |
| F3 | Section 7: "yes, as they conjectured" | cosmetic, credit | The survey only says "it is tempting to conjecture that T > 1 is requested", and the printed version adds that the case T = 1 "might be true". Write: "yes, as they found it tempting to conjecture". |
| F4 | Cor 2(a) | optional simplification | Theorem 1 gives real coefficients directly, see R1. |
| F5 | Section 6 | cosmetic | `code_A` is cited but is not in the shared folder. I did not see it; all my tests use own code. |

**R1 (real coefficients without averaging).** In t = tau - 1/2 the coefficient of lambda = R_k + iP_k + l is sigma_k n_k^{-1} c_i e(i a_k/2) e(lambda/2). Since
i a_k/2 + i P_k/2 = i(L_k+1)/2, this is sigma_k e(R_k/2) (-1)^{i(L_k+1)+l} c_i/n_k. Replace sigma_k by sigma_k e(-R_k/2). The bounds for the ends use only
abs(f) <= sum abs(g_k)/n_k, and the mean over the signs is the same for fixed unimodular factors. So for a suitable choice of signs
  f(t) = sum_k sigma_k sum_{i,l} (-1)^{i(L_k+1)+l} (c_i^{(k)}/n_k) e((R_k+iP_k+l)t)
has real coefficients and satisfies the bound of Theorem 1 on (-1/2,1/2), with the same constant. (Checked exactly for 26,220 frequencies.)

**R2 (one sequence for all c).** There is one infinite sequence lambda_1 < lambda_2 < ... with all gaps in [1,2] for which no c > 0 works. Let Lambda^(s) be finite sets
as in Theorem 1 with quotient <= 1/(s(M_{s-1}+1)), where M_{s-1} is the number of elements of Lambda^(1),...,Lambda^(s-1), and put translates of them one after the
other with gaps 1. The new ranks are r + M_{s-1} <= (M_{s-1}+1) r, so the quotient of the s-th sum with the new ranks is <= 1/s. So the answer is also negative if
the constant may depend on the sequence.

**R3 (what becomes outdated in the sheet and in the two papers).** Not errors of the target, but the integrator has to change them.
- Sheet: the last bullet of "General coefficients" (G5: "So the general case needs another idea"), "The case tau = 0 is the open question" in (G2), the first
  sentences of "What remains open" ("is C(1) > 0?"), the lines "Literature status" and "Our progress" ("The result is partial because ... it remains open").
- `paper/mps-critical-length`: abstract ("For general frequencies and coefficients Nazarov's question remains open. We describe what a counterexample would have
  to contain"), Sections 1.1 and 1.5, Remark on real coefficients in the last section ("the open case is that of real coefficients of both signs"). Corollary 1.8 stays
  true, and the example satisfies all its conclusions. Question 10.2 (runs of equal length, alternately in Z and 1/2+Z) stays open.
- `paper/mps-inequality`: abstract and introduction; Question 9.1, first part: NO, and quantitatively C^{(k)} <= C (log k)^{-1/6}, because the example has at most
  sum (4n_k-3) <= 4K(K+1)/alpha^2 lattice runs, so log K >= c log(number of runs); the second part (does C^{(k)} decay more slowly than 1/k?) stays open. Question 9.4(b):
  NO for every G >= 2 (all gaps are <= 2); for 1 < G < 2 this construction decides nothing, because its jumps tend to 2. Question 9.5 (is C(1) = C(Delta_0) for some
  Delta_0 > 1?): NO, since C(1) = 0 < C(Delta_0). Question 9.4(a) (two cosets) is not touched.
- The constants of Theorems D and E must degenerate: c(K_0,1/2) <= C (log log K_0)^{-1/6} and c(2,kappa) <= C (log(1/kappa))^{-1/6} (Section 4).

## 7. Two closing paragraphs

**(1) Does the example answer the question of the sheet exactly as asked?** Yes. The question is whether the inequality int_{-1/2}^{1/2} abs(sum a_j e(lambda_j t)) dt >= c sum abs(a_j)/j holds
with one absolute c > 0 for all N, all real lambda_1 < ... < lambda_N with gaps >= 1 and all complex a_j. Theorem 1 gives for every eps > 0 a finite 1-separated set and complex
(even real) coefficients with quotient <= eps, on the interval of length exactly 1, with the ranks counted from 1 in the whole set. So Delta = 1 is not allowed in Nazarov's theorem, and his
constants tend to 0 as Delta decreases to 1. It is also negative in the weaker reading with a constant depending on the sequence (R2). Still open: the size of the constants
(c_1 (Delta-1)^3 <= c(Delta) <= C (log log 1/(Delta-1))^{-1/6}, and 1/(2H_N) <= C_N(1) <= C (log log N)^{-1/6}, both with a very large gap), frequencies in two cosets Z and 1/2+Z with many long runs
(the work log constructor_A2.md announces a positive answer there; not audited; it would not contradict Theorem 1, whose sets need more and more cosets), and sets with all gaps <= G for a fixed G < 2.

**(2) Novelty and credit.** I found no earlier counterexample and no earlier positive answer (Section 5); the case is stated as open in Jaming-Kellay-Saba (2023), Jaming-Saba (Question 2),
Jaming-Kellay-Saba-Wang (2024/25) and in two theses (Saba 2024, Wang 2025). The question is Nazarov's; the expectation that Delta > 1 is needed is in the survey, by analogy with Ingham's L2 example. That
example (one junction with jump near 1/2, the function (1+z)^{-alpha}) is a different mechanism and cannot give an L1 counterexample, by (iv) of the sheet. The phenomenon that most of the L1 mass sits just
outside of the interval is known for nonnegative coefficients (Bonami-Revesz, Theorem 5, quoted on the sheet); but there the inequality is true at Delta = 1 (Theorem A), so this is not a precursor of the
result. The tools (fourth power of the Dirichlet kernel, sampling on a shifted grid, random signs, orthogonality) are standard and should be called so; the combination, in particular the shift by a/2 that
hides both large peaks of E_L at the same time, appears to be new.
