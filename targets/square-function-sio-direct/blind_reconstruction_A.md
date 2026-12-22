Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of `square-function-sio-direct` (problem N058)

Written from `blind_statements_A.md` alone. Started Tuesday 22 December 2026, 01:40 PT. FIRST VERSION (partial): Theorem 1(a) for all s, Theorem 2 for 0 < s < 1, Theorem 1(b), (c) for 0 < s < 1.

## 0. Verdict table (preliminary)

| Claim | Range | Verdict | Where |
|---|---|---|---|
| Theorem 1(a) growth | 0 < s <= 1 (the proof works for every s > 0) | VALID, proved | Section 1 |
| Theorem 2 | 0 < s < 1 | VALID, proved (M = 1) | Section 2 |
| Theorem 1(b), (c) | 0 < s < 1 | VALID, proved ((c) by the T1 theorem of Nazarov, Treil, Volberg) | Section 3 |
| Theorem 3 | s = 1 | in progress | |
| Theorem 2, Theorem 1(b), (c) | s = 1 | in progress | |

Conventions. supp(phi) in [0,R_0], R_0 >= 1. C, c > 0 depend only on d, s, phi. For a triple (x,y,z) the side lengths are a <= b <= c, the opposite angles A <= B <= C, and L = c is the longest side; so b >= L/2 and A <= pi/3.

## 1. Growth (Theorem 1(a))

Let mu have no atoms and let S_mu have norm N. Let A_0 >= 10 be a constant with (A_0/4)^s >= 4. Let B = B(x_0,r) be a ball with D := mu(B)/r^s > 0.

*Step 1.* Cover B by at most C_d A_0^d balls of radius r/A_0 centred in B; one of them, B' = B(y_0, r/A_0), has mu(B' n B) >= c A_0^{-d} mu(B). Let F = B' n B and G = B \ B(y_0, 4r/A_0). For x in G, y in F and t in (2r,4r): |x-y| < t, so phi(|x-y|/t) >= 1, and
(x-y).(x-y_0) >= |x-y_0|^2 - |x-y_0| r/A_0 >= (3/4)|x-y_0|^2. As phi >= 0, |R_t(1_F mu)(x)| >= t^{-s-1} (3/4) |x-y_0| mu(F) >= c A_0^{-1} r^{-s} mu(F). Hence S_mu(1_F)(x)^2 >= c A_0^{-2} r^{-2s} mu(F)^2 on G, and
N^2 mu(F) >= c A_0^{-2} r^{-2s} mu(F)^2 mu(G), that is mu(G) <= C A_0^2 N^2 r^{2s}/mu(F) <= C(A_0) N^2 r^{2s}/mu(B) = C(A_0) (N/D)^2 mu(B).

*Step 2.* So B_1 := B(y_0, 4r/A_0) satisfies mu(B_1) >= (1 - C(A_0)(N/D)^2) mu(B), and its radius is r_1 = 4r/A_0. If D >= D_0 := (2 C(A_0))^{1/2} N, then mu(B_1) >= mu(B)/2 and D_1 = mu(B_1)/r_1^s >= 2D.
Iterate: balls B_k of radius r_k -> 0 with D_k >= 2^k D and mu(B_{k+1}) >= (1 - C(A_0) N^2 D^{-2} 4^{-k}) mu(B_k). Hence mu(B_k) >= mu(B) prod_k (1 - 4^{-k}/2) =: c_0 mu(B) > 0 for all k. The centres satisfy |y_{k+1}-y_k| <= r_k, so they converge to a point p, and mu({p}) >= limsup mu(B(p, 3 r_k)) >= c_0 mu(B) > 0 (r_k decreases geometrically). This contradicts the absence of atoms. So D < D_0 = C N. QED

(If N = 0, the argument shows mu = 0. The hypothesis on atoms is needed: for mu = delta_0 one has S_mu = 0.)

## 2. Theorem 2 for 0 < s < 1

**2.1 An averaged function phi.** Let 0 < eta <= (1-s)/2, s' = s + eta in (s,1) and psi(r) = int_1^oo phi(r/u) u^{-s'-1} du/u. With R^psi_t nu(x) = int (x-y) t^{-s-1} psi(|x-y|/t) dnu(y) we have
R^psi_t nu = int_1^oo u^{-eta} R_{tu} nu du/u, so by Minkowski's inequality in L^2(dt/t)
 (int_0^oo |R^psi_t nu(x)|^2 dt/t)^{1/2} <= eta^{-1} S_nu(x).   (2.1)
The substitution v = r/u gives psi(r) = r^{-s'-1} int_0^r phi(v) v^{s'} dv. So psi(r) = c_0 r^{-s'-1} for r >= R_0, c_0 = int phi v^{s'} dv >= 1/2; psi(r) <= C(1+r)^{-s'-1}; and |r psi'(r)| = |phi(r) - (s'+1) psi(r)| <= C(1+r)^{-s'-1} a.e. Let kappa_t(X) = t^{-s-1} X psi(|X|/t). With C independent of eta:
 (k1) kappa_t(X) = c_0 t^{eta} X/|X|^{s'+1} if |X| >= R_0 t;  (k2) |kappa_t(X)| <= C t^{-s-1}|X|;  (k3) |kappa_t(X) - kappa_t(Y)| <= C |X-Y| t^{-s-1} (1 + m/t)^{-s'-1}, m = the distance from 0 to the segment [X,Y].

**2.2 Lemma (Riesz kernels of order sigma < 1).** For 0 < sigma < 1 and a triangle, p_sigma := cos A/(bc)^sigma + cos B/(ac)^sigma + cos C/(ab)^sigma >= c_sigma L^{-2 sigma}, with c_sigma > 0 bounded below on compact subsets of (0,1). (p_sigma is the symmetrization of X/|X|^{sigma+1}.)
*Proof.* cos A >= 1/2. If C <= pi/2, then p_sigma >= (1/2)(bc)^{-sigma}. Let C > pi/2. Then cos C >= -cos A cos B, so (abc)^sigma p_sigma >= a^sigma cos A + b^sigma cos B - c^sigma cos A cos B, and c = p + q with p = a cos B, q = b cos A. For p, q > 0: p^sigma + q^sigma - (p+q)^sigma >= (2-2^sigma) min(p,q)^sigma (the left side increases in max(p,q)). Hence
(abc)^sigma p_sigma >= a^sigma cos A (1 - cos^{1+sigma} B) + b^sigma cos B (1 - cos^{1+sigma} A) + (2-2^sigma) cos A cos B min(p,q)^sigma.
Here A < pi/4. If cos B <= 1/2, the first term is >= c a^sigma. If cos B > 1/2, then min(p,q) >= a/2 and the third term is >= c(2-2^sigma) a^sigma. So p_sigma >= c_sigma (bc)^{-sigma}. QED

**2.3 The integrated kernel.** For t_0 > 0 put F_{t_0}(x,y,z) = int_{t_0}^oo [kappa_t(x-y).kappa_t(x-z) + kappa_t(y-x).kappa_t(y-z) + kappa_t(z-x).kappa_t(z-y)] dt/t. *Claim:* there are eta, c_1 > 0 and A_1, C depending only on d, s, phi with
 F_{t_0} >= c_1 L^{-2s} if L >= A_1 t_0,  |F_{t_0}| <= C t_0^{-2s} if L <= A_1 t_0.
*Proof.* Let x be opposite to the shortest side a = |y-z|, and T = b/R_0. By (k2) the part t >= T is at most C L^2 T^{-2s-2} <= C_2 L^{-2s} in absolute value. Let t < T. The term at x is c_0^2 t^{2 eta} cos A (bc)^{-s'} >= c t^{2 eta} L^{-2s'}. If a >= R_0 t, all three terms are given by (k1) and the sum is c_0^2 t^{2 eta} p_{s'} >= c t^{2 eta} L^{-2s'}.
If a < R_0 t, the other two terms are kappa_t(y-z).[kappa_t(y-x) - kappa_t(z-x)], by (k2), (k3) at most C a^2 t^{-2s-2} (t/b)^{s'+1} in absolute value (the segment has distance >= b/2 from 0 if a <= b/2; for a > b/2 all lengths are comparable with t, and the bound is trivial). The integral over t > a/R_0 of this is C a^{1-s+eta} b^{-s'-1} <= C b^{-2s}. Altogether
F_{t_0} >= c_2 L^{-2s'} int_{t_0}^T t^{2 eta} dt/t - C_3 L^{-2s}, with c_2, C_3 independent of eta. The integral is (T^{2 eta} - t_0^{2 eta})/(2 eta) >= T^{2 eta}/(4 eta) if T >= 2^{1/(2 eta)} t_0. As T >= L/(2R_0), we get F_{t_0} >= (c_2'/eta - C_3) L^{-2s}. Fix eta small. The second bound follows from (k2). QED

**2.4 Consequence.** Let nu be finite with growth Lambda. The kernels kappa_t are bounded for t >= t_0, so by Fubini's theorem and symmetrization, 3 int int_{t_0}^oo |R^psi_t nu|^2 dt/t dnu = int int int F_{t_0} dnu^3. With (2.1) and the claim,
 c_1 int int int_{L >= A_1 t_0} L^{-2s} dnu^3 <= 3 eta^{-2} int S_nu^2 dnu + C t_0^{-2s} nu^3{L <= A_1 t_0} <= C(int S_nu^2 dnu + Lambda^2 nu(R^d)),
because nu^3{L <= A_1 t_0} <= int nu(B(x,A_1 t_0))^2 dnu(x). Let t_0 -> 0:
 E(nu) := int int int_{L>0} L^{-2s} dnu^3 <= C (int S_nu^2 dnu + Lambda^2 nu(R^d)).   (2.2)

**2.5 The operators T_{K,delta}.** int |T_{K,delta} nu|^2 dnu is the integral of K(x-y)K(x-z) over {|x-y| > delta, |x-z| > delta}. Where |y-z| <= delta, both |x-y|, |x-z| are comparable with L, and the integrand is <= C L^{-2s}. On the rest all three sides are > delta, the domain is symmetric, and the symmetrized integrand is at most C L^{-2s}: if a <= b/2, then |K(x-y)K(x-z)| <= C L^{-2s} and
|K(y-z)[K(y-x) - K(z-x)]| <= a^{-s} C a b^{-s-1} <= C b^{-2s}, because s <= 1; if a > b/2 every term is <= C L^{-2s}. Only |K| <= |X|^{-s}, |grad K| <= |X|^{-s-1} were used. So int |T_{K,delta} nu|^2 dnu <= C E(nu), and Theorem 2 for 0 < s < 1 follows from (2.2), with M = 1. QED

(For s < 1 the triple integral E(nu) appears only as the common majorant of two symmetrized kernels; no geometric characterization is used.)

## 3. Theorem 1(b), (c) from (a) and Theorem 2

(b) Let nu = 1_Q mu. By (a), nu has growth Lambda = C N, and int S_nu^2 dnu = int_Q |S_mu 1_Q|^2 dmu <= N^2 mu(Q) (mu(Q) < oo). Theorem 2 gives int_Q |T_{K,delta}(1_Q mu)|^2 dmu <= C N^2 mu(Q).
(c) K/C is an antisymmetric Calderon-Zygmund kernel of order s, mu has growth C N r^s, and by (b) sup_Q mu(Q)^{-1} int_Q |T_{K,delta}(1_Q mu)|^2 dmu <= C N^2 uniformly in delta. This is the hypothesis of the non-homogeneous T1 theorem of Nazarov, Treil and Volberg in its local form for antisymmetric kernels (weak boundedness is automatic); it gives the uniform bound on L^2(mu).
This passage is the same for s < 1 and s = 1. So Theorem 1 is proved for 0 < s < 1, and for s = 1 it follows from Theorem 2.
