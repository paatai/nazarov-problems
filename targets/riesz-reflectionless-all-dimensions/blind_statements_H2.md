Curated by Paata Ivanisvili

# Statements for a blind reader: text H2 (no nonzero reflectionless measure in R^d for 1.3712 <= s <= 1.4012, every dimension d >= 3)

Please prove (K1), (K2), (K3), check (K4) with your own program (rigorous, or at least a careful numerical test of all regions, and say which), prove (K5). Do not open the folder `targets/riesz-reflectionless-middle-range/`, nor any folder with n047 and audit_version in its name. The data files are the eight files in the folder EX/blind_inputs/n047_H2_data (B2_0.txt, B2_a.txt, B2_b.txt, B2_i.txt, B3_0.txt, B3_a.txt, B3_b.txt, B3_i.txt).

## Setting
d >= 3, 4/3 <= s < 3/2, x = e_1 in R^d, K(v) = v|v|^(-s-1). Numbers s', e with
(1.1)  2 < s' < 4-s,  e > 0,  2s < s'+2e < 2+s.
p = (s+1)/2, q = (s'-1)/2, n_0 = p-q = 1-(s'-s)/2 in (0,1), phi(v) = |v|^(-2q)/(2q). For y, z in R^d: X = |y-x|^2, T = |z-x|^2, D = |y-z|, f_y = X^(-p), f_z = T^(-p).
Further Q = 2-s, dl = 2Q-2q = 5-2s-s' < 0, al = 6-s-s', and
k(y) = sum_i C_i(|y-a_i e_1|^2+tau_i)^(-Q), a finite sum, C_i > 0, a_i real, tau_i > 0;   k#(y) = |y|^(e-al)k(y/|y|^2).
For m = rho dy, rho in C_c(R^d minus {0,x}), let u = phi*m, c = u(x), c' = int |z|^dl|z-x|^(-2Q)dm(z), and
(1.2)  Q_x[m] = int {K(y-x).(-grad u)(y)+n_0f_y u(y)-n_0|y|^e f_y u(x)}dm(y)+int int k(y)|y|^dl|z|^dl|y-z|^(-2Q)dm(y)dm(z)-c' int k# dm.
It is elementary (please check) that Q_x[m] = A[m]-c int G_0 dm-c' int k# dm with G_0(y) = n_0(|y|^e-1)f_y, A[m] = int int A(y,z)dm(y)dm(z),
(1.3)  A(y,z) = K0(y,z)+(1/2)(k(y)+k(z))|y|^dl|z|^dl D^(-2Q),
(1.4)  K0(y,z) = (1/4)(f_y-f_z)(X-T)D^(-2q-2)+(p/4q)(f_y+f_z)D^(-2q)-(n_0/4q)(f_yT^(-q)+f_zX^(-q)).

A measure mu >= 0 on R^d is called *nice* if mu(B(x,r)) <= r^s for all x, r; it is *reflectionless* (for the s-Riesz transform) if int R_s(f mu)dmu = 0 (in the usual symmetric sense) for all Lipschitz f with compact support and int f dmu = 0.

**Allowed facts.**
(i) *Theorem R (special case).* Let d >= 3, 1 < s < 2, let (1.1) hold, sg = (s+s')/2, A_0 = s+s'+2e, b = 2e. For three different points x_1, x_2, x_3 of R^d minus {0}, numbered so that |x_1| <= |x_2| <= |x_3| = R, with mutual distances r_1 <= r_2 <= r_3, and for numbers eta > 0, s <= e_0 < sg, theta > s, 0 <= tau < A_0-2s put
 MM = R^(-b)(r_1r_2)^(-sg)(r_1/r_2)^eta  if |x_2| >= R/8 and |x_1| >= R/16;
 MM = R^(-A_0)(R/|x_1|)^tau (R/|x_2-x_3|)^(e_0)  if |x_2| >= R/8 and |x_1| < R/16;
 MM = R^(-theta)|x_2|^(theta-A_0)(|x_2|/|x_1-x_2|)^(e_0)  if |x_2| < R/8 and |x_1| >= |x_2|/8;
 MM = R^(-theta)|x_2|^(theta-A_0)(|x_2|/|x_1|)^tau  if |x_2| < R/8 and |x_1| < |x_2|/8.
A continuous real function Phi(x,y;z) of three different points of R^d minus {0} is called *admissible* if Phi(y,x;z) = -Phi(x,y;z) and |Phi| <= C MM for some C and some eta, e_0, theta, tau as above. Let Phi be a finite sum of admissible functions and
 b(x;y,z) = (1/2)|y|^(-e)|z|^(-e)(y-z)|y-z|^(-s'-1).[K(y-x)-K(z-x)]+(1/2)[Phi(x,y;z)+Phi(x,z;y)].
If there is a continuous function h(x,y) > 0 (x different from y, both different from 0) with int int b(x;y,z)rho(y)rho(z)dydz >= (int h(x,y)rho(y)dy)^2 for all x different from 0 and all 0 <= rho in C_c(R^d minus {0,x}), then the only nice reflectionless measure in R^d for this s is 0.
(ii) The function Phi_0(x,y;z) = n_0|x-y|^(-s-1)|z|^(-e){|y|^(-e)phi(y-z)-|x|^(-e)phi(x-z)} is admissible for all s', e with (1.1).
(iii) The statements (H1), (H2) of text H: *(H1)* N >= 1, x in R^N, 0 < q < p <= 2, n_0 = p-q < 1, K0 from (1.4) for y, z in R^N: int int K0 dnu dnu >= 0 for every finite signed measure nu with compact support in R^N minus {x} and int int D^(-2q)d|nu|d|nu| < infinity. *(H2)* 0 < q <= 1, a in R^N, tau >= 0, h(y) = (|y-a|^2+tau)^(-q): int int (h(y)+h(z))D^(-2q)dnu dnu >= 0 for every finite signed measure nu with compact support in R^N (not containing a, if tau = 0) and int int D^(-2q)d|nu|d|nu| < infinity.
(iv) For 1 < s <= 1.3712 the only nice reflectionless measure in R^d is 0 (text H and the earlier range).

## (K1) Positivity in every dimension
Let N >= 1, x = e_1 in R^N, s, s', e as in (1.1) with q <= 1. Claim: int int A(y,z)dnu(y)dnu(z) >= 0, with A from (1.3), (1.4) for y, z in R^N, for every finite signed measure nu with compact support in R^N minus {0,x} and int int (D^(-2q)+D^(-2Q))d|nu|d|nu| < infinity.

## (K2) The reduction
Let 4/3 <= s < 3/2 and k be given. Claim: there is eps > 0 such that for all s', e with (1.1), |s'-(4-s)| < eps, |e-(3s-4)/2| < eps the following holds: if there is omega_0 > 0 with Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}), then the only nice reflectionless measure for this s in R^d is 0.

## (K3) A criterion with two constants
From now on s' = 4-s, e = (3s-4)/2 (limit values, not allowed in (1.1)), so q = (3-s)/2, p+q = 2, n_0 = s-1, Q = 2-s, dl = 1-s, al = 2. Put psi(y) = |y|^dl|y-x|^(-2Q).
For pairs zeta = (z_1,h), zeta' = (z_1',h') with z_1, z_1' real, h, h' > 0 and y in R^d (y_perp = the component orthogonal to e_1) put
D^2(y,zeta) = (y_1-z_1)^2+|y_perp|^2+h^2, D^2(zeta,zeta') = (z_1-z_1')^2+h^2+h'^2, T(zeta) = (z_1-1)^2+h^2, |zeta|^2 = z_1^2+h^2, k(zeta) = sum C_i((z_1-a_i)^2+h^2+tau_i)^(-Q),
and define A(y,zeta), A(zeta,zeta') by (1.3), (1.4) with these values. Fix T_0 > 0, h_0 > 0, 0 < r < 1. A *test charge* sigma is a signed measure on the set of pairs which consists of
 (S1) finitely many pairs zeta_n = (z_n,h_n) with real weights w_n;
 (S2) the pairs (0,h_0r^n), n = 0,1,2,..., with the weights w_a(h_0r^n)^(2-s/2), w_a >= 0;
 (S3) the pairs (1,sqrt(tau)), 0 < tau < T_0, with the density w_T dtau, w_T real.
(A sigma)(y) = int A(y,zeta)dsigma(zeta), A[sigma,sigma'] = int int A(zeta,zeta')dsigma dsigma', A[sigma] = A[sigma,sigma]; for the parts (S3) of sigma and sigma' the K0-part of A[sigma,sigma'] is understood as w_Tw_T' times the iterated integral
int_0^(T_0)( int_0^(T_0)K0 dtau )dX = (3-2^(2-q))/(2q(1-q)), K0 with f_y = X^(-p), T = tau, D^2 = X+tau.
Let 0 < lam_a < lam_b and g^0 = (1,0), g^1 = (1,lam_a), g^2 = (1,lam_b), g^3 = (0,1). Let sigma_0, ..., sigma_3 be test charges, w_a = 0 for sigma_0 and w_a > 0 for sigma_1, sigma_2, sigma_3, let kp^j = (kp_1^j,kp_2^j) in R^2 (j = 0,...,3) and
(3.1)  S_j := 2A sigma_j-g_1^jG_0-g_2^jk#-kp_1^jphi(y-x)-kp_2^jpsi  on R^d minus {0,x}   (g^j = (g_1^j,g_2^j)),
(3.2)  M_11 = kp^i.g^i-A[sigma_i],  M_22 = kp^j.g^j-A[sigma_j],  M_12 = (1/2)(kp^i.g^j+kp^j.g^i)-A[sigma_i,sigma_j]  for (i,j) = (0,1), (1,2), (2,3).
Claim: suppose that for j = 0,...,3: S_j > 0 on R^d minus {0,x}; lim inf |y-x|^(2q)S_j(y) > 0 at x; lim inf |y|^(2q)S_j(y) > 0 at infinity; lim inf |y|^(s/2)S_j(y) > 0 at 0 for j = 1, 2, 3, lim inf |y|^(s-1)S_0(y) > 0 at 0; and that for (i,j) = (0,1), (1,2), (2,3): M_11 > 0, M_22 > 0, M_12 > -(M_11M_22)^(1/2). Then for every eps > 0 there are s', e with (1.1), |s'-(4-s)| < eps, |e-(3s-4)/2| < eps, and omega_0 > 0 such that Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}).
(Note that S_j depends only on y_1, |y_perp| and s, not on d.)

## (K4) The data
Two groups of four files, each for all s in an interval [s_m-h_w,s_m+h_w]: B2_0, B2_a, B2_b, B2_i: [1.3712,1.3912]; B3_0, B3_a, B3_b, B3_i: [1.3912,1.4012]. In each group the files give (sigma_0,kp^0), (sigma_1,kp^1), (sigma_2,kp^2), (sigma_3,kp^3) in this order; lam_a = 0.9, lam_b = 2; k(y) = 0.075(|y-e_1|^2+4)^(-(2-s)).
Format: line 1 comment; s_m h_w; the two components of g^j, kp_1 kp_2; T_0 w_T h_0 r w_a; number of terms of k; C a tau for each; number of pairs of (S1); for each pair: c, dx, b, w: z = c+dx (c = 0 or 1), b = h^2, w = weight for s = s_m. For general s the weight is w for c = 1, w|zeta|^(-(s-s_m)/2) for c = 0, |zeta|^2 = z^2+b < 1, and w|zeta|^(-(s-s_m)) for c = 0, |zeta| > 1.
Claim: for every s in the interval the hypotheses of (K3) hold. Lower bounds which are claimed for all s of the interval:
| file | |y-x|^(2q)S near x | |y|^(s/2)S (for the files _0: |y|^(s-1)S) near 0 | |y|^(2q)S near infinity |
|---|---|---|---|
| B2_0 | 0.57 | 2.99 | 1.61 |
| B2_a | 0.0012 | 0.0004 | 0.0144 |
| B2_b | 0.0108 | 0.0262 | 0.0212 |
| B2_i | 5.50 | 0.70 | 0.80 |
| B3_0 | 0.59 | 3.18 | 1.66 |
| B3_a | 0.0380 | 0.0019 | 0.0156 |
| B3_b | 0.0036 | 0.0384 | 0.0232 |
| B3_i | 5.09 | 0.72 | 0.80 |
Smallest diagonal entry of the matrices (3.2) for (0,1), (1,2), (2,3): group B2: 0.00070, 0.00070, 0.00116; group B3: 0.00072, 0.00072, 0.00089.

## (K5) The theorem
Claim: for every d >= 3 and every s with 1 < s <= 1.4012 the only nice reflectionless measure for the s-Riesz transform in R^d is 0.
