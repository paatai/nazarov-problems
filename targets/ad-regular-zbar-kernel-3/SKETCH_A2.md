Curated by Paata Ivanisvili

# N053, open case: uniformly non-flat nu, constant densities of all orders, gamma entire. Working notes for constructor_A2.md

## 0. Remarks on the four ideas of the task
(2) gamma is scale invariant: C and u are homogeneous of degree 0 in the scale, nu_{x,r} has the SAME gamma. So blow-ups do not simplify gamma (only rotations and multiplication of nu by constants act on it).
(1) growth: gamma = -G/P with P = int_Gamma e^{tC}dz, G = int_Gamma e^{tC}g'dz of exponential type; so gamma has exponential type. gamma polynomial or of type 0 is excluded at once by comparing singularities of Borel transforms, but exponential type > 0 is not.

## 1. MAIN IDEA: "pole at infinity" (all formal so far)
Phi_t: dPhi_t = lambda_t = e^{tC}d(zbar) - t(u-gamma(t))e^{tC}dz, single valued, entire in t on admissible curves.
 (a) dz ^ dPhi_t = e^{tC} dz ^ dzbar,  dzbar ^ dPhi_t = t(u-gamma(t)) e^{tC} dz ^ dzbar,
 (b) dPhi_s ^ dPhi_t = -((s-t)/(s+t)) dzbar ^ dPhi_{s+t} - kappa(s,t) dz ^ dPhi_{s+t},   kappa(s,t) = (s-t)gamma(s+t)+t gamma(t)-s gamma(s).
 Integrate (b) over U (small s,t: no contribution of E), continue analytically in s,t:
 (B) int_Gamma Phi_s dPhi_t + ((s-t)/(s+t)) int_Gamma zbar dPhi_{s+t} + kappa(s,t) int_Gamma z dPhi_{s+t} = 0 for all s,t, all cycles Gamma.
 If gamma(N) -> infinity along N = s+t, s fixed: dPhi_N ~ N gamma(N) e^{NC}dz, kappa ~ N gamma(N)(1-e^{bs}): the third term is of order gamma^2, the others of order gamma.
 => int_Gamma z e^{NC}dz = O(1/|gamma(N)|) x natural size. Same for int_Gamma e^{NC}dz (law itself), and (multilinear versions) for z^k.
 (c) natural size = e^{Re(N w)}, w = critical value of C which dominates Gamma (minimax). Dominating critical points q_1..q_k (same critical value): sum eps_i a_i f(q_i) = 0 for all polynomials f. Contradiction (separate the points).
 => gamma is bounded on every generic ray => gamma constant = 0 (Phragmen-Lindelof).
 (d) gamma = 0: positivity: sum_{C(p)=w} |C''(p)|^{-1}|u(p)|^2 = 0 => u(p) = 0 at all critical points => S = zbar + u/C' holomorphic, entire, affine => E in a line. Contradiction.
 CONSEQUENCE if everything can be made rigorous: no non-flat nu with all densities constant => T_K bounded => UR. Answer to N053: NO.
