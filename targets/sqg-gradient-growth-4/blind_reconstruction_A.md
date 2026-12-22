Curated by Paata Ivanisvili

# Blind reconstruction A — N165, target sqg-gradient-growth-4 (critical SQG, G(M) >= c M^alpha for every alpha < 2/3)

22 December 2026. Level 1: the hints file was not opened. Statements file md5 0bfa8aed15151d4103b0da3bb9250c80.

## Verdict table

| Statement | Verdict | Where |
|---|---|---|
| 1 (G_T and G_R >= c_alpha M^alpha, alpha < 2/3) | VALID (follows from Statement 2) | Section 1 |
| 2 (viscosity form, kappa^(-2/3+10 eps), time <= log(1/kappa)) | VALID, by an own proof written down in Sections 2-8 | Sections 2-8 |
| Optional (natural limit) | 2/3 for this method, two independent reasons | Section 9 |

Status of the proof: every step is written with its reason, but it was found and written in one session and has had no second reading. The places that a reader should check first are listed in Section 10. No correction to the statements is needed.

## 0. Notation and parameters

l = log(1/kappa). Lambda f(x) = int (f(x)-f(x+z)) k3(z) dz (principal value), k3(z) = 1/(2 pi |z|^3), and int_{|z|>s} k3 = 1/s. v[f] = grad^perp Lambda^{-1} f = p.v. k*f, k = grad^perp q, q(z) = 1/(2 pi |z|) (plus smooth periodic corrections); k is odd. Truncated kernel: k^tr = grad^perp q^tr, q^tr = min(q, 1/(2 pi kappa^2)), so k^tr = k for |z| > kappa^2 and 0 otherwise; v^tr[f] = k^tr * f. S = sin x1 sin x2.

Fix eps in (0,1/500], nu = eps/1000, and
 a = kappa^{1/3-4 eps}, r = kappa^{-2 nu} a, b = kappa^{-nu} a, e^{sigma T} = kappa^{-2/3+9 eps}, h(t) = r e^{-sigma t}, K0 = kappa^{-2/3+10 eps},
where sigma in [0.9,1.1] is the strain of the base flow (Section 2). So
 (P1) a^2 e^{sigma T} = kappa^{eps}; (P2) h(T) = kappa^{1-13 eps-2 nu}; (P3) a/h(T) = kappa^{2 nu} kappa^{-2/3+9 eps} >> K0; (P4) T <= l.
C, c are absolute, C_J may depend on eps; kappa is small. **Hypothesis for contradiction:** |grad Theta(t)| <= K0 for 0 <= t <= T.

## 1. Statement 2 implies Statement 1

Let alpha < 2/3 and 2/3-10 eps > alpha. Put kappa = C/M. theta(x,t) = kappa^{-1}Theta(x,t/kappa) solves (E_1), has the same quotient of Lipschitz norms, ||theta_0|| <= C/kappa = M, and it is not constant. So G_T(M) >= (c/C) kappa^{-2/3+10 eps} >= c' M^alpha. The datum has mean zero, so Known fact (2) gives the same for G_R(M).

## 2. The base flow: a steady state that vanishes near the walls

**Lemma 1.** For small absolute s0 there are g1 (close to sqrt 2) and a smooth psi_* with Lambda psi_* = G(psi_*), G(s) = g1 s (1-phi0(s/s0)), phi0 an even cut-off (1 on [-1,1], 0 off [-2,2], decreasing for s>0). psi_* is odd in x1 and in x2, symmetric in (x1,x2), even about x1 = pi/2 and x2 = pi/2, and close to S in C^1. phi_*(x2) := d_1 psi_*(0,x2) is close to sin in C^1.
*Proof.* In this symmetry class the frequencies are (k1,k2) with k1, k2 odd; |k| = sqrt 2 occurs only for S, the next value is sqrt 10. Write psi = S + chi, chi orthogonal to S, |chi| <= C s0. With m(s) = s(1-phi0(s/s0)) the condition <G(psi)-sqrt2 psi, S> = 0 fixes g1 = sqrt2 |S|^2/<m(psi),S>. Then chi = (Lambda-sqrt2)^{-1}(G(psi)-sqrt2 psi). The right side is O(s0) in sup norm, and its dependence on chi is supported in {|S| <= C s0}, a set of measure O(s0 log(1/s0)). As (Lambda-sqrt2)^{-1}: L^4 -> L^infty is bounded on the complement of S, this is a contraction. Bootstrapping gives smoothness. grad(G(psi)-sqrt2 psi) is bounded and small in L^4, so chi is small in W^{2,4} and in C^1. On the wall, d_1d_2 chi(0,z) = c int_{y1>0} y1 |y-(0,z)|^{-3} H(y) dy with H = d_2(Lambda chi), |H| <= C|y1|^{1/2} (H contains d_2 psi_* and d_2 chi, which vanish on the wall and are Hoelder 1/2) and H small in L^4; so it is small. QED

Put Theta_* = Lambda psi_* = G(psi_*), U_* = grad^perp psi_*, sigma = phi_*'(0). Then Theta_* = 0 on {|psi_*| <= s0}, a neighbourhood of the walls x1 in pi Z and of the axes x2 in pi Z. All corners are hyperbolic with rate sigma; at the origin U_* = (-sigma x1, sigma x2)+..., at (pi,0) the directions are exchanged.

**Class X:** f odd in x1 and f(x+(pi,pi)) = f(x). It is preserved by (E_kappa). Its frequencies with |k| < 2 span K = {sin x1 sin x2, sin x1 cos x2}, |k| = sqrt 2.

**Lemma 2 (coercivity).** Let Gamma be the Legendre transform of the primitive of G (convex) and F(Theta) = int Gamma(Theta) - (1/2)<Theta,Lambda^{-1}Theta>. For f in X: F(Theta_*+f)-F(Theta_*) >= c|f|_2^2 - C|P_K f|_2^2.
*Proof.* The difference is int B - (1/2)<f,Lambda^{-1}f>, B = Gamma(Theta_*+f)-Gamma(Theta_*)-psi_* f >= 0. G is C-Lipschitz, so B >= c f^2. Moreover Gamma(s) = s^2/(2 g1)+p(s), p even, non-decreasing in |s|, constant for |s| >= 2 g1 s0 and <= C s0^2; so off Z = {|psi_*| <= C' s0} we have B >= (1-e1) f^2/(2 g1), e1 small if C' is large (where p matters, |f| >= (C'-2) g1 s0). On X, Lambda^{-1} <= 1/2 off K, and 1/(2 sqrt2) > 1/4. The part of f on Z contributes to <f,Lambda^{-1}f> at most C|Z|^{1/4}|f|_2^2. Take s0 small. QED

## 3. Data, splitting, control of the core

Datum: Theta_0 = Theta_*+eta_0, eta_0 = a F(x1) g(x2), F odd, F(x+pi) = -F(x), F(x) = f(x/r) for |x| <= r, F = 1 on [r,pi-r], f odd, smooth, non-decreasing from -1 to 1 on [-1,1]; g(x+pi) = -g(x), g = 1 for |x| <= 1. So eta_0 is in X, |eta_0| <= a, |grad eta_0| <= C a/r <= C. Theta_0 is smooth, has mean zero, and is bounded with its gradient by an absolute constant.

Let Theta_c and eta solve the linear equation f_t+u.grad f+kappa Lambda f = 0 with the full velocity u and data Theta_*, eta_0. Then Theta = Theta_c+eta, |eta| <= a, both are in X.

**Lemma 3.** ||Theta_c(t)-Theta_*||_2 <= C a l^2 for t <= T.
*Proof.* Let R sin x1 sin(x2-beta) be the K-part of Theta_c, Theta_*^beta the translate of Theta_* by beta in x2, f = Theta_c-Theta_*^beta, y = |f|_2. As u[Theta_c].grad psi_c = 0, d/dt F(Theta_c) <= kappa|Theta_c|^2 + |<Theta_c, v[eta].grad psi_c>|. The last pairing is zero if Theta_c, psi_c are replaced by Theta_*^beta, psi_*^beta (div v = 0 and Theta_* = G(psi_*)), so it is <= C a y. The same holds for d/dt <Theta_c,psi_c>. f has no sin x1 cos(x2-beta) component. Its component along S^beta is controlled by <Theta_c,psi_c> = const+2<psi_*^beta,f>+O(y^2) and by psi_* - S small. Lemma 2 gives y^2 <= C int_0^t (a y+kappa)+C(int_0^t(a y+kappa))^2+C y^4. By continuity y <= C(a l+(kappa l)^{1/2}) <= C a l. The K-part moves with speed O(y+a+kappa), so |beta| <= C a l^2. QED

**Lemma 4 (the core stays away from the walls).** For t <= T, Theta_c = Theta' + O(kappa l) with int_{|psi_*| <= s0/2} |Theta'| dx <= 4 kappa^{20}.
*Proof.* J = 300 levels suffice here; c0 is a small absolute constant, smaller than the gaps between the levels. Replace Lambda by its part with jumps <= c0; the rest is a source O(kappa). Let Theta' = sum of the four solutions Theta^(i) with data Theta_* 1_{Q_i}, Q_i the cells; each has a sign. Let Phi_j, j <= J, be smooth, equal to 1 outside Q_1, functions of psi_* in Q_1, 1 for psi_* <= s0/2, 0 for psi_* >= 3 s0/4, nested (Phi_{j+1} = 1 near supp Phi_j). mu_j = int Phi_j|Theta^(1)|, mu_j(0) = 0. In mu_j' only u-U_* = v[Theta-Theta_*] matters. At points of supp grad Phi_j: the part from distance > c0 is <= C|Theta-Theta_*|_2 <= C a l^2; the part from |z| < kappa^2 is <= C K0 kappa^2; in the middle part Theta_* = 0, eta and the O(kappa l) part give C a l; the interaction of Theta^(1) with itself is antisymmetrised, kernel C/|x-y|, and is <= C mu_{j+1} sup int_{near}|Theta^(1)(y)|/|x-y| dy <= C(a l^2)^{1/2} mu_{j+1}, because the L^1 norm of Theta^(1) in the zone is at most C|Theta-Theta_*|_2+...; the other Theta^(i) have mass <= kappa^{20} there (bootstrap) and give kappa^{-4}kappa^{20}. The dissipation gives C kappa mu_{j+1}. So mu_j' <= C_J (a l^2)^{1/2} mu_{j+1}, and mu_1 <= (C_J a^{1/2} l^2)^J < kappa^{21} for large J. QED

**Consequence.** Near the walls and axes (|psi_*| <= s0/4)
 (3.1) u = U_*+W+v^tr[eta]+O(kappa l^2+kappa^{4/3}), |u-U_*| <= b,
where W is generated by Theta_c-Theta_* at distance >= c0: it is smooth, all derivatives are <= C a l^2 <= b, and W_1 = 0 at x1 = 0. (kappa^{4/3} >= C K0 kappa^2 is the part |z| < kappa^2 of the kernel, applied to the K0-Lipschitz function Theta.)

## 4. The dissipation as a noise

Let L_t be the symmetric pure jump Levy process with jump measure kappa k3(z)1_{|z|<=a}dz, and Phi_t^w the flow of dX = u(X,t)dt+dL_t (for each w an area-preserving homeomorphism, X-L solves an ODE). Then E[eta_0((Phi_t^w)^{-1}x)] solves f_t+u.grad f+kappa Lambda_{<=a} f = 0 (eta^w(x+L_t,t) is transported by u(x+L_t,t); a jump of L is independent of the past, so the expectation of the change is -kappa Lambda_{<=a} dt). The jumps > a are a source of size 2 kappa. So eta = E[eta^w]+O(kappa l), eta^w = eta_0 o (Phi_t^w)^{-1}. Let tau be the first time at which more than l^2 jumps larger than kappa have occurred or the sum of the jumps <= kappa exceeds kappa^{1-nu}. Then P(tau <= T) <= kappa^{30} (the number of jumps > kappa is Poisson with mean T; exponential martingale bound for the rest). For t < tau all displacements by the noise are <= b. Below E always contains 1_{t<tau}.

## 5. Where the fluid near the origin comes from

X_out(t) = kappa^nu e^{-sigma t/2}; note X_out(T) >= kappa^{-0.4 eps}a >> r. rho0 is a small absolute constant.

**Lemma 5.** Let t < tau, |x1| <= X_out(t), |x2| <= 2 rho0, y = (Phi_t^w)^{-1}(x). Then |y1| <= pi-3r and |y2| <= 1. If x1 >= 3r then y1 > r, if x1 <= -3r then y1 < -r.
*Proof.* Go backwards. Up to an error b in the position (noise) and b in the velocity the motion is that of -U_*. Phase 1 (|x1| <= c): |x2| decreases like e^{-sigma s} down to O(b), |x1| grows at most like C e^{sigma s}(X_out+b) (the corrections to the rate sigma are O(|x2|+x1^2), integrable). So this phase lasts at least s1 = sigma^{-1}log(c/X_out), and at its end |x2| <= C X_out. Phase 2: transit in time O(1). Phase 3 near (pi,0): |x2| <= C e^{sigma(t-s1)}X_out <= C e^{sigma t}X_out^2 = C kappa^{2 nu}, and pi-|x1| >= c e^{-sigma(t-s1)}-Cb >= c e^{-sigma t}/X_out-Cb = c kappa^{-2nu}X_out(t)-Cb >> r. If x1 >= 3r >> b, then x1 increases backwards in Phase 1. QED

So in R = {|x1| < X_out(t), |Y(x2)| < rho0} (Y below), with D_c^w = {label y1 < c}, mu(dc) = (1/(2r)) f'(c/r)dc (a probability on (-r,r)),
 (5.1) eta = a(p-2G)+O(kappa l), G = E int 1_{D_c^w} dmu(c), p = P(t<tau),
and in R: {x1 < -3r} is in D_c^w, {x1 > 3r} is outside. Reflection x1 -> -x1 maps the noise to itself and D_c^w to the complement of D_{-c}; so p-2G is odd in x1.

## 6. Coordinates and reference curves

Y(x2) solves phi_* Y' = sigma Y, Y'(0) = 1, on |x2| <= 3 rho0; w = Y'. Then U_*.grad Y = sigma Y+O(x1^2) and U_*.grad(x1/w) = -sigma x1/w+O(|x1|^3).
u^s = U_*+W+omega2 v^far, v^far = v^tr[eta 1_{R^c}], omega2(x2) = 1 for |Y| <= 7rho0/8, = 0 for |Y| >= 15rho0/16. For |x1| <= X_out/2, |Y| <= 15rho0/16: v^far_1 = 0 at x1 = 0, |grad v^far| <= C a/X_out, |D^2 v^far| <= C a/X_out^2. Put
 b1(t) = C(r+a/X_out(t)) (r >= b; so int_0^T b1 <= kappa^{nu}), B(t) = 1+a kappa^{-2nu}e^{sigma t} (B >= c(1+a/X_out^2)), h1(t) = h(t)+kappa^{1-2nu}.
By (P1) a B(t) <= 2 kappa^{eps-2nu}.
lambda = v^tr_2[a sgn(y1)1_R], lambda_h(x) = omega2 lambda(max(|x1|,h1),x2): |lambda_h| <= C a l, |d_1 lambda_h| <= C a/max(|x1|,h1), |d_2 lambda_h| <= C a.

For each (c,w) the reference curve x1 = gamma(x2,t) = gamma_c^w(x2,t) starts as x1 = c, |Y| <= 2rho0 (the flow is outward there and the noise moves the ends by at most b, so the curve is always defined for |Y| <= rho0), is moved by the velocity u^ref = u^s+(0,theta lambda_h) and is translated by the same jumps of L as the fluid. theta = theta_c^w(t) in {0,1} is defined now. Let q_i(t) = e^{-sigma(t-s_i)}|l_{i,1}| for the jumps l_i > kappa at the times s_i <= t. t is *good* if sum q_i <= C h1, or if the largest q_i is >= C(h1+sum of the others). theta = 1 at good times, 0 at bad times.

**Lemma 6.** Let m = sup|gamma|, Pi = sup|gamma'| (sup over |Y| <= rho0).
(a) m(t) <= C(h1(t)+sum q_i(t)); E m <= C h1; E m^2 <= C(h1^2+kappa a).
(b) Pi(t) <= C int_0^t e^{-1.5 sigma(t-s)}B(s)m(s)ds <= C B(t)(h1+sum q_i(t)); E Pi <= C B h1.
(c) At good times |gamma'| <= C B(|gamma|+h1) pointwise. (d) E[Pi^2 1_{bad}] <= C l^8 B^2 h1^2.
*Proof.* (a) The x1-velocity on the curve is -phi_*'(x2)gamma+O((b1+gamma^2)gamma), and x2 converges backwards exponentially to O(b). The small jumps are absorbed by a shift kappa^{1-nu}. The measure of the q_i has the intensity <= C kappa dq/q^2 on (0,a): first moment kappa l, second moment kappa a. (b) A translation does not change gamma' as a function on the curve. The flow gives (gamma')' = -(2phi_*'+O(b1+|x1|)+(d_1u^ref_2)gamma')gamma'+d_2u^s_1, |d_2u^s_1| <= C B|gamma|. The term d_1 lambda_h gamma'^2 occurs at good times only and is <= C a B|gamma'| by (c). Also m(s) <= C e^{sigma(t-s)}(h1(t)+sum q_i(t)) and B is increasing. (c) If one jump dominates, |gamma| >= c max q_i everywhere; otherwise sum q_i <= C h1. (d) At bad times sum q_i <= C l^4(h1+q_(2)), q_(2) the second largest, and E q_(2)^2 <= C kappa^2 int int_{q'<=q<=a} q'^2 dq dq'/(q^2 q'^2) <= C kappa^2 l. QED ((b) and (c) are proved together by continuity in t.)

## 7. The functional

Let chi_j(Y), 1 <= j <= J, be even, non-increasing in |Y|, 1 for |Y| <= Y_j, 0 for |Y| >= Y_{j+1}, Y_j = rho0(1/2+j/(8J)). E_c = 1_{D_c^w}-1_{x1<gamma_c^w} in R,
 V_j(t) = E int dmu(c) int int chi_j(Y) w^{-1}(x1-gamma_c)E_c dx.
Since (x1-gamma)E_c >= 0, V_j >= 0; V_j(0) = 0; and with beta_c(x2) = int|E_c|dx1
 (7.1) int chi_j beta_c^2 dx2 <= C int int chi_j w^{-1}(x1-gamma_c)E_c dx,
because on each line the integral is smallest if E_c fills an interval around gamma_c. Put Ghat = E int 1_{x1<gamma_c}dmu, G' = G-Ghat = E int E_c dmu, |G'| <= G^abs = E int|E_c|dmu <= 1. E_c and G' vanish for |x1| >= Cr (Lemma 5 and |gamma_c| <= Cr for t < tau); there G and Ghat are equal and constant on each side.

**Proposition 7.** For j <= J-2, with sigma_t = sigma-C_J(b1+l^2 a B),
 V_j' <= -sigma_t V_j + C_J l^2 a B V_{j+2} + s(t)V_{j+2}^{1/2}, s(t) = C_J l^8 (a B h1+kappa^{1-7eps}).

*Proof.* **Transport.** Let Phi = chi_j w^{-1}(x1-gamma). Between jumps d/dt int int Phi E_c = int int E_c(d_t+u.grad)Phi, because D_c moves with u and Phi = 0 on the reference curve. The derivative of chi_j gives E_c(x1-gamma)w^{-1}chi_j'(Y)(sigma Y+O(x1^2+b)) <= 0. By the equations for w and gamma
 (d_t+u.grad)((x1-gamma)/w) = -sigma(1+O(b1))(x1-gamma)/w + w^{-1}[u^near_1(x) - (u^near_2(x)-theta lambda_h(gamma,x2))gamma'],
 u^near = v^tr[eta 1_R]+O(kappa l^2+kappa^{4/3}).
(This is where phi_* w' + phi_*' w = sigma w is used.) The O-term contributes C kappa l^2 V_j^{1/2}.

**Jumps.** A jump z moves D_c and gamma_c together. The new value is int int chi_j(Y(x2+z2))w(x2+z2)^{-1}(x1-gamma)E_c dx. The term linear in z has mean 0. So the jumps contribute at most C_J kappa int_{|z|<=a}|z|^2k3 V_{j+1} = C_J kappa a V_{j+1}. (Paths with t >= tau are dropped; this only decreases V_j.)

**First component.** By (5.1) u^near_1 = v^tr_1[a(p-2Ghat)1_R]-2a v^tr_1[G'1_R]+....
 (i) v^tr_1 = -d_2 q^tr*. Integrating by parts, d_2 Ghat = E int gamma_c' delta(x1-gamma_c), so |v^tr_1[(p-2Ghat)1_R]| <= C l E Pi+C|x1| on supp chi_j; the second term comes from the ends |Y| = rho0 and uses oddness. Contribution: C a l^2 B h1 V_j^{1/2}+C a(V_j+(E m^2)^{1/2}V_j^{1/2}), and a(kappa a)^{1/2} = kappa^{1-6eps}.
 (ii) -2a int int (chi_j/w)G' v^tr_1[G'1_R]. *The kernel is odd.* The part of G' with |Y| < Y_{j+2} gives, after exchanging x and y, half of int int (chi_j/w(x2)-chi_j/w(y2))k^tr_1(x-y)G'(x)G'(y), at most C_J a int int beta(x2)beta(y2)min(kappa^{-2},|x2-y2|^{-1}) <= C_J a l int chi_{j+2}beta^2 <= C_J a l V_{j+2}, beta = int|G'|dx1, by (7.1). The part with |Y| > Y_{j+2} is odd in x1 and gives a velocity C_J r|x1|: a smaller contribution of the same form as in (i).

**Second component, bad times.** |u^near_2| <= C a l, so by Lemma 6(d) at most C a l (E Pi^2 1_bad)^{1/2}V_j^{1/2} <= C l^5 a B h1 V_j^{1/2}.

**Second component, good times.** |gamma'| <= CB(|gamma|+h1). Split u^near_2(x)-lambda_h(gamma,x2) = [v^tr_2[a(p-2Ghat)1_R]-lambda_h](x)+[lambda_h(x)-lambda_h(gamma,x2)]-2a v^tr_2[G'1_R](x).
 (iii) For |x1| >= h1 the first bracket is v^tr_2[a(p-2Ghat-sgn)1_R]. |p-2Ghat-sgn(y1)| <= 2P(sup|gamma_c| >= |y1|)+kappa^{30}, which is <= C h1/|y1| and has integral <= C h1. So the bracket is <= C a l min(1,h1/|x1|). As |gamma| <= |x1|+|x1-gamma|, the contribution is <= C a l B(h1 V_j^{1/2}+V_j).
 (iv) If |x1-gamma| <= (|gamma|+h1)/2, the second bracket is <= C a|x1-gamma|/(|gamma|+h1); otherwise it is <= C a l and |gamma|+h1 <= 2|x1-gamma|. Contribution <= C a l B V_j.
 (v) The last term is at most C a B int int chi_j G^abs(|x1|+h1)|v^tr_2[G'1_R]|dx + C a l B V_j. Weight W = |x1|+h1.
 *Claim 1:* int int chi_j (G^abs)^2 W <= C(V_j+h1 V_j^{1/2}). Indeed at a point x the pairs (c,w) with |gamma_c| >= |x1|/2 have probability <= C h1/|x1|, and for the others |x1||E_c| <= 2|E_c||x1-gamma_c|; so (G^abs)^2|x1| <= C h1 G^abs+2E int|E_c||x1-gamma_c|dmu. Use (7.1) for int int chi_j G^abs <= C V_j^{1/2}.
 *Claim 2:* the norm of v^tr_2 on L^2(W) is <= C l. Decompose into the strips |x1| ~ 2^i h1. The norm from strip i' to strip i in L^2 is <= C 2^{-|i-i'|/2} (for |i-i'| >= 2 the kernel is <= C/|x-y|^2; Schur in x2, Hilbert-Schmidt in x1), and the weights cost at most 2^{(i-i')/2}. There are O(l) strips.
 So for the part |Y| < Y_{j+2} the contribution is <= C l a B(V_{j+2}+h1 V_{j+2}^{1/2}). The part |Y| > Y_{j+2} gives |v^tr_2| <= C_J r and at most C_J a B r(V_j+(E m^2+h1^2)^{1/2}V_j^{1/2}), and a B r(kappa a)^{1/2} <= kappa^{1-6eps}.
Collecting all terms gives the proposition. QED

**Corollary 8.** V_1(t) <= kappa^{eps/2}h(t)^2 for t <= T.
*Proof.* A(t) = int_0^t e^{-sigma(t-s)/2}s(s)ds <= C_J l^9[a r e^{-sigma t/2}+a^2 kappa^{-2nu}r+kappa^{1-2nu}aB(t)+kappa^{1-7eps}]. Divide by h(t) >= h(T) = kappa^{1-13eps-2nu}: the terms are a e^{sigma t/2} <= kappa^{eps/2}, a^2kappa^{-2nu}e^{sigma t} <= kappa^{eps-2nu}, and powers >= kappa^{5eps}. So A <= kappa^{eps/2-nu}h. Also e^{-sigma(t-s)/2}A(s) <= A(t). Start from the trivial bound V_J <= C r^2 and go down: if V_{j+2} <= M^2A^2+delta with M = kappa^{-eps/20}, then V_j(t) <= 2 int e^{-sigma(t-s)}[C_J l^2aBV_{j+2}+sV_{j+2}^{1/2}]ds <= M^2A^2+kappa^{eps/30}delta (use sA delta^{1/2}-type terms: 2A delta^{1/2} <= kappa^{eps/25}delta+kappa^{-eps/25}A^2). With J >= 10^4/eps the delta-part is < kappa^{10}. QED

## 8. End of the proof of Statement 2

Let t = T. E sup|gamma_c| <= C h1(T) <= C h(T), so with a constant C2, Ghat >= 3/4 for x1 <= -2C2 h(T) and Ghat <= 1/4 for x1 >= 2C2 h(T), |Y| <= rho0/2. By (7.1) and Corollary 8 int int_{|Y|<=rho0/2}|G'|dx <= C kappa^{eps/4}h(T). So there are x2 and x1^- in (-3C2h,-2C2h), x1^+ in (2C2h,3C2h) (h = h(T)) with |G'| <= 1/16 at (x1^+-,x2) and |Theta'| <= kappa^5 there (Lemma 4: the exceptional set has measure <= 4 kappa^{15}, much less than h(T)). By (5.1) Theta(x1^+,x2)-Theta(x1^-,x2) >= 2a(1/2-1/8)-C kappa l >= a/2. The distance is <= 6C2 h(T). So
 |grad Theta(T)|_inf >= c a/h(T) = c kappa^{2nu}kappa^{-2/3+9eps} > K0 = kappa^{-2/3+10eps},
a contradiction to the hypothesis. Hence sup_{t<=T}|grad Theta(t)|_inf > kappa^{-2/3+10eps}, and T <= log(1/kappa). This is Statement 2 (with c = 1 and an absolute constant C). QED

## 9. Optional: the natural limit of the method

The front has height a <= r (gradient O(1) at time 0) and thickness r e^{-t}. (1) Dissipation: thickness >= kappa up to small powers, so the gradient is <= a/kappa. (2) Straightness: the first order terms vanish by antisymmetry and by the divergence theorem, V/h^2 <= (a^2 e^{t})^{1+...}; the method stops at e^t = a^{-2}. Both together: a = kappa^{1/3}, gradient kappa^{-2/3}. Reason (2) has a geometric side: oddness forces a second front on the wall x1 = pi, and at the time e^t = a^{-2} it reaches the distance about a from the first one. In the proof only the bound a/X_out for its velocity gradient is used. If one could show that this second front stays smooth along the axis, the method might go further; the bound (1) with a about 1 would then allow exponents up to 1. This last sentence is a guess. A count of exponents (not written out) indicates that the simpler argument without the switch theta and without Claims 1, 2 stops at the exponent 4/7, because of the rare large jumps of the noise.

## 10. Remarks for the reader

- Imported facts, all standard: global smooth solutions (given in the statements file); |theta(t)|_inf <= |theta_0|_inf and the comparison principle for f_t+u.grad f+kappa Lambda f = 0; L^p bounds of the Riesz transforms and of their truncations; Morrey's inequality; for the noise, Poisson tails, the exponential inequality for martingales with bounded jumps, and the first and second moment formulas for Poisson point processes.

- Check first: Lemma 6(b),(c),(d) (the switch theta), Section 7 (v), and the use of oddness in 7(i),(ii).
- Degenerate cases: for kappa = 0 the noise disappears and Sections 5-8 become much shorter (deterministic curves), with the limit e^t = a^{-2} only. For a -> 0 with kappa fixed the statement is empty (a/kappa bounds the gradient).
- The statement is not trivially true: with Known fact (1) alone one gets kappa^{-1/2} up to logarithms.
- The constant C in Statement 2 can be taken absolute; the factor c can be 1.
- Files opened: the rules, the statements file, version 2 of the paper, the sheet N165. Before I had read the rules I listed the names of the files in the target folder once (09:08 PT); I opened none of the others. The hints file was not opened.
- Numerical checks (illustration only, folder code_blind_A): `check_params.py` confirms every comparison of powers of kappa used above for eps = 1/500, 1/1000, 10^-5. `base_flow.py` computes the steady state of Lemma 1 and the eigenvalues of Lambda^{-1/2}G'(psi_*)Lambda^{-1/2} on X: one is slightly above 1 (direction of S), one is 1 (translation), all others are <= 0.74 for s0 <= 0.1. This is the structure used in Lemmas 2 and 3. The strain is sigma = 0.63 for s0 = 0.1 and 0.75 for s0 = 0.05; 1-sigma behaves like s0^{1/2}, so sigma >= 0.9 needs s0 of order 0.01. (If sigma were smaller, multiplying Theta_* by a constant would do.)
- Literature: after the first complete version of the proof (13:28 PT) I made a short search on arXiv (four queries, 13:31 PT) and read titles and two abstracts. The closest items are Guo and Luo, arXiv:2512.08816 (norm inflation for the critical equation, already quoted in the sheet) and arXiv:2611.34893 (ill-posedness in W^{k,1} for the surface quasi-geostrophic equations). I found no lower bound for G with a rate. This is a short search, not a complete one.
