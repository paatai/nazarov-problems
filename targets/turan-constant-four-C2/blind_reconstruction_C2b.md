Curated by Paata Ivanisvili

# N129, lists with large gaps (second text): blind reconstruction

Started 2026-12-30 04:52 PT. Read: only `blind_inputs/n129_C2b_blind_statements.md` and the sheet `problems/N129-*/problem.tex` of my checkout. Level 1 (statements only).


## 0. Verdicts
| claim | verdict |
|---|---|
| C (i), (ii), (iii) | PROVED (Section 2) |
| B | PROVED (Section 3), K(eta) = C eta^{-6} |
| E1 | PROVED (Section 4.3), c_1 = .1, eta_1 = .015, K_1 = K(.03) |
| E | PROVED (Sections 4.4-4.8), C = 8; (Q6) replaced by my own version (4.1), because (Q6) does not say where c is |
| E2 | not in my statements file |
| F | PROVED (Section 5) |
| G | PROVED (Section 6), with n instead of n^4 |

## 1. Notation and facts used
D_E, w_E, G, Efin, block, exact list, order, spread as in the statements file; H = upper half plane; P_z = Poisson kernel; C, C_j = absolute constants; "D" without index is D_E for the set named in the context. (Q1)-(Q4), (Q5), (Q7) are used as stated; (Q6) is not used (see 4.5 and Remark 2). Outside facts: Poisson and outer/inner factorisation in H, Harnack, Hardy-Littlewood rearrangement, Pluecker relations, the formula of Hermite-Genocchi, the description of the Green function by polynomials.
Order of the constants. B: K(eta) = C eta^{-6}. E1: K_1 = K(.03), then eta_1, c_1. E: del_0, eps -> e', K_B, K -> rho -> kappa_0 -> A -> (for each q) sig_q > ... > sig_0 = kappa_1(q) -> n_0(q_max).

## 2. Theorem C

**2.0 Tools.** Put h = .65, l = pi/h, a = h/2 = .325. *Goluzin's inequality (form used).* Let f be univalent (meromorphic) in a simply connected domain Omega, phi: Omega -> unit disc conformal. For finite sums g = sum g_j delta_{z_j}, g' with total mass 0 put B(g,g') = sum g_jg'_k log[(f(z_j)-f(w_k))/(phi(z_j)-phi(w_k))] and H(g) = sum g_j conj(g_k) log 1/(1-phi(z_j)conj(phi(z_k))). Goluzin: |B(g,g)| <= H(g) (for the class Sigma; for mass 0 all factors of a Moebius map of f or of z -> 1/z cancel). From 4B(g,g') = B(g+g',g+g')-B(g-g',g-g') and H(g+g')+H(g-g') = 2H(g)+2H(g') and scaling:
|B(g,g')| <= (H(g)H(g'))^{1/2}. (2.1)
Take g = delta_x-delta_y and g' = difference quotients at s. In the limit, for different x, y, s,
|d_s log[(f(x)-f(s))/(f(y)-f(s))] - d_s log[(phi(x)-phi(s))/(phi(y)-phi(s))]| <= kap(s)(-log(1-rho(x,y)^2))^{1/2}, (2.2)
kap = |phi'|/(1-|phi|^2), rho = pseudohyperbolic distance. For the strip |Re z-1/2| < l/2: phi(z) = tan(a(z-1/2)), so for real points kap(s) = a/cos(h(s-1/2)), and (phi(x)-phi(s))/(phi(y)-phi(s)) = const.sin(a(x-s))/sin(a(y-s)).

**2.1 Univalence.** All gaps <= h, Omega an open vertical strip of width l containing [0,1]; by (Q4) nonzero elements of H_Lambda have at most m zeros in Omega. Let t_1,...,t_{m-1} in [0,1], W = {g in H_Lambda : g(t_j) = 0, j < m} (with multiplicities). dim W >= 2; if dim W >= 3, some nonzero g in W vanishes at two more points: m+1 zeros. So W = span(u,v). For s in Omega let q_s in W, q_s != 0, have the additional zero s; it is unique up to a factor (otherwise again m+1 zeros). f = u/v is univalent: f(s) = f(s'), s != s', or f'(s) = 0 would give an element with m+1 zeros. And
q_s(x)/q_s(0) = (v(x)/v(0)) (f(x)-f(s))/(f(0)-f(s)). (2.3)

**2.2 Moving one zero.** Fix x in [0,1] and t_1..t_{m-1} in (0,1], F(s) = |q_s(x)|/(|q_s(0)||x-s|), 0 < s <= 1 (continuous, also at s = x). *F decreases.* For s != x, by (2.2) with y = 0 and beta(u) = 1/u-a cot(au) (odd, increasing on (0,1], 0 < beta(1) = 1-a cot a < .036):
d_s log F <= a cot(a(s-x))-a cot(as)-1/(s-x)+kap(s)(-log(1-rho(0,x)^2))^{1/2} = -a cot(as)-beta(s-x)+(...).
Now a cot(as)+beta(s-x) >= a cot a-beta(1) = 2a cot a-1 > .92, kap(s) <= .325/cos .325 < .344, rho(0,x) <= rho(0,1) = 2T/(1+T^2) < .32 with T = tan .1625, so the last term is < .344*.33 < .12. Hence d_s log F < 0. (If x = 0, F = 1/s.)

**2.3 All zeros at 1.** *If q in H_Lambda has a zero of order m at 1, then |q(x)| >= |q(0)|(1-x)^m on [0,1].* By (Q4) these q form a one-dimensional space; the divided difference of lambda -> e^{i lambda(x-1)} over Lambda is one of them, and by Hermite-Genocchi q(x) = c(x-1)^m ph(x-1), ph(z) = int e^{iz lambda.th}dth over the simplex, normalised to ph(0) = 1. As |ph(-u)| = |ph(u)|, we need: |ph| decreases on [0,1].
By (Q4) q has no zero other than 1 in |Re z-1| < l, so U(u,v) = log|ph(u+iv)| is harmonic in |u| < l; it is even in u. Since |ph(u+iv)| <= int e^{-v lambda.th}dth = ph(iv): N(u,v) := U(0,v)-U(u,v) >= 0. Let 2 < l' < l, b = l'/2. On |u| <= l': U <= C(1+|v|), and by Harnack in discs around (0,v) also U >= -C(1+|v|). So U(u,.) = p_u * U(l',.), p_u the Poisson kernel with Fourier transform cosh(u w)/cosh(l'w). For 0 < u < b the functions
k_1(y) = sin(pi u/b)/(2b(cosh(pi y/b)+cos(pi u/b))), k_2(y) = (pi/4b^2)/cosh^2(pi y/2b)
are positive with the transforms sinh(u w)/sinh(b w), w/sinh(b w). So K := k_1*k_2/2 > 0 has the transform w sinh(u w)/(2 sinh^2(b w)) = w sinh(u w)/(cosh(l'w)-1), and K^(p_0^-1) = -w sinh(u w)/cosh(l'w) = -d_u p_u^. All kernels decay exponentially, U(l',.) grows linearly; hence
-d_u U(u,.) = K*(p_0*U(l',.)-U(l',.)) = K*N(l',.) >= 0 for 0 < u < b, and b > 1. []
(This step needs only h < pi/2.)

**2.4 Proof of (i).** All zeros of q in Omega are t_1,...,t_m, so q(0) != 0. The quotient |q(x)|/(|q(0)| prod|x-t_k|) (continuously extended) does not increase if one t_k moves to 1 (2.2, other zeros fixed in (0,1]). After m moves all zeros are at 1, and the quotient is >= 1 by 2.3. []

**2.5 Proof of (ii).** Let A = {p in H_Lambda : p(0) = 1}, D(p) = -int log|p|dw_E. For p != 0 the integral is finite and continuous in p: locally p = prod(x-z_j).(zero-free factor), the z_j depend continuously on p, and w_E has a density in L^{3/2} (it is O(dist^{-1/2}) at the end points, where G = -1 or 1 simply). If p_k in A, |p_k| -> oo, then D(p_k) = -log|p_k|-int log|p_k/|p_k||dw_E -> -oo. So D has a maximum on A; among the maximum points choose p_0 with the largest number j of zeros in E (with multiplicities). Suppose j < m. There is r in H_Lambda, r != 0, with these j zeros and r(0) = 0 (j+1 <= m conditions). Write p_0 = om P, r = om R, om the polynomial of the j zeros, P != 0 on E. On O = {z in C : P+zR != 0 on E}, an open set containing 0, D(p_0+zr) is harmonic, so it is constant on the component O_1 of 0. R is not 0 on E, so O != C, and O_1 has a finite boundary point z_1; P+z_1R has a zero in E. By continuity p_0+z_1r in A is a maximum point with j+1 zeros in E: contradiction. So p_0 has m zeros t_k in E, none is 0, and by (i) and (Q1)
D(p) <= D(p_0) <= -sum int log|x-t_k|dw_E(x) <= m log(4/|E|). []

**2.6 Proof of (iii)**, and a general remark used later. *(2.4) If L > 0, m >= 1 and D_E(p;0) <= m log(L/|E|)+R for all E in Efin and all p in a class of functions on [0,1] (real analytic, not 0), and if the class is closed under x -> 1-x and under rescaling of a subinterval with end point x_0 to [0,1], then sup_I|p| <= (L|I|/|E|)^m e^R sup_E|p| for measurable E in I = [0,1], |E| > 0.* Let |p(x_0)| = max_I|p|, M = sup_E|p|. The point x_0 divides I into I_+, I_- (one may be a point) and E into E_+, E_-; as |E| = |E_+|+|E_-| and |I| = |I_+|+|I_-|, one of them has |I_+|/|E_+| <= |I|/|E|. The set {x in I_+ : |p(x)| <= M} contains E_+ up to nothing, and |p|^2 is real analytic: so it is a finite union of closed intervals and points (or I_+). Let E' be the union of its intervals of positive length: |E'| >= |E_+|, |p| <= M on E'. After an affine map x_0 = 0, I_+ = [0,1]:
log|p(x_0)| <= int log|p|dw_{E'}+m log(L|I_+|/|E'|)+R <= log M+m log(L|I|/|E|)+R. []
For (iii) the class is the union of all H_Lambda with m+1 elements and gaps <= .65 (for the interval [0,1]); rescaling I_+ to [0,1] multiplies the gaps by |I_+| <= 1, x -> 1-x changes Lambda to -Lambda. So (iii) follows from (ii) with L = 4, R = 0. For an interval I scale to |I| = 1. **Theorem C is PROVED.**

## 3. Proposition B
Notation: c_0(d) := (1+d)arcosh(1/d)-sqrt(1-d^2) = int_0^{1-d} (1-s)ds/sqrt(s^2+2ds) (put s = d(g-1)). C, C_0 = absolute constants.

**3.1 Reduction.** Let lambda_-, lambda_+ be the extreme frequencies. (p'/p-i lambda_-)-(p'/p-i lambda_+) = iS at b, so one of the two numbers has modulus >= S/2: this is |p~(b)| >= (S/2)|p(b)|. Hence D_E(p;b)-D_E(p~;b) <= log(2/S)+int log|p~/p|dw_E, and it is enough to show, for BOTH choices of lambda,
int log|p'/p-i lambda|dw_E <= log S+c_0(|E|)+eta for all E in Efin, if S >= K(eta)m. (3.1)
Passing to the conjugate of p on R exchanges lambda_- and lambda_+; so let lambda = lambda_+, and after multiplication by an exponential lambda_- = 0, lambda_+ = S.

**3.2 The outer function.** p is of polynomial growth in H (frequencies >= 0). Let O be the outer function in H with |O| = |p| on R: log O(z) = (i/pi) int (1/(z-t)+t/(1+t^2))log|p(t)|dt. Then p = O I, and p#(z) := e^{iSz} conj(p(conj z)) (frequencies in [0,S], |p#| = |p| on R) is p# = c O I#, with inner functions I, I#. O is analytic across R off the real zeros of p, and near a real zero x_0 of order k, O = (z-x_0)^k.(analytic, nonzero). At real t with p(t) != 0 put a = Im p'/p, o = Im O'/O. Since |I| <= 1 in H and |I| = 1 on R, I'/I = i beta with beta >= 0; so a >= o, and in the same way S-a = Im p#'/p# >= o. Also Re p'/p = (log|p|)' = Re O'/O. Put
h := 1+(i/S)O'/O = (i/S)(O'/O-iS), so Re h = 1-o/S, |Im h| = |Re O'/O|/S.
*(a) On R: o <= S/2, i.e. Re h >= 1/2, and |p'/p-iS| <= S|h|.* The first from 2o <= a+(S-a). For the second: a-S >= o-S = -S Re h, and a-S <= -o <= S-o = S Re h.
*(b) Re h >= 1/2 in H.* For tau > 0, log O(z+tau)-log O(z) has the real part = Poisson integral of log|p(t+tau)|-log|p(t)| in L^2(dt/(1+t^2)); so its imaginary part v is the Poisson integral of its boundary values, and these are int_t^{t+tau} o ds - pi.(number of zeros of p in (t,t+tau)) <= S tau/2 for almost all t. So v <= S tau/2 in H; divide by tau -> 0: Im O'/O <= S/2 in H.
*(c) |h(z)-1| <= C_0 m/(S Im z) in H.* We have (log O)'(z) = -(i/pi) int (log|p(t)|-c)/(z-t)^2 dt for every constant c. Let z = x+iy, J_k = [x-2^k y,x+2^k y], M_k = sup_{J_k}|p|, c = log M_0. By (Q2) |{t in J_k : |p| < e^{-ms}M_k}| <= 316e^{-s}|J_k|, so int_{J_k} log(M_k/|p|) <= 7m|J_k|, and M_0 <= M_k <= (316.2^k)^m M_0. So int_{J_k}|log|p|-c| <= (13+k)m|J_k|, and summation over J_k minus J_{k-1}, where |z-t| >= 2^{k-1}y, gives |(log O)'(z)| <= C_0m/y.

**3.3 The function omega.** Put kap = C_0m/S <= C_0/K, eps = kap^{1/3}; K is so large that eps <= 1/16. By (b), om := 1-1/h maps H into the closed unit disc; h = 1/(1-om), and |om(z)| <= |h-1|/|h| <= 2kap/Im z by (c). L := log h = -log(1-om) = u+iv, |v| <= pi/2, u >= -log 2; L is continuous up to R except for logarithmic singularities at the real zeros of p (locally finitely many). Size of L: |L(z)| <= 4kap/y for y = Im z >= 4kap (there |om| <= 1/2); for y < 4kap the Schwarz-Pick lemma between x+iy and x+4i kap gives 1-|om(z)| >= y/(12kap), so |u| <= log(12kap/y).
*(d)* |int_a^{a+x} v dt| <= 21kap(1+log^+(x/kap)) and <= pi x/2; hence <= C_2(kap x)^{1/2}. Proof: Cauchy's theorem for L in the rectangle over [a,a+x] of height Y = max(x,4kap): the integral equals int v(t+iY)dt+int_0^Y (u(a+is)-u(a+x+is))ds, at most 4kap+2(4kap(1+log 3)+4kap log^+(x/4kap)).
*(e) Majorisation.* Let J_1 = [-eps,1+eps]. For 0 <= s <= pi/2: int_{J_1}(|v|-s)^+dt <= A(pi/2-s)^2/pi, A <= 1+20eps. Proof: Psi(v) = (|v|-s)^+ is convex, so sig(zeta) = Psi(-arg(1-zeta)) is subharmonic and bounded in the unit disc, continuous on the closed disc without 1. Let U be the Poisson integral of its boundary values; U >= sig. U o om is bounded and harmonic in H with boundary values U(om(t)) >= Psi(v(t)) a.e.; so for z in H: int Psi(v(t))P_z(t)dt <= U(om(z)) <= (1+4|om(z)|)U(0) if |om(z)| <= 1/2, and U(0) = (pi/2-s)^2/pi, because arg(1-e^{i th}) = (th-pi)/2 is uniformly distributed on (-pi/2,pi/2). Take Im z = Y = kap^{2/3}, |om| <= 2eps, and integrate over Re z in [-2eps,1+2eps]: for t in J_1 the integral of P_z(t) is >= 1-Y/eps = 1-eps. So A = (1+4eps)(1+8eps)/(1-eps).

**3.4 The integral.** W(z) := 1/(pi e sqrt(1-G(z)^2)) is analytic in H; on R: Re W dt = dw_E, W real on E, and off E W = i sign(G)/(pi e sqrt(G^2-1)); W = O(1/z) at infinity. By 3.3 the integral of |L||dz| over the half circle |z| = R is O(kap log(R/kap)), so Cauchy's theorem gives int_{-R}^{R} LW dt -> 0 (the singularities on R are integrable), and the real part is
int u dw_E = lim_{R->inf} int_{[-R,R] minus E} v Im W dt. (3.2)
By Boole's identity in (Q1), |{t not in E : |G(t)| < 1+x}| = 2ex = dx, d = |E|: the decreasing rearrangement of |Im W| on R minus E is psi(tau) = (2/pi)(tau^2+2d tau)^{-1/2}.
*Part J_1 minus E* (measure T = 1+2eps-d <= A). By (e) and int_0^tau f* = min_s(s tau+int(f-s)^+) we have int_0^tau |v|* <= int_0^tau V_A, V_A(tau) = (pi/2)(1-tau/A), for tau <= A. So by the inequalities of Hardy-Littlewood and Hardy (psi decreasing)
int_{J_1 minus E}|v||Im W| <= int_0^T |v|*psi <= int_0^T (1-tau/A)(tau^2+2d tau)^{-1/2}dtau <= c_0(d)+(1-1/A)+int_{1-d}^{1-d+2eps}tau^{-1/2}dtau <= c_0(d)+20eps+2(2eps)^{1/2},
since tau+2d >= 1 for tau >= 1-d.
*Part t > 1+eps.* There Im W =: psi_1(t) > 0 decreases (G increases, G > 1), and psi_1(1+s) <= psi(s) <= 2/(pi s). Integration by parts with (d), V(x) = int_{1+eps}^{1+eps+x}v:
|int v psi_1| <= C_2 kap^{1/2} int_0^inf x^{1/2}d(-psi_1(1+eps+x)) <= C_2kap^{1/2} int_0^inf x^{-1/2}dx/(pi(eps+x)) = C_2(kap/eps)^{1/2} = C_2 eps.
The part t < -eps is the same. Together with 3.2 (a): int log|p'/p-iS|dw_E <= log S+int u dw_E <= log S+c_0(d)+C_3eps^{1/2}, C_3 absolute. As eps <= (C_0/K)^{1/3}, (3.1) holds with K(eta) = C eta^{-6} (0 < eta <= 1). []

**3.5 The constant.** Put d = 1/cosh t, t >= 0. Then log(4/d)-log 2-c_0(d) = log(2cosh t)-t-t sech t+tanh t = A(t)+B(t), A = tanh t-t sech t, B = log(1+e^{-2t}). B decreases, and A increases: A' = sech t(sech t-1+t tanh t), and sech t-1+t tanh t vanishes at 0 and has the derivative tanh t(1-sech t)+t sech^2 t >= 0. So on [t_j,t_{j+1}]: A+B >= A(t_j)+B(t_{j+1}). For t <= .67: B >= B(.67) = .2325..; for t >= 1.4: A >= A(1.4) = .2344..; on [.67,1.4] with the step .01 the smallest value of A(t_j)+B(t_{j+1}) is .2373.. (73 values, computed with 30 digits). So the constant is <= log(4/d)-.23 (the true minimum of A+B is .23992..). **Proposition B is PROVED**, with K(eta) = C eta^{-6} and for both extreme frequencies in (3.1).

## 4. Theorem E, E1
**4.1 Sums of small order.** *For F in E measurable, w_E(F) <= (|F|/|E|)^{1/2}. If q has order m' >= 0, b in [0,1], q(b) != 0, E in Efin, then D_E(q;b) <= m'(log(4/|E|)+C_5), C_5 = 2+log 79 < 6.4.*
Proof. By (Q1) the image of the Lebesgue measure on E under G is e ds on [-1,1], e = |E|/2, and the density of w_E is 1/(pi e sqrt(1-G^2)). So w_E(F) is at most the arcsine measure of {1-x <= |s| <= 1} with 2ex = |F|, which is (2/pi)arccos(1-x) <= x^{1/2} (arccos(1-x)/x^{1/2} increases to pi/2 at x = 1). By (Q2) |{t in [0,1] : |q(t)| < e^{-m's}|q(b)|}| <= 316e^{-s}; so D_E(q;b) <= m' int_0^inf min(1,(316e^{-s}/|E|)^{1/2})ds = m'(log(316/|E|)+2).

**4.2 The chain.** Let p in H_Lambda, p != 0, have the exact list Lambda_0 = (lambda_{i_0},...,lambda_{i_m}), i_0 < ... < i_m (positions in Lambda), p(b) != 0. If p' - i lambda p is formed with an extreme frequency lambda of the exact list, the exact list loses one copy of lambda and nothing else happens. So the sums p_0 = p, p_1, ... obtained in this way have exact lists Lambda_k = (lambda_{i_r},...,lambda_{i_s}), and B_k := (lambda_{i_r}, lambda_{i_r+1},...,lambda_{i_s}) is a block of Lambda with the same spread, |B_k| >= |Lambda_k|, k+|B_k| <= n.

**4.3 Proof of E1.** Scale to I = [0,1]. K_1 = K(.03) of Proposition B, eta_1 = .015, c_1 = .1. Let b be a maximum point of |p| on I, M = sup_E|p|, E' in Efin the union of the intervals of positive length of {x in I : |p| <= M}, |E'| >= |E|, d = |E'|. As long as |Lambda_k| >= max(2,eta_1n), B_k has spread >= K_1|B_k| >= K_1|Lambda_k|, and Proposition B (for E' and the fixed b) gives p_{k+1} with p_{k+1}(b) != 0 and D(p_k;b) <= D(p_{k+1};b)+log(4/d)-.2. At the end p_k has order m' = 0 (then D = 0) or m' < eta_1n-1 <= eta_1(n-1), and 4.1 applies. So
D_{E'}(p;b) <= (m-m')(log(4/d)-.2)+m'(log(4/d)+6.4) <= (n-1)log(4/d)-.2(n-1)+6.6 m' <= (n-1)(log(4/d)-.1)
(for m < n-1 use log(4/d) > .2). Hence log|p(b)| = int log|p|dw_{E'}+D_{E'}(p;b) <= log M+(n-1)(log(4/|E|)-c_1). **E1 is PROVED.**

**4.4 Two averages.** E in Efin, d = |E|, b in [0,1].
*(a) For every complex t: Phi(t) := int log max(1,|b-t|/|a-t|)dw_E(a) <= log(4/d).* Phi(t) = int (max(log|a-t|,log|b-t|)-log|a-t|)dw_E(a) is subharmonic in t off E, continuous, and -> 0 at infinity. For t in E: |a-t|, |b-t| <= 1, so Phi(t) <= -int log|a-t|dw_E(a) <= log(4/d) by (Q1). Maximum principle.
*(b) Let q have order m and frequencies in [-S,S], 0 < rho <= 1. Then int log max_{|z-a|<=rho}|q(z)| dw_E(a) <= int log|q|dw_E+C_7(m+S)(rho/d)^{1/2}.* Let M_0 = sup_{[0,1]}|q| = |q(x_0)|.
Growth: |q(z)| <= M_0e^{C(m+S)} for |z| <= 6: by (Q2) |q(t)| <= (316(1+2|t|))^mM_0 on R, and for Im z > 0 the function e^{iSz}q(z) has frequencies >= 0, so log|e^{iSz}q(z)| <= int P_z(t)log|q(t)|dt <= log M_0+Cm; the same below. Zeros: z_1,...,z_N in |z| <= 4, N <= m+8(2S)/(2pi) by (Q4). Q = prod(z-z_s); |Q| >= 1 on |z| = 6, so log|q/Q| <= log M_0+C(m+S) in |z| <= 6. H := log M_0+C(m+S)-log|q/Q| is >= 0 and harmonic in |z| < 4, and H(x_0) <= C(m+S)+N log 5; by Harnack |grad H| <= C'(m+S) in |z| <= 2. So for a in [0,1], |z-a| <= rho: log|q(z)| <= log|q(a)|+C'(m+S)rho+sum_s log(1+rho/|a-z_s|). By 4.1, w_E{|a-Re z_s| < y} <= (2y/d)^{1/2}, so
int log(1+rho/|a-z_s|)dw_E(a) <= int_0^inf (2y/d)^{1/2} rho dy/(y(y+rho)) = pi(2rho/d)^{1/2}. Sum over s; rho <= (rho/d)^{1/2}. []

**4.5 The inequality (Q6) with c in the hull of the frequencies.** (Q6) does not say where c is, and the application needs c in (or near) the hull. So I prove the version that is needed:
*Lemma. Let q = sum_{j<=k}P_je^{i mu_jz}, deg P_j = n_j-1, nu = sum n_j, different real mu_j, |mu_j| <= S. There are complex t_1,...,t_{nu-k} such that for real a != b, |a-b| <= 1, a not in {t_s}, 0 < rho <= 1:*
|q(b)| <= (C_6(S+nu)/(k rho))^k max_{|z-a|<=rho}|q(z)| prod_s max(1,|b-t_s|/|a-t_s|). (4.1)
Notation: f_j = P_je^{i mu_jz}, V = span(f_j), v = (f_1,...,f_k)^T, Wr(f_1,...,f_k) = R(z)e^{i sig z}, sig = sum mu_j, R a polynomial of degree nu-k with leading coefficient gam != 0 (Vandermonde), t_s = zeros of R.

*Step 1.* **|det(v(a),v'(a),...,v^{(k-2)}(a),v(b))| <= (|b-a|^{k-1}/(k-1)!)|gam| prod_s max(|a-t_s|,|b-t_s|) for real a, b.** (4.2)
Let a < b (otherwise z -> -z), and sig = 0 (multiply V by an exponential). For 0 <= r <= k put X_r(b,a) = det(v(a),...,v^{(k-r-1)}(a),v(b),...,v^{(r-1)}(b)); X_0 = R(a), X_k = R(b). The Pluecker relation in C^k modulo the k-2 common columns gives, for 1 <= r < k,
X_r d_ad_bX_r-d_aX_r d_bX_r = +-X_{r-1}X_{r+1}. (4.3)
(In detail: x_1 = v^{(k-r-1)}(a), x_2 = v^{(k-r)}(a), y_1 = v^{(r-1)}(b), y_2 = v^{(r)}(b), [x,y] = determinant with the k-2 common columns; X_r = [x_1,y_1], d_aX_r = [x_2,y_1], d_bX_r = [x_1,y_2], d_ad_bX_r = [x_2,y_2] up to a common sign, X_{r-1} = +-[x_1,x_2], X_{r+1} = +-[y_1,y_2].)
Constants: for v = (1,z,...,z^{k-1}/(k-1)!) X_r is invariant under translation and homogeneous, so |X_r| = c_r|b-a|^{r(k-r)}, c_0 = c_k = 1, c_1 = 1/(k-1)!, and (4.3) gives c_{r-1}c_{r+1} = r(k-r)c_r^2; so all c_r > 0. For general V, Taylor's formula v^{(l)}(b) = sum v^{(l+i)}(a)(b-a)^i/i! gives X_r(b,a) = (b-a)^{r(k-r)}Y_r(b,a), Y_r entire, |Y_r(a,a)| = c_r|R(a)|.
*Coordinates.* Fix real x different from all Re t_s. For w = y+i eta in H let a = x+iw, b = x+i conj(w); so b-a = 2eta > 0. Write t_s = x+i om_s; then |a-t_s| = |w-om_s|, |b-t_s| = |w-conj(om_s)|, and max(|a-t_s|,|b-t_s|) = |w-om_s*|, where om_s* is om_s or its conjugate, Im om_s* < 0. So u := log|gam|+sum_s log|w-om_s*| is harmonic in H and continuous on the closure. Put, for 0 <= r <= k,
Sig_r(w) = log|X_r(b,a)|-log(c_r(2eta)^{r(k-r)})-u(w).
Sig_0, Sig_k <= 0. For 1 <= r < k, where X_r != 0: Laplace log|X_r| = 4Re d_w d_{conj w}log X_r = -4Re d_ad_b log X_r >= -4|X_{r-1}X_{r+1}|/|X_r|^2, and Laplace(-log eta) = 1/eta^2; hence
Laplace Sig_r >= (r(k-r)/eta^2)(1-exp(Sig_{r-1}+Sig_{r+1}-2Sig_r)). (4.4)
*Boundary.* For w -> y_0 in R: Sig_r -> log|R(x+iy_0)|-u(y_0) = 0. *Infinity.* X_r is a sum of terms e^{i sig_Jb+i(sig-sig_J)a}.(polynomial in a, b of total degree <= nu-k), sig_J = partial sums of the mu_j; with sig = 0 and b-a real these exponentials have modulus 1. So |X_r| <= C_V(1+|w|)^{nu-k} for eta >= 1, and for eta <= 1 the maximum principle in b on |b-a| = 2 gives |Y_r| <= C_V(1+|w|)^{nu-k}. So each Sig_r is bounded above.
*Maximum principle.* ph(w) = log|w+i|+log(1+eta) is >= 0 on the closed half plane, -> inf at infinity, Laplace ph = -(1+eta)^{-2}. Let e > 0, Sig_r^e = Sig_r-e ph. Suppose sup_{r,w}Sig_r^e > 0. It is attained at some w_0 in H, for some r with 1 <= r < k. There Sig_{r-1}^e+Sig_{r+1}^e-2Sig_r^e <= 0; this combination is the same as without e, so by (4.4) Laplace Sig_r^e(w_0) >= e(1+eta)^{-2} > 0, a contradiction at a maximum. So Sig_r <= e ph for every e > 0: Sig_r <= 0. For y = 0, r = 1 this is (4.2) with (a+b)/2 = x; the exceptional x by continuity. []
(Numerical check of (4.2): 3200 random cases, k = 2, 3, degrees <= 7: largest quotient of the two sides 1.00000.)
*Step 2. Interpolation.* Let R(a) != 0, tau = |b-a| <= 1, PP = prod_s max(1,|b-t_s|/|a-t_s|), M = S+nu. For l < k let e_l in V with e_l^{(i)}(a) = delta_{il} (i < k), N_l = e_l(b). Then q(b) = sum_l N_lq^{(l)}(a). For real mu let Pi(mu) = sum_l N_l(i mu)^l; this is the value at b of the element of V whose first k derivatives at a are those of g = e^{i mu(z-a)}. For mu different from all mu_j apply (4.2) to V+Cg (k+1 functions; R_mu, gam_mu, t_s(mu) in place of R, gam, t_s; again nu-k zeros). In the determinant subtract from the row of g the row of the interpolating element: it becomes (0,...,0,g(b)-Pi(mu)). So
|e^{i mu(b-a)}-Pi(mu)| <= (tau^k/k!)|gam_mu| prod_s max(|a-t_s(mu)|,|b-t_s(mu)|)/|R(a)| = (tau^k/k!) PP e^{L(mu)}, L(mu) = int_l log|R_mu/R|dpi. (4.5)
Here l is the vertical line through (a+b)/2 and pi the harmonic measure of the half plane bounded by l at b (or at a: the same measure); int_l log|z-t|dpi(z) = log max(|a-t|,|b-t|) for every complex t.

*Step 3. L(mu) <= k log(260M/tau) for |mu| <= M.* Let W_r = Wr(f_1..f_r) = R_re^{i sig_rz}, W_r^+ = Wr(f_1..f_r,e^{i mu z}) = R_r^+e^{i(sig_r+mu)z}, h_r = R_r^+/R_r, h_0 = 1, |h_k| = |R_mu/R|. The identity Wr(W_r,W_{r-1}^+) = W_{r-1}W_r^+ gives h_r = h_{r-1}H_r,
H_r = (log W_{r-1}^+)'-(log W_r)' = i(mu-mu_r)+sum 1/(z-t) over the zeros of R_{r-1}^+ - sum 1/(z-t) over the zeros of R_r: at most 2nu fractions.
Let g_1 be the sum of 1/(z-t) over a set of n_1 of these zeros, all with the same sign and on the same side of l (or on l). In the half plane on the other side Re g_1 (or Re(-g_1)) > 0; so g_1^{1/2} has argument at most pi/4 in modulus and int_l|g_1|^{1/2}dpi <= 2^{1/2}|g_1(b or a)|^{1/2} <= 2^{1/2}(2n_1/tau)^{1/2}. With the four groups: int_l|H_r|^{1/2}dpi <= |mu-mu_r|^{1/2}+8(2nu/tau)^{1/2}, and by Jensen int_l log|H_r|dpi <= 2log(...) <= log(2|mu-mu_r|+256nu/tau) <= log(260M/tau). Sum over r <= k.

*Step 4. End.* By (4.5), for real |mu| <= M (all, by continuity): |Pi(mu)| <= 1+PP(260M)^k/k! <= 2PP(260M)^k/k! (k <= nu <= M). The coefficients of a polynomial of degree < k bounded by 1 on [-1,1] have the sum of moduli <= 2 sum_{j<k}(1+2^{1/2})^j <= 2.3^k (Chebyshev expansion). So sum_l|N_l|M^l <= 4PP(780M)^k/k!. By Cauchy |q^{(l)}(a)| <= l! rho^{-l}max_{|z-a|<=rho}|q|, and l! rho^{-l}M^{-l} <= rho^{-k} (l < k <= M). Hence |q(b)| <= 4PP(780M)^k/(k! rho^k) max|q|, and k! >= (k/e)^k gives (4.1), C_6 = 8500. []

**4.6 Few different frequencies.** *Let q have nu terms, k different frequencies, spread S; E in Efin, d = |E|, b in [0,1], q(b) != 0, 0 < rho <= 1. Then*
D_E(q;b) <= (nu-k)log(4/d)+k log(C_6(S+nu)/(k rho))+C_7(nu+S)(rho/d)^{1/2}. (4.6)
Proof: multiply q by an exponential so that all |mu_j| <= S; take the logarithm of (4.1), integrate over a with dw_E, use 4.4 (a) for each t_s and 4.4 (b). []

**4.7 Clusters.** *Let del_1, eps in (0,1), K' >= 1, r in N. There are sig_0 = sig_0(r,eps,del_1,K') > 0 and n_0(r,eps,del_1,K') such that for n >= n_0: let q have the exact list L, eps n <= nu = |L| <= n, spread <= K'n, and let r closed intervals of length <= sig_0n contain all elements of L except a sublist X, |X| <= k_0n, k_0 <= 1. Let d = |E| >= del_1, b in [0,1], q(b) != 0. Then D_E(q;b) <= 1+eps n, or there is q^ with q^(b) != 0, at most r+k_0n different frequencies, at most nu+r+(eps/log(4/del_1))n terms, spread <= K'n and D_E(q;b) <= D_E(q^;b)+1+eps n.*
(a) *Scales.* Put th = eps/(r log(4/del_1)), 1 = sig_r > sig_{r-1} > ... > sig_0 with (24sig_i/sig_{i+1})^{th} = sig_{i+1}/(C_9e^{A+1}); A = A(eps,del_1) >= 1 and the absolute C_9 >= 24 are chosen below. *There are i < r and at most r-i closed intervals J_1, J_2, ... of length <= 3sig_in, with mutual distances > sig_{i+1}n, containing all elements of L outside X.* Start with i = 0 and the given intervals. If at stage i two intervals have a distance <= sig_{i+1}n, replace them by their hull, of length <= 6sig_in+sig_{i+1}n <= 3sig_{i+1}n, and go to stage i+1; at stage r-1 one interval is left. Fix this i, sig := sig_{i+1}, h := sig n/4. Intervals without elements of L are dropped; let c_j in J_j be the centre of the hull of the elements of L in J_j.
(b) *Transform.* B(z) = i int_0^inf e^{-izx}q(x)dx (Im z < 0) is rational: B = N/prod_{lam in L}(z-lam), deg N < nu, and q(x) = (1/2pi i) int e^{izx}B(z)dz over a contour around L. For Im z > 0, B(z) = -i int_{-inf}^0 e^{-izx}q(x)dx. Let M_q = sup_{[0,1]}|q|. For h/2 <= |Im z| <= h: |B(z)| <= (C/sig)^nM_q. In fact by (Q2) |q(x)| <= (316(1+2|x|))^{nu-1}M_q; with h_1 = |Im z| and s^m <= m!e^s for s = h_1(1+2x)/4: int_0^inf e^{-h_1x}(1+2x)^mdx <= m!(4/h_1)^me^{h_1/4}(2/h_1), and m! <= n^m, h_1 >= sig n/8.
(c) *Contours.* For each j and each side of J_j choose a real point x at a distance between h and 2h from J_j with sum_{lam in X}log(1+h/|x-lam|) <= 2|X|; it exists, because the average of log(1+h/|x-lam|) over an interval of length h is <= int_{-1/2}^{1/2}log(1+1/|u|)du < 2. Gam_j := boundary of the rectangle with these two points on its vertical sides and height |Im z| <= h. The rectangles are disjoint. *On Gam_j: |B| <= (C/sig)^nM_q.* On the horizontal sides this is (b). On a vertical side z = x+iy, |y| <= h: by Chebyshev's inequality |N(x+iy)| <= 14^n max over h/2 <= y' <= h of |N(x+iy')| <= (C/sig)^nM_q prod_L(|x-lam|+h), and |B(x+iy)| <= |N(x+iy)|/prod_L|x-lam|; the quotient of the products is <= 2^ne^{2|X|}, since |x-lam| >= h for lam in the J's.
(d) *Collapsing the clusters.* Let L_j = elements of L in J_j, n_j = |L_j|, P_j(z) = prod_{L_j}(z-lam), t = 12sig_i/sig_{i+1}; |lam-c_j| <= 3sig_in = th', |z-c_j| >= h on Gam_j, th'/h = t. Expand 1/P_j(z) = sum_{l>=0}h_l(z-c_j)^{-n_j-l}, |h_l| <= binom(n_j+l-1,l)(3sig_in)^l, and let T_j be the partial sum over l < l_0 := ceil(th n). Put q_j(x) = (1/2pi i)int_{Gam_j}e^{izx}B(z)dz, q^_j(x) = (1/2pi i)int_{Gam_j}e^{izx}B(z)P_j(z)T_j(z)dz, q^ = q-sum_j(q_j-q^_j). B P_j has inside Gam_j poles only at elements of X. So by residues q^_j belongs to the list (c_j with multiplicity n_j+l_0-1) + (elements of X inside Gam_j), and q-sum q_j to the elements of X outside all Gam_j. So q^ has at most r+|X| different frequencies, at most nu+r(l_0-1) <= nu+r th n terms, and its spread is at most that of L.
*Error.* 2t = 24sig_i/sig_{i+1} < 1/24 (as th < 1). On Gam_j |1-P_jT_j| <= (1+t)^n sum_{l>=l_0}2^{n+l}t^l <= 2.4^n(2t)^{th n}. |e^{izx}| <= e^h on [0,1], the length of Gam_j is <= 4n. With (c):
sup_{[0,1]}|q-q^| <= rn(C_9/sig_{i+1})^n(24sig_i/sig_{i+1})^{th n}M_q = rn e^{-(A+1)n}M_q <= e^{-An}M_q for n >= n_0(r); this defines C_9.
(e) *Comparison.* By the proof of 4.1 int log(M_q/|q|)dw_E <= n(log(4/del_1)+6.4) =: nA_0. If |q(b)| <= 2e^{-An/2}M_q, then D_E(q;b) <= log 2-An/2+nA_0 <= 1 if A >= 2A_0. Otherwise |q-q^| <= |q(b)|/2 on [0,1], so |q^(b)| >= |q(b)|/2, and int log|q^|dw_E <= int log|q|dw_E+int log(1+e^{-An}M_q/|q|)dw_E. With m = nu-1, F_s = {|q| < e^{-ms}M_q}, w_E(F_s) <= (316e^{-s}/del_1)^{1/2} and s_0 = An/(2m) >= A/2 the last integral is at most
e^{-An/2}+(log 2+ms_0)w_E(F_{s_0})+m int_{s_0}^inf w_E(F_s)ds <= e^{-An/2}+(1+A/2+2)n(316/del_1)^{1/2}e^{-A/4} <= eps n, if A = A(eps,del_1) is large. []

**4.8 Proof of Theorem E.** Scale to I = [0,1]. Let p != 0, M = sup_E|p|, E' the union of the intervals of positive length of {|p| <= M} in I, |E'| >= |E| >= del_0, |p(x_0)| = sup_I|p|.
*One-sided position.* Let e' = eps del_0/8. If one of [0,x_0], [x_0,1] is shorter than e', let I_1 be the other one; if not, let I_1 be one with |E' cut I_1|/|I_1| >= |E'|. Then |I_1| >= e' and d := |E' cut I_1|/|I_1| >= |E'|(1-eps/8), so log(4/d) <= log(4/|E|)+eps/4, d >= del_1 := del_0/2. Map I_1 to [0,1] by an affine map, x_0 -> 0; E_1 in Efin is the image of E' cut I_1, |E_1| = d. The list becomes +-|I_1|Lambda.
*Constants.* K_B = K(.03) >= 1 (Proposition B), K = K_B/e'; rho in (0,1] with 3C_7(1+K_B)(rho/del_1)^{1/2} <= eps; k_0 := kappa_0 <= 1/2 with 2kappa_0 log(C_6(K_B+3)/(2kappa_0 rho)) <= eps; kappa_1(q) = sig_0(q,eps,del_1,K_B) of 4.7. All depend only on del_0, eps (and q). In the new position (W) gives spread(B) >= K_B|B|, (G) gaps <= .65, (F) is unchanged, and in (A) the intervals have length <= kappa_1(q)n.
By 4.6 and the choice of rho, kappa_0: *a sum q with at most 3n terms, at most 2kappa_0n different frequencies and spread <= K_Bn has D(q;0) <= (nu(q)-1)log(4/d)+2eps n.* (4.7) (k log(X/k) increases for k <= X/e.)
*Chain.* Use 4.2 with b = 0 and E_1. As long as |Lambda_k| >= eps n and spread(B_k) >= K_B|B_k|, Proposition B gives D(p_k;0) <= D(p_{k+1};0)+log(4/d)-.2 (for n >= 2/eps the order of p_k is >= 1). Let k be the first index where this stops. Recall k+|Lambda_k| <= k+|B_k| <= n. It remains to bound D(p_k;0).
(1) |Lambda_k| < eps n: by 4.1 D(p_k;0) <= (|Lambda_k|-1)log(4/d)+6.4eps n.
(2) |Lambda_k| >= eps n, spread(B_k) < K_B|B_k| <= K_Bn. As |B_k| >= eps n, B_k has (G), (F) or (A).
 (G): p_k is in H_{B_k}; Theorem C (ii): D(p_k;0) <= (|B_k|-1)log(4/d).
 (F): (4.7) for q = p_k.
 (A): 4.7 for q = p_k, L = Lambda_k, K' = K_B, r = q (the number of intervals), X = the elements of Lambda_k outside the intervals. Either D(p_k;0) <= 1+eps n, or D(p_k;0) <= D(q^;0)+1+eps n, where q^ has at most r+kappa_0n <= 2kappa_0n different frequencies (n >= q_max/kappa_0) and nu(q^) <= |Lambda_k|+r+eps n/log(4/del_1) <= 3n terms. By (4.7), as log(4/d) <= log(4/del_1), D(p_k;0) <= (|Lambda_k|-1)log(4/d)+4eps n+1+r log(4/del_1).
For n >= n_0(del_0,eps,q_max) all cases give D_{E_1}(p;0) <= (n-1)log(4/d)+7eps n. As |p| <= M on E' this is
log|p(x_0)| <= log M+(n-1)log(4/|E|)+8eps n. **Theorem E is PROVED**, C = 8. It uses Proposition B, Theorem C (ii), 4.1, 4.4-4.7 and (Q1), (Q2), (Q4); (Q6) itself is replaced by (4.1).

## 5. Theorem F
Let mu_j be the gaps of Lambda. Divide every gap mu_j > 0 into ceil(mu_j|I|/2.19) equal parts; this inserts max(0,ceil(mu_j|I|/2.19)-1) numbers in the gap, N in total. The new list Lambda' has n' = n+N elements, all gaps <= 2.19/|I|, and H_Lambda is contained in H_Lambda'. Apply (Q7) to p as an element of H_Lambda': sup_I|p| <= n' max |q(x)|/sup_J|q| sup_E|p|, where q in H_Lambda' and J in I is an interval with |J| >= |E|, x in I. (Q3) for the pair J in I and the order <= n'-1 of q (P_k(y) increases in k for y >= 1) gives |q(x)| <= n'P_{n'-1}(2|I|/|J|-1)sup_J|q| <= n'P_{n'-1}(2/delta-1)sup_J|q|. Finally Laplace's integral P_k(cosh t) = (1/pi)int_0^pi (cosh t+sinh t cos f)^k df <= e^{kt}. So sup_I|p| <= n'^2e^{(n'-1)g(delta)}sup_E|p|. **Theorem F is PROVED.**

## 6. Theorem G
*Result (stronger than claimed):* if eps = |I minus E|/|I| <= 1/30, then sup_I|p| <= n exp(6(n-1)eps^{1/2}+7.5 eps S|I|)sup_E|p|.

Let I = [0,1], frequencies in [-S/2,S/2] (multiply by an exponential), M = sup_E|p| > 0, M* = sup_I|p| = |p(x_0)|. Replace E by E_1 = union of the intervals of positive length of {x in I : |p| <= M}; |I minus E_1| <= eps. g_I, g_{E_1}: Green functions of the complements of I, E_1 with pole at infinity; g_I <= g_{E_1}; g_I(t) = arcosh|2t-1| for real t outside I.

**6.1 Growth.** |p(z)| <= nM* exp(S|Im z|/2+(n-1)g_I(z)) for all complex z. For real t outside I, (Q3) for I and the hull of I and t together with P_k(cosh s) <= e^{ks} gives |p(t)| <= nM*e^{(n-1)g_I(t)}. For Im z > 0, e^{iSz/2}p(z) has frequencies >= 0, so log|e^{iSz/2}p(z)| <= int P_z(t)log|p(t)|dt (Poisson kernel), and g_I, harmonic in H, continuous on the closure and O(log|z|), is the Poisson integral of its boundary values. The lower half plane is the same.

**6.2** *g_{E_1} <= 3eps^{1/2} on I.* Theorem F for the list with n equal elements (N = 0; polynomials) applied to powers of polynomials gives |P(x)| <= e^{g(delta)deg P}sup_{E_1}|P|, delta = 1-eps, hence g_{E_1}(x) <= g(delta) (g_{E_1}(x) = sup of log(|P(x)|/sup_{E_1}|P|)/deg P). And g(delta) = arcosh(1+2eps/(1-eps)) <= 2(eps/(1-eps))^{1/2}.

**6.3** *Let D = D(x_0,R), R = 15eps <= 1/2. The harmonic measure of the circle in D minus E_1 at x_0 is <= 1/2.* One of [x_0,x_0+R], [x_0-R,x_0] is in I. After scaling: D = unit disc, x_0 = 0, F = part of E_1 in [0,1], |F| >= 1-1/15. Let U(z) = int_F log|(1-zt)/(z-t)|dt; U = 0 on the circle, U is harmonic off F; so the harmonic measure of F at 0 is >= U(0)/sup U, sup U = sup over [0,1]. For x in [0,1]: U(x) <= int_0^1 log(1/|x-t|)dt+int_0^1 log(1-xt)dt <= 1-x log x-(1-x)log(1-x)-x/2 < 1.475. (Maximum at x = 1/(1+e^{1/2}).) And U(0) >= int_{1/15}^1 log(1/t)dt = 1-(1+log 15)/15 > .752. The quotient is > .509.

**6.4 End.** u = log|p|-log M-(n-1)g_{E_1} is subharmonic off E_1, <= 0 on E_1, and by 6.1 u <= log(nM*/M)+S|Im z|/2 everywhere. In D: |Im z| <= R. So u(x_0) <= (1/2)(log(nM*/M)+SR/2), i.e.
log(M*/M) <= 3(n-1)eps^{1/2}+(1/2)log n+(1/2)log(M*/M)+15 eps S/4. Multiply by 2. **Theorem G is PROVED**, with n instead of n^4, c = 1/30, C = 7.5.

## 7. Remarks
1. *Claims not in my sheet.* The order of work names E2; the statements file has no claim E2. If it is needed, send me the statement.
2. *(Q6).* As written ("a real c") it cannot be used in Theorem E: for c far outside the hull of the frequencies the right-hand side is arbitrarily large. The text should say where c is. Section 4.5 proves the version that is needed, with the constant (8500(S+nu)/(k rho))^k and no c (all |mu_j| <= S).
3. *Numerical test of C (i)* with 60 digits: 500 lists with gaps <= .65, m <= 5, clustered and spread zeros in (0,1], x on a grid: smallest value of |q(x)|/(|q(0)|prod|x-t_k|) is 1.0042. (A first test in double precision gave small numbers; this was round-off.)
4. *Numerical test of B:* p = sin(pi N x), N = 5, 20, 60, E = N-1 intervals around the zeros with equal or random lengths, |E| = .02, .1, .3, .7: int log|p'/p-iS|dw_E-log S is always below c_0(|E|) (largest value 1.836 against 2.298 for |E| = .1).
5. *Stronger than claimed:* G with n instead of n^4; B for both extreme frequencies in (3.1) and K(eta) = C eta^{-6}; E with C = 8; E1 with c_1 = .1, eta_1 = .015.
6. *Further tests.* B on superlevel sets of |p'/p-i lambda| (160 cases, m <= 3, S = 100, 250, complex zeros): int log|p'/p-i lambda|dw_E-log S-c_0(|E|) <= -.309. The bound |X_r| <= c_r|b-a|^{r(k-r)}|gam| prod_s max(|a-t_s|,|b-t_s|) of 4.5 with 40 digits (k = 3, 4, all r, 2880 pairs): largest quotient .99999.
7. *Not checked:* the literature statements behind (Q1)-(Q5), (Q7), which the sheet allows to quote; the values of the absolute constants C_1,...,C_9 beyond what is written.

Level 1 (statements only; nothing else on the target was opened). Finished 2026-12-30 05:49 PT.
