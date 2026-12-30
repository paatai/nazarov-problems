Curated by Paata Ivanisvili

# N129, line P, third text: zeros in discs, lists of small spread, and (T4) without loss for all lists when |E|/|I| is small

## 1. Statements

Notation of `constructor_Z.md` (= [Z]; its Lemmas 1-6 and Proposition 5 are used): sums of order m, exact list, spread S, H_Lambda, Efin (finite unions of disjoint closed intervals of positive length in [0,1]), canonical measure w_E, D_E(p;b) = log|p(b)| - int log|p|dw_E, D(c,R) = {|z-c| < R}.

**Theorem Q (zeros in discs).** There is an absolute constant kappa_0 > 0 such that: let m >= 1, nu_0,...,nu_m complex numbers (repetitions allowed), |nu_j| <= sigma, and let p != 0 be in the span of the functions z^k e^{nu_j z}, k < multiplicity of nu_j. Then p has at most m zeros (with multiplicity) in every disc of radius <= kappa_0 m/sigma.
(The best constant is smaller than 1/2: Remark 2.4. Classical estimates give 3m + 4 sigma R, or m + S(b-a)/(2 pi) for strips; the point is that the number is exactly the one for polynomials of degree m as long as sigma R <= kappa_0 m.)

**Theorem S (small spread, arbitrary gaps).** There is an absolute kappa_1 > 0 such that: let Lambda be a list of n >= 2 real numbers with spread S, I a bounded interval, S|I| <= kappa_1(n-1). Then
 (i) for all measurable E in I, |E| > 0, and all p in H_Lambda: sup_I|p| <= (4|I|/|E|)^{n-1} sup_E|p|;
 (ii) if I = [0,1] and q in H_Lambda has n-1 zeros t_1,...,t_{n-1} in (0,1] (with multiplicity), then |q(x)| >= |q(0)| prod_k|x-t_k| for all x in [0,1];
 (iii) if I = [0,1]: D_E(p;0) <= (n-1)log(4/|E|) for all E in Efin and p in H_Lambda with p(0) != 0.
(Constructor C2 has the same for lists with all GAPS <= 0.65/|I|. Here only the mean gap has to be small: clusters at large distances are allowed.)

**Theorem T (all lists, small sets, no loss).** There is an absolute delta_0 > 0 such that for every n >= 1, every list Lambda of n real numbers, every bounded interval I, every measurable E in I with 0 < |E| <= delta_0|I| and every p in H_Lambda
   sup_I|p| <= ( 4|I|/|E| )^{n-1} sup_E|p|.
So (T4) holds with the exact constant 4, without any factor, for ALL lists, if |E| <= delta_0|I|.

*Used from other texts:* [A] = `turan-exact-l2/constructor_A.md`, Theorem 3 (exact interval theorem, audited; only as a crude growth bound); [Z]; the area theorem. The idea to move zeros and Lemmas 3.3-3.5 are constructor C2's proof of his Theorem C (`turan-measurable-all-ratios-2/constructor_C2.md`, Section C) with the disc of Theorem Q in
place of his strip; all proofs are given here. C, c > 0 are absolute constants.

## 2. Proof of Theorem Q

If sigma = 0, p is a polynomial of degree <= m. Let sigma > 0; H = H_nu the (m+1)-dimensional space, omega_nu(zeta) = prod(zeta-nu_j). H is invariant under translations, so we consider discs with centre 0.

**2.1. Crude growth.** For p in H let M(R) = max_{|z| <= R}|p|. If kappa := sigma/m and 0 < R <= R' <= 1/(500 kappa), then
   M(R') <= (R'/R)^m e^{7m sqrt(kappa R')} M(R).                                                                                        (2.1)
*Proof.* As in [Z, Lemma 6]: with Jf(z) = int_0^z f, P := prod_j(1-nu_jJ)p is a polynomial of degree <= m, max_{|z| <= R}|P| <= sum_{k <= m+1} C(m+1,k)(sigma R)^k/k! M(R), and M(R) <= sum_{k >= 0} C(m+k,k)(sigma R)^k/k! max_{|z| <= R}|P|. For k <= m (and k = m+1 in the first sum) the terms are
<= (2m)^k(kappa mR)^k/(k!)^2 <= (8 kappa R m^2)^k/(2k)!, with sum <= cosh(m sqrt(8 kappa R)) <= e^{3a}, a := m sqrt(kappa R); for k > m they are <= (4e kappa R)^k, with sum <= 8e kappa R <= sqrt(kappa R) <= a. So the factors are <= e^{3a} and <= e^{3a}+a <= e^{4a}, and max_{|z| <= R'}|P| <= (R'/R)^m max_{|z| <= R}|P|. QED

**2.2. Proposition Q1.** There are absolute K >= 10^6 and kappa_0 > 0 with the following property. Let rho > 0, sigma rho <= kappa_0 m, p in H, p != 0, and suppose that m zeros t_1..t_m of p (with multiplicity) lie in D(0,rho) and that p has no other zeros in D(0,K rho). Then p has no other zeros in D(0,2K rho).
*Proof.* Scale to rho = 1; kappa = sigma/m <= kappa_0. K will be a large absolute constant and then kappa_0 = kappa_0(K) small. eps_1, eps_2, ... denote quantities that are as small as we like if K is large (and then kappa_0 small).
*(a) p in the annulus.* p = g prod(z-t_j), g without zeros in D(0,K). Choose |z_2| = sqrt K with |p(z_2)| = M(sqrt K). By (2.1) and the maximum principle, on D(0,K)
 |g| <= M(K)/(K-1)^m <= K^{m/2}e^{7m sqrt(kappa K)}M(sqrt K)/(K-1)^m, while |g(z_2)| >= M(sqrt K)/(sqrt K+1)^m. So v := log(sup_{D(0,K)}|g|) - log|g| is harmonic, >= 0 in D(0,K) and v(z_2) <= m log( sqrt K/(sqrt K-1) ) + 7m sqrt(kappa K) <= 3m/sqrt K if kappa_0 <= 1/(49K^2).
By Harnack's inequality v(0) <= 2v(z_2), v <= 18m/sqrt K on D(0,K/2), and |zg'(z)/g(z)| = |z||grad v(z)| <= |z|(8/K)(18m/sqrt K) <= 36m/sqrt K for |z| <= K/4. With psi(z) := zp'(z)/p(z) = sum_j z/(z-t_j) + zg'/g we get
   p(z) != 0,  |psi(z)-m| <= eps_1m,  eps_1 := 38K^{-1/2},  for sqrt K <= |z| <= K/4.                                                       (2.2)
*(b) The Borel transform.* For |zeta| > sigma let B(zeta) = int p(z)e^{-zeta z}dz along a ray from 0 to infinity on which Re(zeta z) > sigma|z|. It does not depend on the ray, B = A/omega_nu with a polynomial A of degree <= m, A != 0 (z^ke^{nu z}/k! has the transform (zeta-nu)^{-k-1}), and p(z) = (1/2 pi i)oint_{|zeta| = s}e^{zeta z}B(zeta)d zeta for s > sigma.
Let K^{5/8} <= |z_0| <= K^{7/8}, psi_0 = psi(z_0), zeta_0 := p'(z_0)/p(z_0) = psi_0/z_0. As Re(zeta_0z_0) = Re psi_0 >= (1-eps_1)m > sigma|z_0|, we may use the ray through z_0:
   B(zeta_0) = z_0p(z_0)e^{-psi_0} int_0^infinity e^{F(x)}dx,   e^{F(x)} := ( p(xz_0)/p(z_0) ) e^{-psi_0(x-1)}.
Let x_- = K^{-1/8}, x_+ = K^{1/8}/4, E_0(x) = x-1-log x. For x in [x_-,x_+], xz_0 is in the annulus of (2.2), F is smooth with F(1) = 0, and with h(x) = psi(xz_0)-m, |h| <= eps_1m,
   F(x) + mE_0(x) = int_1^x ( h(y)/y - h(1) )dy.
For y in [1/2,2] Cauchy's estimate on a disc of radius |z_0|/8 gives |h'(y)| <= 8eps_1m, so |h(y)/y-h(1)| <= 18eps_1m|y-1| and the integral is <= 9eps_1m(x-1)^2 <= 72eps_1mE_0(x) for x in [1/2,2]; for the other x it is <= eps_1m(|log x|+|x-1|) <= 7eps_1mE_0(x). So
   |F(x)+mE_0(x)| <= eps_2mE_0(x) on [x_-,x_+],  eps_2 := 72eps_1.                                                                          (2.3)
For x < x_-: on the circle |z| = x_-|z_0| we have |d log|p|/d arg z| = |Im psi| <= eps_1m, so |p(xz_0)| <= M(x_-|z_0|) <= e^{pi eps_1m}|p(x_-z_0)| and
   |e^{F(x)}| <= exp( pi eps_1m + Re F(x_-) + Re psi_0(x_- - x) ) <= exp( -m[ (1-eps_2)((1/8)log K-1) - pi eps_1 - 2x_- ] ) <= e^{-m((1/8)log K-2)}.
For x > x_+, if x|z_0| <= 1/(500 kappa), (2.1) gives |p(xz_0)| <= (x/x_+)^me^{7m sqrt(kappa|z_0|x)}e^{pi eps_1m}|p(x_+z_0)|, so |e^{F(x)}| <= exp( m[ pi eps_1+log(x/x_+)+7sqrt(kappa|z_0|x) - (1-eps_2)E_0(x_+) - (1-eps_1)(x-x_+) ] ) <= exp( -m[ x_+/4+(x-x_+)/2 ] )
(7sqrt(kappa K) <= 1/100, x_+ large). For larger x the growth bound of [A] on the ray, |p(xz_0)| <= (4x/x_m)^me^{sigma x|z_0|}M(1/(500 kappa)), x_m = 1/(500 kappa|z_0|), adds at most m(log 4+0.32+kappa|z_0|x) to the exponent; the same final bound holds.
Let I_0 := int_0^infinity e^{-mE_0}dx = e^mm!/m^{m+1} >= (2 pi/m)^{1/2}. By (2.3), |e^{F}-e^{-mE_0}| <= eps_2mE_0e^{-(1-eps_2)mE_0} <= eps_2e^{-mE_0/2}, and int e^{-mE_0/2}dx <= 2I_0 for all m >= 1; the tails are <= C(e^{-m((1/8)log K-2)}+e^{-mx_+/4}). Hence, uniformly in m >= 1,
   B(zeta_0) = z_0p(z_0)e^{-psi_0}I_0(1+e_0),  |e_0| <= eps_3.                                                                              (2.4)
*(c) A has no zeros in a large disc.* Let 2mK^{-7/8} <= |zeta| <= (m/2)K^{-5/8}. The function zeta z - psi(z) has exactly one zero z = z(zeta) in K^{5/8} < |z| < K^{7/8}: on the outer circle |zeta z-m| >= m, on the inner one |zeta z-m| >= m/2, both > eps_1m >= |psi-m|, so zeta z-psi has the same winding numbers (1 and 0) as zeta z-m.
z(zeta) is analytic, and by (2.4) B(zeta) = z p(z)e^{-psi(z)}I_0(1+e_0), z = z(zeta), is not 0. Let zeta run once around |zeta| = s_0 := mK^{-3/4}. As z = psi/zeta with psi near m, z(zeta) has the winding number -1 about 0; p has m zeros in D(0,sqrt K) and none in sqrt K <= |z| < K, so p(z(zeta)) has the winding number -m; e^{-psi(z)} and
1+e_0 have the winding number 0. So B has the winding number -(m+1), and A = B omega_nu has the winding number 0 on |zeta| = s_0 (all nu_j are inside because kappa_0 < K^{-3/4}). **So the polynomial A has no zeros in |zeta| <= s_0.**
On |zeta| = s_0 we have |z(zeta)| = (m/s_0)(1+O(eps_1)), and by (2.2) log|p(z(zeta))| varies by at most C eps_1m, Re psi by 2eps_1m; log|omega_nu(zeta)| = (m+1)log s_0 + O(m kappa K^{3/4}). So by (2.4) the oscillation of log|A| on |zeta| = s_0, hence on the disc, is <= eps_4m, and the gradient estimate for positive harmonic functions gives
   |zeta A'(zeta)/A(zeta)| <= 4eps_4m|zeta|/s_0 <= 2eps_4m  for |zeta| <= s_0/2.                                                            (2.5)
*(d) Back to p.* Let K' = 1000 and K' sigma <= |zeta| <= s_0/2 (this annulus is large if kappa_0 is small). There zeta B'(zeta)/B(zeta) = -(m+1)+rho(zeta), rho = zeta A'/A - sum_j nu_j/(zeta-nu_j), |rho| <= eps_5m, eps_5 := 2eps_4+2/(K'-1) <= 1/100.
Let 2K' sigma <= |zeta_1| <= s_0/4 and z_1 := -B'(zeta_1)/B(zeta_1) = (m+1-rho(zeta_1))/zeta_1. Then
   p(z_1) = (1/2 pi)zeta_1B(zeta_1)e^{zeta_1z_1} int_{-pi}^{pi} e^{Phi(t)+it}dt,  Phi(t) = zeta_1z_1(e^{it}-1)+log( B(zeta_1e^{it})/B(zeta_1) ), Phi(0) = 0,
   Phi'(t) = i(m+1)(e^{it}-1) + i[ rho(zeta_1e^{it})-rho(zeta_1)e^{it} ].
|d rho(zeta_1e^{it})/dt| <= 2eps_5m by Cauchy (discs of radius |zeta|/2 lie in the annulus), so the last bracket is <= 3eps_5m|t| and |Phi(t)-(m+1)(e^{it}-1-it)| <= (3/2)eps_5mt^2 <= 8eps_5y(t), y(t) := (m+1)(1-cos t) >= 2(m+1)t^2/pi^2.
Let J_0 = int_{-pi}^{pi}e^{(m+1)(e^{it}-1-it)+it}dt = 2 pi e^{-(m+1)}(m+1)^m/m! >= (2 pi/(m+1))^{1/2}/1.1 (Stirling). The difference between the integral above and J_0 is at most int e^{-y}(e^{8eps_5y}-1)dt <= 8eps_5 int y e^{-(1-8eps_5)y}dt <= 8eps_5 int_R e^{-(m+1)t^2/pi^2}dt = 8eps_5 pi^{3/2}(m+1)^{-1/2} <= J_0/2
(y e^{-(1/2-8eps_5)y} <= 1; eps_5 <= 1/100: 8 pi^{3/2}/100 = .446 and (2 pi)^{1/2}/2.2 = 1.139). So p(z_1) != 0.
Every z with 8(m+1)/s_0 <= |z| <= (m+1)/(4K' sigma) is such a point z_1: the equation zeta z = m+1-rho(zeta) has a solution in 2K' sigma < |zeta| < s_0/4, because |zeta z| >= 2(m+1) on the outer and <= (m+1)/2 on the inner circle and |rho| <= m/100. As 8(m+1)/s_0 <= 16K^{3/4} <= K/2 and (m+1)/(4K' sigma) >= 1/(4K' kappa_0) >= 2K
for kappa_0 small, p has no zeros in K/2 <= |z| <= 2K. QED

**2.3. End of the proof of Theorem Q.** Let f_0..f_m be the basis of H with f_j^{(k)}(0) = delta_{jk} (0 <= j,k <= m; H is the solution space of omega_nu(d/dz)f = 0). For X = (x_0..x_m) put
   I(X) := prod_{j <= m}j! det( f_j[x_0,...,x_k] )_{0 <= j,k <= m}   (divided differences) = prod j! det( f_j(x_k) )/prod_{j<k}(x_k-x_j) for different x_k.
I is entire and symmetric, I(0) = 1 (f_j[0,..,0] = f_j^{(k)}(0)/k!), and by Newton's interpolation formula I(X) = 0 if and only if some p in H, p != 0, is divisible by prod_k(z-x_k). (I is the Harish-Chandra-Itzykson-Zuber integral of the pair (nu,X).)
For rho > 0 let Omega(rho) be the set of the X with |x_i| < K rho for one index i and |x_k| < rho for all k != i, and rho_* := sup{rho : I != 0 on Omega(rho)} > 0. *Claim:* rho_* >= kappa_0m/sigma.
Suppose rho_* < kappa_0m/sigma. Let T in D(0,rho_*)^m. For |z| < K rho_* we have I(T,z) != 0. The function p_T(z) := I(T,z)prod_j(z-t_j) is in H (for different t_j it is a multiple of det( f_j(t_1)..f_j(t_m) f_j(z) ), in general a limit of such functions), it is not 0, and its zeros in D(0,K rho_*) are exactly t_1..t_m. By Proposition Q1 I(T,z) != 0 for |z| < 2K rho_*.
By symmetry I != 0 on the complete Reinhardt domain Omega' = {X : |x_i| < 2K rho_* for one i, |x_k| < rho_* for k != i}. So 1/I has a power series that converges in Omega', hence in the logarithmically convex hull of Omega', and by the identity theorem I != 0 there. The hull contains, for 0 < eta < 1/m, all X with |x_i| < (2K)^{1-m eta}rho_* for one i and
|x_k| < (2K)^{eta}rho_* for k != i (convex combination of the logarithms with the weights 1-m eta, eta,...,eta). For small eta (2K)^{1-m eta} >= K(2K)^{eta}, so the hull contains Omega((2K)^{eta}rho_*). This contradicts the definition of rho_*. So the claim holds.
If p in H, p != 0, had m+1 zeros X in D(0,rho), rho <= kappa_0m/sigma (open disc), then I(X) = 0 with X in Omega(rho') for some rho' < rho_*, a contradiction. QED (closed discs: replace kappa_0 by kappa_0/2.)

**2.4. Remarks.** (1) Let nu_j = +-sigma, each sign (m+1)/2 times, and let p in H have p(0) = 1, p^{(k)}(0) = 0 for 1 <= k <= m; p = 1-(+-1)sigma^{m+1}z^{m+1}/(m+1)!+.... Numerically p has m+1 zeros in |z| < 0.46m/sigma for m = 39, 79 (and none in |z| < 0.36m/sigma): so kappa_0 < 1/2.
(2) Numerics (`code_P/qdisc.py`): six types of lists, m <= 30, zeros in [0,1]: no additional zero in |z-1/2| < R for S = cm, cR <= .75 (243 cases); additional zeros occur for cR >= 1. (3) Under the assumptions of Theorem Q the proof gives more: if m zeros lie in D(0,rho), rho <= kappa_0m/sigma, there are no others in D(0,K rho).

## 3. Proof of Theorem S

Let kappa_1 := kappa_0/50 (<= 1/100). Throughout Sections 3.1-3.4 Lambda = (lambda_0..lambda_m), m >= 1, is a list of real numbers with spread S <= kappa_1m. By Theorem Q (for e^{-icz}q, c the midpoint of the frequencies, sigma = S/2) **every q in H_Lambda, q != 0, has at most m zeros in Delta := D(0,100)**.

**3.1. The variation of a zero.** Fix m-1 points t^ in Delta. V = {q in H_Lambda : q vanishes on t^ (with multiplicity)} has dimension 2 (>= 2 by counting, and if it were >= 3 some q != 0 in V would have m+1 zeros in Delta). For s in Delta let q^{(s)} be the element of V, unique up to a factor, that vanishes on t^ and s; it has no other zeros in Delta.
Let u_1,u_2 be a basis of V. After division by prod(z-t^_i) they have no common zeros in Delta, and w := u_1/u_2 is injective on Delta (w(a) = w(b), a != b, or w'(a) = 0, would give an element of V with m+1 zeros). We can take q^{(s)} = u_2 (w-w(s)). So for x, x*, s in Delta (x, x* different from s and from t^) and a path of s
   d log| q^{(s)}(x)/q^{(s)}(x*) | = -Re( Y ds ),   Y = Y(x;x*,s) := w'(s)[ 1/(w(x)-w(s)) - 1/(w(x*)-w(s)) ].                          (3.1)
Y does not change if w is replaced by a Moebius transform of w.

**Lemma 3.2.** If |x|,|x*|,|s| <= 1, then Y = Y_0e^{kappa}, Y_0 := 1/(x-s) - 1/(x*-s), |kappa| <= 2*10^{-4}|x-s||x*-s|. Also |B(a,b)| <= 2*10^{-4} for |a|,|b| <= 1, where B(a,b) := w'(a)w'(b)/(w(a)-w(b))^2 - 1/(a-b)^2.
*Proof.* B(a,b)da db is invariant under Moebius transformations of w and (as a bidifferential) under Moebius transformations of the variable. For a univalent w on the unit disc and b = 0, F(a) := w'(0)/(w(a)-w(0)) = 1/a + sum_{n>=0}b_na^n is univalent in the unit disc, so sum n|b_n|^2 <= 1 (area theorem) and |B(a,0)| = |F'(a)+a^{-2}| = |sum nb_na^{n-1}| <= 1/(1-|a|^2).
Moving b to 0 by an automorphism of the disc, |B(a,b)| <= 1/((1-|a|^2)(1-|b|^2)); for the disc of radius rho = 100 the bound is rho^2/((rho^2-|a|^2)(rho^2-|b|^2)) <= 2*10^{-4} for |a|,|b| <= 1. By a Moebius transformation we may assume that w has no pole in Delta (w(Delta) is not the whole sphere). G(a,b) := log( (w(a)-w(b))/(a-b) ) is analytic
in Delta x Delta, symmetric, and d^2G/da db = B. Now Y/Y_0 = exp( G(x,x*)-G(x,s)-G(s,x*)+G(s,s) ), and the exponent is int_s^x int_s^{x*}B(a,b)db da. QED

For |kappa| <= 1: Re e^kappa >= e^{-|kappa|} (for |kappa| = r, Re kappa = u: Re e^kappa >= e^u(1-(r^2-u^2)/2), and the right side increases with u on [-r,r]).

**Lemma 3.3 (moving a zero).** Let x* in [0,1), y in [0,1], y != x*, t^ in Delta, and l(s) := log|q^{(s)}(y)/q^{(s)}(x*)| - log|y-s| (extended continuously to s = y).
 (a) l does not increase if s moves on the real axis from a point of (x*,1] to 1, or from a point of [-1,x*) to -1.
 (b) If s moves on the half circle e^{i phi}, pi >= phi >= 0, from -1 to 1, l changes by at most 4/(1-x*).
*Proof.* By (3.1) dl = -Re[( Y-1/(y-s) )ds]. We use |kappa| <= 2*10^{-4}|y-s||x*-s| and log(A/B) >= (A-B)/A.
(a) *s in (x*,1), to the right:* claim Re Y >= 1/(y-s). If y > s: (y-s)Y_0 = (y-x*)/(s-x*) and log of this is >= y-s >= |kappa|, so Re Y >= Y_0e^{-|kappa|} >= 1/(y-s). If x* < y < s: Y_0 < 0, (s-y)|Y_0| = (y-x*)/(s-x*) <= e^{-(s-y)} <= e^{-|kappa|}, so |Y| <= 1/(s-y). If y < x*: Y_0 = (x*-y)/((s-x*)(s-y)) > 0, Re Y > 0 > 1/(y-s).
*s in (-1,x*), to the left:* claim Re Y <= 1/(y-s). If y < s: Y_0 < 0, (s-y)|Y_0| = (x*-y)/(x*-s) >= e^{s-y} >= e^{|kappa|}, so Re Y <= -|Y_0|e^{-|kappa|} <= -1/(s-y). If s < y < x*: Y_0 > 0, (y-s)Y_0 = (x*-y)/(x*-s) <= e^{-(y-s)/2} <= e^{-|kappa|}, so Re Y <= 1/(y-s). If y > x*: Y_0 < 0, Re Y < 0 < 1/(y-s).
(b) Y-1/(y-s) = Y_0(e^kappa-1)-1/(x*-s), |Y_0(e^kappa-1)| <= ( |x*-y|/(|y-s||x*-s|) )2|kappa| <= 10^{-3}, and |x*-e^{i phi}| >= 1-x*; the length of the path is pi, and pi(10^{-3}+1/(1-x*)) <= 4/(1-x*). QED

**3.4. All zeros at one point.** For a list Lambda' with M+1 elements let phi^{Lambda'}(r) := E exp(ir sum_j theta_j lambda_j), theta uniformly distributed on the simplex {theta_j >= 0, sum theta_j = 1}, and let q_0^{Lambda'}(z) := (divided difference of zeta -> e^{i zeta z} at the points of Lambda') = (iz)^M phi^{Lambda'}(z)/M! (Hermite-Genocchi). q_0^{Lambda'} is in H_{Lambda'} and
has a zero of order M at 0; |phi^{Lambda'}(-r)| = |phi^{Lambda'}(r)| for real r. Lambda'+lambda = the list with lambda added once more.

**Lemma 3.4.** Let mean, V be the mean of the lambda_j and V = sum(lambda_j-mean)^2. For 0 < r <= 1: phi^Lambda(r) != 0 and d/dr log|phi^Lambda(r)| = -r (V/((m+1)(m+2)))(1+theta(r)), |theta(r)| <= 1/8. In particular |phi^Lambda| does not increase on [0,1].
*Proof (C2's Lemma C2).* *Step 1.* Let Lambda' have M+1 elements, M >= m+1, the spread S, lambda in conv Lambda', q = q_0^{Lambda'}, z(r) := (r/M)[ (q'/q)(r)-i lambda ]. Claim: |z(r)-1| <= 0.02. Theorem Q applies to Lambda' in Delta, so q has no zeros in Delta except 0. If all M zeros of q(.-a) are moved with a, (3.1) gives
 (q'/q)(x)-(q'/q)(x*) = M Y(x;x*,0) (t^ = {0,...,0}). For x = r, x* = -r: Re(q'/q)(-r) = -Re(q'/q)(r) because |q(-r)| = |q(r)|; Y_0 = 2/r; so Re(q'/q)(r) = (M/r)Re e^kappa, |Re e^kappa-1| <= 4*10^{-4}. Next q'/q = M/x+L(x), L = (log phi^{Lambda'})' analytic in Delta, L(0) = i mean(Lambda'). Differentiating
in x, L'(x) = M/x^2 - M w'(0)w'(x)/(w(x)-w(0))^2 = -M B(x,0), |L'| <= 2*10^{-4}M. So |Im (q'/q)(r)-lambda| <= 2*10^{-4}M+S <= (2*10^{-4}+kappa_1)M, and the claim follows (kappa_1 <= 1/100).
*Step 2.* With q = q_0^{Lambda+lambda}, M = m+1: (d/dz-i lambda)q = i q_0^Lambda (Leibniz rule for divided differences), so phi^Lambda(r)/phi^{Lambda+lambda}(r) = z(r). Applying this twice, phi^{Lambda+lambda+lambda}(r)/phi^Lambda(r) = 1+O(0.05) for lambda in conv Lambda (more precisely the modulus of the difference to 1 is <= 1/8).
*Step 3.* d phi^Lambda(r)/d lambda_j = ir E[theta_je^{ir...}] = (ir/(m+1))phi^{Lambda+lambda_j}(r) (the uniform law weighted with theta_j is the Dirichlet law with lambda_j counted twice, E theta_j = 1/(m+1)), and sum_j phi^{Lambda+lambda_j} = (m+1)phi^Lambda. Put J(lambda) := Im( phi^{Lambda+lambda}(r)/phi^Lambda(r) ). Then
J'(lambda) = (r/(m+2))Re( phi^{Lambda+lambda+lambda}/phi^Lambda ) = (r/(m+2))(1+O(1/8)) on conv Lambda, and sum_jJ(lambda_j) = Im(m+1) = 0. As phi^{s Lambda}(r) = phi^Lambda(sr),
 r d/dr log|phi^Lambda(r)| = sum_j lambda_j d/dlambda_j log|phi^Lambda(r)| = -(r/(m+1)) sum_j lambda_jJ(lambda_j) = -(r/(m+1)) sum_j(lambda_j-mean)(J(lambda_j)-J(mean)) = -(r^2/((m+1)(m+2)))V(1+theta), |theta| <= 1/8. QED

**Lemma 3.5 (all zeros in [0,1]).** Let x* in [0,1), let q in H_Lambda, q != 0, have the m zeros t_1..t_m in [0,1] \ {x*} (with multiplicity), and let k_0 be the number of the t_k < x*. Then for all y in [0,1]
   log|q(y)/q(x*)| >= sum_k log|y-t_k| - m log(1-x*) + log|phi^Lambda(1-y)| - log|phi^Lambda(1-x*)| - 4k_0/(1-x*).                              (3.2)
*Proof.* q(x*) != 0 because q has at most m zeros in Delta. By continuity we may assume y != x*, y not a zero. Move the zeros one after the other to 1: a zero t_k > x* directly (Lemma 3.3 (a)), a zero t_k < x* first to -1 (Lemma 3.3 (a)), then along the half circle (Lemma 3.3 (b)); all points stay in the closed unit disc. In this way log|q(y)/q(x*)| - sum log|y-t_k| decreases, up to
increments of total size <= 4k_0/(1-x*), to its value for the function q_0^Lambda(z-1), which is log( |1-y|^m|phi^Lambda(1-y)| ) - log( |1-x*|^m|phi^Lambda(1-x*)| ) - m log|y-1|. (If y = 1, replace y by y' -> 1.) QED

**Lemma 3.6 (zeros of a maximiser; constructor C2, Lemma C4).** Let Lambda be any list of m+1 real numbers, E in Efin, b real. The maximum of D_E(q;b) over the q in H_Lambda with q(b) != 0 is attained by some q that has at least m zeros in E (with multiplicity).
*Proof.* q -> int log|q|dw_E is continuous on H_Lambda \ {0} (the potential of w_E is continuous), and D_E(q;b) depends only on q up to factors and tends to -infinity if q(b)/|q| -> 0; so the maximum exists. Let q be a maximiser with the largest possible number r of zeros in E, and suppose r < m. The f in H_Lambda that vanish at these zeros form a space of
dimension >= 2; take f in it, not proportional to q. h := f/q is bounded and analytic on a neighbourhood of E and not constant. For complex eps let u(eps) := D_E(q+eps f;b) = log|q(b)+eps f(b)| - int log|q|dw_E - int log|1+eps h(x)|dw_E(x). The set N = {-1/h(x) : x in E} (in the sphere) is compact, infinite, 0 not in N. On the component U of its complement
that contains 0 the last integral is harmonic (at infinity after subtracting log|eps|, so that u is defined there with f in place of q+eps f). So u is subharmonic in U with a maximum at 0, hence constant in U; in particular the point eps_0 with q(b)+eps_0f(b) = 0 is not in U. As N is infinite and disjoint from U, the boundary of U contains a point eps_1 != eps_0. eps_1 is in N,
D_E(q+eps_1f;b) = max by continuity, and q+eps_1f has the r old zeros and one more zero in E. Contradiction. QED

**3.7. End of the proof of Theorem S.** (ii) Lemma 3.5 with x* = 0, k_0 = 0 (m = n-1), and |phi(1-x)| >= |phi(1)| by Lemma 3.4. (iii) By Lemma 3.6 it is enough to consider q in H_Lambda with q(0) != 0 and at least n-1 zeros in E; it has exactly n-1 zeros t_k in Delta, all in E, not 0. By (ii) and [Z, Lemma 4 (c)]
D_E(q;0) = -int log|q(x)/q(0)|dw_E(x) <= -sum_k int log|x-t_k|dw_E(x) <= (n-1)log(4/|E|).
(i) Let I be closed, p != 0, |p(x_0)| = max_I|p|. For one of the two parts I_+ of I on the two sides of x_0, |E n I_+|/|I_+| >= |E|/|I|. By an affine map (and x -> -x) I_+ = [0,1], x_0 = 0; the spread is now S|I_+| <= kappa_1(n-1). The set {x in [0,1]: |p(x)| <= sup_E|p|} is a finite union of closed intervals and points and contains E n I_+;
let E_1 in Efin be a subset of it with |E_1| = |E n I_+|. By (iii) |p(0)| <= e^{D_{E_1}(p;0)}sup_{E_1}|p| <= (4/|E_1|)^{n-1}sup_E|p|. QED

## 4. Tools for Theorem T

Fixed numbers: r_0 := 1/20, K_3 := 3/r_0 = 60. For E in Efin: delta = |E|, L = log(1/delta), eta := L^{-2}, R := L^{-1}, M_I := sup_{[0,1]}|p|. delta is as small as we need; o(1) and eps_i(delta) denote quantities that tend to 0 as delta -> 0, uniformly in E, m, p and the list.

**Lemma 4.1 (decoupling).** Let q(z) = sum_{j=1}^{N_0}1/(z-zeta_j), Im zeta_j <= 0, N >= N_0, N > 0, E in Efin.
 (a) Let A in E be a Borel set, theta = w_E(E \ A), 0 < kappa_2 <= 1, 0 <= C_1 <= kappa_2N/delta. Then int_A log(|q|+C_1)dw_E <= (1-theta)log(N/delta) + log 4 + kappa_2^{1/2} + theta log(1/kappa_2) + C_1^2delta^2/(2 kappa_2^2N^2).
 (b) Let B in E be a Borel set, 0 < theta = w_E(B) < 1, 0 <= C_1 <= N/(theta^2 delta). Then int_B log(|q|+C_1)dw_E <= theta( log(N/delta) + 2 log(1/theta) + 4 ).
 (c) For w in C, B in E with w_E(B) = theta > 0: int_B log^+(1/|x-w|)dw_E <= theta( L + 2 log(2/theta) + 2 ); for A in E, theta = w_E(E \ A) in (0,1): int_A log(1/|x-w|)dw_E <= (1-theta)L + log 4 + theta + 2 theta log(1/theta).
*Proof.* (a) Put C_2 = kappa_2N/delta. By (the proof of) [Z, Lemma 4 (b)] int_E log|q-iC_2|dw_E <= log(4N/delta)+kappa_2^{1/2}, and |q-iC_2| >= C_2 on E \ A; so int_A log|q-iC_2|dw_E <= log(4N/delta)+kappa_2^{1/2}-theta log(kappa_2N/delta). On A log(|q|+C_1) <= log|q-iC_2|+C_1^2/(2C_2^2).
(b) Put C_2 = N/(theta^2delta). |q|+C_1 <= 2max(|q|,C_2), so the integral is <= theta log(2C_2)+int_E log^+(|q|/C_2)dw_E, and |q-iC_2| >= max(|q|,C_2). In the proof of [Z, Lemma 4 (a)] we had int log|q-c|dw_E <= log|c|+arcosh(1+2N/(|c|delta)) for real c, and arcosh(1+y) <= (2y)^{1/2}. Taking the Poisson mean over c,
int_E log(|q-iC_2|/C_2)dw_E <= (1/pi)int_R (4N/(C_2|t|delta))^{1/2}dt/(1+t^2) = 2 theta (2/pi) int_0^infinity t^{-1/2}dt/(1+t^2) = 2 sqrt2 theta.
(c) First part: Step 2 of the proof of [Z, Proposition 7] (it uses only w_E(A') <= (2|A'|/delta)^{1/2}). Second part: (a) with N = 1, C_1 = 0, kappa_2 = theta^2, q = 1/(z-w^), w^ = w or conj(w). QED

**Lemma 4.2.** Let p have order m >= 1, S <= K_3m, x in [0,1]. Then log|p(x)| >= log M_I - Cm log(1/eta) - sum_{w: |x-w| < eta}log(1/|x-w|) (zeros w of p). The number of zeros with distance < eta from [0,1] is <= 11m.
*Proof.* Step 1 of the proof of [Z, Proposition 7]; Lemma 1 of [Z] gives at most m+S/(4 pi) zeros in D(x,1/4). QED

**Lemma 4.3 (one well).** Let p have order m >= 1, S <= K_3m, x_1 in [0,1], M_2 := M_{x_1}(2R), W_a = {zeros w : |w-x_1| <= 12eta}, N_a = |W_a| >= (1-eps)m, eps <= 1/2. Then N_a <= m(1+240eta) and
 (i) log|p(x)| <= log M_2 + m log(l/(2R)) + CmR^{1/2} for x in [0,1], |x-x_1| <= l, r_0 <= l <= 1;  (ii) M_2 <= C^mM_I;
 (iii) log|p(y)| >= log M_2 - N_a log(2R) + sum_{w in W_a}log|y-w| - Cm( eps + R^{1/2} + eta/R + (R+eps)log(1/eta) ) for y in [0,1], |y-x_1| <= 5eta.
*Proof.* This is [Z, Lemma 6 and Step 3 of Proposition 7] with S <= 60m in place of S <= 4m; we repeat the changes. Let i l_j be the exponents of p_c, |l_j| <= 30m, J f(z) = int_{x_1}^z f, P = prod(1-i l_jJ)p_c, a polynomial of degree <= m. As in Section 2.1, for R' <= 4R
 max_{|z-x_1| <= R'}|P| <= e^{3a}M_{x_1}(R'), M_{x_1}(R') <= e^{4a}max_{|z-x_1| <= R'}|P|, a = m(30R')^{1/2}; the first inequality holds also for the maxima over a real interval with the end point x_1. So M_{x_1}(2R) <= 2^m e^{CmR^{1/2}}M_{x_1}(R).
(i) As in [Z, Lemma 6 (ii)], p_c(x_1+t) = sum_j a_jp_j(t), |a_j| <= (2R)^{-j}max_{|z-x_1| <= 2R}|P|, and with rho_1 = (2R)^{1/2}, i = m-j: |p_j(t)| <= rho_1^{-i}(|t|+rho_1)^me^{30m rho_1}. So |p_c(x_1+t)| <= e^{CmR^{1/2}}M_2(2R)^{-m}(l+rho_1)^m sum_i(2R/rho_1)^i, and (l+rho_1)^m <= l^me^{20m rho_1}.
(ii) For a polynomial P of degree <= m the maximum over the disc of radius 2R about x_1 is <= C^m times the maximum over [x_1,x_1+2R] or [x_1-2R,x_1]; one of these intervals is in [0,1].
(iii) Let W_b be the other zeros in D(x_1,2R): N_b = |W_b| <= m+4RS/(2 pi)-N_a <= m(eps+40R). With g and v as in [Z], v(z_1) <= log(M_{x_1}(2R)/M_{x_1}(R)) - N_a log 2 + 24N_a eta/R <= Cm(eps+R^{1/2}+eta/R), v <= 9v(z_1) at the points y, and |b_w(y)| >= eta for w in W_b. QED
(In [Z] the quantities R = 1/L, eta = L^{-2} are the same.)

## 5. The dichotomy

**Proposition 5.1.** There are absolute C_8, delta_3 > 0 such that for every E in Efin with delta <= delta_3 at least one of the following holds:
 (A) log M_I - int log|p|dw_E <= m log(4/delta) for all sums p of order m >= 1 with S <= 4m (all m);
 (B) there is an interval J in [0,1], |J| <= 10eta, with w_E(E \ J) <= theta_1 := C_8L^{-3/2}.
*Proof.* Suppose (A) is false for p and put D = log M_I - int log|p|dw_E > m log(4/delta). By Step 2 of the proof of [Z, Proposition 7] there are an interval J_{i_0} and an interval J containing it, |J| <= 10eta, with theta := w_E(E \ J) <= eps_2 = O(log L/L), such that the number N_{i_0} of zeros with distance < eta from J_{i_0} is >= (1-eps_1)m,
eps_1 = O(log L/L), and the points of E \ J have distance >= 2eta from J_{i_0}; so for x in E \ J the zeros w with |x-w| < eta are not among these N_{i_0} zeros and belong to a set of at most 1.64m-(1-eps_1)m <= 0.7m zeros. We may assume theta > 0. Let x_1 be the midpoint of J; the N_{i_0} zeros are in W_a. By Lemma 4.3 (eps = eps_1; all errors are <= CmL^{-1/2})
and Lemma 4.1 (c)
 - int_{E n J} log|p|dw_E <= -(1-theta)( log M_2 - N_a log(2R) ) + N_a( (1-theta)L+log 4+theta+2 theta log(1/theta) ) + CmL^{-1/2}.
By Lemma 4.2 and Lemma 4.1 (c)
 - int_{E \ J} log|p|dw_E <= -theta log M_I + Cm theta log L + 0.7m theta( L+2 log(2/theta)+2 ).
By Lemma 4.3 (i) (l = 1) log M_I - log M_2 + N_a log(2R) <= (m-N_a)log(1/(2R)) + CmL^{-1/2} <= CmL^{-1/2}. Since N_a <= m(1+240eta), adding log M_I gives
   D <= m log(4/delta) - 0.3m theta L + Cm theta( log(1/theta)+log L+1 ) + CmL^{-1/2}.
If theta >= C_8L^{-3/2}, then log(1/theta) <= 2 log L, the third term is <= 0.1m theta L for small delta, and D <= m log(4/delta) - 0.2m theta L + CmL^{-1/2} <= m log(4/delta) if 0.2C_8 >= C. This is a contradiction; so theta < theta_1. QED

## 6. Concentrated sets (case (B))

In this section E in Efin and J = [a_J,e_J] in [0,1] are fixed, |J| <= 10eta, theta := w_E(E \ J) <= theta_1 = C_8L^{-3/2}; x_1 = midpoint of J; delta is small.

**Lemma 6.1 (cost of a removal).** Let p have order m >= 1 and spread S = sm (s >= 0 arbitrary), lambda one of its extreme frequencies. Then int_E log|p'/p-i lambda|dw_E <= log(4m/delta) + log(1+2eta s) + eps_7(delta), eps_7(delta) -> 0.
*Proof.* Let x in E n J, p(x) != 0. We use [Z, Lemma 2 (b)] with r = eta. Let Z_J be the set of the zeros w with dist(w,J) < eta, |Z_J| <= N := m+12eta S/(2 pi) <= m(1+2eta s). The at most m+S eta zeros of D(x,2eta) that are not in Z_J have distance >= eta from x, the zeros of Z_J outside D(x,2eta) have distance >= 2eta. So
|p'(x)/p(x)-i lambda| <= |sum_{Z_J}1/(x-w)| + C_1 <= |q_a(x)|+C_1, C_1 = C(m/eta+S), q_a(z) = sum_{Z_J}1/(z-w^) (w^ = w or conj(w), Im w^ <= 0; see the proof of [Z, Proposition 5]). For x in E \ J that proof with r = eta gives |p'(x)/p(x)-i lambda| <= |q_b(x)|+C_1', C_1' = C(m+S)/eta, q_b the sum over the at most
N_b := m+S(1+2eta)/(2 pi) zeros with distance < eta from [0,1]. Note m/N <= 1, S/N <= 1/eta, N_b >= (m+S)/7, N_b/N <= L^2.
Lemma 4.1 (a) with A = E n J, kappa_2 := max(theta,delta^{1/4}): C_1delta/(kappa_2N) <= C delta^{3/4}/eta -> 0. Lemma 4.1 (b) with B = E \ J (if theta > 0): C_1' <= N_b/(theta^2delta) for small delta. The sum of the two bounds is
<= log(4N/delta) + theta log(N_b/N) + kappa_2^{1/2} + 3theta log(1/theta) + 4theta + o(1) <= log(4N/delta)+o(1), because theta log L -> 0. QED

**Lemma 6.2 (points close to J).** Let p have order m >= 1, S <= K_3m, x in [0,1], |x-x_1| <= r_0+10eta. Then log|p(x)| - int log|p|dw_E <= m( log(4r_0/delta) + eps_8 ), eps_8 = eps_8(delta) = C L^{-1/2}.
*Proof.* Let N_a be the number of zeros with |w-x_1| <= 12eta. For y in J, |y-w| < eta implies |w-x_1| <= 6eta. By Lemma 4.2 and Lemma 4.1 (c) (theta L <= C_8L^{-1/2}; for w fixed int_{E n J}log^+(1/|y-w|)dw_E <= L+3)
   log M_I - int log|p|dw_E <= Cm log L + N_a(L+3) + 11m theta( L+2 log(2/theta)+2 ) <= N_aL + C_9m log L.
If N_a <= m(1-(C_9+1)log L/L), the right side is <= m(L-log L) <= m log(4r_0/delta). Otherwise use Lemma 4.3 with eps = (C_9+1)log L/L (all its errors are <= CmL^{-1/2}):
 log|p(x)| <= log M_2+m log((r_0+10eta)/(2R))+CmL^{-1/2};  - int_{E n J}log|p|dw_E <= -(1-theta)(log M_2-N_a log(2R))+N_a(L+log 4+theta log 2)+CmL^{-1/2}
(int_{E n J}log(1/|y-w|)dw_E = int_E - int_{E \ J} <= log(4/delta)+theta log 2 by [Z, Lemma 4 (c)]);  - int_{E \ J}log|p|dw_E <= -theta log M_I+CmL^{-1/2}. The sum is
 <= theta log(M_2/M_I) + ( m-(1-theta)N_a )log(1/(2R)) + m log(r_0+10eta) + N_a(L+log 4) + CmL^{-1/2} <= m log(4r_0/delta)+CmL^{-1/2},
because M_2 <= C^mM_I, m-(1-theta)N_a <= Cm log L/L and N_a <= m(1+240eta). QED

**Lemma 6.3 (small spread).** Let p have order m >= 1, S <= kappa_1m, x* in [0,1], dist(x*,J) >= r_0. If x* < a_J, then log|p(x*)| - int log|p|dw_E <= m log(4/delta) + m log(1-x*). If x* > e_J, the same holds with log x* in place of log(1-x*).
*Proof.* Let x* < a_J (the other case follows by x -> 1-x). Let Lambda be the exact list of p. By Lemma 3.6 it is enough to consider q in H_Lambda, q(x*) != 0, with at least m, hence (Theorem Q) exactly m zeros t_1..t_m in Delta, all in E. Let k_0 = #{k : t_k < x*}. As 1-x* >= r_0, (3.2) and [Z, Lemma 4 (c)] give
 log|q(x*)| - int log|q|dw_E <= - sum_k int log|y-t_k|dw_E(y) + m log(1-x*) + 4k_0/r_0 - int( log|phi^Lambda(1-y)|-log|phi^Lambda(1-x*)| )dw_E(y).
If t_k < x*, then t_k has the distance >= r_0 from J, and with Lemma 4.1 (c) - int log|y-t_k|dw_E <= log(1/r_0)+theta(L+2 log(2/theta)+2) <= log(1/r_0)+1 <= log(4/delta)-4/r_0. For the other t_k, - int log|y-t_k|dw_E <= log(4/delta). So the first and the third term together are <= m log(4/delta).
The last integral is >= 0: put V' = V/((m+1)(m+2)) (Lemma 3.4). For y in J, 1-x* >= (1-y)+r_0 and log|phi^Lambda(1-y)|-log|phi^Lambda(1-x*)| = int_{1-y}^{1-x*}rV'(1+theta(r))dr >= (7/16)V'r_0^2; for y in [0,1] it is >= 0 if y >= x*, and >= -(9/16)V' in general. So the integral is >= V'( (7/16)r_0^2(1-theta)-(9/16)theta ) >= 0. QED

**6.4. The functional W.** X_- := {x in [0,1] : x <= a_J-r_0}, X_+ := {x in [0,1] : x >= e_J+r_0}, X := X_- u X_+ (not empty). On X_- let N(x) := log(1-x)+eps_8chi(x), where chi = 0 if a_J <= 1-r_0, and chi(x) = ( (x-a_J+2r_0)^+/r_0 )^2 if a_J > 1-r_0 (so 0 <= chi <= 1, 0 <= chi' <= 2/r_0, chi(a_J-r_0) = 1). On X_+ let N be given by the reflection x -> 1-x
(N(x) = log x + ...). For sums p of order m >= 0 (any spread) let
   W(p) := max_{x in X}( log|p(x)| - mN(x) ) - int log|p|dw_E.

**Proposition 6.5.** If delta is small, W(p) <= m log(4/delta) for all sums p of order m, for all m >= 0.
*Proof.* Induction on m; W(p) = 0 for m = 0. Let m >= 1, S = sm the spread of p. If s <= kappa_1, Lemma 6.3 and N(x) >= log(1-x) (resp. log x) give the claim. Let s > kappa_1 and let b in X be a point where log|p|-mN has its maximum. By reflection we may assume b in X_-. Then p(b) != 0, 1-b >= r_0. For every extreme frequency lambda and p~ = p'-i lambda p (order m-1), if p~(b) != 0,
   W(p) = [ log|p~(b)|-(m-1)N(b)-int log|p~|dw_E ] + int log|p~/p|dw_E - log|p~(b)/p(b)| - N(b) <= W(p~) + int log|p~/p|dw_E - log( (1-b)|p~(b)/p(b)| ).                (6.1)
*Case 1: b = a_J-r_0, s <= K_3.* By Lemma 6.2 W(p) <= m( log(4r_0/delta)+eps_8-N(b) ). If a_J > 1-r_0, N(b) >= log r_0+eps_8. If a_J <= 1-r_0, N(b) = log(1-b) >= log(2r_0), and eps_8 <= log 2. In both cases W(p) <= m log(4/delta).
*Case 2: b = a_J-r_0, s > K_3.* Choose lambda with |Im(p'(b)/p(b))-lambda| >= S/2. By (6.1), Lemma 6.1 and 1-b >= r_0, W(p) <= W(p~)+log(4/delta)+log( 2(1+2eta s)/(sr_0) )+eps_7, and 2(1+2eta s)/(sr_0) <= 2/3+80eta. So W(p) <= W(p~)+log(4/delta).
*Case 3: b < a_J-r_0.* The function log|p|-mN has a maximum on [0,a_J-r_0] at b, so its derivative at b is 0 if b > 0 and <= 0 if b = 0; hence Re(p'(b)/p(b)) <= mN'(b) = m( -1/(1-b)+eps_8chi'(b) ) <= -(m/(1-b))(1-40eps_8). Choose lambda as in Case 2. Then (1-b)|p~(b)/p(b)| >= m( (1-40eps_8)^2+r_0^2s^2/4 )^{1/2}. Put t = s/40 = r_0s/2,
t >= t_0 := kappa_1/40. By (6.1) and Lemma 6.1 W(p) <= W(p~)+log(4/delta)+G, G = log(1+80eta t)+eps_7-(1/2)log( (1-40eps_8)^2+t^2 ). For small delta (1+80eta t)^2 <= 1+t^2/2 for all t >= t_0 (160eta t <= t^2/4, 6400eta^2 <= 1/4), so
   G <= eps_7+(1/2)log( (1+t^2/2)/(1+t^2-80eps_8) ) <= eps_7 - (1/2)( t^2/2-80eps_8 )/( 1+t^2 ) <= eps_7 - (t_0^2/8)/(1+t_0^2) < 0   if 80eps_8 <= t_0^2/4.
So W(p) <= W(p~)+log(4/delta) in the Cases 2 and 3, and W(p~) <= (m-1)log(4/delta) by the induction hypothesis. QED

## 7. End of the proof of Theorem T

Let I be closed, p in H_Lambda, p != 0. By an affine map I = [0,1]. As in [Z, Section 1] we may assume that E in Efin, |E| = delta <= delta_0, |p| <= s_0 := (the original sup_E|p|) on E. Let M <= n-1 be the order of p and |p(b)| = sup_{[0,1]}|p|, b in [0,1]. It is enough to show D_E(p;b) <= M log(4/delta), because then log(|p(b)|/s_0) <= D_E(p;b) <= (n-1)log(4/delta).
If M = 0, D_E = 0. Let M >= 1.
**(A) holds for E.** Put p_0 = p and, as long as p_j has order m_j >= 1 and spread S_j >= 3m_j, let p_{j+1} be the sum of [Z, Proposition 5] for this b (order m_j-1). We stop at p_k when m_k = 0 or S_k < 3m_k. By [Z, (4.1)] D_E(p;b) <= k( log(4/delta)-1/100 )+D_E(p_k;b), and D_E(p_k;b) <= m_k log(4/delta) by (A). As k+m_k = M, D_E(p;b) <= M log(4/delta).
**(A) does not hold.** Then (B) holds and Section 6 applies.
*If dist(b,J) >= r_0*, let b in X_- (the case b in X_+ follows by reflection). By Proposition 6.5 D_E(p;b) <= W(p)+MN(b) <= M log(4/delta)+MN(b), and N(b) <= 0: this is clear if chi(b) = 0; if chi(b) > 0, then a_J > 1-r_0, b > 1-3r_0 and N(b) <= log(3r_0)+eps_8 < 0.
*If dist(b,J) < r_0*, put p_0 = p and, as long as m_j >= 1 and S_j > K_3m_j, let p_{j+1} = p_j'-i lambda p_j with an extreme frequency lambda of p_j for which |p_{j+1}(b)| >= (S_j/2)|p_j(b)|. By Lemma 6.1 D_E(p_j;b) <= D_E(p_{j+1};b)+log(4/delta)+log( 2(1+2eta s)/s )+eps_7, s = S_j/m_j > 60, so the step costs less than log(4/delta).
At the end m_k = 0 or S_k <= K_3m_k, and in the second case D_E(p_k;b) <= m_k( log(4r_0/delta)+eps_8 ) <= m_k log(4/delta) by Lemma 6.2 (|b-x_1| <= r_0+10eta). So D_E(p;b) <= M log(4/delta). QED
