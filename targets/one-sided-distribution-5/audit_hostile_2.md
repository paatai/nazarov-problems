Curated by Paata Ivanisvili

# Hostile audit of N130, text `n130_5b_audit_version.md` (md5 1e15eafb71a66c4c16447499c7d6494c)

Started: 2026-12-30 08:58 PST. Same auditor as `n130_5_audit_hostile.md`. Read: the frozen text, `targets/one-sided-distribution-4B/constructor_B.md` (called [4B]), `targets/one-sided-distribution-3/constructor_A.md` (Theorem 1), the sheet. No other report was read.

## 0. Verdicts (filled at the end)

* **Proposition F: VALID.** (Lemmas 1-6, 8-10, Proposition 7: VALID; errors of different scales are added, the factor Lambda^2 = e^{M/20} occurs once.)
* **Theorem D: VALID**, given [4B] (Lemmas 6, 9, Propositions 7, 8 there are applied with all hypotheses). C_D is absolute.
* **Theorem E: VALID.** c_E is absolute, M_f depends on f and eps (to be said in the statement, K6).
* **Corollary G: VALID.** Order: K, eps(K), C_1, M_0, M; no circle.
* **Theorem H: VALID.** One loss M -> M/20 for all scales; no condition on X, abs(E), abs(Sigma).
* **Theorem I: VALID**, given Theorem 1 of `one-sided-distribution-3` (through it N134).
* FH: items 2 and 3 are used exactly as stated (3. for r and 2r in Lemma 4, and once for the bound w_0). For H and I "covered by the J_n" is enough (K2).
* To be fixed: interpretation and wording only (K1-K6), no proof is affected.

## 1. Table: step - what I checked - result

### 1.1 Section 1 (FH) and Section 2

| step | what I checked | result |
|---|---|---|
| FH, item 3 from small local measure | a piece that meets [-2r,-r] lies in [-4r,-r/2] (otherwise it covers one of the two neighbouring blocks, whose measure is small); three blocks r/2, r, 2r >= R_*/8 | correct |
| gamma, Gevrey class | (1+eps)(1-eps/2) = 1 + eps/2 - eps^2/2 >= 1; order 1/gamma > 1, so compactly supported functions exist | correct |
| parameters | 2k log 17 = 0.0472 M <= M/20; k log((A-4)/5) >= 803 (M/120 - 1) >= 2M; (b lambda)^gamma = (C_1 M^{1+eps}/64)^gamma >= C_1^{1/2} M | correct |
| "every piece that meets (-inf,-R_*/4) has length <= w_0" | take r = abs(x) for a point x of the piece, r > R_*/4 >= D_0/4; short: delta M/r <= 4 delta M/D_0 = w_0; long: counted in 3., so <= delta M/D_0 | correct; first use of 3. |
| Lemma 1 | on supp Theta^v: abs(t) >= lambda/2, so abs(v) <= b lambda/8 <= b abs(t)/4; Cauchy-Schwarz with weight 1 + lambda^2 xi^2; (Phi-Theta)^v = Phi^v kappa(./lambda) has support in (-lambda,lambda); works for bounded sigma_1 (no decay needed) | correct |
| (2.2), symmetry | B_f(rho,sigma) = int rho f conj(conj(sigma)(D) f); B_{f#}(sigma,rho) recomputed | correct |
| Lemma 2 | only f(y), y < -R_*/4 enters; f = sum f_n + nu there with norm(nu) <= e^{-M}; conj(sigma) is of the same type (conj Phi_v = Phi_{-v}); pieces with rho f_n not 0 do not reach -R_*/4 (length <= lambda/8). Uses of item 2: covering of E by the J_n and mutual distance >= lambda, exactly as stated; "coincides" is needed only in Section 7 (interior points of pieces lie in U(E)) | correct; the frequency position does not enter, so also s of order R_* << r is allowed |

### 1.2 Sections 3-5 (Lemmas 3-6, Proposition 7)

| step | what I checked | result |
|---|---|---|
| Lemma 3 | the phases e(-c zeta) cancel; two half-plane estimates; P_{eta+2y} <= (4/3) P_{2y} for eta+2y in [3y/2,5y/2]; P_{2y}(xi-t) <= 1.5 P_{2y}(xi_0-t); product (8/3) e^{4 pi w y} | correct (3 e^{5 pi w y} is generous) |
| Lemma 4 | r = abs(x_c)+D_i-b; 4r >= abs(x_c)+4D_i+b iff 5b <= 3 abs(x_c); w_i = 4 delta M/D_i >= 4 delta M/r, so each such piece is counted in 3. for r or for 2r; number <= (2 delta M/D_0)/w_i = D_i/(2D_0); bad measure <= 2 delta M/D_0 + D_i/64 | correct; item 3 is used for r and 2r, r >= R_*, exactly as stated |
| (4.1), Lemma 5(a) | nodes with distance >= abs(j-j') 2D_i/k; (5k)^{k-1}/(k-1)! <= e (5e)^{k-1}; density of x_j^omega is k/abs(G); a point lies in O_{c,i} for <= 4D_i/D_0 cells; 2ek(5e)^{k-1} <= 17^k for large k (5e = 13.6) | correct; the bound Lambda does not depend on i |
| Lemma 5(b) | contour abs(z-x_c) = AD, D >= D_i | correct |
| Lemma 6 | H is entire, growth from Lemma 3 with y = 2AD+2b, 5 pi 2.1 * 8 * 10^{-4} = 0.0264; sum over infinitely many cells: sum_c D_0 P_{2y}(xi_c - t) <= C and int mu <= 1; result C Lambda^2 e^{-M} + C Lambda e^{-1.9M} | correct |
| Prop. 7, order of the replacements | (beta^i,tau^i) -> (beta^i,tau^{i+1}): beta^i*Phi vanishes on pieces longer than w_i, w_i D_{i+1} = 8 delta M; (beta^i,tau^{i+1}) -> (beta^{i+1},tau^{i+1}): tau^{i+1}*Phi' vanishes on pieces longer than w_{i+1}, w_{i+1}D_{i+1} = 4 delta M. In both cases beta^i and beta^{i+1} are compared with the same beta: errors add up, Lambda^2 occurs once | correct |
| Prop. 7(a) | beta^K*Phi lives on x < -X | correct |
| Prop. 7(b) | cells -R_*-5D_0 <= xi_c <= -R_*; Z_K; D_K in [t/10, 2t]: at most 5 values (log_2 20 = 4.3); exponents: M/20 - M/4 = -M/5, (2K_0+2)e^{-0.9M} <= e^{-M/3} | correct |

**Key point.** The displacement D_i is measured from the *base cell*, equally in x and in xi, and not from the origin. Therefore base cells (x_c, xi_c') with any ratio abs(x_c)/abs(xi_c') are admissible, and a long piece (relative to D_i) is only avoided, never used. This removes the condition on the lengths and also the problem of low frequencies of long pieces.

(Numerical test with random data, 4 pieces: Lemma 8 holds to 16 digits at three points; in Lemma 3 the largest quotient of both sides over 1500 random discs is 0.24.)

### 1.3 Section 6 (Lemmas 8-10, Proposition F)

| step | what I checked | result |
|---|---|---|
| Lemma 8 | q_t(y) = b^{-1/2} int q^(v) e(v(y-t)/b) dv; q_t(x) b^{-1/2} e(v(y-t)/b) = Phi_v(x-t) e(v(y-x)/b); integration over t <= -p gives beta*Phi_v and the shift xi -> xi + v/b | correct |
| Lemma 9 | sup over tau of int tau H_v, tau = 0 on (-R_*,inf), is int_{xi<-R_*} abs(H_v); Lemma 2 + Prop. 7(a); for abs(v) > V only int abs(m) <= C and the decay of q^; G_p >= 0 is needed to pass from phi_b*G_p to G_p | correct; the estimate is for *all* columns x <= -p and all rows xi <= -R_*-2D_0 at once, no summation over scales is left |
| Lemma 10 | (i) phi(D) has a kernel supported in abs(x-y) < lambda, also for unbounded Y; (ii) for fixed n only t in an interval of length b + abs(J_n) <= 2b; mass of q_t^ outside [-D_0,D_0] | correct |
| Prop. F | p = R_*+D_0, a_p = 1 left of -p-b/2, dist = 6R_*-2D_0 >= 2D_0; the indices with J_n in (-inf,T] exhaust E left of T because T is not an interior point; second half by symmetry with (2.1) of [4B] | correct |

### 1.4 Section 7 (Theorem D) against [4B]

The statements of Lemmas 1, 6, 9, Propositions 5, 7, 8 and the proof of Theorem C in [4B] were read again.

| step | what I checked | result |
|---|---|---|
| cut points | Lemma 9 of [4B] with start -8R_* needs 8R_* >= 2000a, true since 2000(a+b) <= A_0 <= R_*; T_* in [-9R_*,-8R_*]; T_* and T_0 depend only on U(E), not on the mesh | correct |
| number of steps | N <= 2a/alpha+1, N' <= 2b_1/beta+2, c_0^{-1/2} = 256: N+N' <= 2^{10}(a b_1')^{1/2}+3; inner square: a_1'b_1' <= a_1b_1+3 | correct |
| boundary data | i = N: T = -inf, trivial. j = N': Prop. F for the corners (T_i, S_*), for *all* cut points T_i at the same row; cut points are not in U(E), so not interior points of pieces | correct |
| induction | Prop. 7 needs product of masses <= alpha beta = c_0 and m_0 <= m <= M; Prop. 8 needs m >= 3*10^4 b abs(J), abs(J) <= 200a; guaranteed by M' >= C_D(1+ab), because no level below M' is used | correct |
| Step 2 | P_{<S} is decreasing in S, so S(T_*,S_0;M_1) gives the first half of S(T_*,S;.) for S <= S_0, and Lemma 6(a) gives the second half at points S not in U(Sigma) | correct |
| constant | M/10 and 3^{-n} are absolute; C_D does not depend on eps (important for Corollary G) | correct; should be said |

### 1.5 Section 8 (Theorem E, Corollary G)

| step | what I checked | result |
|---|---|---|
| Theorem E | if the sum is <= c_E log^2 M then a, b <= c_E log^2 M, both roots together <= 2 c_E^{1/2} log M, so M' >= M^{1/2} >= C_D(1+ab) for large M; A_0 = 2000(a+b)+log M <= D_0 <= R_*; T, S -> -inf with abs(T), abs(S) <= C log^2 M | correct |
| end of the proof in [4B], Section 7 | needs only S(T_k,S_k;M'_k), M'_k >= M_k^{1/2}, log M_k <= abs(T_k), abs(S_k) <= C log^2 M_k, and f fixed; the decomposition f = g+h in Section 6 there uses only S(T,S;M') | correct |
| quantifiers | c_E depends only on C_D, hence not on eps; M_f depends on f and on eps (and through eps on K in Cor. G) | correct; state it |
| Cor. G, order | K -> eps(K) with C K^3 eps < c_E/2 (C, c_E absolute) -> C_1(eps), M_0(eps) -> M large. No circle | correct |
| Cor. G, FH | lambda = M^{-eps}, D_0 = C_1 M^{1+2eps}, R_* = 2^{M^{3eps}}; blocks [-2r,-r], r >= R_*/8, meet two dyadic intervals with i >= M^{3eps}-4, so measure <= 3K M^{-3eps} <= (delta/(3C_1)) M^{-2eps} for large M; log_2 X <= M^K | correct |
| Cor. G, sums | a, b <= 4K^2 log M; a_1, b_1 <= K(2 + 3 eps log M + o(1)); left side of Theorem E <= C K^3 (eps log^2 M + log M) | correct |

### 1.6 Section 9 (Theorems H, I)

| step | what I checked | result |
|---|---|---|
| H, Step 1 | Prop. 7(b) with R_* = D_0 = R: tau supported in [-5R,-R], beta = 1_{(-inf,-p]}, p >= R (all far columns at once); Lemma 3 with xi_0 = 0, y = 2AR+2b: (C/R) e^{M/30}; k points in alternate parts of [-5R,-R], distance >= abs(j-j') 2R/k; k e (15e)^{k-1} <= 42^k; 42^k = e^{0.0312M}, 0.0312-1/6 < -1/8; contour error <= e^{-M}/R | correct; positive frequencies up to 10R included |
| H, Step 2 | dist([-3R,3R], outside of [-8R,8R]) = 5R >= 2D_0; exponent 1/16 > 1/17; for all p in [R,3R/2] | correct |
| H, Step 3 | a(D) chi_* (1-a_{5R/4}(D)): frequency gap R/4-b > 2 lambda, chi_* moves frequencies by <= 2 lambda up to e^{-2M}; this replaces Step 2 of the first text and needs Step 2 only for p = 5R/4 | correct |
| H, Steps 4, 5 | z = 0 left of -R-b/2; three regions; no information on f on (0,inf) is used, because a(D)f is small on [-3R,3R]; (1-a)f = 0 left of -2R; e^{-M}+4e^{-M/17} <= e^{-M/20} | correct |
| "only one loss" | H is applied once, for all scales beyond R; inside, Lambda^2 = e^{M/20} and 42^k occur once each | correct |
| Theorem I | M' = M/20 (since norms are <= e^{-M/20}, integrals <= e^{-2M'}); J = 4+2 kappa_0 log M; same table as in 1.4 of the first report; R >= C_1 M^{1+eps} -> inf gives F -> f | correct |
| Remark: Theorem A of the first text is contained in H | FH(M,lambda',R) with lambda' = C_1M^{1+eps}/R <= lambda; no piece is long, so 3. is empty; the conclusion is stronger (norm e^{-M/20} instead of e^{-M/40}); delta is smaller here (A = 100e^{800}) | correct up to the value of delta and the definition of F |

## 2. Attempts to refute

* **Combs.** A comb can be cut off at the distance D from a base cell only if most teeth at this distance have length >= c M/D. For the regularized Dirac comb, and for the fixed function f_b = (1+H)^{-b} sum delta_n of my first report, every dyadic block [-2r,-r] has teeth of length about M/(pi r), total length about M/pi, so 3. fails by the factor M^{1+eps}. No contradiction; and it shows that *some* bound on the total length of the long pieces is necessary (at least < M/pi for lambda < 1). Between c lambda M^{-eps} and c M I know neither a proof nor an example.
* **One long piece, low frequencies.** A piece J at -r with abs(J) = c w_0 >> M/r and a hypothetical content at the frequency -s, s << r (this is not excluded by the growth of its transform alone). The base cell (J, -s) is moved by D_0, 2D_0, ... in both variables; at the start all pieces are short relative to D_0. So the point is covered. I tried to use pieces of E at -r-D_i that are long relative to D_i for *all* i: this needs more than D_i/(2D_0) pieces of length > 4 delta M/D_i in O_{c,i} for some i, i.e. total length > 2 delta M/D_0 in two dyadic blocks. Excluded by 3.
* **A base cell next to a long piece, or a long piece that crosses the boundary of a cell or of -R_*/4.** Only bumps of width b around the nodes matter; relevant pieces have length <= w_0 <= lambda/8 and do not reach -R_*/4. Fine.
* **Infinitely many cells and pieces.** beta may be 1 on a whole half-line; the bounds are sup abs(beta^i) <= Lambda and sum_c D_0 P_{2y}(xi_c-t) <= C, int mu <= 1. No summation over cells or scales is hidden.
* **Slow decay of f.** In F, D, E, G the condition log_2 X <= e^{M/10} is really used (Prop. 7(a)): it is a (mild) condition on the left tails of f and f^, int_{-inf}^{-X} <= e^{-2M}. In H and I it is not needed, because tau has a short support there and the pigeonhole principle applies.
* **f = 0 on R_-, or f^ = 0 on R_- (one set empty).** Theorem E then says that the other set has measure >= c log^2 M; true, since log abs(f^) is integrable against d xi/(1+xi^2), so this set covers most of (-cM,0).

## 3. Issues

| no. | place | issue and fix | kind |
|---|---|---|---|
| K1 | title, "There is no condition on the length of a single piece", "pieces of any length" | 3. implies that every piece beyond R_*/4 has length <= 4 delta M/D_0 = c(eps) lambda M^{-eps} (this is used in Section 2). **Fix:** "no condition of the type delta M/abs(x) on the length of a single piece; by 3. each far piece has length <= c(eps) lambda M^{-eps}". | wording |
| K2 | FH, item 2, "coincides" | needed only for F, D, E, G. **Fix (makes H, I stronger):** "In Theorems H and I it is enough that E cap (-inf,-R/4) is *covered* by the J_n: Lemma 2 and Step 2 use only that f is small outside of the union, and Step 5 uses E itself." So for H and I a cluster whose hull is shorter than delta M/r is harmless; in D, E, G the measure of the hulls counts. | to be fixed (small gain) |
| K3 | "can be sharp only if there are critical chains ... measure about K/i in the i-th dyadic interval" | not proved, heuristic. A total mass about log M can also sit on few dyadic blocks (e.g. mass 1 on the blocks i = 2^j) with light mass elsewhere; if the heavy blocks contain long pieces, neither Corollary G nor Theorem 1 of `one-sided-distribution-3` (which counts *all* occupied blocks) applies. **Fix:** "The simplest scenario in which the bound of [4B] would be sharp is a critical chain: ... [heuristic]". | to be fixed (interpretation) |
| K4 | Section 10, "in this class", "for sets without clusters" | the class of Theorem E is FH, i.e. also 3. **Fix:** "for sets that satisfy FH". | to be fixed (interpretation) |
| K5 | Section 10, "Not decided": "for most scales r ... for every lambda in (M^{1+2eps}/r,1)" | the complement of the proved case is larger: for every admissible lambda there is *at least one* r >= R_*/4 at which 2. or 3. fails (lambda is the same for all scales in FH). **Fix:** say so. | to be fixed (interpretation) |
| K6 | Theorems D, E | say that C_D, c_E do not depend on eps, and that M_f depends on f and eps; in Theorem E list the hypotheses (FH, E, Sigma in (-X,0), log_2 X <= e^{M/10}, a, b < infinity). Corollary G needs this. | to be fixed (statement) |
| K7 | notation | b = D_0/64 and b = abs(Sigma); a = abs(E), a_p, a = a_{3R/2}; K number of scales and constant in Cor. G; k_lambda, k | cosmetic |

No fatal issue, no gap inside a proof.

## 4. The points that decide the validity (own derivation)

1. *Two ways to compute one number.* For bumps rho = rho_1*Phi, sigma = sigma_1*Phi' (width b, b lambda >= M^{1+eps}) the number B(rho,sigma) = int sigma conj(f^) (rho f)^ equals, up to C sup abs(rho_1) sup abs(sigma_1) e^{-M}, both int sigma_1 H_rho with H_rho entire in xi (built from the pieces J_n that rho sees) and int rho_1 H'_sigma with H'_sigma entire in x (built from the pieces J'_n that sigma sees). The first form needs only the gaps of E and the smoothness of sigma, the second one only the gaps of Sigma and the smoothness of rho.
2. *Moving outwards.* If rho sees only pieces of length <= w, then H_rho grows at most like e^{C A w D} in discs of radius AD; for wD <= 8 delta M this is e^{M/30}. So sigma_1 may be replaced, cell by cell, by a density at the distance about D with the same moments of order < k, k = [M/120]; the error is e^{M/30} (5/(A-4))^k << e^{-M}. The new density has modulus <= 17^k *for every D*, because the interpolation nodes and the cell have the same geometry at every scale. It may avoid the b-neighbourhood of all pieces of length > w', if these have density <= 1/32 there: this is condition 3.
3. *No accumulation.* sigma^i and sigma^{i+1} are both compared with sigma (not with each other), rho^i and rho^{i+1} with rho. Hence B(rho,sigma) = B(rho^K,sigma^K) + O(K e^{-0.9M}), and the last term is small because f, f^ are small beyond X, or by the pigeonhole principle.

I found no error in these three steps. They also answer the question that my first report left open (long pieces with low frequencies): the displacement is measured from the base cell.

## 5. Which theorem should be on the sheet

Theorem I, in the slightly stronger form of K2 (it contains Theorem B of the first text up to the value of delta). Proposed text:

```latex
\textbf{Theorem} (far parts without clusters, 30~December 2026). \emph{Let $0<\varepsilon\le\frac14$, $\kappa\ge1$. There are an
absolute constant $\delta>0$ and $C=C(\varepsilon)$ with the following property. Let $f\in L^2(\R)$. Suppose that for a sequence $M\to\infty$ there are
$E,\Sigma\subset\R_-$ with $\int_{\R_-\setminus E}|f|^2+\int_{\R_-\setminus\Sigma}|\hat f|^2\le e^{-2M}$ and $\lambda\in(0,1]$ such that, with $R=CM^{1+\varepsilon}/\lambda\le M^\kappa$,
the set $E\cap(-\infty,-\frac R4)$ is covered by intervals with mutual distances $\ge\lambda$, and for every $r\ge\frac R4$ those of them that meet
$[-2r,-r]$ and are longer than $\delta M/r$ have total length $\le\delta M/R$; and let the same hold for $\Sigma$. If moreover
$(1+|E\cap(-2R,0)|)(1+|\Sigma\cap(-2R,0)|)\le M/\log^5M$, then $f=0$.} Nothing is assumed in $(-\frac R4,0)$, and $E$, $\Sigma$ may have infinite measure.
So for functions of this kind question~(a) is true up to logarithms, and question~(c) is true. (Uses the answer to N134.)
```

Corollary G may be mentioned in one sentence of the discussion (the simplest scenario for sharpness of log^2 M is impossible without clusters), not as the main result.

## 6. What stays open, exactly

1. (a), (b), (c) of the sheet for arbitrary exceptional sets. Unconditionally only (1+A(M))(1+B(M)) >= c log^2 M is known; no power of M, no example with a product << M.
2. Exactly the sets that violate the hypothesis of Theorem I: for every lambda in [C M^{1+eps-kappa}, 1] and every covering of the far part by intervals with gaps >= lambda there is an r >= R(lambda)/4 such that the covering intervals that meet [-2r,-r] and are longer than delta M/r have total length > delta M/R(lambda) (for E or for Sigma). There are two kinds: *clusters* (many tiny pieces with gaps < lambda whose hulls are long), about which Theorems F-I say nothing;
3. and *heavy blocks without clusters*: dyadic blocks beyond R in which pieces longer than delta M/r have total length between c lambda M^{-eps} and c M. One such block interrupts the telescoping (F-I), and Theorem 1 of `one-sided-distribution-3` helps only if E occupies few dyadic blocks altogether. The combination "few heavy blocks, all others light" is not treated; with the present tools I would expect a constant *factor* of the level as the cost of each heavy block, so at most c log M of them could be passed [heuristic, no proof].
4. Whether condition 3. can be relaxed to total length <= c M (combs show that c < 1/pi is necessary for lambda < 1), and the size of delta.
5. (b): the loss log^5 M excludes any statement with constants B, B'; even under FH the Morgan-type question (b) at the critical exponents 1/p+1/p' = 1 is not answered.

## 7. Novelty and credit

Same search as for the first text (30 December 2026): nothing on two half-lines beyond Nazarov's theorem on sets of finite measure (1993, 2.5), Malman (arXiv:2310.20188, one decay condition) and the qualitative quotation in Kulikov-Nazarov-Sodin (arXiv:2306.14013). New as far as I can tell. Credit to be kept: the corner induction, the statements S(T,S;m) and the question of critical chains are from [4B]; Theorem 1 of `one-sided-distribution-3` and N134 for Theorem I.

Not checked: the proofs in [4B] and in `one-sided-distribution-3` (audited elsewhere); I read them, but I checked only the statements, the induction of Section 6 and the end of the proof of Theorem B in [4B].
