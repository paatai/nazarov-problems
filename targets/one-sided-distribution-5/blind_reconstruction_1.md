Curated by Paata Ivanisvili

# N130, target one-sided-distribution-5: blind reconstruction (Theorems A and B)

Source used: only EX/blind_inputs/n130_5_blind_statements.md (md5 c46c942f223de3efb6084f43c52faf5c). No other file of the project on this subject was opened.
Started 08:18, finished 08:43 Pacific time, 30 December 2026.

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Theorem A | **PROVED** (complete proof in sections 0-5; both integrals are <= e^{-4M/5}, which is stronger than the claimed e^{-M/20}) | 1 (no hint asked or received) |
| Theorem B | **PROVED** (section 6; from Theorem A and the allowed Theorem 1; "0 < lambda_j <= 1" is read as in Theorem A, see 7.3) | 1 |

Supplement (section 7, not needed for the verdicts): Theorem A holds already for R >= C_1'M/lambda (instead of M^2/lambda), and with e^{-(2-eps)M} for every eps > 0 (delta, C_1, M_0 depend on eps).

## Plan of the proof of Theorem A (idea)

1. Let g be the Gaussian 2^{1/4} e^{-pi t^2}, V f(x,xi) = int f(t) g(t-x) e^{-2 pi i t xi} dt and S = |V f|^2, so that int int S = ||f||^2.
   Let Psi = S * (k tensor k), where k >= 0, int k = 1 and k^ is supported in [-lambda/2, lambda/2] (k lives at the scale 1/lambda, with tails exp(-c sqrt(lambda |x|))).
2. For fixed x the Fourier transform of S(x, .) is the autocorrelation of t -> f(t) g(t-x). The factor k^ keeps only the shifts |y| <= lambda/2. The gaps of length >= lambda
   force the two points t, t+y to lie in the SAME interval J_n; hence |y| <= const delta M/|x|. So Psi(x, .) is, up to errors of total L^1 norm about e^{-M}, a function with spectrum in
   |y| <= const delta M/|x|, that is, a polynomial of degree <= K = theta M on |xi| <= A|x|. The same holds with x and xi interchanged.
3. So Psi is a polynomial in each variable separately at each scale X_j = 2^j X_0. By a two-variable argument there are polynomials P_j(x,xi) close to Psi on [-2X_j,-X_j]^2, neighbours P_j, P_{j+1}
   are close to each other, and P_j -> 0 on every fixed square because int int Psi <= 1 (Liouville-type argument). Hence Psi, and then S, is exponentially small in L^1 on
   {x < -cR, |xi| <= B|x|} and {xi < -cR, |x| <= B|xi|}.
4. The exponential smallness of S on this set gives the two estimates of Theorem A (cut-offs of Gevrey class 2, off-diagonal decay).

(Details: the sections below.)

## 0. Conventions and the order of the constants

R_- = (-infinity,0); 1_Y is multiplication by an indicator function, 1_Y(D) the Fourier multiplier with symbol 1_Y. For f in L^2 put f* := conj(f^).
**Symmetry (S).** (f*)^ = conj(f). Hence H(M,lambda,R) holds for (f,E,Sigma) if and only if it holds for (f*,Sigma,E).

Order of choice (alpha is fixed, so K is an absolute constant; K >= 1 because alpha(-2) = 1):
1. C_a = e K^2, c_a = (pi/(2eK))^{1/2}; c_k = c_a/sqrt2, C_k = 4 C_a^2/c_a^2; C_2 = 4 C_a/(pi c_a^2).
2. A = 32, Lam = 4A+6 = 134, theta = 1/300 (so 3 theta log Lam < 0.049).
3. delta = theta e^{-1/theta}/(8 pi e A).
4. C_1 = max(128, 128/c_k^2).
5. M_0 >= 1 last, so large that for all M >= M_0 and all R >= C_1 M^2:
   C_k e^{-M} <= 1/8;  1485 A^3 (theta M+1)^{10} <= e^{0.05 M};  e^{-pi R^2/16} + e^{-pi(7R/8)^2} + C_2 e^{-c_a R/4} <= (1/2) e^{-0.45 M};  25 e^{-0.9M} <= e^{-0.8M}.

In the whole proof of Theorem A: M >= M_0, 0 < lambda <= 1, R >= C_1 M^2/lambda (so R >= C_1 M^2 >= 128), H(M,lambda,R), and
K_0 := floor(theta M) (degree of the polynomials; the letter K is reserved for the Gevrey constant).

## 1. Three lemmas

**Lemma 1.** (a) |(alpha')^(s)| <= C_a exp(-c_a |s|^{1/2}) for all real s.
(b) There is k >= 0 on R with int k = 1, k^ = 0 outside [-1/2,1/2], int_{|x|>=r} k dx <= C_k exp(-c_k r^{1/2}) (r >= 0).
(c) If R >= 2 and u in L^2 has u^ = 0 a.e. on (-infinity,R/4), then || 1_{R_-}(D)[alpha(./R) u] || <= C_2 e^{-c_a R/4} ||u||.

Proof. (a) alpha' lives on [-2,-1]. For j >= 0: |2 pi s|^j |(alpha')^(s)| <= int |alpha^{(j+1)}| <= K^{j+2}((j+1)!)^2 <= K^2 (4K j^2)^j (use j+1 <= 2^j, j! <= j^j, 0^0 = 1).
Take j = floor(c_a |s|^{1/2}); then 4K j^2 <= 4K c_a^2 |s| = 2 pi |s|/e, so |(alpha')^(s)| <= K^2 e^{-j} <= e K^2 exp(-c_a|s|^{1/2}). (s = 0: 1 <= eK^2.)
(b) b(y) := -alpha'(2y-3/2) is real, smooth, supported in [-1/4,1/4], int b = 1/2, so ||b||^2 >= 1/2 by Cauchy-Schwarz. Put k := |b^|^2/||b||^2. Then int k = 1 and k^ is an autocorrelation
of b divided by ||b||^2, so it vanishes for |y| > 1/2. Since |b^(x)| = (1/2)|(alpha')^(x/2)|, k(x) <= (1/2) C_a^2 exp(-2c_k|x|^{1/2}); hence
int_{|x|>=r} k <= C_a^2 e^{-c_k r^{1/2}} int_0^infinity e^{-c_k x^{1/2}} dx = (2C_a^2/c_k^2) e^{-c_k r^{1/2}} = C_k e^{-c_k r^{1/2}}.
(c) For eps > 0 let alpha_eps(x) = e^{eps x} alpha(x/R), in L^1 cap L^2. Integration by parts: alpha_eps^(xi) = (2 pi i xi - eps)^{-1} int e^{eps x} R^{-1} alpha'(x/R) e^{-2 pi i x xi} dx.
So |alpha_eps^(xi)| <= ||alpha'||_1/(2 pi |xi|) and alpha_eps^(xi) -> (alpha')^(R xi)/(2 pi i xi) for xi != 0 as eps -> 0. For xi < 0, (alpha_eps u)^(xi) = int_{R/4}^infinity alpha_eps^(xi-eta) u^(eta) d eta,
where |xi-eta| >= R/4; dominated convergence and alpha_eps u -> alpha(./R)u in L^2 give for a.e. xi < 0
  (alpha(./R)u)^(xi) = int_{R/4}^infinity (alpha')^(R(xi-eta)) (2 pi i (xi-eta))^{-1} u^(eta) d eta.
By Young's inequality and (a) the norm in L^2(R_-) is at most ||u|| times int_{R/4}^infinity C_a e^{-c_a (Rs)^{1/2}} ds/(2 pi s) = (C_a/2pi) int_{R^2/4}^infinity e^{-c_a v^{1/2}} dv/v
<= (C_a/2pi) e^{-c_a R/4} int_0^infinity e^{-c_a v^{1/2}/2} dv = (C_a/2pi)(8/c_a^2) e^{-c_a R/4} = C_2 e^{-c_a R/4} (used: v >= R^2/4 >= 1, v^{1/2} >= R/2). QED

For lambda > 0 let k_lambda(x) = lambda k(lambda x): int k_lambda = 1, k_lambda^ = 0 outside [-lambda/2,lambda/2], int_{|x|>=r} k_lambda <= C_k exp(-c_k(lambda r)^{1/2}).

**Lemma 2 (Gaussian window).** Let g(t) = 2^{1/4} e^{-pi t^2}; so ||g|| = 1, g^ = g, int_{|t|>=d} g^2 <= e^{-2 pi d^2} for d >= 0. For f in L^2 put V f(x,xi) = int f(t) g(t-x) e^{-2 pi i t xi} dt.
(a) V is an isometry from L^2(R) into L^2(R^2), so V*V = I, ||V*|| <= 1; and |V f(x,xi)| = |V f*(xi,x)|.
(b) Let a in L^2(R^2) vanish outside {(x,xi): x in X} and let Y in R with dist(X,Y) >= d. Then ||1_Y V*a|| <= e^{-pi d^2} ||a||. If a vanishes outside {xi in X}, then ||1_Y(D) V*a|| <= e^{-pi d^2}||a||.

Proof. (a) Plancherel in xi for fixed x: int |V f(x,xi)|^2 d xi = int |f(t)|^2 g(t-x)^2 dt (*); integrate in x. By Parseval, with (g(.-x)e^{2 pi i . xi})^(eta) = g(eta-xi) e^{-2 pi i x(eta-xi)},
|V f(x,xi)| = |int f^(eta) g(eta-xi) e^{2 pi i x eta} d eta| = |int conj(f^(eta)) g(eta-xi) e^{-2 pi i x eta} d eta| = |V f*(xi,x)|.
(b) For v in L^2 supported in Y: |<V*a,v>| = |<a,Vv>| <= ||a|| (int_X int |Vv|^2 d xi dx)^{1/2}, and by (*) int_X int |Vv|^2 = int_Y |v(t)|^2 int_X g(t-x)^2 dx dt <= ||v||^2 e^{-2 pi d^2}.
The second statement is the same with the formula |Vv(x,xi)| = |int v^(eta) g(eta-xi) e^{2 pi i x eta} d eta| and Plancherel in x. QED

**Lemma 3 (polynomials).** Let P_N be the polynomials of degree <= N in one variable (complex coefficients), I a compact interval.
(a) There is a linear map Pi_I : L^1(I) -> P_N with Pi_I p = p for p in P_N, ||Pi_I u||_{L^1(I)} <= (N+1)^2 ||u||_{L^1(I)}; and sup_I |p| <= (N+1)^2 |I|^{-1} ||p||_{L^1(I)} for p in P_N.
(b) If I = [-2X,-X], X > 0 and p in P_N, then sup_{|t|<=AX} |p(t)| <= Lam^N sup_I |p|; hence ||p||_{L^1([-AX,AX])} <= 2A (N+1)^2 Lam^N ||p||_{L^1(I)}.
(c) Let h in L^1(R) be continuous with h^ = 0 outside [-b,b], L > 0, and p(xi) = sum_{m<=N} h^{(m)}(0) xi^m/m!. Then int_{-L}^{L} |h-p| <= (2 pi b L)^{N+1}/(N+1)! ||h||_{L^1(R)}.

Proof. (a) Let l_m (m <= N) be the orthonormal Legendre polynomials of L^2(I): |l_m| <= ((2m+1)/|I|)^{1/2} on I. Pi_I u(t) = int_I sum_{m<=N} l_m(t) l_m(s) u(s) ds; the kernel is bounded by
sum_{m<=N} (2m+1)/|I| = (N+1)^2/|I|. Both claims follow.
(b) With s = (t+3X/2)/(X/2), I becomes [-1,1] and |s| <= 2A+3 for |t| <= AX. For |s| >= 1, |p| <= |T_N(s)| sup_I|p| (Chebyshev), and |T_N(s)| <= (|s|+(s^2-1)^{1/2})^N <= (2|s|)^N <= (4A+6)^N = Lam^N.
The L^1 bound: 2AX * Lam^N * (N+1)^2 X^{-1} ||p||_{L^1(I)}.
(c) h is entire of exponential type 2 pi b and bounded on R. Bernstein's inequality in L^1 (from M. Riesz' interpolation formula
h'(x) = (4s/pi^2) sum_{m in Z} (-1)^m (2m+1)^{-2} h(x+(2m+1)pi/(2s)), s = 2 pi b, and sum (2m+1)^{-2} = pi^2/4) gives ||h^{(N+1)}||_1 <= (2 pi b)^{N+1}||h||_1.
Taylor's formula h-p = int_0^xi (xi-t)^N/N! h^{(N+1)}(t) dt and Fubini: int_{-L}^{L}|h-p| <= int_{-L}^{L} |h^{(N+1)}(t)| (L-|t|)^{N+1}/(N+1)! dt <= L^{N+1}/(N+1)! ||h^{(N+1)}||_1. QED

## 2. The averaged phase-space density is a polynomial in each variable separately

Put S = |V f|^2 and Psi(x,xi) = int int S(x-x',xi-xi') k_lambda(x') k_lambda(xi') dx' d xi'. S is continuous, S >= 0, int int S = ||f||^2 <= 1; so Psi >= 0 and int int Psi <= 1.
Write S[f], Psi[f] when the function matters. By Lemma 2(a), S[f*](xi,x) = S[f](x,xi), hence Psi[f*](xi,x) = Psi[f](x,xi).

**Proposition 1.** There are measurable p on (-infinity,-R/16] x R with p(x,.) in P_{K_0} for each x, and q on R x (-infinity,-R/16] with q(.,xi) in P_{K_0} for each xi, such that
  int_{x<=-R/16} int_{|xi|<=A|x|} |Psi-p| d xi dx <= 6 e^{-M},    int_{xi<=-R/16} int_{|x|<=A|xi|} |Psi-q| dx d xi <= 6 e^{-M}.

Proof. By the symmetry (S) and Psi[f*](xi,x) = Psi[f](x,xi) the second statement for f is the first one for f*. So we prove the first one.

*Step 1 (exact localisation).* Let E' be the union of the J_n and f_0 := f 1_{E' cup [-R/64,infinity)}. Then f-f_0 lives on (-infinity,-R/64)\E', a subset of R_-\E, so ||f-f_0|| <= e^{-M}.
Let rho = M^{1/2}, g_1 = g 1_{[-rho,rho]}, V_1 u(x,xi) = int u(t) g_1(t-x) e^{-2 pi i t xi} dt. As in Lemma 2(a), ||V_1u|| = ||u|| ||g_1||, ||(V-V_1)u|| = ||u|| ||g-g_1|| <= e^{-pi M}||u||.
With S_1 := |V_1 f_0|^2 we get
  ||S-S_1||_{L^1(R^2)} <= ||Vf-V_1f_0|| (||Vf||+||V_1f_0||) <= 2(||V(f-f_0)|| + ||(V-V_1)f_0||) <= 2(e^{-M}+e^{-pi M}) <= 4e^{-M}.
Let Psi_1 be formed from S_1 as Psi from S. Since int k_lambda = 1, ||Psi-Psi_1||_{L^1(R^2)} <= 4e^{-M}.

*Step 2 (the spectrum in xi).* For z in R let u_z(t) = f_0(t) g_1(t-z) and G_z(xi) = int S_1(z,xi-xi') k_lambda(xi') d xi'. Then S_1(z,.) = |(u_z)^|^2, G_z >= 0, int G_z = ||u_z||^2, and
  int G_z(xi) e^{2 pi i y xi} d xi = k_lambda^(-y) int u_z(t+y) conj(u_z(t)) dt.                                   (2.1)
**Claim.** If z <= -R/32, then (2.1) vanishes for |y| > 2 delta M/|z|.
Indeed rho = M^{1/2} <= R/128, because R >= 128 M^2. So u_z lives in [z-rho,z+rho], and z+rho <= -3R/128 < -R/64; hence u_z lives in E' cap [z-rho,z+rho]. If |y| > lambda/2, then k_lambda^(-y) = 0.
If |y| <= lambda/2 and u_z(t+y) conj(u_z(t)) != 0, then t and t+y belong to E'. They belong to the same J_n, because two different intervals have distance >= lambda > |y|.
So |y| <= |J_n| <= delta M/|t| <= delta M/(|z|-rho) <= 2 delta M/|z| (rho <= R/128 <= |z|/4). This proves the claim.

*Step 3 (the average in x).* Let x <= -R/16. Then Psi_1(x,.) = int k_lambda(x') G_{x-x'} dx' = Psi_2(x,.) + Psi_3(x,.), where Psi_2 is the part |x'| <= |x|/2 and Psi_3 >= 0 the part |x'| > |x|/2.
Since |x|/2 >= R/32 and int int S_1 = ||f_0||^2||g_1||^2 <= 1,
  int_{x<=-R/16} int_R Psi_3 d xi dx <= int_{|x'|>=R/32} k_lambda(x') dx' <= C_k exp(-c_k(lambda R/32)^{1/2}) <= C_k e^{-2M} <= e^{-M},
because lambda R/32 >= C_1M^2/32 >= 4M^2/c_k^2. For |x'| <= |x|/2 we have x-x' <= -|x|/2 <= -R/32; by the claim, G_{x-x'} has its spectrum in |y| <= 4 delta M/|x| =: b_x. So h = Psi_2(x,.) is
continuous, h^ = 0 outside [-b_x,b_x], and ||h||_{L^1(R)} <= sup_z ||u_z||^2 < infinity.

*Step 4 (Taylor polynomial).* Let p(x,.) be the Taylor polynomial of degree K_0 of Psi_2(x,.) at xi = 0 (its coefficients are measurable in x: limits of difference quotients). By Lemma 3(c) with L = A|x| and
2 pi b_x L = 8 pi A delta M, and by n! >= (n/e)^n, K_0+1 > theta M,
  int_{|xi|<=A|x|} |Psi_2-p| d xi <= (8 pi e A delta M/(K_0+1))^{K_0+1} ||Psi_2(x,.)||_1 <= (8 pi e A delta/theta)^{K_0+1} ||Psi_2(x,.)||_1 = e^{-(K_0+1)/theta}||Psi_2(x,.)||_1 <= e^{-M}||Psi_2(x,.)||_1.
Integrate over x <= -R/16 and use int int Psi_2 <= int int Psi_1 <= 1: the contribution is <= e^{-M}.
Sum of the three errors: 4e^{-M}+e^{-M}+e^{-M} = 6e^{-M}. QED

## 3. The two-variable argument

**Proposition 2.** int int_Omega Psi dx d xi <= e^{-0.9 M}, where Omega = {x <= -R/16, |xi| <= (A/2)|x|} cup {xi <= -R/16, |x| <= (A/2)|xi|} (A/2 = 16).

Proof. Notation: N = K_0; X_j = 2^j R/16, I_j = [-2X_j,-X_j] (length X_j), Q_j = I_j x I_j, j = 0,1,2,...; eps_0 = 6e^{-M};
  a_j = int_{x in I_j} int_{|xi|<=A|x|} |Psi-p|,  b_j = int_{xi in I_j} int_{|x|<=A|xi|} |Psi-q|,  e_j = a_j+b_j.  By Proposition 1, sum_j e_j <= 2 eps_0.
P_N tensor P_N = polynomials in (x,xi) of degree <= N in each variable. All projections Pi below are those of Lemma 3(a) on the interval I_j; Pi_x acts in x, Pi_xi in xi; they commute.

*(i) Approximation on Q_j.* Let P_j := Pi_x Pi_xi Psi on Q_j, an element of P_N tensor P_N. As Pi_xi p = p, we have Psi - Pi_xi Psi = (Psi-p) - Pi_xi(Psi-p) on Q_j, so ||Psi-Pi_xi Psi||_{L^1(Q_j)} <= (1+(N+1)^2) a_j;
in the same way ||Psi-Pi_x Psi||_{L^1(Q_j)} <= (1+(N+1)^2) b_j. Since Psi-P_j = (Psi-Pi_x Psi) + Pi_x(Psi-Pi_xi Psi),
  ||Psi-P_j||_{L^1(Q_j)} <= (1+(N+1)^2)(b_j+(N+1)^2 a_j) <= 4(N+1)^4 e_j.

*(ii) Extension in one variable.* Let x in I_j. Then p(x,.)-P_j(x,.) in P_N; {|xi| <= AX_j} is contained in {|xi| <= A|x|}; so by Lemma 3(b), integrated over x in I_j,
  int_{x in I_j} int_{|xi|<=AX_j} |Psi-P_j| <= a_j + 2A(N+1)^2 Lam^N int_{Q_j}|p-P_j| <= a_j + 2A(N+1)^2 Lam^N (a_j+4(N+1)^4 e_j) <= Gam e_j,   Gam := 11A(N+1)^6 Lam^N.
In the same way (with q)  int_{xi in I_j} int_{|x|<=AX_j} |Psi-P_j| <= Gam e_j.

*(iii) Neighbours.* On the rectangle I_{j+1} x I_j (x in I_{j+1}, xi in I_j) both P_j and P_{j+1} are close to Psi: I_j is contained in [-AX_{j+1},AX_{j+1}], so the first estimate of (ii) for j+1 applies to P_{j+1};
I_{j+1} = [-4X_j,-2X_j] is contained in [-AX_j,AX_j], so the second estimate of (ii) for j applies to P_j. Hence ||P_j-P_{j+1}||_{L^1(I_{j+1} x I_j)} <= Gam(e_j+e_{j+1}).
Lemma 3(a),(b), used in both variables, gives
  sup_{|x|<=AX_j, |xi|<=AX_j} |P_j-P_{j+1}| <= Lam^{2N} (N+1)^4 (X_jX_{j+1})^{-1} Gam (e_j+e_{j+1}) = Gam' X_j^{-2}(e_j+e_{j+1}),   Gam' := (1/2)Lam^{2N}(N+1)^4 Gam.

*(iv) P_J -> 0.* ||P_J||_{L^1(Q_J)} <= int int Psi + 4(N+1)^4 e_J <= 1+8(N+1)^4 eps_0, a bound independent of J; so by Lemma 3(a),(b) sup_{[-AX_J,AX_J]^2}|P_J| <= Lam^{2N}(N+1)^4 X_J^{-2}(1+8(N+1)^4 eps_0) -> 0 as J -> infinity.

*(v) Summation.* Let i >= 0. On [-AX_i,AX_i]^2 (contained in [-AX_j,AX_j]^2 for j >= i) we have by (iii),(iv) |P_i| <= sum_{j>=i} |P_j-P_{j+1}| <= Gam' sum_{j>=i} X_j^{-2}(e_j+e_{j+1}). Therefore
  sum_i int_{[-AX_i,AX_i]^2} |P_i| <= 4A^2 Gam' sum_j (e_j+e_{j+1}) sum_{i<=j} 4^{-(j-i)} <= (16/3)A^2 Gam' * 2 sum_j e_j <= (64/3) A^2 Gam' eps_0 <= 22 A^2 Gam' eps_0.
If x <= -R/16 and |xi| <= (A/2)|x|, then x in I_j for some j and |xi| <= AX_j; the same with x and xi interchanged. So by (ii)
  int int_Omega Psi <= sum_j (2 Gam e_j + 2 int_{[-AX_j,AX_j]^2}|P_j|) <= (4 Gam + 44 A^2 Gam') eps_0 <= 45 A^2 Gam' eps_0   (Gam <= 2Gam', A^2 >= 8)
  = 45 A^2 * (11A/2)(N+1)^{10} Lam^{3N} * 6e^{-M} = 1485 A^3 (N+1)^{10} Lam^{3N} e^{-M} <= e^{0.05M} e^{0.049M} e^{-M} <= e^{-0.9M},
because N <= theta M and 3 theta log Lam < 0.049 (choice of M_0, theta). QED

Remark. (iii)-(v) are a quantitative Liouville theorem: Psi is integrable on R^2 and at every scale it is close to one polynomial; the polynomials of neighbouring scales are close to each other, so all of them are close to 0.
The one-sidedness is enough because the rectangles I_{j+1} x I_j lie in {x < 0, xi < 0}, and polynomials extend to the other quadrants.

## 4. f is small in the third quadrant of phase space, outside a square of size R

**Proposition 3.** Let Omega_1 = {x <= -R/8, xi <= R/2} cup {xi <= -R/8, x <= R/2}. Then int int_{Omega_1} |V f|^2 dx d xi <= 2 e^{-0.9 M}.

Proof. *If (x_0,xi_0) in Omega_1 and |x'|,|xi'| <= R/16, then (x,xi) := (x_0+x',xi_0+xi') in Omega.* By symmetry let x_0 <= -R/8, xi_0 <= R/2. Then x <= -R/16 and xi <= 9R/16. If |xi| <= 16|x|, then (x,xi) in Omega.
Otherwise |xi| > 16|x| >= R, so xi < -R (because xi <= 9R/16), and |x| < |xi|/16 <= 16|xi|; again (x,xi) in Omega.
Now Psi = S*(k_lambda tensor k_lambda) with S, k_lambda >= 0 gives
  int int_Omega Psi = int int S(x_0,xi_0) [int int k_lambda(x')k_lambda(xi') 1_Omega(x_0+x',xi_0+xi') dx' d xi'] dx_0 d xi_0 >= (int_{|x'|<=R/16} k_lambda)^2 int int_{Omega_1} S,
and int_{|x'|>R/16} k_lambda <= C_k exp(-c_k(lambda R/16)^{1/2}) <= C_k e^{-2M} <= 1/8, so the square is >= 1/2. Use Proposition 2. QED

**Proposition 4.** || 1_{R_-}(D)[alpha(./R) f] || <= 2 e^{-0.45M}  and  || 1_{R_-}(x) alpha(D/R) f || <= 2 e^{-0.45 M}.
(In words: the part of f in x < -R has practically only positive frequencies, and the part of f with frequencies < -R lives practically in x > 0.)

Proof. First inequality. Let a = Vf and U_1 = {x > -R/8}\Omega_1, U_2 = {x <= -R/8}\Omega_1; U_2 is contained in {xi > R/2}. By V*V = I, f = f_1+h_1+h_2 with f_1 = V*(1_{Omega_1}a), h_1 = V*(1_{U_1}a), h_2 = V*(1_{U_2}a).
* ||f_1|| <= ||1_{Omega_1}a|| <= sqrt2 e^{-0.45M} (Proposition 3); the operator 1_{R_-}(D) alpha(./R) has norm <= 1.
* alpha(x/R) = 0 for x >= -R, and dist({x > -R/8},(-infinity,-R)) = 7R/8; so by Lemma 2(b) ||alpha(./R)h_1|| <= ||1_{(-infinity,-R)}h_1|| <= e^{-pi(7R/8)^2}.
* Let h_2 = h' + h'' with (h'')^ = 1_{(-infinity,R/4)} (h_2)^. By Lemma 2(b) (d = R/4), ||h''|| <= e^{-pi R^2/16}. By Lemma 1(c), ||1_{R_-}(D)[alpha(./R)h']|| <= C_2 e^{-c_a R/4}.
The sum is <= sqrt2 e^{-0.45M} + (1/2)e^{-0.45M} <= 2e^{-0.45M} by the choice of M_0.
Second inequality: apply the first one to f* = conj(f^) (symmetry (S)). F[alpha(./R)f*](x) = int alpha(xi/R) conj(f^(xi)) e^{-2 pi i x xi} d xi = conj( (alpha(D/R)f)(x) ), so ||1_{R_-}(D)[alpha(./R)f*]|| = ||1_{R_-}(x) alpha(D/R)f||. QED

## 5. Proof of Theorem A (with e^{-4M/5} instead of e^{-M/20})

Write alpha_R for multiplication by alpha(x/R), so F = (1-alpha(D/R))(1-alpha_R)f.
1. ||F|| <= ||f|| <= 1, because 0 <= alpha <= 1.
2. f-F = alpha_R f + alpha(D/R)(1-alpha_R)f = alpha_R f + alpha(D/R)f - alpha(D/R)alpha_R f. As alpha(./R) vanishes on [-R,infinity) and 0 <= alpha <= 1, ||f-F|| <= 2||f 1_{(-infinity,-R)}|| + ||f^ 1_{(-infinity,-R)}||.
3. *Frequency side.* F^(xi) = (1-alpha(xi/R)) (f^(xi) - (alpha_R f)^(xi)). For xi <= -2R this is 0. For xi in (-2R,0)\Sigma, |F^| <= |f^| + |(alpha_R f)^|. Since R_-\Sigma_0 = (-infinity,-2R] cup ((-2R,0)\Sigma), Proposition 4 gives
   ||F^||_{L^2(R_-\Sigma_0)} <= e^{-M} + 2e^{-0.45M} <= 3e^{-0.45M}.
4. *Space side.* F = (1-alpha_R)f - alpha(D/R)f + alpha(D/R)alpha_R f. The first term is 0 for x <= -2R and at most |f| on (-2R,0)\E: norm <= e^{-M} on R_-\E_0. The second term has norm <= 2e^{-0.45M} on R_- (Proposition 4).
   The third one: alpha(D/R) = alpha(D/R)1_{R_-}(D), so its norm on R is <= ||1_{R_-}(D)[alpha_R f]|| <= 2e^{-0.45M}. Hence ||F||_{L^2(R_-\E_0)} <= 5e^{-0.45M}.
5. Squares: both integrals are <= 25 e^{-0.9M} <= e^{-0.8M} <= e^{-M/20} for M >= M_0. **Theorem A is proved.**

## 6. Proof of Theorem B (from Theorem A and the allowed Theorem 1)

As in Theorem A, 0 < lambda_j <= 1 is understood (see Remark 7.3). delta, C_1 are the constants of Theorem A. "j large" may depend on kappa, B and the absolute constants.

Fix B >= 1. For j large M_j >= M_0; let F_j be the function F of Theorem A for (M_j,lambda_j,R_j), E_j^0 = E_j cap (-2R_j,0), Sigma_j^0 = Sigma_j cap (-2R_j,0), and
  M'_j = M_j/40,  a_j = 1+|E_j^0|,  b_j = B(1+|Sigma_j^0|),  J_j = 2+log_2(2R_j).

*Hypotheses of Theorem 1 for F_j, E_j^0, Sigma_j^0, M'_j, a_j, b_j, J_j.*
* ||F_j|| <= 1, |E_j^0| <= a_j, |Sigma_j^0| <= b_j, M'_j >= 1, and (1.1) holds because e^{-M_j/20} = e^{-2M'_j} (Theorem A).
* (T1): a_j <= M_j/log^5 M_j <= M_j <= 2R_j for j large (R_j >= C_1M_j^2), and E_j^0 is contained in [-2R_j,0]. So J_{E_j^0}(a_j,infinity) <= 2+log_2(2R_j/a_j) <= J_j, because a_j >= 1.
* (1.2): J_j <= 3+kappa log_2 M_j <= C_kappa log M_j. Hence J_j log(2+M'_j) <= C_kappa log^2 M_j <= c_0 M'_j for j large, and
  J_j a_j b_j log^2(2+M'_j) <= C_kappa log M_j * B M_j log^{-5}M_j * log^2 M_j = C_kappa B M_j/log^2 M_j <= c_0 M'_j for j large.

*Conclusion.* There are w_j: R -> [0,1] with w_j >= 1-e^{-c_1M'_j} on {|x| <= c_1M'_j/b_j} and int_{-b_j}^{b_j} |(w_jF_j)^|^2 <= e^{-2c_1M'_j}. Moreover
M'_j/b_j >= (1/(40B)) M_j/(1+|Sigma_j^0|) >= log^5 M_j/(40B) -> infinity, so w_j(x) -> 1 for every x. By Theorem A
  ||F_j-f|| <= 2||f 1_{(-infinity,-R_j)}|| + ||f^ 1_{(-infinity,-R_j)}|| -> 0,  since R_j >= C_1M_j^2 -> infinity.
So ||w_jF_j-f|| <= ||F_j-f|| + ||(1-w_j)f|| -> 0 (dominated convergence). As b_j >= B,
  int_{-B}^{B} |f^|^2 = lim_j int_{-B}^{B} |(w_jF_j)^|^2 <= lim_j e^{-2c_1M'_j} = 0.
B was arbitrary, hence f^ = 0 and f = 0. **Theorem B is proved.**
(The exponent 5 of the logarithm is not needed: any exponent > 3 is enough in this argument.)

## 7. Supplement (not needed for the verdicts)

**7.1 A weaker condition on R.** *Theorem A holds, with the same delta, if R >= C_1M^2/lambda is replaced by R >= C_1' M/lambda (0 < lambda <= 1), C_1' = max(128, 4/c_a), M >= M_0'.*
Proof. Only the kernel k is changed; it may depend on M. Let n = ceil(M), s(v) = sin(pi v)/(pi v), k(x) = c_n s(x/(2n))^{2n}, int k = 1. Then k >= 0, and k^ is a 2n-fold convolution of functions supported in
|y| <= 1/(4n); so k^ = 0 outside [-1/2,1/2]. For |v| <= 1/(2 n^{1/2}), s(v)^{2n} >= (1-pi^2/(24n))^{2n} >= 1-pi^2/12 > 0.177, so 1/c_n >= 2n * 0.177 n^{-1/2} >= 0.354 and c_n < 3. For r >= 2n
  int_{|x|>=r} k <= 4n c_n int_{r/(2n)}^infinity (pi v)^{-2n} dv <= (4n/(2n-1)) c_n pi^{-2n} <= 12 pi^{-2n} <= 12 e^{-2.28M}.
Hence int_{|x|>=r} k_lambda <= 12e^{-2.28M} for lambda r >= 2n, in particular for r = R/32 and r = R/16. The other places where R >= C_1M^2 was used: M^{1/2} <= R/128 (true for R >= 128M) and the last-but-one
condition in the choice of M_0 (true for R >= C_1'M and M large, because c_aC_1'/4 >= 1 > 0.45). Nothing else changes. QED
Consequently Theorem B holds with C_1'M_j/lambda_j <= R_j <= M_j^kappa (its proof used only R_j -> infinity and M_j <= 2R_j). The condition is natural: for R of order M/lambda the intervals are shorter than the gaps.

**7.2 Exponents.** *For every eps in (0,1) there are delta, C_1, M_0 depending only on eps (and alpha) such that for M >= M_0, 0 < lambda <= 1, R >= C_1M/lambda and H(M,lambda,R) both integrals of Theorem A are <= e^{-(2-eps)M}.*
(The hypothesis has e^{-2M}; so almost nothing is lost.)
Proof. k as in 7.1. Omega(tau,A) := {x <= -tau R, |xi| <= A|x|} cup {xi <= -tau R, |x| <= A|xi|}, sigma(tau,A) := int int_{Omega(tau,A)} |Vf|^2 <= 1.
*One step.* Let 1/32 <= tau <= 1/16, 0 < gamma <= 1/100, 4 <= A <= A_*. Then
  sigma(tau+gamma,A/4) <= e^{-eps M/32} sigma(tau-gamma,2A) + e^{-(2-eps/4)M}.                                     (7.1)
Repeat the proof of Proposition 1 on D = {x <= -tau R, |xi| <= A|x|} with three changes.
(1) D+[-gamma R,gamma R]^2 lies in Omega(tau-gamma,2A), and |S-S_1| <= eta|Vf|^2 + (1+1/eta)|Vf-V_1f_0|^2 with ||Vf-V_1f_0||^2 <= 4e^{-2M}. With eta = e^{-eps M/8}:
    int int_D |Psi-Psi_1| <= eta sigma(tau-gamma,2A) + (1+1/eta)4e^{-2M} + ||S-S_1||_1 * 2 int_{|x'|>=gamma R} k_lambda, and the last term is <= 4e^{-M} * 24e^{-2.28M} <= e^{-2M}.
(2) Split at |x'| = |x|/8 instead of |x|/2: then x-x' <= -7R/256, and x-x'+rho < -R/64 (rho <= R/128); the spectrum is again in |y| <= 4 delta M/|x|; the tail (r = R/256) is <= 12e^{-2.28M} <= e^{-2M}.
(3) delta <= theta e^{-2/theta}/(8 pi e A) makes the Taylor error <= e^{-2M}.
So Proposition 1 holds on D (and by symmetry on the second set) with eps_0 = eta sigma(tau-gamma,2A) + 11e^{-(2-eps/8)M} in place of 6e^{-M}. The proof of Proposition 2 (with X_0 = tau R) gives
int int_{Omega(tau,A/2)} Psi <= 248 A^3 (N+1)^{10}(4A+6)^{3N} eps_0 <= e^{eps M/12} eps_0, if 3 theta log(4A+6) <= eps/16 and M is large. If (x_0,xi_0) in Omega(tau+gamma,A/4) and |x'|,|xi'| <= gamma R, then
(x_0+x',xi_0+xi') in Omega(tau,A/2); so, as in Proposition 3, sigma(tau+gamma,A/4) <= 2 int int_{Omega(tau,A/2)} Psi, and (7.1) follows for M large.
*Iteration.* m = ceil(64/eps), gamma = 1/(64m), A_* = 64 * 8^{m-1}; use (7.1) for i = 1,...,m with tau = 1/32+(2i-1)gamma, A = A_* 8^{-(i-1)}. (Choice of the constants: eps, m, gamma, A_*, theta, delta, C_1, M_0;
C_1 >= max(1024, 4/gamma, 8/c_a), which gives lambda R/256 >= 2 ceil(M) and lambda gamma R >= 2 ceil(M).) The result is sigma(1/16,16) <= e^{-m eps M/32} + 2e^{-(2-eps/4)M} <= 3e^{-(2-eps/4)M}. Omega(1/16,16) = Omega contains Omega_1. Now Proposition 4 and section 5 with this bound (R >= 8M/c_a)
give ||1_{R_-}(D)[alpha(./R)f]|| <= 2e^{-(1-eps/8)M} and both integrals <= 25e^{-(2-eps/4)M} <= e^{-(2-eps)M}. QED

**7.3 The range of lambda in Theorem B.** Theorem B in the statement file does not repeat "0 < lambda_j <= 1"; I read it as in Theorem A (otherwise Theorem A cannot be quoted). For lambda_j > 1 one may replace lambda_j by 1, because
H(M,lambda,R) implies H(M,1,R); this works if R_j >= C_1M_j^2 (or, by 7.1, R_j >= C_1'M_j). The case lambda_j > 1 with R_j < C_1'M_j is not covered by my proof. Suggestion: add "0 < lambda_j <= 1" to the statement.

## 8. What was used, what was not checked

* Used without proof (standard): Plancherel and Parseval, Young's inequality for convolutions, the bound |P_m| <= 1 for Legendre polynomials on [-1,1], Chebyshev's inequality |p(s)| <= |T_N(s)| sup_{[-1,1]}|p| for |s| >= 1,
  M. Riesz' interpolation formula (it gives Bernstein's inequality in L^1; see R. P. Boas, Entire Functions, Academic Press 1954, Chapter 11). A cruder Bernstein inequality ||h'||_1 <= C b ||h||_1 would only change delta.
* Used as a black box in Theorem B: Theorem 1 of the statements file (condition (T1)). I did not check that theorem.
* No tool of the project was used for Theorem A.
* Where the hypotheses enter: the smallness of delta only in the Taylor step (Proposition 1, Step 4); the gaps >= lambda only in Proposition 1, Step 2; R >= C_1M^2/lambda only in the tails of k_lambda (R/32, R/16),
  in M^{1/2} <= R/128 and in the cut-off errors of Proposition 4; ||f|| <= 1 in the Liouville step (iv) and in the error bounds.
* Self-check (second reading): the points that decide the validity are (2.1) with the Claim (same interval J_n), the L^1 form of all errors (so that nothing depends on lambda or on the number of scales), and step (iii), where the
  two polynomials of neighbouring scales are compared on the rectangle I_{j+1} x I_j, on which both one-variable statements are available. No numerical computation was used.
