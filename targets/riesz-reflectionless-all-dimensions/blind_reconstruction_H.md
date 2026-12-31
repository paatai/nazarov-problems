Curated by Paata Ivanisvili

# N047, text H: blind reconstruction of (H1)-(H5)

Source: only `blind_inputs/n047_H.md` (md5 c86d5f2768f1ad3967b04bb938a04f5b) and the data files `blind_inputs/n047_H_data/cert_a.txt` ... `cert_d.txt` (md5 40e77581..., 4e039ed5..., 3cb6f2f4..., cbc16014...). Level 1, no level 2 request.

## Table of verdicts

| claim | verdict | level | remarks |
|---|---|---|---|
| (H1) positivity of K0 in every dimension | PROVED as stated | 1 | Section 1 |
| (H2) positivity of the H-term | PROVED as stated | 1 | Section 2 |
| (H3) criterion with a test charge | PROVED as stated | 1 | Section 3 (the identity Q_x = A-u(x)int g is checked in Section 0) |
| (H4) the data | PROVED, computer-assisted: own program, ball arithmetic with rigorous error control, all regions | 1 | Section 4; kap-A[sigma] >= 0.003355, 0.003445, 0.001897, 0.001404 |
| (H5) the theorem | PROVED from (H3), (H4) and the allowed facts (i) Theorem R', (ii) | 1 | Section 5; the two allowed facts themselves were not checked |

## Main ideas

(H1), (H2). Expand the kernel in powers of <y,z>/(|y|^2+|z|^2). By Schur's theorem it suffices that each coefficient, a function of |y|^2, |z|^2, is positive definite. In t = log(|y|/|z|) it is a convolution kernel, for K0 the derivative of sinh(pt)(2cosh t)^(-q-n) (minus sinh((p-q)t) for n = 0); its Fourier transform is xi Im[Gamma Gamma] up to a positive factor, and the sign follows from the monotonicity of arg Gamma(c+i eta) in c. p <= 2 and p-q < 1 (resp. q <= 1) are exactly what the argument needs; outside of these ranges numerical tests show negative eigenvalues.

(H3). A pair (z_1,h) is the limit n -> oo of the uniform measure on a sphere of radius h in n new dimensions; so A is positive on measures plus pairs. A[m-u(x)sigma] >= 0 gives Q_x[m] >= u(x)int S dm+(kap-A[sigma])u(x)^2. Since the limit values are not allowed in (1.1), take s' = 4-s-delta, e = (3s-4)/2+delta, weights h_k^(3-3s/2-delta), density tau^(-delta/4): then all homogeneities at x and at 0 are preserved, S_delta > 0 by compactness, and the scale invariant energy of (S3) is reached with logarithmic cut-offs.

(H4). Closed form for the K0-part of (S3); second-order mean value form in (log r,theta,s) with ball arithmetic on 3.3 million boxes; explicit estimates in the three zones near x, near 0 (log-periodicity) and near infinity.

---

# 0. The identity Q_x[m] = A[m]-u(x) int g dm: checked

-grad phi(v) = v|v|^(-2q-2), so K(y-x).(-grad u)(y) = f_y int (y-x).(y-z)D^(-2q-2)dm(z), and (y-x).(y-z) = (X+D^2-T)/2. Integrate in dm(y) and symmetrize in (y,z): the first term of Q_x[m] is
 int int [(1/4)(f_y-f_z)(X-T)D^(-2q-2)+(1/4)(f_y+f_z)D^(-2q)]dm dm.
From h_1u = (n_0f+H)u and u = (1/2q)int D^(-2q)dm one gets int int [(n_0/4q)(f_y+f_z)+(1/4q)(H(y)+H(z))]D^(-2q)dm dm, and 1/4+n_0/(4q) = p/(4q). Finally -h_0(y)u(x) = -g(y)u(x)-n_0f_yu(x) with u(x) = (1/2q)int T^(-q)dm(z), which gives -u(x)int g dm-(n_0/4q)int int(f_yT^(-q)+f_zX^(-q))dm dm. The sum is A[m]-u(x)int g dm. (All integrals converge absolutely: 2q+1 = s' < 3 <= d, supp rho avoids x and 0.)

---

# 1. (H1): PROVED (level 1)

Translate so that x = 0; X = |y|^2, T = |z|^2, <y,z> = scalar product. K0 is considered on the compact set supp nu, which does not contain 0.

**1.1 Regularization.** For 0 < r < 1 put D_r^2 = (1-r)(X+T)+rD^2 = X+T-2r<y,z> and let K^(r) be the kernel K0 with D_r instead of D. On supp nu x supp nu: |X-T| <= CD and |f_y-f_z| <= CD, D_r^2 >= rD^2, so |K^(r)| <= C(1+D^(-2q)) uniformly for 1/2 <= r < 1; and K^(r) -> K0 for y != z. The diagonal is |nu|x|nu|-null because the energy is finite. By dominated convergence it is enough to show int int K^(r)dnu dnu >= 0 for every r < 1.

**1.2 Expansion.** |2r<y,z>/(X+T)| <= r < 1, so the binomial series converges uniformly; with (q+1)_n = (q)_n(q+n)/q
 K^(r)(y,z) = sum_{n>=0} (2r)^n (q)_n/(4q n!) <y,z>^n b_n(X,T),
 b_n(X,T) = (X+T)^(-q-n)[(q+n)(X^(-p)-T^(-p))(X-T)/(X+T)+p(X^(-p)+T^(-p))] - [n=0] n_0(X^(-p)T^(-q)+T^(-p)X^(-q)).
<y,z>^n is a positive definite kernel. By Schur's product theorem it suffices that every b_n is a positive definite kernel on (0,oo) (continuous positive definite kernels have nonnegative energy for every finite signed measure on a compact set).

**1.3 Convolution form.** Let X = e^(2a), T = e^(2b), t = a-b. Then X+T = 2e^(a+b)cosh t, X-T = 2e^(a+b)sinh t, X^(-p)+T^(-p) = 2e^(-p(a+b))cosh pt, X^(-p)-T^(-p) = -2e^(-p(a+b))sinh pt, X^(-p)T^(-q)+T^(-p)X^(-q) = 2e^(-(p+q)(a+b))cosh n_0t. Hence

  (1.1) b_n(X,T) = 2e^(-(p+q+n)(a+b))B_n'(a-b), B_n(t) = sinh(pt)(2cosh t)^(-q-n)-[n=0] sinh(n_0t).

The factor e^(-(p+q+n)a)e^(-(p+q+n)b) is harmless, so we need: G_n := B_n' is a positive definite function on R.
B_n is odd. For n >= 1, B_n and B_n' are O(e^(-(q+n-p)|t|)), q+n-p > 0. For n = 0 and t > 0
 B_0(t) = (1/2)e^(n_0t)[(1-e^(-2pt))(1+e^(-2t))^(-q)-1]+(1/2)e^(-n_0t) = O(e^((n_0-2)t)+e^(-(p+q)t)+e^(-n_0t)),
and the same for B_0'; this decays because 0 < n_0 < 1. So G_n is continuous and integrable for every n.

**1.4 Fourier transform.** For Re alpha, Re beta > 0 (substitute v = e^(2t) in the Beta integral)

  (1.2) int_R e^((alpha-beta)t)(2cosh t)^(-alpha-beta)dt = Gamma(alpha)Gamma(beta)/(2Gamma(alpha+beta)).

*Claim: for all n >= 0 and real xi != 0*

  (1.3) G_n^(xi) = int G_n(t)e^(-i xi t)dt = (xi/(2Gamma(q+n))) Im[Gamma(alpha)Gamma(beta)], alpha = (q+n+p+i xi)/2, beta = (q+n-p-i xi)/2.

B_n is odd, so G_n^(xi) = i xi B_n^(xi) = xi int B_n(t)sin(xi t)dt. For n >= 1 apply (1.2) with alpha-beta = p+i xi, alpha+beta = q+n and its complex conjugate: int sinh(pt)e^(i xi t)(2cosh t)^(-q-n)dt = i Im[Gamma(alpha)Gamma(beta)]/(2Gamma(q+n)). This is (1.3).
For n = 0 fix xi != 0, and for q' > max(0,p-2) let B~(t) = sinh(pt)(2cosh t)^(-q')-(1/2)e^((p-q')t), t > 0; B~ = O(e^((p-q'-2)t)+e^(-(p+q')t)), so int_0^oo B~(t)sin(xi t)dt is a real-analytic function of q'. For q' > p it equals (by the case just treated and int_0^oo e^(-ct)sin(xi t)dt = xi/(xi^2+c^2))
 Im[Gamma((q'+p+i xi)/2)Gamma((q'-p-i xi)/2)]/(4Gamma(q'))-(1/2)xi/(xi^2+(q'-p)^2),
which is real-analytic in q' too (no poles since xi != 0). So the formula holds for q' = q. As B_0(t) = B~(t)+(1/2)e^(-n_0t) for t > 0 and n_0 = p-q, the two terms with xi/(xi^2+n_0^2) cancel, and G_0^(xi) = 2xi int_0^oo B_0 sin(xi t)dt gives (1.3).

**1.5 The sign.** G_n^ is even; let xi > 0, eta = xi/2, and let theta(c), c in R, be the continuous branch of arg Gamma(c+i eta) that is given by theta'(c) = Im psi(c+i eta) = sum_{k>=0} eta/((c+k)^2+eta^2) > 0. From Gamma(z+1) = zGamma(z) and theta'(c) -> 0, c -> +oo:

  (1.4) theta(c+1)-theta(c) = arg(c+i eta) in (0,pi), c in R.

Let c_1 = (q+n+p)/2, c_0 = (q+n-p)/2. Then Gamma(alpha)Gamma(beta) = Gamma(c_1+i eta)conj(Gamma(c_0+i eta)), so the sign of (1.3) is the sign of sin(theta(c_1)-theta(c_0)). Since c_1-c_0 = p in (0,2] and theta increases,
 0 < theta(c_1)-theta(c_0) <= theta(c_0+2)-theta(c_0) = arg(c_0+i eta)+arg(c_0+1+i eta).
If n >= 1, then c_0 > 0 and the right side is < pi. If n = 0, then c_0 = -n_0/2 in (-1/2,0) and the right side is pi-arctan(eta/(n_0/2))+arctan(eta/(1-n_0/2)) < pi, because n_0/2 < 1-n_0/2. So G_n^(xi) > 0 for xi != 0, and G_n^(0) >= 0 by continuity. A continuous integrable function with nonnegative Fourier transform is positive definite. ∎

(Where the hypotheses are used: p <= 2 and p-q < 1 in 1.5, q < p in 1.3.)

---

# 2. (H2): PROVED (level 1)

Put y~ = (y-a,sqrt(tau)) in R^(N+1); then |y~-z~| = D, X := |y~|^2 = |y-a|^2+tau, T := |z~|^2 are bounded away from 0 on supp nu, and (h(y)+h(z))D^(-2q) = X^(-q)T^(-q)(X^q+T^q)D^(-2q). As in 1.1, 1.2 (now the kernel is <= CD^(-2q)) it suffices that for every n >= 0 the kernel (X^q+T^q)(X+T)^(-q-n) = 2e^(-n(a+b))E_n(a-b), E_n(t) = cosh(qt)(2cosh t)^(-q-n), X = e^(2a), T = e^(2b), is positive definite. Let eps > 0. By (1.2) with alpha-beta = q+i xi, alpha+beta = q+n+eps and its complex conjugate
 int cosh(qt)(2cosh t)^(-q-n-eps)e^(i xi t)dt = Re[Gamma(c_0+q+i eta)conj(Gamma(c_0+i eta))]/(2Gamma(q+n+eps)), c_0 = (n+eps)/2, eta = xi/2.
For eta > 0, since q <= 1: 0 < theta(c_0+q)-theta(c_0) <= theta(c_0+1)-theta(c_0) = arg(c_0+i eta) < pi/2, so the transform is positive (for xi < 0 by evenness, for xi = 0 by continuity). So cosh(qt)(2cosh t)^(-q-n-eps) is positive definite for every eps > 0, and so is its pointwise limit E_n (eps -> 0). ∎

---

# 3. (H3): PROVED (level 1)

Fix s in [4/3,3/2) and the data. Throughout 0 <= delta <= delta_0, delta_0 small (depending on s only, in particular delta_0 < (3-2s)/2), C, c > 0 are constants independent of delta and y.

**3.0 The perturbed parameters.** Put
 s'_delta = 4-s-delta, e_delta = (3s-4)/2+delta, q_delta = q-delta/2, n_delta = p-q_delta = s-1+delta/2;
delta = 0 gives the limit values. For 0 < delta < delta_0: 2 < s'_delta < 4-s, e_delta > 0, s'_delta+2e_delta = 2s+delta in (2s,2+s), i.e. (1.1); and 0 < q_delta < 1, q_delta < p <= 2, p-q_delta < 1, so (H1), (H2) may be used. H_delta, phi_delta, g_delta, A_delta are the objects with these values (same C_i, a_i, tau_i). The measure sigma_delta consists of (S1) unchanged, (S2) the pairs eta_k = (0,h_k), h_k = h_0r^k, with weights w_a h_k^(gamma), gamma = gamma_delta := 2q_delta-s/2 = 3-3s/2-delta, (S3) the pairs theta_tau = (1,sqrt(tau)), 0 < tau < T_0, with density w_T tau^(-delta/4)dtau. So sigma_0 = sigma. Let S_delta = 2A_delta sigma_delta-g_delta-kap phi_delta(y-x), S_0 = S. We use s < 3/2 in the form

  (3.0) p-1/2 = s/2 < q_delta, and gamma_delta-q_delta = q_delta-s/2 >= (3-2s)/4 > 0.

*Formula for g.* |y/|y|^2-ae_1|^2+tau = |y|^(-2)(1-2ay_1+(a^2+tau)|y|^2) and e_delta-s-1+2q_delta = -s/2, so
  (3.1) g_delta(y) = n_delta(|y|^(e_delta)-1)f_y+|y|^(-s/2)P_delta(y), P_delta(y) = sum C_i(1-2a_iy_1+(a_i^2+tau_i)|y|^2)^(-q_delta), 0 < P_delta(y) <= C(1+|y|)^(-2q_delta), P_delta(0) = sum C_i.

*Splitting of K0.* K0(y,z) = f_yU(X,T,D^2)+f_zU(T,X,D^2), U(X,T,D^2) = (1/4)(X-T)D^(-2q-2)+(p/4q)D^(-2q)-((p-q)/4q)T^(-q). (3.2)
Note U(0,T,T) = T^(-q)(-1/4+p/4q-(p-q)/4q) = 0.

*The part (S3).* For every y and every pair zeta: D^2(y,theta_tau) = X+tau and D^2(zeta,theta_tau) = T(zeta)+tau. If D^2 = X+T, then K0 = b_0(X,T)/(4q) with b_0 from 1.2 (case <y,z> = 0). With X = e^(2a), tau = e^(2b), p+q_delta = 2-delta/2 and (1.1), tau^(-delta/4)dtau = 2e^((p+q_delta)b)db, hence
  (3.3) int_0^(T_0)K0^delta(y,theta_tau)tau^(-delta/4)dtau = (1/q_delta)X^(-1+delta/4)int_{-oo}^{b_0}B_0'(a-b)db = -(1/q_delta)X^(-1+delta/4)B_0((1/2)log(X/T_0)), b_0 = (1/2)log T_0,
where B_0(t) = sinh(pt)(2cosh t)^(-q_delta)-sinh(n_delta t) (odd, exponentially decaying, see 1.3).

**3.1 Behaviour near x.** Let (delta,y) -> (0,x). *Pairs with T(zeta) in [k_0,k_1], k_0 > 0* (all pairs of (S1), (S2) for suitable k_0, k_1): |D^2-T| <= X+2(XT)^(1/2), so |U(X,T,D^2)| <= CX^(1/2), f_yU = O(X^(1/2-p)) = o(X^(-q_delta)) by (3.0), and f_zU(T,X,D^2) = -(n_delta/4q_delta)T^(-p)X^(-q_delta)+O(1); the H-term is O(1). So X^(q_delta)A_delta(y,zeta) -> -((s-1)/4q)T(zeta)^(-p) uniformly in these zeta. *Part (S3):* for t -> -oo, B_0(t) = -(1/2)e^(-n_delta|t|)(1+o(1)) uniformly in delta, and -1+delta/4+n_delta/2 = -q_delta, so X^(q_delta)(3.3) -> T_0^(q-1)/(2q); the H-term is <= C int_0^(T_0)tau^(-q_delta-delta/4)dtau <= C. *g_delta* = O(X^(1/2-p))+O(1) = o(X^(-q_delta)). Since sum_k h_k^gamma converges uniformly in delta,
  (3.4) X^(q_delta)S_delta(y) -> L_x := -((s-1)/2q)int_{(S1)+(S2)}T^(-p)dsigma+w_TT_0^(q-1)/q-kap/(2q), (delta,y) -> (0,x).
For delta = 0 this says |y-x|^(2q)S(y) -> L_x; so L_x > 0 by hypothesis.

**3.2 Behaviour at infinity.** Let delta -> 0, |y| -> oo. For T(zeta) in [k_0,k_1]: D^2 = X+O(X^(1/2)), f_yU(X,T,D^2) = O(X^(-p)), U(T,X,D^2) = X^(-q_delta)(-1/4+p/4q_delta-n_delta/4q_delta+O(X^(-1/2))) = O(X^(-q_delta-1/2)). Part (S3): B_0(t) = O(e^(-n_delta t)), t -> oo, so (3.3) = O(X^(-p)). Hence X^(q_delta)K0-terms -> 0, X^(q_delta)(1/4q_delta)(H_delta(y)+H_delta(zeta))D^(-2q_delta) -> H(zeta)/(4q), also after integration over (S3). |y|^(2q_delta)|g_delta(y)| <= C(|y|^(e_delta-s-1+2q_delta)+|y|^(-s/2)) = 2C|y|^(-s/2) -> 0. So
  (3.5) X^(q_delta)S_delta(y) -> L_oo := (1/2q)(int H dsigma-kap), and L_oo = lim|y|^(2q)S(y) > 0.

**3.3 Behaviour near 0.** Let (delta,y) -> (0,0). The contributions of (S1), (S3), the terms (|y|^(e_delta)-1)f_y, phi_delta(y-x) and the pairs eta_k with h_k >= 1/4 are bounded, so after multiplication by |y|^(s/2) they tend to 0. For zeta = (0,h), h < 1/4, D^2 = |y|^2+h^2: X-T = -2y_1+O(D^2), f_y-f_zeta = -p(X-T)(1+O(D)), f_y+f_zeta = 2+O(D), H_delta(y)+H_delta(zeta) = 2H_delta(0)+O(D). Hence
 A_delta(y,eta) = M_delta(y,h)+O(D^(1-2q_delta))+O(1), M_delta(y,h) = D^(-2q_delta)[(p+H_delta(0))/(2q_delta)-py_1^2/D^2].
The errors contribute at most C|y|^(s/2)sum_k h_k^gamma(1+(|y|+h_k)^(1-2q_delta)) <= C|y|^(s/2)(1+|y|^(1-s/2)) -> 0 (sums over geometric progressions; gamma > 0, gamma+1-2q_delta = 1-s/2 > 0). The main terms are |y|^(s/2)h_k^gamma M_delta(y,h_k) = Phi_delta(h_k/|y|,y_1/|y|),
 Phi_delta(v,w) = v^gamma(1+v^2)^(-q_delta)[(p+H_delta(0))/(2q_delta)-pw^2/(1+v^2)], |Phi_delta(v,w)| <= C min(v^(gamma_(delta_0)),v^(-s/2)),
and Phi_delta -> Phi_0 locally uniformly in v > 0, uniformly in |w| <= 1; since (h_k/|y|)_k is a geometric progression, sum_k|Phi_delta-Phi_0|(h_k/|y|,.) -> 0 uniformly in y. Finally |y|^(s/2)g_delta(y) -> sum C_i. Altogether
  (3.6) |y|^(s/2)(S_delta(y)-S(y)) -> 0, (delta,y) -> (0,0).

**3.4 S_delta > 0 for small delta.** On compact subsets of R^d minus {0,x}, S_delta -> S uniformly as delta -> 0 (explicit continuous functions; dominated convergence in (S2), where |A_delta(y,eta_k)| <= C, and in the H-term of (S3)). Suppose there are delta_j -> 0 and y_j with S_(delta_j)(y_j) <= 0. Pass to a subsequence with y_j -> y_oo in R^d minus {0,x}, or -> x, or -> 0, or |y_j| -> oo. In the first case S(y_oo) <= 0; in the other cases (3.4), (3.6) with lim inf|y|^(s/2)S > 0, and (3.5) are violated. So there is delta_1 > 0 with S_delta > 0 on R^d minus {0,x} for 0 < delta < delta_1.

**3.5 The energies.** A_delta[sigma_delta] is defined as in the statement: the K0-part of (S3) with itself is the iterated integral, by (3.3) (substitute t = (1/2)log(X/T_0))
  (3.7) I_delta = int_0^(T_0)X^(-delta/4)(int_0^(T_0)K0^delta tau^(-delta/4)dtau)dX = -(2/q_delta)int_{-oo}^0 B_0(t)dt = (2/q_delta)int_0^oo B_0(t)dt.
For delta = 0, with v = e^(2t), 2B_0 = v(1+v)^(-q)-v^(q-1)(1+v)^(-q)-v^(1-q)+v^(q-1), dt = dv/2v: I_0 = (1/2q)int_1^oo[(1+v)^(-q)-v^(-q)-v^(q-2)(1+v)^(-q)+v^(q-2)]dv = (1/2q(1-q))[(1-2^(1-q))-(2^(1-q)-1)+1] = (3-2^(2-q))/(2q(1-q)), as claimed. All other parts converge absolutely, uniformly in delta: (S1)-(S1) is a finite sum (h_k > 0); (S1)-(S2): sum h_k^gamma < oo; (S2)-(S2): |X-T| = |h_k^2-h_l^2| <= D^2, so |A_delta(eta_k,eta_l)| <= C(h_k^2+h_l^2)^(-q_delta) <= C(h_kh_l)^(-q_delta), and sum_{k,l}(h_kh_l)^(gamma-q_delta) < oo by (3.0); (S1)+(S2) with (S3): |K0^delta(zeta,theta_tau)| <= C(tau^(1-p)+tau^(-q_delta)) because U(tau,T,T+tau) = O(tau), and p-1+delta/4 < 1, q_delta+delta/4 < 1; H-part of (S3)-(S3): (tau+tau')^(-q_delta) is integrable. So A_delta[sigma_delta] -> A[sigma], delta -> 0.

**3.6 Positivity.** *Claim: for 0 < delta < delta_1, m = rho dy, rho in C_c(R^d minus {0,x}), lambda real:*
  (3.8) A_delta[m]-2lambda int(A_delta sigma_delta)dm+lambda^2A_delta[sigma_delta] >= 0.
(a) Let first sigma' be a finite signed measure on a compact set Pi_c = {(z_1,h): |z_1| <= 1/c, c <= h <= 1/c} of pairs. For n >= 4 let mu_zeta be the uniform probability measure on {(z_1,0,h omega) : omega in S^(n-1)} in R x R^(d-1) x R^n = R^(d+n). The signed measure nu_n = m-lambda int mu_zeta dsigma'(zeta) on R^(d+n) has compact support not containing x (|z-x|^2 = T(zeta) >= c^2). For y in R^d and z in supp mu_zeta: |y-z|^2 = D^2(y,zeta), |z-x|^2 = T(zeta), H(z) = H(zeta). For z = (z_1,0,h omega), z' = (z_1',0,h'omega'): |z-z'|^2 = D^2(zeta,zeta')-2hh'v >= 2c^2(1-v), v = omega.omega', whose law has the density c_n(1-v^2)^((n-3)/2) on [-1,1]; E v^2 = 1/n and E(1-v)^(-1) = (n-2)/(n-3) <= 2. So nu_n has finite energy, and (H1), (H2) (with tau_i > 0) in R^(d+n) give A_delta[m]-2lambda int(A_delta sigma')dm+lambda^2 int int E A_delta(z,z')dsigma'dsigma' >= 0. As n -> oo, v -> 0 in probability, |A_delta(z,z')| <= C(1+(1-v)^(-q_delta)) is uniformly integrable (q_delta < 1), so E A_delta(z,z') -> A_delta(zeta,zeta') boundedly. This is (3.8) for sigma'.
(b) For eps -> 0 let sigma^eps be: (S1), (S2) with k <= 1/eps, (S3) with the density w_T chi_eps(tau)tau^(-delta/4), chi_eps(tau) = min{1,(log(tau/eps^2)/log(1/eps))^+}. It lives on a set Pi_c. By dominated convergence A_delta sigma^eps -> A_delta sigma_delta uniformly on supp m, and all parts of the energy converge except possibly the K0-part of (S3) with itself. With chi(b) = chi_eps(e^(2b)) this part is w_T^2 times
 (2/q_delta)int int_{a,b<b_0}B_0'(a-b)chi(a)chi(b)da db = (2/q_delta)[-int_{-oo}^{b_0}chi(a)B_0(a-b_0)da+int chi'(b)(int_{-oo}^{b_0}chi(a)B_0(a-b)da)db].
The first term tends to int_0^oo B_0 dt. In the second one int_R B_0(a-b)da = 0, |chi(a)-chi(b)| <= 2|a-b|/log(1/eps), and b <= (1/2)log eps on supp chi'; so the inner integral is at most (2/log(1/eps))int|t||B_0|dt+C e^(-c(b_0-b)) -> 0 uniformly, while int|chi'|db = 1. So the K0-part tends to w_T^2I_delta, and (3.8) for sigma^eps gives (3.8) for sigma_delta.

**3.7 End of the proof.** Choose delta in (0,delta_1) with A_delta[sigma_delta] <= (kap+A[sigma])/2 and omega_0 = (kap-A[sigma])/2 > 0. Let rho >= 0, lambda = u(x) = int phi_delta(y-x)dm(y) >= 0. By Section 0 and (3.8)
 Q_x[m] = A_delta[m]-u(x)int g_delta dm >= u(x)int(2A_delta sigma_delta-g_delta)dm-u(x)^2A_delta[sigma_delta] = u(x)int S_delta dm+(kap-A_delta[sigma_delta])u(x)^2 >= omega_0u(x)^2. ∎

---

# 4. (H4): PROVED, computer-assisted with rigorous error control (own program, level 1)

**4.0 What was done.** Own C++ program (folder `n047_H_blind_code/`; compile with -O3 -march=native -ffp-contract=off). Ball arithmetic in double precision: every rounding error is added to the radius; exp, log, expm1, log1p, sin, cos are own Taylor/atanh routines with a proved error bound (no library functions in the verified part). All input decimals are balls. The s-interval of each file (cert_a: [1.3333333,1.3432], which contains 4/3) is divided into 4 parts. For a box (centre c, half-widths h) in the variables (u,theta,s), u = log of the radius, a function F is bounded below by
 F(c)-sum_i h_i|dF/di(c)|-(1/2)sum_i h_i^2 max(0,-inf_box F_ii)-sum_(i<j) h_ih_j sup_box|F_ij|,
where value and gradient at c and the Hessian over the box are enclosed by jets. Boxes that fail are halved.
Tests of the program: 1200 random points against a quadruple precision evaluation of the definition (all inside the enclosures), 7200 random points in random boxes (no violation), a separate double precision program (agreement 4e-7), (3.3) and (3.7) against quadrature. The usual reservation applies: correctness of compiler and hardware.

**4.1 The function.** The K0-part of (S3) is the closed form (3.3): int_0^(T_0)K0dtau = X^(-q)(T_0^(q-1)/2q)F_3(X/T_0), F_3(v) = 1-(v/(1+v))^q-v^(2q-2)(1-(1+v)^(-q)). In the H-part of (S3), H(1,sqrt(tau)) >= H(1,sqrt(T_0)) is replaced by this lower bound; this gives S^- <= S. To avoid cancellation, U(X,T,D^2) = T^(-q)[E(p/4q-R)+R om+X/(4T)] with om = D^2/T-1, E = expm1(-q log1p(om)), R = (T-X)/(4D^2) is used for T >= 4X, the same with X, T exchanged for T <= X/4, and f_y-f_zeta = T^(-p)expm1(-p log1p((X-T)/T)) otherwise. Of (S2) the pairs k <= 98 are used. Three regions, F = N S^-:
 (R0) y = x+e^u(cos,sin), -46.0625 <= u <= -0.6875, N = |y-x|^(2q); (R1) y = e^u(cos,sin), -27.6875 <= u <= -0.6875, N = |y|^(s/2); (R2) y = e^u(cos,sin), -0.75 <= u <= 23.0625, N = |y|^(2q), boxes inside |y-x| < 1/2 omitted.
*Omitted pairs k >= 99:* h_99 < 1.1e-25, gamma = 3-3s/2 in [0.943,1], so sum_{k>=99}2w_ah_k^gamma <= 4e-25. For h <= h_99: if |y-x| >= 1/2, |A(y,(0,h))| <= 62|y|^(-2q)+1.1 (use X >= 1/4, |X-T| <= 3max(D,D^2), |f_y-f_zeta| <= 26|X-T|), and in (R2) |y|^(2q)|A| <= 64; in (R0) |X^qA| <= X^(1-s)(3.3+1.3+0.2) <= 4e15. So the omitted part of F is at most 2e-9 in all three regions.

**4.2 Result of the box computation.** F >= 1e-7 on every box (margin asked: 1e-7 > 2e-9), in all three regions, for all four files and all s-parts: 12 runs, 3 306 014 boxes, no failure (log_verify.txt). So S > 0 there. Smallest values of F at box centres:

| file | (R0) | (R1) | (R2) |
|---|---|---|---|
| cert_a | 0.00359 | 0.00158 | 0.00080 |
| cert_b | 0.00254 | 0.00109 | 0.00055 |
| cert_c | 0.00188 | 0.00081 | 0.00041 |
| cert_d | 0.00093 | 0.00035 | 0.00018 |

**4.3 Limits and energy** (log_limits.txt; second-order mean value form in s; lower bounds valid for all s of the file):

| file | kap-A[sigma] >= | L_x >= | L_oo >= |
|---|---|---|---|
| cert_a | 0.003355 | 0.004153 | 0.006725 |
| cert_b | 0.003445 | 0.002622 | 0.006518 |
| cert_c | 0.001897 | 0.001962 | 0.007470 |
| cert_d | 0.001404 | 0.001497 | 0.006281 |

L_x, L_oo are (3.4), (3.5) (in L_oo the positive (S3) part is dropped). In A[sigma] the double sum over the 968 pairs is evaluated directly, (S3) with the pairs by (3.3), (S3) with itself by (3.7), the H-parts of (S3) are bounded by their absolute values (< 5.1e-7 in total), and the pairs k >= 99 contribute at most 2e-8: for l <= k, |A(eta_k,eta_l)| <= 0.95h_l^(-2q)+0.6, so they give at most w_a^2(1.9/(1-r^(s/2)))sum_{k>=99}h_k^(3-2s)+1e-20 < 1.2e-8. All three positivity conditions kap > A[sigma], L_x > 0, L_oo > 0 hold; the values are consistent with the ones in the statement.

**4.4 The three remaining zones.** Constants (upper bounds for all files and all s, log_limits.txt): sum|w|T^(-q-1/2) <= 18.9, sum|w|T^(1/2-p) <= 5.7, sum|w|T^(-q) <= 3, sum|w|H(zeta)T^(1/2) <= 4.3 (sums over the pairs of (S1), (S2)), T >= 6.7e-6, T <= 1.51e5, H <= sum C_itau_i^(-q) <= 0.27. V(k,om) := T^q U(X,T,D^2) with k = X/T, om = D^2/T-1; from 4.1, |V| <= k/2+0.76|om|(1+0.01) and |om| <= k+2k^(1/2), so |V| <= 1.6k^(1/2) for k <= 1e-10.

*(Z1) 0 < |y-x| <= r_1 = e^(-46.0625) < 1e-20.* Here X/T < 1.5e-35 for all pairs. In X^qA(y,zeta) the f_y-part is at most X^((3-2s)/2)·1.6T^(-q-1/2), the f_zeta-part is -((s-1)/4q)T^(-p) up to T^(-p)(2X/T)^q, the H-part is at most 0.2(2X/T)^q. For (S3), F_3(v) >= 1-v^q-qv^(2q-1), v = X/T_0 < 2e-35, and the H-part is positive. Finally X^q|g| <= 1.1(s-1)e r_1^(3-2s)+1e-30 < 2e-7. Hence
 X^qS(y) >= L_x-E_x, E_x = 3.21 r_1^(3-2s)sum|w|T^(-q-1/2)+1e-6,
and L_x-E_x >= 0.00412, 0.00254, 0.00177, 0.00116 for cert_a, ..., cert_d. So S > 0, and lim|y-x|^(2q)S = L_x > 0.

*(Z2) |y| >= e^(23.0625) > 1.03e10.* X > 1e20, T/X < 1.6e-15, D^2 >= X/2. In X^qA(y,zeta): the f_zeta-part is at most 1.6T^(1/2-p)X^(-1/2), the f_y-part at most 0.13X^(1-s)T^(-q), the H-part is H(zeta)/(4q) up to 0.31(2.6H(zeta)(T/X)^(1/2)+X^(-q)). The K0-part of (S3) is at most 4e-9, its H-part is positive, X^q|g| <= (s-1)X^(1-s)(|y|^e+1)+0.28|y|^(-s/2) < 3e-7. So X^qS(y) >= L_oo-1e-6 > 0.006, and lim|y|^(2q)S >= L_oo > 0 (L_oo without the positive (S3) part).

*(Z3) 0 < |y| <= r_0 = e^(-27.6875) < 9.5e-13.* Let F(y) = |y|^(s/2)S(y), M_oo(y) = 2w_a sum_{k in Z}Phi_0(h_0r^k/|y|,y_1/|y|)-sum C_i with Phi_0 from 3.3; M_oo is invariant under y -> ry. *Claim: |F(y)-M_oo(y)| <= 1.4e-6 for 0 < |y| <= 1.66e-12.* (i) The terms k < 0 of M_oo: |Phi_0(v,.)| <= 1.2v^(-s/2), so they give at most 2.4w_a(|y|/h_0)^(s/2)r^(s/2)/(1-r^(s/2)) <= 2.2e-7. (ii) For k >= 0, D^2 = |y|^2+h_k^2 <= 8.4e-7; the expansions of 3.3 with explicit constants (|X-T| <= 2.001D, |f'(xi)+p| <= 4.5pD between X and T, |(X-T)^2-4y_1^2| <= 4.001D^3, |H(y)+H(eta)-2H(0)| <= 0.7D) give |A(y,eta_k)-M_0(y,h_k)| <= 7.8D^(1-2q)+0.25 <= 7.8h_k^(1-2q)+0.25; multiplied by 2w_a|y|^(s/2)h_k^gamma and summed (sum_k h_k^(1-s/2) <= 0.75, sum_k h_k^gamma <= 0.004): <= 1e-8. (iii) The other terms of 2A sigma, kap phi(y-x), n_0(|y|^e-1)f_y are bounded for |y| <= 1.66e-12 by C_rest <= 72 (natural enclosure, sum of absolute values, log_limits.txt); times |y|^(s/2) <= 1.42e-8 this is <= 1.03e-6; and |P(y)-P(0)| <= 1e-11.
For |y| in [r_0,e^(-27.125)] the box computation was repeated with the margin 5e-4 (log_period_near_0.txt, no failure for any file): F >= 4.99e-4 there. Since e^(-27.125) > r_0/r (r = 0.6) this annulus contains a point y* = r^(-j)y for every 0 < |y| <= r_0, |y*| <= 1.66e-12. So F(y) >= M_oo(y)-1.4e-6 = M_oo(y*)-1.4e-6 >= F(y*)-2.8e-6 > 4.9e-4. Hence S > 0 and lim inf|y|^(s/2)S >= 4.9e-4 > 0 at 0.

The regions (R0), (R1), (R2), (Z1), (Z2), (Z3) cover R^d minus {0,x} (e^(-0.6875) > 1/2 > e^(-0.75)). So for every s in [4/3,1.3712] the hypotheses of (H3) hold for the corresponding file. ∎

---

# 5. (H5): PROVED (from the allowed facts (i), (ii), (H3), (H4))

Let d >= 3 and 1 < s <= 1.3712. If s < 4/3, this is fact (ii). Let 4/3 <= s <= 1.3712. Then s lies in the interval of one of the four files ([4/3,1.3432], [1.3432,1.3532], [1.3532,1.3632], [1.3632,1.3712]) and s < 3/2. By (H4) the hypotheses of (H3) hold, so by Section 3 there are delta > 0, s' = 4-s-delta, e = (3s-4)/2+delta with (1.1) and omega_0 > 0 such that Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}); here Q_x is formed with H_delta(y) = sum C_i(|y-a_ie_1|^2+tau_i)^(-q_delta), 2q_delta = s'-1 = 3-s-delta. The hypotheses on H in Theorem R' hold: H_delta is a finite sum with C_i, tau_i > 0, so it is bounded near 0 and O(|y|^(-2q_delta)) at infinity, and
 2q_delta-(s+1-s'-e) = 2s'+e-s-2 = 4-3s/2-delta > 0, 2q_delta-(2s+1-s'-2e) = 2(s'+e-s-1) = 2-s > 0
for small delta. Theorem R' (d >= 3, 1 < s < 2) gives: the only nice reflectionless measure for this s in R^d is 0. ∎
