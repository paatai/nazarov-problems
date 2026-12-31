Curated by Paata Ivanisvili

# Second reader: Addition B of n055_s2_blind_reconstruction.md (all large R, every exponent below 2s/(s+3))

**Verdict: VALID.** For 1 < s <= 3, d > s and mu nonzero, nice and reflectionless: R^{-g} mu(B(0,R)) tends to infinity for every g < 2s/(s+3); for s = 2 every g < 4/5, for s = 3 every g < 1. Nothing has to be repaired. Started Tue Dec 29 10:37:24 PM PST 2026. Text: `EX/n055_s2_blind_reconstruction.md`, md5 fa1e6eb9be38c51a6f76c3971f185c69.

Notation as in the text: M(R) = mu(B(0,R)), nu = chi_R mu, m = nu(R^d), alpha = m/R^s, G_R the square function of nu, F(R) = int G_R^2 dnu, T = int abs(V)^2 dnu.

## Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| (B1) good scales | n = floor(delta log_8 R_j) failures give M(R_j) > 8^{pn} M(8^{-n}R_j) >= 8^{-p} R_j^{p delta} M(R_j^{1-delta}); M(R_j^{1-delta}) >= c > 0 for large j; p delta > g+1; 8R <= R_j because i >= 1; R_j <= R^{1/(1-delta)} | OK |
| (B2) H and the sign | H converges absolutely by (0); inner cut-offs: where both points lie in B(0,3R) the cut-off is 1, otherwise the points are at distance >= R, so dominated convergence; outer integral = -int f_1 H dmu | OK |
| (B2) equation for nu | symmetrization gives (1/2)double-int K(f(x)-f(y))dnu dnu + int f_1 H dmu for the first part of V^0; the term -chi_R H cancels the last integral | OK |
| (B2) vector q | the difference of the two sides vanishes on the kernel of f -> int f chi_R dnu; f = 1 gives q; int chi_R dnu >= M(R), m <= M(8R) <= 8^p M(R) | OK |
| (B3) bounds of V | near part (2/R) int_{abs(x-y)<3u} abs(x-y)^{1-s} dmu <= C u/R; far part C(u/R) int_{2u<abs(x-y)<11R} abs(x-y)^{-s} dmu <= C(u/R)(1+log(R/u)); q chi_R and chi_R H have gradient O(1/R) | OK |
| (B3) V as a test field | V is bounded with modulus u(1+log(R/u))/R; mollifications keep the modulus and converge uniformly; the majorant abs(x-y)^{1-s}(1+log) is integrable for nu x nu | OK |
| (B4) far pairs | (C/R)(eta R)^{1-s}(1+l) m^2 = C(1+l) eta^{1-s} alpha m | OK |
| (B4) near pairs | D_R nu <= alpha; sum over r_i = 2^{-i} eta R of r_i(1+l+i)(alpha+(l+i)^{1/2} G) <= C eta R[(1+l)alpha+(1+l)^{3/2}G]; Cauchy-Schwarz and Proposition 3; T is finite, so the term with T^{1/2} may be absorbed | OK |
| (B4) exponent | alpha <= C R^{g'-s}, m <= C R^{g'}: 2(g'-s)/(s+1)+g' = ((s+3)g'-2s)/(s+1) < 0; alpha >= c R^{-s}, so log(1/alpha) <= C log R | OK |
| (B5) | Fatou along the good scales; D_R mu(x) <= R^{-s} M(5R); point mass excluded | OK |
| Prop. 3, Lemma 4 | first radius 8^j r with nu(B_{j+1}) <= 8^{s+1} nu(B_j); inner part summed with the factor 8^{-(j-i)}; test field phi e; R_r nu bounded by C(Lambda + sup abs(V)) uniformly in r | OK |
| Prop. 3, Lemma 5 | (a) F_kappa bounded and Hoelder of order -kappa, mollifications admissible; (b) only weak convergence in L^2(nu) is needed because V is fixed | OK |
| Prop. 3, 3.3 | nu * phi_eps has growth C Lambda r^s (uses s < d); T_kappa(rho_eps) -> T_kappa(nu) for fixed kappa < 0; Fatou in N and in kappa | OK |
| Prop. 3, Lemma 7 | bracket is O(abs(y-x)^2) because 1-(1-beta)-beta = 0; antisymmetric term; third term gives +beta | OK |
| Prop. 3, 3.5 | exponents: sigma+1-s' = 1-beta, outer weight e^{-(1-beta)u}; L_l integrable: e^{(1+beta)tau} at -infinity, e^{beta tau} at +infinity (here beta < 0 is needed for l = 0, 1) | OK |
| Prop. 3, Lemma 9 | composition formula recomputed; a, b, c, e; continuation over z = 0 (l = 0) and z = -1 (l = 1) | OK |
| Prop. 3, Lemma 10 | a-b = e-c = (s+1)/2 <= 2 (only use of s <= 3); (6), (7), (8) recomputed; a+b-c-e = s'-d-1 | OK |
| Prop. 3, 3.8 | exponent sigma-beta = s, so j does not depend on beta; one vanishing moment | OK |
| Logic | the negation of lim R^{-g}M(R) = infinity is M(R_j) <= C R_j^g along a sequence; the proof excludes this for every g < 2s/(s+3) | OK |

## Remarks (all cosmetic)

1. (B2), after "with cut-offs that tend to the indicator of B(0,8R)" add: "(dominated convergence: if both points lie in B(0,3R), both cut-offs are 1; otherwise the points have distance at least R, and int f_1 dmu = 0 gives absolute convergence of the outer integral)".
2. (B4), before "Hence T <=" add: "(T is finite, because V is bounded)".
3. Credit: 2s/(s+3) is the formula 2k/(3s+3-2k) of `paper/reflectionless-cubic-identity`, Theorem 3(a) (non-integer s, k = ceil(s)), at k = s. New are the integers s = 2 and s = 3; for non-integer s the exponent of that theorem is larger.
4. The statement improves the sheet N055 at s = 2 (1/5 -> 4/5) and at s = 3 (0.0105 -> 1) for all large R. It does not reach s/2, so Question 10.4 stays open.

## Log
22:37 start; 23:11 B1 to B5 done; then Section 3 of the text (Proposition 3) line by line.
23:12 verdict. Part (2) of the task (improvement) is in `targets/riesz-growth-all-radii/constructor_H.md`. No numerical test was made. Automated reader.
