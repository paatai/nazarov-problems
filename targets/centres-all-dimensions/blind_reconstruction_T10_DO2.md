Curated by Paata Ivanisvili

# N121 T10/DO2: blind reconstruction

Started: Wed Dec 30 08:31:44 AM PST 2026. Sources read: blind_inputs/n121_T10_DO2_blind_statements.md (md5 575f47639dd832a52f0282a1a270158e); for T2 from 10:20 on also blind_inputs/n121_T2_level2.md (md5 9dc6df53ce37c94997046a08895b25c1). Nothing else on this subject.

## Verdict table

| statement | verdict | level |
|---|---|---|
| T1 thickness lemma | PROVED | 1 |
| T2 boundary centroid, d = 7 | PROVED AT LEVEL 2 | 2 |
| D1 contact points | PROVED | 1 |
| D2 second moment, d >= 50 | PROVED | 1 |
| D3 h*_d <= Delta_d <= 1.05 h*_d, d >= 4 | PROVED (exact certificates for 4 <= d <= 48) | 1 |
| D4 d = 4, (diam K)^2 <= 2.8 R^2 | PROVED (exact certificates) | 1 |

## Log
- 08:47: D1, D2, T1 proved and written (sections below).
- 08:59: D3/D4: a moment/SOS relaxation built from the fields (x-p_j)F(<x,p_j>,<p_j,e>,<x,e>,|x|^2), F >= 0 on K, and D1 gives numerically the bound 1.05 h*_d for all tested d = 5,...,48; d = 4 needs a higher degree (running). Certificates still have to be made rigorous.
- 09:34: D3 for 5 <= d <= 48: exact certificates found and verified in rational arithmetic (cover_5_48.json); d = 49 follows from the second-moment bound with a better rational lower bound of h*_49; d = 4 (statements 3 and 4) is running with a higher degree.
- 09:43: D3 and D4 proved: 231 exact certificates, verified by an independent program (verify_independent.py). Now T2.
- 10:10: T2: sharpness, the upper bound for b and partial lower bounds of the mean width proved; exact sticking points written down; level 2 request sent.
- 10:20: level 2 granted for T2; level-1 state recorded at the head of the T2 section before the file was opened.
- 10:51: T2 proved at level 2: own proofs of L1-L3, L5, L7, own substitute for L4, own branch and bound (t <= 0.99 for all mu, t >= 0.99 for mu >= 0.08), own hand proof for t >= 0.99, mu <= 0.08.

---
## D1. PROVED (level 1)

Conventions: lambda_j >= 0, sum lambda_j = 1, sum lambda_j p_j = 0 (such weights exist because o = 0 is the circumcentre). We drop the indices with lambda_j = 0.

*Second inequality.* x, p_j in K, so |x-p_j|^2 <= 2+2 delta, i.e. |x|^2+1-2<x,p_j> <= 2+2 delta. Hence <x,p_j> >= -delta-(1-|x|^2)/2.

*First inequality.* Let G_ij = <p_i,p_j>. The same computation for x = p_i gives G_ij + delta >= 0 for all i,j (for i = j: 1+delta > 0). Put u_i = lambda_i^{1/2} > 0 and A_ij = u_i (G_ij+delta) u_j >= 0. Since sum_j G_ij lambda_j = <p_i, sum lambda_j p_j> = 0 and sum lambda_j = 1, we get sum_j A_ij u_j = delta u_i. Schur test: for real v,
sum A_ij v_i v_j <= sum A_ij (v_i^2 u_j/u_i + v_j^2 u_i/u_j)/2 = delta |v|^2.
Let P be the matrix with rows u_i p_i^T, M := P^T P = sum lambda_i p_i p_i^T. The nonzero eigenvalues of M are those of P P^T = (u_i G_ij u_j) = A - delta u u^T <= A <= delta I. Hence M <= delta I, which is sum lambda_j <x,p_j>^2 <= delta |x|^2. QED

Corollary (Jung): 1 = tr M <= d delta, so delta >= 1/d and (diam K)^2 >= 2(d+1)/d.

## D2. PROVED (level 1)

o = 0, R = 1. The point 0 is in conv{p_j}, hence in K, and K is star-shaped about 0 with radial function rho <= 1. Polar coordinates: int_K |x|^2 = int rho^{d+2}/(d+2) dtheta <= int rho^d/(d+2) dtheta = (d/(d+2)) |K|. So |g|^2 <= mean |x|^2 <= d/(d+2). With (diam K)^2 >= 2(d+1)/d (Jung, see D1): |g|/diam K <= d (2(d+1)(d+2))^{-1/2}.

*Lower bound for h*_d.* On the simplex q(w) := sum_{i<j} w_i w_j = (1-|w|^2)/2 is concave and >= 0, so T = q^{1/2} is concave and admissible. Let w be uniform on the simplex, k = d-m >= 1. By Cauchy-Schwarz E T^{j} squared <= E T^{j-1} E T^{j+1}, so E T^{k+1}/E T^k is non-decreasing in k and is >= E T^2/E T >= (E T^2)^{1/2}. Since E|w|^2 = 2/(m+2), E T^2 = m/(2(m+2)). Hence

h_{m,d} >= ((d-m)/(d-m+1)) (m/(2(m+2)))^{1/2}.   (L)

*d = 2n >= 50, m = n.* The claim d(2(d+1)(d+2))^{-1/2} <= 1.05 h_{n,2n} follows from (L) if 1.1025 n(2n+1) >= 2(n+1)(n+2), i.e. 0.205 n^2 - 4.8975 n - 4 >= 0; at n = 25 the value is 1.6875 > 0 and the left side is increasing for n >= 12.
*d = 2n+1 >= 51, m = n+1.* It follows from (L) if 2.205 n^2 (2n+3) >= (2n+1)^2 (n+3), i.e. 0.41 n^3 - 9.385 n^2 - 13 n - 3 >= 0; at n = 25 the value is 212.6 > 0 and the derivative 1.23 n^2 - 18.77 n - 13 is > 0 for n >= 16. QED
(d = 49 is not covered by (L); it is treated under D3.)

## T1. PROVED (level 1)

Notation: P = orthogonal projection onto E, Q = PK (convex body in E; Q = {0} if m = d), for z in Q: K_z = K cap (z+E^perp), psi(z) = E h_{K_z}(theta) (theta uniform on the unit sphere of E^perp). sigma = normalized surface measure of bd K, sigma_E = its image under P. The barycentre of sigma_E is Pb, and Pb is an interior point of Q (b is an interior point of K).

(a) *psi is concave and >= 0 on Q.* K_{(1-s)z+sz'} contains (1-s)K_z + sK_z', and h is monotone and Minkowski-linear; psi >= 0 because E theta = 0.
(b) *psi(z) >= m |K_z|_m / |rbd K_z|_{m-1} for z in int Q.* K_z is then a convex body in the m-dimensional plane z+E^perp. m = 1: both sides are half of the length of the segment K_z (|rbd| = 2 points). m >= 2: Urysohn's inequality gives psi(z) >= (|K_z|/kappa_m)^{1/m}, and the isoperimetric inequality |rbd K_z| >= m kappa_m^{1/m} |K_z|^{(m-1)/m} gives m|K_z|/|rbd K_z| <= (|K_z|/kappa_m)^{1/m}.
(c) *Coarea.* For z in int Q the plane z+E^perp meets int K, so bd K cap (z+E^perp) = rbd K_z. The Jacobian of P restricted to the tangent spaces of bd K is <= 1. Hence by the coarea formula for the Lipschitz hypersurface bd K, for measurable f >= 0 on int Q: int_{bd K, Px in int Q} f(Px) dS(x) >= int_{int Q} f(z) |rbd K_z|_{m-1} dz.
(d) *Jensen.* Let l be an affine function on E with l >= psi on Q and l(Pb) = psi(Pb) (it exists since Pb is interior). Then psi(Pb) = int l d sigma_E >= int_{int Q} psi d sigma_E >= |bd K|^{-1} int_{int Q} psi(z)|rbd K_z| dz >= |bd K|^{-1} int m |K_z| dz = m|K|/|bd K| = (m/d) mu.
(e) *End.* K contains K_{Pb}; for x in K_{Pb} and w in E: <x,w> = <b,w>. So E h_K(w+r theta) >= <b,w> + r psi(Pb) >= <b,w> + r (m/d) mu. For m = d: (b) with K_z = K is the statement. QED

## D3 and D4. PROVED (level 1, with exact certificates)

**Setting.** o = 0, R = 1, (diam K)^2 = 2(1+delta), 1/d <= delta <= 1, g != 0, e = g/|g|. E = mean over the uniform distribution of K, p_j, lambda_j as in D1. For x in K: u_j = <x,p_j>, c_j = <p_j,e>, s = <x,e>, r = |x|^2, Y = 1-r >= 0, l_j = u_j+delta+Y/2 >= 0 (D1). All of |u_j|,|c_j|,|s|,r are <= 1.

**Admissible functionals.** Let F(u,c,s,r) be a polynomial which is >= 0 at (u_j,c_j,s,r) for all x in K. Since p_j in K, <x-p_j,nu(x)> >= 0 for a.e. x in bd K, so by the divergence theorem (K is a Lipschitz domain)
0 <= int_{bd K} F <x-p_j,nu> dS = int_K div((x-p_j)F) dx, that is, E L F(u_j,c_j,s,r) >= 0 with
L F = dF + (u-1)F_u + (s-c)F_s + 2(r-u)F_r.
Moreover: (i) sum lambda_j u_j = 0 and sum lambda_j c_j = 0 for each x; (ii) E(u_j - c_j s) = <g,p_j> - c_j|g| = 0; (iii) for polynomials alpha,beta in (s,r) and v = alpha x + beta e, D1 gives delta|v|^2 - sum lambda_j (alpha u_j+beta c_j)^2 >= 0; (iv) for a vector y let y' be its component orthogonal to e; then |alpha x'+beta p_j'|^2 = alpha^2(r-s^2)+2 alpha beta(u_j-c_j s)+beta^2(1-c_j^2) >= 0.

**Certificate.** Let sigma_i, tau_i be sums of squares of polynomials in (u,c,s,r). Put
P = L(sigma_1 + sigma_2 Y + sigma_3 l + sigma_4 Y l) + (tau_1 + tau_2 Y + tau_3 l + tau_4 Y l) + sum_k (1 or Y)[alpha_k^2(r-s^2)+2 alpha_k beta_k(u-cs)+beta_k^2(1-c^2)] + sum_k (1 or Y)[delta(alpha_k^2 r+2 alpha_k beta_k s+beta_k^2) - (alpha_k u+beta_k c)^2],
where in the last sum alpha_k,beta_k depend on (s,r) only. By the above, E sum_j lambda_j P(u_j,c_j,s,r) >= 0. Reduce P modulo the monomials u s^i r^j, c s^i r^j (mean zero by (i)) and u c^b = c^{b+1}s (equal means by (ii), b fixed power of the constant c_j). If the reduced polynomial is U_0 - s + rho(u,c,s,r), then 0 <= U_0 - |g| + |rho|_1 (sum of the absolute values of the coefficients), hence
|g| <= U := U_0 + |rho|_1.
The bound uses only Y >= 0, l_j >= 0 and M <= delta I, which become weaker when delta grows. So U = U(delta_2) is valid for every K with delta <= delta_2.

**Covering.** If delta_1 < delta_2 and U(delta_2)^2 <= f^2 2(1+delta_1), then |g| <= f diam K for all K with delta in [delta_1,delta_2]. A chain 1 = delta_0 > delta_1 > ... > delta_N = 1/d gives the statement for all K.

**Computation.** The factors (matrices L_i, integers divided by 2^44; Gram matrix = L_i L_i^T, so positivity is automatic) were found by a small interior-point code (ipm.py, cert3.py, cover.py, cover4.py); they are stored in certificates.npz (231 certificates; polynomials of x-degree 4 or 6). The program verify_independent.py reads only these integers, builds P with FLINT in exact rational arithmetic, computes U and checks the chains. Result: all 231 verified.

**Lower bounds for h*_d.** T = q^{1/2} (see D2), k = d-m: h_{m,d} >= (k/(k+1)) E q^{(k+1)/2}/E q^{k/2}. The moments E q^j are rational: E|w|^{2j} = j! m!/(m+2j)! [z^j](sum_i ((2i)!/i!) z^i)^{m+1}. For the half-integer moment use Taylor polynomials at a rational point a^2: q^{1/2} <= third order Taylor polynomial (fourth derivative < 0), q^{-1/2} >= third order Taylor polynomial (fourth derivative > 0). This gives rational lower bounds h_d (hlow.py), e.g. h_5 = 0.389363 (m=2), h_6 = 0.418992 (2), h_7 = 0.448694 (3), h_10 = 0.504649 (4), h_20 = 0.589927 (9), h_30 = 0.624444 (14), h_48 = 0.653019 (23), h_49 = 0.654020 (24). For d = 4: h_{1,4} >= 0.34482 (T = chord-arc function with v_0 = 0.5068: exact integrals give 0.3448208...).

**Statement 3.** 5 <= d <= 48: chains with f = 1.05 h_d. d = 4: for delta in [2/5,1] chains with f = 1.05*0.34482, for delta in [1/4,2/5] with f = 0.34482. d = 49: 49(2*50*51)^{-1/2} = 0.686137 <= 1.05*0.654020 = 0.686721, so the second-moment bound of D2 suffices. d >= 50: D2. With the known bound Delta_d >= h*_d this is statement 3 for every d >= 4.
(Proof of Delta_d >= h*_d for completeness: v_0..v_m regular simplex with edge 1, f a unit vector orthogonal to its plane, T admissible, 0<t<1, small eps: K = {sum w_i v_i + s f + y : 0 <= s <= tT(w), y orthogonal to the v_i-plane and f, |y| <= eps s}. K is convex, lies in the circumball of the simplex for small eps because |sum w_i v_i - o|^2 = R_m^2 - q(w), so o(K) = o; for x = u+sf, x' = u'+s'f in K (y = 0) with s >= s' >= 0: |x-x'|^2 <= |u-u'|^2+R_m^2-|u-o|^2, which is convex in u', so <= max_j (2R_m^2-2<u-o,v_j-o>) <= 2R_m^2(1+1/m) = 1; hence diam K <= 1+2 eps; the f-coordinate of g is t(d-m)/(d-m+1) int T^{d-m+1}/int T^{d-m}.)

**Statement 4.** (diam K)^2 <= 2.8 R^2 means delta <= 2/5; the chains for d = 4 on [1/4,2/5] have strict inequality with f = 0.34482 < c_4/2:

| delta_2 | delta_1 | U(delta_2) | 0.34482 (2(1+delta_1))^{1/2} |
|---|---|---|---|
| 0.40 | 0.38 | 0.568836 | 0.572858 |
| 0.38 | 0.36 | 0.556776 | 0.568691 |
| 0.36 | 0.345 | 0.565544 | 0.565546 |
| 0.345 | 0.33 | 0.555909 | 0.562384 |
| 0.33 | 0.30 | 0.545319 | 0.556005 |
| 0.30 | 0.25 | 0.520651 | 0.545208 |

(for 0.40 and 0.38 polynomials of x-degree 6, else 4). QED

Sanity check: at d = 4, delta = 1 the certificate gives |g| <= 0.69131 R, and the lower bound c_4 = 0.68964 is known, so the certificates are close to the truth and on the right side.

## T2. State at level 1 (not finished)

*Note written at 10:20 Pacific time, before the level-2 file was opened: everything in this section (sharpness (a), the bound (b), the bounds (c) from the contact points, the three sticking points (1)-(3)) and T1 are my own work at level 1. In addition (exploration only, not proved): thin-body bounds for beta by the certificates of D3 with d-1 = 6 in place of d; the slice idea of point (2). What follows after the heading "T2 at level 2" uses the statements L1-L9.*

Normalisation: o = 0, R = 1, b = c(bd K), beta = |b|, e = b/beta, M = E h_K(theta) = W/2, gamma = gamma_7 = 5/16, mu = 7|K|/|bd K|. The statement is **16 M > 7 beta**. p_j, lambda_j: contact points and weights (sum lambda_j p_j = 0).

**Proved so far.**
(a) *Sharpness.* K_rho = conv({-e} cup (e_rho + rho D)), D the unit ball of e^perp, e_rho = (1-rho^2)^{1/2} e. The circumball is the unit ball for small rho (contact points -e and the rim), W -> 2 gamma_d, the lateral area dominates and has centroid at height -1+2(d-1)/d = (d-2)/d in the limit. So |c-o|/W -> (d-2)/(2 d gamma_d).
(b) *Upper bound for b.* For every convex body K in R^d and every unit vector e: d<b,e> <= (d-1)h_K(e) - h_K(-e) + mu. Proof (smooth K, then approximation): p in K with <p,e> = -h_K(-e), phi = h_K(e)-<x,e> >= 0. The first variation formula for the field phi(x)(x-p) gives int_{bd K} [(d-1)phi + <grad^T phi, x-p>] dS = int H phi <x-p,nu> dS >= 0 (H >= 0 mean curvature), and <grad^T phi,x-p> = -<x-p,e> + <x-p,nu><nu,e>, <x-p,nu> >= 0, int <x-p,nu> dS = d|K|.
(c) *Contact points alone.* For each theta the numbers u_j = <p_j,theta> have lambda-mean 0, so max u_j |min u_j| >= v := sum lambda_j u_j^2 and max u_j + |min u_j| >= 2 v^{1/2}; v^{1/2} is concave in the matrix M_P = sum lambda_j p_j p_j^T (trace 1), so M >= E <theta,M_P theta>^{1/2} >= gamma. With a further point z of K: 2M >= E Psi(|<z,theta>|, v), Psi(y,v) = 2v^{1/2} for y <= v^{1/2}, y+v/y otherwise (again concave in M_P, so the minimum is at M_P = pp^T).

**Where I am stuck (exact points).**
(1) *Contact points in general position.* For contact points +-p and z = e, |z| = 1, one gets 16M >= 5(1+cos(chi/2)+sin(chi/2))/2 (chi = angle of z and p). With (b) this gives a positive margin for mu = 0. For general contact sets I need the linear version: E max(<z,theta>, max_j <p_j,theta>) >= sum_j lambda_j E max(<z,theta>, |<p_j,theta>|). Numerically it is true (minimum 0 only for antipodal sets), I have no proof; (c) gives only 0.739(1-m) instead of 1.0355(1-m) for the gain (m = sum lambda_j <p_j,e>^2).
(2) *Thin cones.* For m = 1 the bound (b) needs a gain of M which is linear in mu (16M >= 5+mu), T1 at the point b gives only about 22 mu^2, so mu < 0.045 is not covered by (b)+T1. (A repair with the slices K_t, |bd K_t|^{1/5} concave, seems possible: excess of the surface measure only near the top.)
(3) *Middle range* mu in (0.05,0.35), m small: margins of the combination (b)+(c)+T1 are negative by at most 0.15.

## T2 at level 2 (after opening blind_inputs/n121_T2_level2.md; all proofs below are my own)

Notation as in that file: o = 0, R = 1, d = 7 in the end, n = d-1, M = w/(2 gamma_d) = (pi/2)^{1/2} E h_K(G) (G standard Gaussian), E = mean over bd K, mu = d|K|/|bd K| = E<x,nu>, rho = d|b|/(d-2); claim M > rho; assume M <= rho. For p in K: e_p = E[<x-p,nu> nu]. Facts: E nu = 0, <x-p,nu> >= 0, E<x-p,nu> = mu, so |e_p| <= mu.

**First variation formula (F).** For p in K and phi >= 0 of class C^1 near bd K: E[(d-1)phi + <grad phi,x-p> - <grad phi,nu><x-p,nu>] >= 0. (For smooth K the left side is |bd K|^{-1} int H phi <x-p,nu> dS with the mean curvature H >= 0; a general K is approximated by smooth convex bodies K_i containing K: the measures (x,nu(x))_# S_i converge weakly and p in K_i.)

**L1.** phi = h_K(u)-<x,u> in (F) gives (d-1)h_K(u) >= <db-p-e_p,u> for all u, so (db-e_p-p)/n in K. *Choice of p*.* On the compact convex set C = conv{p_j} the map p -> z(p) = db-e_p is affine and continuous. Suppose z(p) != 0 on C (if z(p) = 0 for some p in C then d|b| <= mu, rho <= mu/(d-2) and M >= mu/gamma_d > rho by L6 with E = {0}; done). The set-valued map p -> {p' in C: <p',z(p)> = min_C <.,z(p)>} has non-empty convex values and closed graph; by Kakutani it has a fixed point p*. With v = z/|z|, z = z(p*): p*.v = min_j tau_j =: -t, tau_j = <p_j,v>, and p* is a convex combination of contact points with tau_j = -t. t >= 0 since sum lambda_j tau_j = 0. q = (z-p*)/n in K; c = q.v = ((d-2)zeta+t)/n <= 1, zeta = |z|/(d-2).

**L2.** L6 with E = {0}: gamma_d M >= mu. From db = z+e_{p*}: rho <= zeta+mu/(d-2). With mu <= gamma_d M <= gamma_d rho: rho <= zeta+theta_0 rho, so rho <= zeta/(1-theta_0). M >= 1 (see (c) above) gives zeta >= 1-theta_0. c <= 1 gives zeta <= 1+(1-t)/(d-2). Also mu <= gamma_d rho <= gamma_d zeta/(1-theta_0).

**L3.** (F) with phi = 1-|x|^2 >= 0 and p = p*: with s = <x,nu> in [0,1], r = <p*,nu> <= s:
(d-1) - (d+1)E|x|^2 + 2<b,p*> + 2E[s(s-r)] >= 0. Here <b,p*> = (<z,p*>+<e_{p*},p*>)/d = (-(d-2)zeta t + E[(s-r)r])/d. So
E|x|^2 <= 1-(2/(d+1))[1+((d-2)/d)zeta t - E(s-r)(s+r/d)].
Pointwise (s-r)(s+r/d) <= s-(1-1/d)r, because the difference of the two sides is (1-s)(s-(1-1/d)r)+r^2/d >= 0 (r <= s, 0 <= s <= 1). E s = mu, E r = 0. So E(s-r)(s+r/d) <= mu. Finally |b|^2 = E|x|^2-E|x-b|^2 and E|x-b|^2 >= (E<x-b,nu>)^2 = mu^2. This is L3:
|b|^2 <= 1-mu^2-(2/(d+1))[1-mu+((d-2)/d)zeta t].

**L5.** Write G = tau v + g, G* = tau v - g (same law). Then M = (pi/2)^{1/2} E[first + second; tau > 0], first = (1/2)(h_K(G)+h_K(G*)), second = (1/2)(h_K(-G)+h_K(-G*)). Let theta = sum lambda_j tau_j^2, y = theta/t, m_1 = sum lambda_j tau_j p_j', T' = sum lambda_j p_j' (x) p_j'; tr T' = 1-theta. (t = 0 forces theta = 0; then put y = 0, m_1 = 0; the case is a limit.)

*Two-sided lemma.* Let w_j >= 0, sum w_j = 1, a_j, X_j real, P = max(a_j+X_j), N = max(a_j-X_j). Then (P+N)/2 >= a + (Var_w X - Var_w a)_+^{1/2}, a = sum w_j a_j. Proof: 0 <= sum w_j (P-a_j-X_j)(N-a_j+X_j) = PN-(P+N)a+sum w a^2+X(P-N)-sum w X^2 with X = sum w_j X_j. With s = (P+N)/2, e = (P-N)/2: (s-a)^2 >= Var_w X-Var_w a+(e-X)^2. And s >= a, because P >= a+X, N >= a-X.

*Third moments.* sum lambda_j (tau_j+t)(tau_j-y)^2 >= 0 gives sum lambda_j tau_j^3 >= theta(y-t).

*Second half.* a_j = -tau_j tau, X_j = -<p_j',g>, weights w_j = lambda_j(1-kappa tau_j) >= 0 (0 <= kappa <= 1; |tau_j| <= 1): a = kappa theta tau; Var_w a <= V_k tau^2; Var_w X = <g,Q g> with Q = sum w_j p_j'(x)p_j' - kappa^2 m_1(x)m_1 >= 0 and tr Q = sum lambda_j(1-kappa tau_j)(1-tau_j^2)-kappa^2 m^2 = 1-theta+kappa sum lambda_j tau_j^3-kappa^2 m^2 >= R_k^2. Also second >= <-tau v, p*> = t tau. So second >= max(t tau, kappa theta tau+(<g,Qg>-V_k tau^2)_+^{1/2}).

*Reduction to few variables.* For alpha >= alpha' , V real, 0 < tau_0 <= inf put F(x) = int_0^{tau_0} phi(tau) max(alpha tau, alpha' tau+(x-V tau^2)_+^{1/2}) dtau, x >= 0, where D := V+(alpha-alpha')^2 > 0. The second entry is larger than the first iff tau < tau_1 x^{1/2}, tau_1 = D^{-1/2} (for V < 0 and D <= 0: for all tau), so F'(x) = (1/2) int_0^{min(tau_0/x^{1/2}, tau_1)} phi(x^{1/2} r)(1-V r^2)^{-1/2} dr is decreasing in x: F is concave and increasing. So Q -> E_g F(<g,Qg>) is concave, increasing and rotation invariant on the positive semidefinite matrices; its minimum under tr Q >= R^2, 0 <= Q <= L (R^2/2 <= L <= R^2) is attained at an extreme point of {tr Q = R^2, 0 <= Q <= L}, i.e. at eigenvalues (L,R^2-L,0,...), and without the bound L at (R^2,0,...,0). In polar coordinates of (tau,g_1) (density r e^{-r^2/2} dr df/(2 pi), (pi/2)^{1/2} E r = pi/2): (pi/2)^{1/2} E[max(..);tau>0] = (1/2) int_0^{pi/2} max(..) df with tau -> cos f, g_1 -> sin f. This gives second half >= J_k; with alpha = c, alpha' = 0, V = theta, trace 1-theta: first half >= A (q in K gives the entry c tau).

*D.* T' >= m_1(x)m_1/theta (Cauchy-Schwarz) gives the second entry, with g_1 = <g,m_1>/m. Third entry: the weights lambda_j(1+tau_j/t) >= 0 give the point r = y v+m_1/t of K; so m^2/t^2+y^2 <= 1; q' = -p*'/n has length <= (1-t^2)^{1/2}/n; so (1/2)(h_K(G)+h_K(G*)) >= (1/2)(<r,(tau,+-|g_1| m_1/m)>+<q,.>), with conditional mean over the other coordinates of g at least (1/2)[(c+y)tau+(m/t-(1-t^2)^{1/2}/n)|g_1|]. As the other two entries depend on (tau,g_1) only, Jensen's inequality allows the maximum. QED

**L7** (d = 7; L6 = T1). *b_v.* db = z+e with |e| <= mu, e = e_{p*}: |db-(db.v)v| = |e-(e.v)v| <= mu, |db| = (d-2)rho, and db.v >= |z|-mu > 0. So b.v >= b_v.
(a) T1 with E = Rv: E[h_K(tau v+g) | tau, |g|] >= b_v tau+|g|(n/d)mu, so E[first|tau] >= max(c tau, b_v tau+eps_1). On 0 < tau < tau_0 use the entries of A; the reduction above with tau_0 < inf gives a(tau).
(b) If the largest eigenvalue of T' is >= s(1-theta), let g_1 be the coordinate in its direction; <g,T'g> >= s(1-theta)g_1^2. T1 with E = span(v,e_1): E[first | tau,g_1] >= b_v tau+(E_5)(5/7)mu (the e_1-components of G and G* cancel). For fixed f and r = |(tau,g_1)| (density r e^{-r^2/2}): (2/pi)^{1/2} int max(r m, r a+k) r e^{-r^2/2} dr = Lambda(m,a,k) (elementary). This is C_1(s). If all eigenvalues of T' are <= s(1-theta), use the reduction with L = s(1-theta) (first half) and, since w_j <= lambda_j(1+kappa t), Q <= (1+kappa t)T' <= (1+kappa t)s(1-theta), with L = min(R_k^2,(1+kappa t)s(1-theta)) (second half; if L < R_k^2/2 the case does not occur or L may be replaced by R_k^2/2).

**L4' (my own substitute for L4).** With a = 3/196, k_0 = (49/48)(6/49)^2(41/7)^2 = 0.52509..., d = 7:
|b|^2 <= 5/7 - (10/49) zeta t + mu{a + [((2/7)|b|+a t)^2 + ((a+4/49)(1-t^2)^{1/2}+(2/49)mu)^2]^{1/2}} - k_0 mu^2.
*Proof.* p* = sum alpha_i p_i, p_i contact points with p_i.v = -t. Fix i; p = p_i, u = (b-p)/|b-p| (b is interior, so b != p), X = <x-p,u>, x^ = part of x-p orthogonal to u, w = <x-p,nu> >= 0, E w = mu; E X = |b-p|, E x^ = 0.
(F) with phi = 1-|x|^2: (d+1)E|x|^2 <= (d-1)+2<b,p>+2E w<x,nu>.
(F) with phi = (X-lam)^2, lam = dE X/(d-1): (d+1)E X^2 >= d^2(E X)^2/(d-1)+2E w(X-lam)<u,nu>.
|b|^2 = E|x|^2-E|x-b|^2 = E|x|^2-E X^2+(E X)^2-E|x^|^2. Hence (d+1)|b|^2 <= (d-1)+2<b,p>-|b-p|^2/(d-1)-(d+1)E|x^|^2+2E w<nu,p+lam u+x^> (x-(X-lam)u = p+lam u+x^).
Insert |b-p|^2 = |b|^2+1-2<b,p>, multiply by (d-1)/d^2, use (d-1)(p+lam u) = d b-p:
|b|^2 <= (d-2)/d+(2/d)<b,p>+(2/d^2)E w<nu,d b-p>+{(2(d-1)/d^2)E w<nu,x^>-((d^2-1)/d^2)E|x^|^2}.
*The bracket {..}.* E<x^,nu> = (d-1)mu/d (divergence theorem). Add 2kap(E<x^,nu>-(d-1)mu/d) = 0, maximise over x^ (|nu| <= 1) and choose kap = ((d-1)mu/d^2)((d^2-1)/d-1): {..} <= a E w^2-k_0 mu^2, a = (d-1)/((d+1)d^2).
*Average over i with the weights alpha_i.* Write w_i = s-r_i, s = <x,nu> <= 1, r_i = <p_i,nu>, r' = <p*,nu> = sum alpha_i r_i, w' = s-r' = sum alpha_i w_i, E w' = mu. <b,p*> = (-(d-2)zeta t+<e_{p*},p*>)/d, <e_{p*},p*> = E(s-r')r'. Since E(s-r')r'-sum alpha_i E w_i r_i = E Var_alpha(r_i) = E Var_alpha(w_i),
|b|^2 <= (d-2)/d-(2(d-2)/d^2)zeta t-k_0 mu^2+E{(2/d)w'<nu,b>+(2/d^2)Var_alpha(w_i)+a sum alpha_i w_i^2}.
For fixed x let W = max w_i = w_{i_0}. sum alpha_i w_i^2 = w'^2+Var, Var_alpha(w_i) <= (W-w')w' (all w_i >= 0). So {..} <= w'[(2/d)<nu,b>+a W+(2/d^2)(W-w')], W <= 1-<p_{i_0},nu>, W-w' = <p*-p_{i_0},nu>, hence {..} <= w'(a+|y|), y = (2/d)b-a p_{i_0}+(2/d^2)(p*-p_{i_0}). The v-component of y is (2/d)b.v+a t; its part orthogonal to v is (2/d)b_perp+(2/d^2)p*_perp-(a+2/d^2)(p_{i_0})_perp, of length <= (2/d)(mu/d)+(a+4/d^2)(1-t^2)^{1/2} (|d b_perp| = |e_perp| <= mu, see L7). QED
(The bound is used by iteration from |b| <= 1; every iterate is a valid upper bound.)

**L8.** For given (c,t,mu): zeta = (6c-t)/5, U = min{zeta+mu/5, (16/15)zeta, (7/5)(right side of L3)^{1/2}, (7/5)(bound L4')}; rho <= U. The lower bounds of L5 and L7 increase in b_v, and M_low(rho)-rho decreases in rho (slope of M_low <= 0.36: d b_v/d rho <= 0.717 and d M_low/d b_v <= 1/2), so it is enough to have M_low > U with rho = U in b_v. Variables c, t, y = theta/t in [0,1], h = m/(t(1-y^2)^{1/2}) in [0,1], mu in [0,0.4] (mu <= gamma zeta/(1-theta_0) <= 0.4).
*Program* (own, t2_l8_branch_and_bound.c): kappa in {0,1}; s_i in {.78,.81,.84,.87,.90,.925,.95,.97,.985}; tau_0 in {0,.05,.12,.25,.45,.65,.9,1.2,1.7}. On a box every parameter is replaced by its worst value (J_1: R_1^2 = 1-t(1+t)y+t y^2-h^2t^2(1-y^2), decreasing in t and h, convex in y; V_1 = t(1+t)y(1-y)). Integrals are bounded from below: (R sin^2 f-V cos^2 f)^{1/2} is concave for V >= 0 where it is defined, cos f is concave; so on each cell of a grid (96 cells, graded near pi/2) the maximum of several entries has integral >= the largest chord value; products with sin f or with chi (A_T: the part tau < tau_0 has the factor chi(tau_0/cos f), chi(R) = erf(R/2^{1/2})-(2/pi)^{1/2}R e^{-R^2/2}) are bounded by products of chords; the three-variable integrals are concave in the eigenvalue form s cos^2 psi+(1-s) sin^2 psi and are interpolated in cos 2psi. Rounding errors are below 1e-10; a safety 0.002 was subtracted from M_low.
*Result* (t2_l8_run.log): t in [0,0.99], all mu: 183204 boxes, none left; t in [0.99,1], mu >= 0.08: 29444 boxes, none left. So M > U >= rho, with margin >= 0.002, except possibly for t >= 0.99 and mu < 0.08.

**L9' (t >= 0.99, mu <= 0.08; by hand; my own version of L9).** Assume M <= rho. eps = 1-t <= 0.01, a = eps+mu <= 0.09, p_0 a contact point with p_0.v = -t, e = -p_0. M <= rho <= zeta+mu/5 <= 1+a/5. From M >= 1: 6c = 5 zeta+t >= 6-a, so |q| >= c >= 1-a/6.

*Step 1: eps <= mu/1.28.* f = angle(q,e). angle(e,v) = arccos(1-eps) >= (2eps)^{1/2}; angle(q,v) <= arccos(1-a/6) <= 1.0015(a/3)^{1/2}. So f >= (2eps)^{1/2}-1.0015(a/3)^{1/2} and f <= 0.1416+0.1735 <= 0.3151. Let q^ = q/|q| = cos f e+sin f w', u = sin(f/2)e-cos(f/2)w', m^ = cos(f/2)e+sin(f/2)w'. p_0.u <= 0 and sum lambda_j p_j.u = 0 give a contact point p_1 with h = p_1.u >= 0. As e = sin(f/2)u+cos(f/2)m^, q^ = -sin(f/2)u+cos(f/2)m^: |p_1+e|^2 = 2+2h sin(f/2)+2y_1, |p_1-q^|^2 = 2+2h sin(f/2)-2y_1, |y_1| <= cos(f/2); the sum of the two distances is smallest for h = 0, |y_1| = cos(f/2): >= 2cos(f/4)+2sin(f/4). M is at least a quarter of the perimeter of the triangle (-e,p_1,q) (M of a planar convex set is perimeter/4), so
1+a/5 >= M >= (1/2)(cos(f/4)+sin(f/4)+cos(f/2))-a/12, and (1/2)(..)-1 >= f/8-(5/64)f^2-f^3/768 >= 0.1002 f. So f <= (17/60)a/0.1002 <= 2.829a. If mu < 1.28 eps then a < 2.28 eps <= 0.0228, f <= 0.0645, the last factor improves to 0.1199, f <= 2.364a <= 5.39 eps <= 0.539 eps^{1/2}; but f >= eps^{1/2}(2^{1/2}-1.0015(0.76)^{1/2}) >= 0.5411 eps^{1/2}: contradiction. So eps <= 0.78125 mu, a <= 1.78125 mu.

*Step 2: sections.* y = 1-x.e in [0,2], K_y the section, b(y) its mean half-width, r(y) the radius of the 6-ball with the same surface area |K_y|' := |rbd K_y|_5; r(y) <= b(y) (Alexandrov-Fenchel), r(.) is concave, r := max r(y). -e and K_y lie in K: M >= 1-y/2+k b(y), k = (pi/8)^{1/2}E_6 = 1.47262. Hence r(y) <= alpha_0 y+alpha_1 a, alpha_0 = 1/(2k) = 0.33953, alpha_1 = 1/(5k) = 0.13581.
|K| = int |K_y|_6 dy <= int r(y)|K_y|'/6 dy <= r S/6, so mu <= 7r/6.
Top: y_min = 1-h_K(e) <= 1-q.e <= 1-(1-0.015)(1-f^2/2) <= 0.0473 (f <= 0.2547).

*Step 3: surface near the top.* For s_0 in (y_min,1): S(bd K cap {y < s_0})-|K_{s_0}| <= int_{y_min}^{s_0} |K_y|'(1.0125+2r(y)/(2-y))dy. Proof: take the axis from -e to a point of K with y = y_min; its slope sigma_0 satisfies sigma_0 <= (1-0.9527^2)^{1/2}/1.9527 <= 0.156, (1+sigma_0^2)^{1/2} <= 1.0125. If g is the normal speed of rbd K_y (in y) and g_0 the speed in the sheared coordinates with this axis fixed, then (1+g^2)^{1/2} <= 1.0125+|g_0|, int g_0 = int g = d|K_y|/dy, and g_0 >= -h_y/(2-y) with h_y >= 0 the support function of K_y from the axis (K contains the cone over K_y with apex -e), int h_y = 6|K_y|. So int |g_0| <= d|K_y|/dy+12|K_y|/(2-y), and |K_y| <= r(y)|K_y|'/6; the top face has area |K_{y_min}|.
Also S >= int |K_y|'dy >= |S^5| r^5 (2-y_min)/6 by concavity of r(.).
Hence with F(R) = S(K cap {x.e <= R-1}) (surface area of the cut body, 0 <= R <= 2), F(2) = S:
F(2-s_0)/S =: phi^6 >= 1-D, D = (6/1.9527) int_0^{s_0}(r(y)/r)^5(1.0125+2r(y)/(2-y))dy.

*Step 4: mean height.* F^{1/6} is concave on [0,2] (Brunn-Minkowski for the surface area in R^7) and S(bd K cap {x.e < R-1}) = F(R)-|K_{2-R}|. So E y = (1/S)int_0^2 F dR-mu/7, and with the chords of F^{1/6} on [0,2-s_0], [2-s_0,2]:
7E y >= 2phi^6+s_0(1+phi+..+phi^5)-mu =: 2+G-mu. G increases with phi; phi^6 >= 1-D gives G >= 6s_0(1-D)-2D.
On the other hand 7b = z+e_{p*}, |7b| = 5rho >= 5M >= 5, the part of 7b orthogonal to v has length <= mu, so 7b.e >= t(25-mu^2)^{1/2}-(2eps)^{1/2}mu and 7E y = 7-7b.e <= 2+5eps+0.1002mu^2+(2eps)^{1/2}mu. Together
G <= mu+5eps+0.1002mu^2+(2eps)^{1/2}mu <= 5.056 mu <= min(0.4045, 5.899 r).   (*)

*Step 5: contradiction.* (i) r <= 0.3: take alpha_0 s_0+alpha_1 a = 0.95 r. With a <= 1.78125 mu <= 2.0782 r: 1.9667 r <= s_0 <= 2.798 r, r(y) <= 0.95 r on the layer, D <= 1.1088 r(1.0125+1.9r/(2-2.798r)), G >= L(r) := 11.8r(1-D)-2D with this D. For r <= 0.0686: D <= 1.2027 r <= 0.0826 and L >= 8.41 r > 5.899 r. L is concave (D is convex, increasing), L(0.0686) >= 0.577, L(0.3) >= 0.768; so L > 0.4045 on [0.0686,0.3]. (ii) r >= 0.3: s_0 = 1/2: r(y) <= 0.182, D <= 0.0284, G >= 3(1-D)-2D >= 2.85. Both contradict (*). QED

**Conclusion.** For every convex body K in R^7: M > rho, that is |c(bd K)-o(K)| < (5/(14 gamma_7)) W(K); the constant is best possible by (a). **T2: PROVED AT LEVEL 2** (used from the level-2 file: the statements L1-L3, L5, L7 and the scheme of L8, L9; all proofs, the bound L4', the program and the version L9' are mine).
