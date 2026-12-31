Curated by Paata Ivanisvili

# N213, text on speeds: blind reconstruction of S1, S2, S3, S4 (S5 to S8: another reader)

Started: 31 December 2026, 00:09 PT. Read: blind_inputs/N213_speeds_level1.md (md5 2d3df4ca2b8c1d2fecf3d07643173396), briefs/CHECK_BRIEF.md. From earlier tasks I knew my own reports on N213; nothing else on this problem was opened.

| statement | verdict | level | section |
|---|---|---|---|
| S3 (Gauss space with weights a_j) | PROVED (from the theorem that may be used) | 1 | 1 |
| S4 (equivalence of three forms on the cube) | PROVED (same c in all three) | 1 | 2 |
| S1, lower bound for c(L) | PROVED (stronger: c_p L^{-(1-2/p)}, no logarithm) | 1 | 3 |
| S1, upper bound for c(L) | PROVED | 1 | 4 |
| S2 (Gaussian measure on [0,x_1]) | PROVED | 1 | 5 |

Conventions: functions are real unless said otherwise, phi(x) = |x|^{p-2}x, p' = p/(p-1), R(x) = |x|^{p/2}sgn x.

## 1. S3

H_alpha(x) = prod_j H_{alpha_j}(x_j) with the monic Hermite polynomials H_k; supp f^ = the set of alpha with a non-zero coefficient c_alpha of f = sum c_alpha H_alpha.

**Step 1: a in {1,2,...}^n.** The numbers a.alpha are integers; so we may replace d by the smallest integer >= d. For M in N let y_{j,l,i} (j <= n, l <= M, i <= a_j) be independent standard Gaussian variables, xi_{j,l} = prod_{i <= a_j} y_{j,l,i}, and
  h_{j,k} = k! M^{-k/2} e_k(xi_{j,1},...,xi_{j,M}),   F_M = sum_alpha c_alpha prod_j h_{j,alpha_j}   (e_k = elementary symmetric polynomial).
h_{j,k} is a combination of products of a_jk different coordinates y. So prod_j h_{j,alpha_j} is an eigenfunction, with the eigenvalue a.alpha, of the number operator N on R^m, m = M sum a_j. Hence F_M has no Hermite components of degree < d, and e^{-tN}F_M is the function F_M belonging to e^{-tN_a}f. By the theorem that may be used
  ||e^{-tN}F_M||_p <= e^{-2dt/p}||F_M||_p.          (1.1)
*Claim: ||F_M||_p -> ||f||_p as M -> oo, for every polynomial f.* Let p_{j,r} = M^{-r/2} sum_l xi_{j,l}^r. From sum_k z^k e_k(xi) = exp(sum_r (-1)^{r-1} z^r (sum_l xi_l^r)/r) we get h_{j,k} = Q_k(p_{j,1},...,p_{j,k}) with a polynomial Q_k, and Q_k(x,1,0,...,0) = H_k(x), because exp(zx-z^2/2) = sum_k z^kH_k(x)/k!. The xi_{j,l} have mean 0, variance 1 and all moments. So for M -> oo the vector (p_{1,1},...,p_{n,1}) converges in law to a standard Gaussian vector G, p_{j,2} -> 1 and p_{j,r} -> 0 (r >= 3) in probability, and all moments of all p_{j,r} are bounded in M. Hence F_M -> f(G) in law and E|F_M|^{p+1} is bounded; so E|F_M|^p -> E|f(G)|^p.
Apply the claim to f and to e^{-tN_a}f in (1.1): ||e^{-tN_a}f||_p <= e^{-2dt/p}||f||_p.

**Step 2: a in [0,oo)^n.** If a = a*/s with s in N and a* in {1,2,...}^n, then a*.alpha >= sd on supp f^ and e^{-tN_a} = e^{-(t/s)N_{a*}}; Step 1 gives the factor e^{-2(sd)(t/s)/p}. For general a take rational vectors a^(m) -> a with a^(m)_j > a_j. Then a^(m).alpha >= a.alpha >= d, and e^{-tN_{a^(m)}}f -> e^{-tN_a}f in L^p. This proves the first claim.

**Step 3: the vector v_j = E phi(f)N_jf/E|f|^p.** For a in [0,oo)^n let d(a) = min{a.alpha : alpha in supp f^}. The function h(t) = ||e^{-tN_a}f||_p^p satisfies h(t) <= e^{-2d(a)t}h(0) with equality at t = 0, and h'(0) = -pE phi(f)N_af. So
  a.v >= (2/p)d(a) for all a in [0,oo)^n.          (1.2)
K = (2/p)(conv supp f^ + [0,oo)^n) is convex and closed. If v were not in K, there would be a in R^n with a.v < inf_{u in K} a.u. The infimum is -oo if some a_j < 0; so a is in [0,oo)^n and the infimum is (2/p)d(a), against (1.2). So v is in K. **S3 is proved.** []
(For complex polynomials the same proof works with Re E|f|^{p-2}conj(f)N_jf.)

## 2. S4

Here E_i = (1-flip_i)/2, so E_iw_S = w_S if i is in S and 0 otherwise; N = sum_i E_i. a(S) = sum_{i in S} a_i, 1_S = indicator vector of S, supp f^ = {S : f^(S) != 0}.

**(i) => (ii).** Let f != 0 and first a in {1,2,...}^n. Put m = a_1+...+a_n, d = min{a(S) : S in supp f^}. Divide {1,...,m} into blocks B_1,...,B_n with |B_i| = a_i and let T: {-1,1}^m -> {-1,1}^n, (Ty)_i = prod_{l in B_i} y_l. T carries the uniform measure to the uniform measure, and w_S(Ty) is the Walsh function of the union of the B_i, i in S, which has a(S) elements. So F = f(T.) satisfies ||F||_p = ||f||_p, F^(S') = 0 for |S'| < d and NF = (sum_i a_iE_if)(T.), N on {-1,1}^m. By (i) the function h(t) = ||P_tF||_p^p satisfies h(t) <= e^{-pcdt}h(0), with equality at t = 0; so -pE phi(F)NF = h'(0) <= -pcd E|F|^p, that is
  sum_i a_iE phi(f)E_if >= c d E|f|^p.          (2.1)
Both sides of (ii) are homogeneous of degree 1 in a; so (ii) holds for all a with positive rational entries. For a in [0,oo)^n take rational a^(m) -> a with a^(m)_i > a_i; then min a^(m)(S) >= min a(S), and the left sides converge.

**(ii) => (iii).** Let v_i = E phi(f)E_if/E|f|^p and K = c(conv{1_S : S in supp f^}+[0,oo)^n), a closed convex set. By (ii), a.v >= c min a(S) = inf_{u in K} a.u for all a in [0,oo)^n; for all other a this infimum is -oo. So v cannot be separated from K, and v is in K: there is a probability measure b on supp f^ with v_i >= c sum_S b(S)1_S(i) = c b{S : i in S}.

**(iii) => (i).** Let f != 0, f^(S) = 0 for |S| < d. Then P_tf != 0 has the same property. Summing (iii) for P_tf over i gives E phi(P_tf)NP_tf/E|P_tf|^p >= c sum_S b(S)|S| >= cd, so d/dt ||P_tf||_p^p = -pE phi(P_tf)NP_tf <= -pcd||P_tf||_p^p. Integrate. **S4 is proved** (for every p > 1, with the same c in all three statements). []

## 3. S1, lower bound

We show more: c(L) >= c_p L^{-(1-2/p)}, c_p = (p-1)cos(pi/p)/(9p^2). As log(eL) >= 1, this gives the lower bound of S1. P_z = e^{-zN}.

**Lemma 1 (Turan).** Let u(r) = sum_{i<=L} c_ie^{-m_ir}, c_i, m_i complex, Re m_i >= g > 0. Then |u(r)| <= 8^L e^{-gr/2} max_{[0,r]}|u| for r >= 0.
Proof. Let n = L, h = r/(2n), w_i = e^{-(m_i-g)h}, so |w_i| <= 1. Let A(z) = prod_i(1-w_iz) and B the Taylor polynomial of degree n of 1/A. Then 1-A(z)B(z) = sum_{k=n+1}^{2n} b_kz^k, and at z = 1/w_i its value is 1. The coefficients of A and B are dominated by those of (1+z)^n and (1-z)^{-n}; so sum|b_k| <= 2^n binom(2n,n) <= 8^n. From sum_k b_ke^{(m_i-g)hk} = 1 for all i,
  u(r) = sum_i c_ie^{-m_ir} sum_k b_ke^{(m_i-g)hk} = sum_k b_ke^{-ghk}u(r-hk),
and hk >= r/2, 0 <= r-hk <= r. []

**Lemma 2.** Let 0 < psi < pi/2, U(z) = sum_{i<=L} c_ie^{-l_iz} with real l_i >= l_1 > 0 and |U| <= 1 in the closed sector |arg z| <= psi. Then |U(T)| <= 1/2 for all T >= 9L^{1-2psi/pi}/(l_1 cos psi).
Proof. Let g = l_1cos psi, R = 4L log 8/g. Lemma 1 on the rays z = re^{+-i psi} (m_i = l_ie^{+-i psi}) gives |U| <= 8^Le^{-gr/2} there; for r >= R this is <= 8^{-L}. log|U| is subharmonic and bounded above by 0 in the sector; hence for T > 0
  log|U(T)| <= -(L log 8) w(T),   w(T) = harmonic measure at T of the part {|z| >= R} of the two rays.
The map z -> z^{pi/(2psi)} onto the right half-plane gives w(T) = (2/pi)arctan((T/R)^{pi/(2psi)}) >= (1/2)min(1,(T/R)^{pi/(2psi)}). So |U(T)| <= 1/2 if (T/R)^{pi/(2psi)} >= 2/(3L) (note log 8 = 3 log 2), i.e. for T >= R(2/(3L))^{2psi/pi}; and R(2/(3L))^{2psi/pi} <= (4 log 8/g)L^{1-2psi/pi}, 4 log 8 < 9. []

**Lemma 3 (Stein).** ||P_zh||_p <= ||h||_p for |arg z| <= pi/p, p >= 2, h complex-valued.
Proof. Let z = re^{ia}, |a| <= pi/p. Consider T_y = P_{z(y)}, z(y) = r exp(iapy/2), 0 <= Re y <= 1. For Re y = 0, z(y) > 0 and T_y is a contraction of L^oo. For Re y = 1, |arg z(y)| = |a|p/2 <= pi/2 and T_y is a contraction of L^2. Stein's interpolation theorem at y = 2/p, where 1/p = (2/p)(1/2) and z(y) = z, gives the claim. []

**Lemma 4.** If ||P_Tf||_p <= (1/2)||f||_p, T > 0, then E phi(f)Nf >= ((p-1)/(p^2T))E|f|^p.
Proof. Let R = R(f), so E R^2 = E|f|^p. For real a, b we have the two inequalities
 (3.1) (phi(a)-phi(b))(a-b) >= (4(p-1)/p^2)(R(a)-R(b))^2,   (3.2) (phi(a)b+phi(b)a)/2 >= 2R(a)R(b)-(R(a)^2+R(b)^2)/2.
(3.1) is Cauchy-Schwarz for R(a)-R(b) = (p/2)int_b^a|x|^{p/2-1}dx. (3.2): if ab > 0, the left side is >= R(a)R(b) by the arithmetic-geometric mean inequality; if ab <= 0, it is >= -(|a|^p+|b|^p)/2 and R(a)R(b) <= 0. Let (x,x') be the stationary reversible pair at time t, E u(x)v(x') = E uP_tv. (3.1) gives E phi(f)(f-P_tf) >= (4(p-1)/p^2)E R(R-P_tR). Divide by t, let t -> 0 and use that E R(R-P_tR)/t is non-increasing in t (spectral theorem): E R(R-P_TR) <= T(p^2/(4(p-1)))E phi(f)Nf. By (3.2), E phi(f)P_Tf >= 2E RP_TR-E R^2 = E|f|^p-2E R(R-P_TR). By Hoelder E phi(f)P_Tf <= (1/2)E|f|^p. So 2E R(R-P_TR) >= (1/2)E|f|^p, and the claim follows. []

**Conclusion.** Let f = sum_{i<=L} f_i, Nf_i = lam_if_i, lam_i >= lam_1 > 0, and ||g||_{p'} <= 1. U(z) = E gP_zf = sum_i e^{-lam_iz}E gf_i is bounded by ||f||_p for |arg z| <= pi/p (Lemma 3). Lemma 2 with psi = pi/p < pi/2 gives |E gP_Tf| <= (1/2)||f||_p for T = 9L^{1-2/p}/(lam_1cos(pi/p)); so ||P_Tf||_p <= (1/2)||f||_p, and Lemma 4 gives E phi(f)Nf >= c_pL^{-(1-2/p)}lam_1E|f|^p. **The lower bound is proved.** []
(Only f_i in L^p is used; so the same bound holds for every symmetric Markov semigroup.)

## 4. S1, upper bound

**The diffusion.** l > 0 large, measure e^s ds on [0,l] (norms ||.||_r below are with respect to it; dividing by the total mass does not change E phi(f)Nf/E|f|^p), N = -d^2/ds^2-d/ds, reflecting ends. For j >= 1 let x_j = pi j/l, k_j = x_j+1/(4x_j) and e_j(s) = e^{-s/2}(cos x_js+(2x_j)^{-1}sin x_js). Then e_j' = -k_je^{-s/2}sin x_js vanishes at both ends and Ne_j = -e^{-s}(e^se_j')' = (x_j^2+1/4)e_j.

**An analytic function.** Let h = (p-2)/(4p) > 0 and, for |w| <= 1, H(w) = (hl/pi)(pi/2-(4/pi)sum_{m odd}w^m/m^2) (sum over odd m >= 1). By the Fourier series of |theta|, Re H(e^{i pi s/l}) = h|s| for |s| <= l. The Taylor coefficients of H are real, and w H'(w) = -(2hl/pi^2)log((1+w)/(1-w)) for |w| < 1. For real s put w = w(s) = e^{i pi(s+i)/l}, G(s) = H(w(s)). Then
  G'(s) = (i pi/l)wH'(w) = -(2ih/pi)log((1+w)/(1-w)).          (4.1)
Let j_0 be an integer with |V-(2h/pi)log(2l/pi)| <= pi/l for V = pi j_0/l, and Psi(s) = exp(iVs+G(s)-G(0)).
 (a) *Growth.* Psi(0) = 1 and (log|Psi|)' = Re G' = (2h/pi)arg((1+w)/(1-w)) lies in (-h,h), because (1+w)/(1-w) has positive real part. So |Psi(s)| <= e^{h|s|}.
 (b) *Frequencies.* e^{H(w)} = sum_{m>=0}c_mw^m with real c_m, |c_m| <= max_{|w|=1}|e^H| = e^{hl}, and G(0) = H(e^{-pi/l}) >= 0 (it is a mean of the values h|s|). So O(s) := Im Psi(s) = sum_{j>=j_0}b_j sin x_js with real b_j, |b_j| <= e^{hl-pi(j-j_0)/l}.
 (c) *Shape near 0.* (1+w)/(1-w) = i cot(pi(s+i)/(2l)) = (2l/pi)(1-is)^{-1}(1+O(l^{-2})) uniformly for 0 <= s <= 2. By (4.1) and the choice of V, iV+G'(s) = (2ih/pi)log(1-is)+O(1/l) = (2h/pi)arctan s+i(h/pi)log(1+s^2)+O(1/l). So, uniformly on [0,2],
  O(s) -> O_oo(s) = exp((2h/pi)int_0^s arctan x dx) sin((h/pi)int_0^s log(1+x^2)dx)   as l -> oo,
 and O_oo > 0 on (0,2], since the argument of the sine lies in (0,h/2).

**The function f.** Let J be an integer >= l^2, O_J(s) = sum_{j_0<=j<=J}b_j sin x_js and f = -sum_{j_0<=j<=J}(b_j/k_j)e_j. So f' = e^{-s/2}O_J. By (b), |O-O_J| <= sum_{j>J}|b_j| <= (l/pi)e^{V+hl-pi l} =: d_l -> 0, because h < 1/4 and V = O(log l). Let p' = p/(p-1) and let g >= 0, g != 0 be a fixed smooth function with support in [1,2].
 - *Upper bound for f'.* By (a), ||f'||_p^p = int_0^l|O_J|^pe^{(1-p/2)s}ds <= 2^p int_0^oo(e^{phs}+d_l^p)e^{(1-p/2)s}ds <= A_p^p for large l, because ph+1-p/2 = -(p-2)/4 < 0.
 - *Lower bound for f.* int f'g e^sds = int O_J g e^{s/2}ds -> int O_oo g e^{s/2}ds =: 2I_p > 0. On the other hand int f'g e^sds = -int f(g'+g)e^sds. So for large l, I_p <= ||f||_p||g'+g||_{p'}, i.e. ||f||_p >= a_p > 0.
 - Integration by parts and Hoelder: int phi(f)Nf e^sds = (p-1)int|f|^{p-2}|f'|^2e^sds <= (p-1)||f||_p^{p-2}||f'||_p^2 <= (p-1)(A_p/a_p)^2||f||_p^p.
All levels of f are >= V^2 >= ((h/pi)log l)^2 for large l. So E phi(f)Nf <= C_p(log l)^{-2}lam_1E|f|^p, and f has at most J levels.

**Conclusion.** Given an integer L >= L_0(p), take l = L^{1/2}, J = L: c(L) <= 4C_p(log L)^{-2}. For all L, c(L) <= c(1) = 1, since E phi(f)Nf = lam_1E|f|^p for one level. So c(L) <= C'_p(log(eL))^{-2} for all L >= 1. **The upper bound is proved, and with it S1.** []

## 5. S2

Let p > 2, D >= 1, p' = p/(p-1) < 2.

**Rescaling.** Put x = x_1-s/x_1, 0 <= s <= x_1^2, and q(s) = s-s^2/(2x_1^2). Then e^{-x^2/2} = e^{-x_1^2/2}e^{q(s)} and N = x_1^2M with Mu = -u''-q'u' = -e^{-q}(e^qu')' (' = d/ds), 0 <= q' = 1-s/x_1^2 <= 1. Let 1 = e_0, e_1, ... be the eigenfunctions of M with u' = 0 at both ends, 0 = n_0 < n_1 < ... the eigenvalues. An eigenvalue x_1^2n_j of N is >= d = Dx_1^2 iff n_j >= D. Norms are those of L^r(e^qds) on [0,x_1^2]. Fix once and for all a smooth g >= 0, g != 0, with support in [1,2]. Let Y be the span of the e_j' with 1 <= j, n_j < D, and Z the span (finite sums) of the e_j' with n_j >= D.

**Lemma 5.** There is X = X(D,p) such that ||g-y||_{p'} >= (1/2)||g||_{p'} for all y in Y if x_1 >= X.

**Lemma 5 implies S2.** The annihilator of Z in L^{p'} is Y: the e_j', j >= 1, are orthogonal in L^2(e^qds); if y in L^{p'} annihilates Z, subtract an element of Y to get y* that annihilates all e_j'. For u smooth with u' in C_c^oo(0,x_1^2) the coefficients of u = sum u_je_j decay faster than every power of n_j; so u' = sum u_je_j' uniformly and int y*u'e^qds = 0. Hence y* = 0. By the Hahn-Banach theorem sup{|int vge^qds| : v in Z, ||v||_p <= 1} = dist(g,Y) >= (1/2)||g||_{p'}. So there is a finite sum f = sum_{n_j>=D}c_je_j with ||f'||_p <= 1 and
  (1/4)||g||_{p'} <= |int f'g e^qds| = |int f(g'+q'g)e^qds| <= ||f||_p(||g'||_{p'}+||g||_{p'}).
As 1 <= e^q <= e^2 on [1,2], ||f||_p >= a_p > 0 with a_p depending on p (and g) only. So ||f'||_p <= a_p^{-1}||f||_p, and
  E phi(f)Nf = x_1^2(p-1)E|f|^{p-2}|f'|^2 <= x_1^2(p-1)(E|f|^p)^{1-2/p}(E|f'|^p)^{2/p} <= x_1^2(p-1)a_p^{-2}E|f|^p = (C_p/D)dE|f|^p, C_p = (p-1)/a_p^2.

**Proof of Lemma 5.** *A uniform bound.* y = e_j' satisfies -y''-q'y'-q''y = n_jy and y = 0 at both ends. So K_j = e^{q/2}e_j' is a Dirichlet eigenfunction, -K''+WK = n_jK, W = q'^2/4-q''/2 = (1-s/x_1^2)^2/4+1/(2x_1^2), 0 <= W <= 1. The K_j are orthogonal in L^2(ds). Let y be in Y, K = e^{q/2}y, S = -d^2+W. Then ||K'||_2^2 <= (SK,K) <= D||K||_2^2, so sup|K|^2 <= 2||K||_2||K'||_2 <= 2D^{1/2}||K||_2^2. Since q >= 0 and p' < 2,
  ||y||_{p'}^{p'} = int|K|^{p'}e^{(1-p'/2)q}ds >= int|K|^{p'}ds >= ||K||_2^2(sup|K|)^{p'-2} >= (2D^{1/2})^{-(2-p')/2}||K||_2^{p'}.          (5.1)
*Compactness.* If Lemma 5 is false, there are x_1 -> oo (a sequence) and y in Y with ||g-y||_{p'} < (1/2)||g||_{p'}. Then ||y||_{p'} is bounded, and by (5.1) ||K||_2 <= C with C independent of x_1. For m = 0,1,2,... let u_m = S^mK (for each x_1). It is a combination of the same eigenfunctions; so u_m(0) = 0, ||u_m||_2 <= CD^m, ||u_m'||_2 <= CD^{m+1/2}. For a subsequence u_m -> v_m locally uniformly on [0,oo) for every m. As W -> 1/4 locally uniformly and u_m'' = Wu_m-u_{m+1}, the limits are C^2 and
  -v_m''+v_m/4 = v_{m+1},   v_m(0) = 0,   int_0^oo v_m^2ds <= C^2D^{2m}.
So also v_m''(0) = 0, and the odd extensions V_m to the real line are C^2 with -V_m''+V_m/4 = V_{m+1}. For the Fourier transform F of V_0: int(t^2+1/4)^{2m}|F(t)|^2dt <= C'D^{2m} for all m; so F = 0 for t^2+1/4 > D. By Fatou's lemma and q(s) -> s, int_0^oo|v_0|^{p'}e^{(1-p'/2)s}ds <= liminf||y||_{p'}^{p'} < oo. As p' < 2, Hoelder's inequality gives int|V_0|e^{b|s|}ds < oo for some b > 0; so F is analytic in |Im t| < b. It vanishes on an open set of the line; so F = 0 and v_0 = 0. Hence K -> 0 and y = e^{-q/2}K -> 0 uniformly on [0,2], and liminf||g-y||_{p'} >= lim||g||_{p'}, while ||g-y||_{p'} < (1/2)||g||_{p'}. Contradiction. **S2 is proved.** []

## 6. Numerical checks (only as a safeguard)

One core, scratch files outside the shared folder.
- Example of Section 4 (closed form of Psi by the dilogarithm), p = 3, 4, 8, l from 30 to 10^15: |Psi| <= e^{h|s|} holds; the quotient int phi(f)Nf/int|f|^p is practically constant in l (0.240, 0.22, 0.16), while the lowest level grows like (log l)^2; the product (quotient/lowest level)(log l)^2 stays bounded (at most 82, 35, 12). For l = 30, p = 4 the Fourier coefficients of Psi below j_0 vanish up to 10^{-14}.
- Lemma 1: 20,000 random exponential sums with L <= 7, never violated.
- Lemma 5, p = 4: the relative distance dist(g,Y)/||g|| for D = 1, 2, 4 and x_1 = 2,...,10 was between 0.95 and 1.00; for D = 4 it increases with x_1.

## 7. Summary

*S3, S4.* The weights a_j are produced from the unweighted case by a map that raises degrees and keeps the law: on the cube x_i = product of a_i new signs (exact), in Gauss space x_j = normalized sum of products of a_j new Gaussians (in the limit, central limit theorem). The statements on the vector (E phi(f)N_jf) are the dual form (separation of a point from a convex polyhedron).
*S1, lower bound.* On L^p the semigroup is contractive in the sector |arg z| <= pi/p; an exponential sum with L terms bounded in a sector must be small at T of order L^{1-2/p}/lam_1 (Turan's lemma on the two rays and harmonic measure). The logarithm in the statement is not needed.
*S1, upper bound.* An explicit function on [0,l] with measure e^sds: e^{s/2}f' is the imaginary part of e^{iVs}e^{H}, where Re H = h|s| makes the phase of e^H turn with speed -(2h/pi)log(2l/pi) near 0 and so cancels the high frequency V there.
*S2.* The same effect by compactness: combinations of low modes that are small in L^{p'}, p' < 2, are band-limited and exponentially small away from the end x_1, hence tend to 0; by duality the high modes contain a function with energy of order x_1^2. The proof gives no explicit X(D).

*Points that decide the validity.* Step 1 of Section 1 (h_{j,k} has degree exactly a_jk). Lemma 2 (harmonic measure in the sector). Section 4, (4.1) and (a)-(c). Formula (5.1), a bound uniform in x_1, and the limit argument after it.

*Published facts used.* The theorem allowed in S3; Stein's interpolation theorem for analytic families; the maximum principle for subharmonic functions bounded above in a sector; Hahn-Banach; Arzela-Ascoli. Lemma 1 is a form of Turan's first main theorem and is proved here.

*Not checked.* S5 to S8 (not my part); novelty; sharpness of the powers in S1. No statement was found false. No level 2 information was requested or used.

Finished: 31 December 2026, 00:15 PT.
