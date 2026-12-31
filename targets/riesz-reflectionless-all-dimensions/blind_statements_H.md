Curated by Paata Ivanisvili

# Statements for a blind reader: text H (no nonzero reflectionless measure in R^d for 4/3 <= s <= 1.3712, every dimension d >= 3)

Please prove (H1), (H2), (H3), check (H4) with your own program (rigorous, or at least a careful numerical test of all regions, and say which), prove (H5). Do not open the folder `targets/riesz-reflectionless-middle-range/`, nor any folder with n047 and audit_version in its name. The data files are `EX/blind_inputs/n047_H_data/cert_a.txt` to `cert_d.txt`.

## Setting
d >= 3, 1 < s < 3/2, x = e_1 in R^d, K(v) = v|v|^(-s-1). Numbers s', e with
(1.1)  2 < s' < 4-s,  e > 0,  2s < s'+2e < 2+s.
p = (s+1)/2, q = (s'-1)/2, n_0 = p-q = 1-(s'-s)/2 in (0,1), phi(v) = |v|^(-2q)/(2q). For y, z in R^d: X = |y-x|^2, T = |z-x|^2, W = |y|^2, D = |y-z|, f_y = X^(-p), f_z = T^(-p).
H(y) = sum_i C_i(|y-a_i e_1|^2+tau_i)^(-q), a finite sum, C_i > 0, a_i real, tau_i > 0. h_1 = n_0 f+H, h_0(y) = |y|^(e-s-1)h_1(y/|y|^2), g = h_0-n_0 f.
For m = rho dy, rho in C_c(R^d minus {0,x}), let u = phi*m and
Q_x[m] = int {K(y-x).(-grad u)(y)+h_1(y)u(y)-h_0(y)u(x)}dm(y).
It is elementary (please check) that Q_x[m] = A[m]-u(x) int g dm with A[m] = int int A(y,z)dm(y)dm(z),
A(y,z) = K0(y,z)+(1/4q)(H(y)+H(z))D^(-2q),
(1.6)  K0(y,z) = (1/4)(f_y-f_z)(X-T)D^(-2q-2)+(p/4q)(f_y+f_z)D^(-2q)-(n_0/4q)(f_yT^(-q)+f_zX^(-q)).

A measure mu >= 0 on R^d is called *nice* if mu(B(x,r)) <= r^s for all x, r; it is *reflectionless* (for the s-Riesz transform) if int R_s(f mu)dmu = 0 (in the usual symmetric sense) for all Lipschitz f with compact support and int f dmu = 0.

**Allowed facts.** (i) *Theorem R'.* Let d >= 3, 1 < s < 2 and let (1.1) hold. If there is omega_0 > 0 with Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}), then the only nice reflectionless measure in R^d for this s is 0. (Hypotheses on H: a finite sum as above, bounded near 0, O(|y|^(-2q)) at infinity with 2q > max(s+1-s'-e, 2s+1-s'-2e).) (ii) For 1 < s < 4/3 the only nice reflectionless measure in R^d is 0.

## (H1) Positivity of K0 in every dimension
Let N >= 1 be arbitrary, x in R^N, 0 < q < p <= 2, p-q < 1, and let K0 be defined by (1.6) with n_0 = p-q for y, z in R^N. Claim: int int K0 dnu dnu >= 0 for every finite signed measure nu with compact support in R^N minus {x} and int int D^(-2q)d|nu|d|nu| < infinity.

## (H2) Positivity of the H-term
Let 0 < q <= 1, a in R^N, tau >= 0, h(y) = (|y-a|^2+tau)^(-q). Claim: int int (h(y)+h(z))D^(-2q)dnu dnu >= 0 for nu as in (H1) (for tau = 0 let a be outside the support of nu).

## (H3) A criterion for positivity with a test charge
From now on s' = 4-s, e = (3s-4)/2 (limit values, not allowed in (1.1)), so q = (3-s)/2, p+q = 2, n_0 = s-1, 4/3 <= s < 3/2. For pairs zeta = (z_1,h), zeta' = (z_1',h') with z_1, z_1' real, h, h' > 0 and y in R^d (y_perp = the component orthogonal to e_1) put
D^2(y,zeta) = (y_1-z_1)^2+|y_perp|^2+h^2, D^2(zeta,zeta') = (z_1-z_1')^2+h^2+h'^2, T(zeta) = (z_1-1)^2+h^2, H(zeta) = sum C_i((z_1-a_i)^2+h^2+tau_i)^(-q),
and define A(y,zeta), A(zeta,zeta') by the formulas above with these values. Let sigma be the signed measure on the set of pairs which consists of
 (S1) finitely many pairs zeta_k = (z_k,h_k) with real weights w_k;
 (S2) the pairs (0,h_0r^k), k = 0,1,2,..., 0 < r < 1, with the weights w_a(h_0r^k)^(3-3s/2), w_a > 0;
 (S3) the pairs (1,sqrt(tau)), 0 < tau < T_0, with the density w_T dtau, w_T > 0.
(A sigma)(y) = int A(y,zeta)dsigma(zeta), A[sigma] = int int A(zeta,zeta')dsigma dsigma; for the part (S3) with itself the K0-part of A[sigma] is understood as the iterated integral
int_0^(T_0)( int_0^(T_0)K0 dtau )dX = (3-2^(2-q))/(2q(1-q)) (independent of T_0), K0 with f_y = X^(-p), T = tau, D^2 = X+tau.
Let kap > 0 and S(y) := 2(A sigma)(y)-g(y)-kap phi(y-x) for y in R^d minus {0,x}.
Claim: suppose that S > 0 on R^d minus {0,x}, that lim inf |y-x|^(2q)S(y) > 0 at x, lim inf |y|^(s/2)S(y) > 0 at 0, lim inf |y|^(2q)S(y) > 0 at infinity, and that kap > A[sigma]. Then there are numbers s', e with (1.1) and omega_0 > 0 such that Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}).
(Note that S depends only on y_1, |y_perp| and s, not on d.)

## (H4) The data
Four files, each for all s in an interval [s_m-h_w,s_m+h_w]: cert_a [1.3332,1.3432], cert_b [1.3432,1.3532], cert_c [1.3532,1.3632], cert_d [1.3632,1.3712].
Format: line 1 comment; s_m h_w; T_0 kap w_T h_0 r w_a; number of terms of H; C a tau for each; number of pairs of (S1); for each pair: c, dx, b, w: z = c+dx (c = 0 or 1), b = h^2, w = weight for s = s_m. For general s the weight is w for c = 1, w|zeta|^(-3(s-s_m)/2) for c = 0, |zeta|^2 = z^2+b < 1, and w|zeta|^(-(s-s_m)) for c = 0, |zeta| > 1.
Claim: for every s in the interval (and s >= 4/3) the hypotheses of (H3) hold: S > 0, the three lower limits are positive, kap > A[sigma]. (Values of kap-A[sigma]: at least 0.002795, 0.003309, 0.001774, 0.001308; of |y-x|^(2q)S near x: at least 0.0035, 0.0013, 0.00029, 0.00034; of |y|^(2q)S near infinity: at least 0.006.)

## (H5) The theorem
Claim: for every d >= 3 and every s with 1 < s <= 1.3712 the only nice reflectionless measure for the s-Riesz transform in R^d is 0.
