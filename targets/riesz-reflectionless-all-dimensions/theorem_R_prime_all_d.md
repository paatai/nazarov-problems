Curated by Paata Ivanisvili

# Theorem R' for k = 2, every dimension d >= 3 and nonnegative densities

30 December 2026. Complete text of the reduction that is used in `constructor_H_v2.md`. It replaces Section 7 of `reduction_R9_S3.md` (constructor S3), which is written for d = 3, for real densities and for another class of functions H. The additions are issue 1 of the hostile audit (`audit_hostile_H.md`); they were written out and followed line by line by the integrator. `reduction_R9_S3.md` is in the folder `targets/riesz-reflectionless-middle-range`; its Sections 1 to 5 (Theorem R) are stated and proved for every d >= 3. [CI] = `paper/reflectionless-cubic-identity`.

## 1. Statement

d >= 3, 1 < s < 2, x = e_1. K(v) = v|v|^(-s-1), K_{s'}(v) = v|v|^(-s'-1), phi(v) = |v|^(1-s')/(s'-1), so -grad phi = K_{s'}. n_0 = 1-(s'-s)/2. "Nice" means mu(B(x,r)) <= r^s for all balls.

(R1)  2 < s' < 4-s,  e > 0,  2s < s'+2e < 2+s.
(R2)  H(y) = sum_(i<=N) C_i(|y-a_i e_1|^2+tau_i)^(-(s'-1)/2),  C_i >= 0, a_i real, tau_i > 0 (finite sum),
      h_1(y) = n_0|y-x|^(-s-1)+H(y),  h_0(y) = |y|^(e-s-1)h_1(y/|y|^2).

For m = rho dy, rho in C_c(R^d minus {0,x}), u = phi*m:

(R3)  Q_x[m] = int {K(y-x).(-grad u)(y)+h_1(y)u(y)-h_0(y)u(x)}dm(y).

> **Theorem R' (k = 2, every d >= 3).** Let (R1), (R2) hold, and suppose that there is omega_0 > 0 with Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}). Then every nice reflectionless measure for the s-Riesz transform in R^d is zero.

(The theorem also holds for the functions H of (7.3) in `reduction_R9_S3.md`; this is not used here.)

## 2. Proof: the certificate

Put sigma = (s+s')/2, D = (s+s'+2e)/3, A = 3D. By (R1) s < sigma < 2 and s < D < (2+2s)/3. So (1.1) of `reduction_R9_S3.md` holds with k = 2; there b = 3D-2 sigma = 2e and 3D-2s = s'+2e-s. The results quoted there from [CI] hold for all d >= 3 and s in (1,2), because the hypothesis (H) of [CI] contains s <= 3. In Lemma 5.1 there one uses e_1 < sigma < 2 < d, and |y-z|^(-s') is locally integrable in R^d because s' < 4-s < 3 <= d.

**Extension to all x.** For x != 0 let R_x be a rotation with R_x x = |x|e_1 and h_i(x;y) = |x|^(-s-1)h_i(R_x y/|x|). This does not depend on the choice of R_x, because h_i(y) depends only on |y| and |y-e_1|: indeed |y-a e_1|^2 = |y|^2-2ay_1+a^2 and 2y_1 = |y|^2+1-|y-e_1|^2. Explicitly
 h_1(x;y) = n_0|x-y|^(-s-1)+H(x;y),  H(x;y) = |x|^(-s-1)sum_i C_i(|y/|x|-a_i x/|x||^2+tau_i)^(-(s'-1)/2).
As a form in mu, with dm = |y|^(-e)dmu, the certificate is

(2.1)  b(x;y,z) = Sym_{y,z}{Y(y,z).K(y-x)+|y|^(-e)|z|^(-e)[h_1(x;y)phi(y-z)-h_0(x;y)phi(x-z)]},  Y(y,z) = |y|^(-e)|z|^(-e)K_{s'}(y-z).

**First term.** Y(z,y) = -Y(y,z), so Sym_{y,z}{Y(y,z).K(y-x)} = (1/2)Y(y,z).[K(y-x)-K(z-x)]. This is a term G_2 with |Y(y,z)| = |y-z|^(-s')m^(-2e)(m/m')^e, m = max(|y|,|z|), m' = min(|y|,|z|). By (2.1) of `reduction_R9_S3.md` it satisfies (M), since e < s'+2e-s.

**Second term.** For all x, y != 0

(2.2)  h_0(x;y)|y|^(-e) = h_1(y;x)|x|^(-e).

By homogeneity let |x| = 1. Then h_1(y;x) = |y|^(-s-1)h_1(w), where w = R_y x/|y| has |w| = 1/|y| and |w-e_1| = |x-y|/|y|. The point y/|y|^2 has the same two numbers (with respect to x in place of e_1). So h_1(y;x) = |y|^(-s-1)h_1(y/|y|^2) = h_0(y)|y|^(-e).
Put a(x,y) = h_1(x;y)|y|^(-e). By (2.2) the second term is Sym_{y,z}Phi with

(2.3)  Phi(x,y;z) = |z|^(-e){a(x,y)phi(y-z)-a(y,x)phi(x-z)}.

Phi(y,x;z) = -Phi(x,y;z). So this is a term G_5, and we have to check (M).

## 3. Proof: condition (M) for Phi

**Bounds for a.** Let M_1 = max(|x|,|y|). H(x;y) is a C^1 function on (R^d minus {0})^2, homogeneous of degree -s-1.
(A1) *|x|, |y| comparable* (quotient between 1/16 and 16): |a(x,y)| <= C|x-y|^(-s-1)M_1^(-e), |a(x,y)-a(y,x)| <= C|x-y|^(-s)M_1^(-e-1). The first bound is clear, since H(x;y) <= C|x|^(-s-1) and |x-y| <= CM_1. In the difference the main term is n_0|x-y|^(-s-1)(|y|^(-e)-|x|^(-e)). The rest J(x,y)-J(y,x), J(x,y) = H(x;y)|y|^(-e), vanishes for x = y and is C^1 and homogeneous of degree -s-1-e; so it is at most CM_1^(-s-2-e)|x-y| <= C|x-y|^(-s)M_1^(-e-1). (For |x-y| > M_1/16 the last bound is trivial.)
(A2) *|y| < |x|/8:* |a(x,y)| <= C|x|^(-s-1-e)(|x|/|y|)^e and |a(y,x)| <= C|x|^(-s-1-e)(|x|/|y|)^(s+2-s'). In the second bound h_1(y;x) <= C|x|^(-s-1)+C|y|^(-s-1)(|x|/|y|)^(-(s'-1)), and s+2-s' > 0 because s' < 4-s < s+2.

Put tau = max(e,s+2-s') and e_0 = max(s,s'-1). Then e_0 < sigma, because s < s' < s+2.

**Region (I)**, all moduli between R/16 and R; r is the shortest side, the two others are ~ r_2.
- r = |x-y|: write the brace in (2.3) as [a(x,y)-a(y,x)]phi(y-z)+a(y,x)[phi(y-z)-phi(x-z)]. So |Phi| <= CR^(-2e)(R^(-1)r^(-s)r_2^(1-s')+r^(-s-1)r r_2^(-s')) <= CR^(-2e)r^(-s)r_2^(-s') = CR^(-b)(r r_2)^(-sigma)(r/r_2)^(sigma-s).
- r = |y-z| or r = |x-z|: |Phi| <= CR^(-2e)r_2^(-s-1)r^(1-s') = CR^(-b)(r r_2)^(-sigma)(r/r_2)^(n_0), and n_0 > 0.

**Region (IIa)**, one small modulus R_1 < R/16, the two other moduli between R/8 and R.
- z small: with the same splitting |Phi| <= CR_1^(-e)R^(-e-s')|x-y|^(-s) = CR^(-A)(R/R_1)^e(R/|x-y|)^s.
- y small: by (A2) |Phi| <= CR^(-e){R^(-s-1-e)(R/R_1)^eR^(1-s')+R^(-s-1-e)(R/R_1)^(s+2-s')|x-z|^(1-s')} <= CR^(-A)(R/R_1)^tau(R/|x-z|)^(s'-1).
- x small: the same with |y-z|, by antisymmetry.

**Region (IIb)**, one far modulus R, the two other moduli R_1 <= R_2 < R/8; q is the factor in the definition of MM with these tau and e_0.
- z far: if |x|, |y| are comparable, then |Phi| <= CR^(-e)(|x-y|^(-s)R_2^(-e-1)R^(1-s')+|x-y|^(-s)R_2^(-e)R^(-s')) <= CR^(-theta)R_2^(theta-A)(R_2/|x-y|)^s with theta = e+s'-1. If R_1 < R_2/8, then by (A2) |Phi| <= CR^(1-s'-e)R_2^(-s-1-e)(R_2/R_1)^tau, with the same theta.
- x far: the first part of (2.3) is at most C|z|^(-e)R^(-s-1)|y|^(-e)|y-z|^(1-s') <= CR^(-theta)R_2^(theta-A)q with theta = s+1. The second one is at most C|z|^(-e)R^(1-s'-e)|y|^(-(s+2-s'))R^(1-s') <= CR^(-theta)R_2^(theta-A)q with theta = e+2s'-2.
- y far: the same, by antisymmetry.

**The conditions on the exponents.** From (R1) 2e > 2s-s' and s' > 2. Hence s'+e > s+s'/2 > s+1 and 2s'+e > s+3s'/2 > s+2. So
 e < s'+2e-s,  s+2-s' < s'+2e-s,  e+s'-1 > s,  e+2s'-2 > s,
that is, 0 <= tau < 3D-2s and theta > s in all cases. This proves (M). (Where Phi satisfies the bounds with different theta, decompose Phi accordingly; MM may depend on the part.)

## 4. Proof: condition (P), and the end

For |x| = 1 and 0 <= rho in C_c(R^d minus {0,x}) the hypothesis, with m = |y|^(-e)rho dy, gives int int b(x;y,z)rho(y)rho(z)dydz = Q_x[m] >= omega_0(int phi(x-z)|z|^(-e)rho(z)dz)^2. b is homogeneous of degree -A and invariant under rotations about 0. So for all x != 0 the form is at least (int h(x,y)rho(y)dy)^2 with
 h(x,y) = omega_0^(1/2)|x|^(-(A-2(s'-1)-2e)/2)phi(x-y)|y|^(-e) > 0,
because both sides have the same degree. This is (P) for nonnegative rho. In the proof of Theorem R the condition (P) is used at one place only, in (5.1) of Lemma 5.1 there, for the functions rho_eps = phi_eps*mu_F >= 0. So nonnegative rho are enough, and Theorem R gives mu = 0. QED
