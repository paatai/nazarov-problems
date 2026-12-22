Curated by Paata Ivanisvili

# N053, sixth attack: the open statement (Q') of `ad-regular-zbar-kernel-3`, Section 7. Ideas (started 09:13 PT, 22 December 2026)

Notation of [K3] = `ad-regular-zbar-kernel-3/constructor_A.md`: nu AD-regular, unbounded support E, Omega = complement of E, C = C_nu, u = u_nu - lambda, (1.1) with gamma, lambda_t = e^{tC} d(conj z) - t(u-gamma(t)) e^{tC} dz. The stationary phase at the zeros of C' (route of the other constructor) is not used here.

## 0. The law (1.1) as an infinitesimal response to linear maps (new formulation; short proof)
For |s| < 1 let k_s(w) = 1/(w - s conj w) = c(w) + s K(w) + O(s^2), C_s(z) = int [k_s(z-w) + 1_{|w|>1} k_s(w)] dnu(w) (= Cauchy transform of the image of nu under L_s(z) = z - s conj z, seen in the z-plane). For a compact clopen piece F of E and a loop Gamma in Omega around F put
    P_{F,s}(t) = int_Gamma e^{t C_s} (dz - s d(conj z)),  P_F = P_{F,0}.
(A) (1.1) gives, for every F: d/ds log P_{F,s}(t) at s=0 equals t(lambda + gamma(t)). [ d/ds C_s = u_nu; use int_Gamma lambda_t = 0.]
Consequence: if gamma is entire, all zeros of P_F are stationary (to first order) under every L_s; under z -> az they move as t_0 -> a t_0. So P_F reacts to linear maps as if only their conformal part acted. For lines this is false (zeros k e^{i phi}/theta).

## 1. Where the lower density bound enters (idea 3)
(B) Suppose nu satisfies (1.1), has growth nu(B(z,r)) <= C_0 r, and has compact clopen pieces F_k with nu(F_k) >= c diam F_k and diam F_k / dist(F_k, E \ F_k) -> 0. Then gamma = 0.
Proof: on a circle of radius sqrt(m rho) (m = nu(F), rho = dist(F,E\F)) around F, for all |s| <= 1/2, C_s = f_s + O(eps), eps = sqrt(m/rho), f_s = far field at F. The part of C_s coming from F contributes exactly 2 pi i m t, the rest O(eps^2 |t|^2 r). So log( P_{F,s}(t) e^{-t f_s} / (2 pi i m t) ) = O_T(eps), uniformly for |t| <= T, |s| <= 1/2, holomorphic in s. Cauchy's estimate in s and (A): t gamma(t) = O_T(eps). Let k -> infinity.
Meaning: AD-regularity forbids isolated pieces (nu(F) >= rho/C_0 forces rho <= C_0^2 diam F). Without the lower bound (discs of Jaye-Nazarov, r_n/sqrt(r_{n-1} r_n) -> 0) isolated pieces occur, and then gamma = 0 is forced: this is why the disc example has gamma = 0. The lower bound enters exactly here: it is what allows gamma to be different from 0. It gives no contradiction by itself.

## 2. Linear images (attempt at an algebraic contradiction, idea 2)
(C) If nu is AD-regular with constant densities of all orders, and if the image of nu under L_s has constant densities of all orders for all s near 0, then nu is a multiple of length on a line.
Proof: second-order expansion of the composition L_s L_{s'} = D_a L_{sigma'}, a = 1 + s conj s', sigma' = (s+s')/a. The coefficient of s conj(s') in the pulled-back distribution kappa_t = dbar e^{tC} is kappa_t - t d/dt kappa_t. It must be a scalar multiple of kappa_t. So kappa_t = g(t) nu for small t, e^{tC} = (g(t)/pi) C + entire. Comparing t and t/2: C satisfies a quadratic equation with entire coefficients, C is locally a jump between two holomorphic functions, nu has a rectifiable part, and [K3, Corollary 5] applies.
So a non-flat nu leaves the class under every linear map that is not a similarity. The first-order law (1.1) says nothing about the images; no contradiction.

## 3. Quasiconformal maps (idea 1)
(D) For t in the component U_0 (containing 0) of {gamma regular, k_t := |t| sup_Omega |u - gamma(t)| < 1}, e^{tC} is in L^p_loc for p < 1 + 1/k_t. Proof: w -> Phi_t(conj w) is quasiconformal with Beltrami coefficient -t(u - gamma(t)) for small t (degree 1, polynomial growth); continuation in t by the holomorphic dependence of normalized solutions on the coefficient; integrability of the derivative of a quasiconformal map (Astala). In particular e^{sC} in L^1_loc for |s| < 1/sup|u|.
This bounds the exponential moments of C from above. For uniformly non-flat nu they grow at least like e^{c|s|^2 n} at depth n; both bounds are compatible. No contradiction.

## 4. Construction (idea 4)
Conditions per clopen piece: one identity (A) for all t, i.e. infinitely many scalar equations per piece. They are additive in F, so unions of pieces give nothing new; the content is at each point and all scales. A symmetric Cantor scheme can satisfy finitely many orders at finitely many generations; I found no formal obstruction and no construction.

## 5. Bilinear relations (used by the other constructor; noted here only for the special case)
int_Gamma Phi_s dPhi_t = ((s-t)/(s+t)) int_Gamma Phi_{s+t} d(conj z) - kappa(s,t) int_Gamma Phi_{s+t} dz, kappa(s,t) = (t-s)gamma(s+t) + s gamma(s) - t gamma(t). kappa = 0 iff gamma(t) = ct. So gamma = 0 and gamma = ct behave alike.

## 6. Checks and details
- Exact check of (A): a row of point masses D at the integers. L_s maps it to a row of spacing 1-s, so P_F(s;t) = (1-s) P_F(0; t/(1-s)), and P_F(0;t) = 2i sin(pi D t) (residues in w = e^{2 pi i z}). Hence d/ds log P_F at s=0 is pi D t cot(pi D t) - 1 = t gamma(t), the line type. (B) does not apply to the row: it has no linear growth, nu(F)/dist is not small.
- Used in (B): linear growth gives nu(F) <= C_0 diam F, so nu(F)/dist -> 0; nu(F) >= c diam F makes the circle of radius sqrt(nu(F) dist) surround F.
- (C), the composition: L_s L_{s'} z = (1 + s conj s') z - (s+s') conj z. With D_a z = az the pull-back of kappa_t under D_a is (1/conj a) kappa_{t/a}. The terms conj(s) s' cancel; s conj(s') has the coefficient kappa_t - t d/dt kappa_t.
- Second variable: P_F(s;t) is holomorphic for |s| < 1. For |s| -> 1 the map L_s tends to a projection onto a line, so boundary values are given by projections of nu. For purely unrectifiable E almost all projections are singular and the boundary behaviour is wild (already the coefficient of t, which is constant, is not recovered from pointwise limits). Tried: Schwarz reflection in s = sigma^2, t = i sigma T; it only reproduces P_E = 2 pi i nu(E) t for a compact E without exterior field. No contradiction.
- The moduli of the zeros of P_F, as functions on SL(2,R)/SO(2), are strictly subharmonic and by (A) critical at the identity. This is compatible with a minimum or a saddle. No contradiction.
