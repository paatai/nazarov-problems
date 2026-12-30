Curated by Paata Ivanisvili

# Notes B, second part (29 Dec, from 16:20 PT): the missing step (A_i) for (F2)

## Reductions
* Only cubes R that are BALANCED (all f_l, l != i, have nearly the same distribution, even on the children of R; otherwise a second function is spread) and SPLIT (the common distribution has two parts of mass >= theta' at distance >= c l(R)) are open. If the distribution is concentrated (1-theta') in a small cube, the two-distance argument of Lemma 10 gives a large field beside that cube, so (A_i) holds.
* So in one block all f_l, l != i, may be taken equal to one measure nu.

## KEY IDEA (16:50 PT): one complex variable, i = M, n = 1, equal functions
phi(x,t) = c int_0^infty u(x,tau)^m exp(-t^2/(4 tau)) dtau/sqrt(tau), u = heat extension of nu >= 0.
 phi_xx + phi_tt = c int m(m-1) u^{m-2} u_x^2 exp(-t^2/(4 tau)) dtau/sqrt(tau) =: 2 D >= 0
 (use u_tau = u_xx, (u^m)_xx = m(m-1)u^{m-2}u_x^2 + (u^m)_tau, phi_tt = -c int (u^m)_tau exp(..) dtau/sqrt(tau)).
F = phi_x - i phi_t = -V + i s, s = -phi_t > 0: F lies in the upper half plane, and dbar F = (phi_xx+phi_tt)/2 = D >= 0 is REAL.
For 0<q<1/m: int_bottom F^q dx - int_top F^q dx = 2i iint q F^{q-1} dbar F, and Re(2i F^{q-1}) = 2|F|^{q-1} cos(pi/2-(1-q)theta) >= 0, theta = arg F in (0,pi).
So Re int F(x,0)^q dx >= Re F(top)^q = s_0^q cos(pi q/2) > 0: field V and density nu^m cannot both be small at most points. Substitute for H^1 (m = 1).

To do: (a) local version in a cube R; (b) i <= m (kernels |x-y|^2+|y-z|^2); (c) n >= 2; (d) nearly equal functions (balanced cubes).

## (b): i = 1, m = 2, n = 1. Fields A (symbol k/sqrt(k^2+k_2^2)) and C (symbol k_2/sqrt(k^2+k_2^2)), k = k_2+k_3.
Look for sigma(t;k_2,k_3), sigma(0)=1 (or any local form), int_0^infty sigma dt = 1/omega_*, omega_* symbol of V_* = alpha A + beta C symmetrized (V_* = k/omega_*), with both sigma(t) and -sigma_t - k^2 int_t^infty sigma positive semidefinite as kernels in (kappa,kappa'), k_2 = kappa, k_3 = -kappa'. Then the same argument works.

## 17:15 PT. i = M, n = 1 is settled (local lemma, to be written):
Phi = s + iV, s = -phi_t > 0, V = -phi_x, dbar Phi = -iD, D = (phi_xx+phi_tt)/2 = (m(m-1)/2) int u^{m-2}u_x^2 e^{-t^2/4tau} dtau/sqrt tau >= 0.
Green on (x_-,x_+)x(0,h): int Re Phi^q (bottom) = int Re Phi^q (top) + int_right Im Phi^q - int_left Im Phi^q + 2q iint Re(Phi^{q-1}) D.
|Im Phi^q| <= sin(q pi/2)|Phi|^q, Re Phi^q >= cos(q pi/2)|Phi|^q: take q SMALL, then the side terms are absorbed. So for every interval R with controlled far growth
 |{x in R: |T(f,...,f)|+f^m >= delta <f>_R^m}| >= c|R|. This gives (9.1) of constructor_A.md for n = 1, hence (M2), p<2, n = 1.
## i = 1 (m = 2, n = 1): only the fields A (kernel a/(a^2+d^2)^{3/2}) and C (d/(a^2+d^2)^{3/2}), a = x-y, d = y-z. V_alpha = alpha A + beta C, beta = 2sqrt2-(1+sqrt2)alpha.
 E_alpha = 1-|k|/omega_* is positive definite for 0.3<=alpha<=2 [numerical]; near alpha = 1.44 the block kappa kappa'<0 is that of 1/(|kappa|+|kappa'|) up to 0.4%.
 Need: D_t PSD with int e^{-|k|t}D_t dt = E_alpha and s >= 0. Natural extensions fail slightly (min eigenvalue -0.003 against max 0.6).
 Taylor coefficients b_n(alpha) = 2Re(K_alpha rho_0^n), rho_0 = (3+i)/4: not monotone, so D = sum (b_n-b_{n+1})|d^{n+1}u|^2-terms has small negative coefficients for n>=8.

## 18:00 PT. The clean form: LOGARITHM instead of powers (n = 1)
dbar log Phi = -iD/Phi, |arg Phi| < pi/2, so on (x_-,x_+)x(0,h):
 int log|Phi(x,0)| dx >= int log|Phi(x,h)| dx - pi h, whenever s > 0, D >= 0. (No smallness of q, no side terms to estimate; an additive real constant v_0 in V is allowed.)
Local lemma: choose I in R, |I| = theta l(R), with f(I) >= kappa_1 |I| <f>_R; far part of the field = v_0 + O(theta A) on I; constants from the log inequality do not depend on theta. OK.
Nearly equal functions: BALANCED on the children of R (not only on the grid): replace every f_l by one nu, error small in measure (weak type + Marcinkiewicz integral).
## i = 1: LP (code_B/lp_i1.py) finds p_n(v), v = t^2/tau, with p_0 = 1, p_n(0) = b_n(alpha), R_n = n(p_{n-1}-p_n)+(2-v)p_n'+4v p_n'' >= 0, and S >= 0.24 (1+r^2)^{-3/2} (alpha = 1.33). So (A_1) for m = 2, n = 1 should be TRUE; certificate has to be made exact.
 (exact b_n: Taylor coefficients of alpha Theta_A + beta Theta_C, NOT 2Re K rho_0^n, which is only close.)

## 18:35 PT. State
Section 6 of constructor_B.md written (Theorem 3: n=1, m=2, all exponents). Certificate cert_i1.json verified (verify_cert.log), second check verify_second.log.
Extra: L = {l}, p_l > 2: sum t_l^{1/p_l} lambda_R <= Ca, gives e = m+p_l-1; examples 6.5.
n >= 2: d/dt int log|grad w| dx = -int s delta/|F|^2 - int Y0(z) div_x e, e = grad_x w/|grad_x w|, z = |grad_x w|/s, Y0 = arctan z - z/(1+z^2), delta = Laplace w >= 0.
 (small steps: positive; atoms: sign depends on m, n). Li-Yau: Hess_x w >= -(m s/t) I.

## 19:00 PT. n >= 2, i = M: |grad w|^q with (n-1)/(mn) <= q < 1/m
(Corrected 19:15: for one atom w = c(m|x|^2+t^2)^{-(mn-1)/2} is NOT radial in (x,t); |grad w|^q is pointwise subharmonic above the atom only for q >= (n-1)/n. The number (n-1)/(mn) comes from I_q(t) = I_q(0) - c t^{n-mnq} + O(t) for sums of atoms.) Conjecture: t -> int |grad w(x,t)+v_0|^q dx is non-increasing for these q (n = 1: q = 0, the logarithm). Numerics (levelwise_nd.py, onestep_nd.py) agree.
Pointwise form: data (m-linear Li-Yau): dm(tau) = u^m (t/2tau) g_t dtau/s, eta = 2tau/t^2, beta = t grad log u, Gamma = t^2 Hess log u >= -I/eta;
 A = E[eta beta beta^T], b = E[beta], G = E[eta Gamma] >= -I, kappa = E[1/eta], kappa A >= b b^T, tr G = (1-kappa)/m - tr A;
 Hess_x w = (s/t) m(mA+G), grad s = (s/t) m b, delta = (s/t) m(m-1) tr A, w_tt = (s/t)(kappa-1), -delta_t >= (s/t^2) m(m-1)|b|^2.
pointwise_lp2.py (cutting planes, with null Lagrangians) finds B close to |F|^q for n = 2, m = 2, q = 0.4: feasible.
