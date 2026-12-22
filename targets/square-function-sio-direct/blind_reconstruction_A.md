Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of `square-function-sio-direct` (problem N058)

Written from `blind_statements_A.md` alone. Started Tuesday 22 December 2026, 01:40 PT. FIRST VERSION (partial): Theorem 1(a) for all s, Theorem 2 for 0 < s < 1, Theorem 1(b), (c) for 0 < s < 1.

## 0. Verdict table (preliminary)

| Claim | Range | Verdict | Where |
|---|---|---|---|
| Theorem 1(a) growth | 0 < s <= 1 (the proof works for every s > 0) | VALID, proved | Section 1 |
| Theorem 2 | 0 < s < 1 | VALID, proved (M = 1) | Section 2 |
| Theorem 1(b), (c) | 0 < s < 1 | VALID, proved ((c) by the T1 theorem of Nazarov, Treil, Volberg) | Section 3 |
| Theorem 3, K homogeneous of degree -1 (M = 2), and K = h(|X|) K_hom with h of bounded variation in |X| | s = 1 | VALID, proved | Section 4 |
| Theorem 3, general K in K(1,M) | s = 1 | in progress; no pointwise kernel comparison can prove it | Section 5.1 |
| Theorem 2, Theorem 1(b), (c) | s = 1 | in progress; the method of Section 2 cannot extend to s = 1 | Section 5.2 |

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

(Numerics, `code_blind_A/integrated.py`, phi = 1_[0,1), 4*10^5 triangles including very flat and very short ones: for s = 0.2, 0.5, 0.8, 0.9 the averaged kernel satisfies F_0 L^{2s} >= c/eta in the tested range of eta, while the kernel without averaging is negative at equally spaced collinear points. So the averaging is needed.)

(For s < 1 the triple integral E(nu) appears only as the common majorant of two symmetrized kernels; no geometric characterization is used.)

## 3. Theorem 1(b), (c) from (a) and Theorem 2

(b) Let nu = 1_Q mu. By (a), nu has growth Lambda = C N, and int S_nu^2 dnu = int_Q |S_mu 1_Q|^2 dmu <= N^2 mu(Q) (mu(Q) < oo). Theorem 2 gives int_Q |T_{K,delta}(1_Q mu)|^2 dmu <= C N^2 mu(Q).
(c) K/C is an antisymmetric Calderon-Zygmund kernel of order s, mu has growth C N r^s, and by (b) sup_Q mu(Q)^{-1} int_Q |T_{K,delta}(1_Q mu)|^2 dmu <= C N^2 uniformly in delta. This is the hypothesis of the non-homogeneous T1 theorem of Nazarov, Treil and Volberg in its local form for antisymmetric kernels (weak boundedness is automatic); it gives the uniform bound on L^2(mu).
This passage is the same for s < 1 and s = 1. So Theorem 1 is proved for 0 < s < 1, and for s = 1 it follows from Theorem 2.

## 4. Theorem 3 for homogeneous kernels (s = 1)

Notation: for s = 1 and a kernel K, p_K(x,y,z) = K(x-y).K(x-z) + K(y-x).K(y-z) + K(z-x).K(z-y) (three terms; dot product if K is vector valued). kappa(x,y,z) = 1/R (R the circumradius) = 2 dist(z, line(x,y))/(|x-z||y-z|) is the Menger curvature. For the Riesz kernel X/|X|^2 one has p_R = kappa^2/2 (Melnikov).

**4.1 Lemma.** Let K(X) = Omega(X/|X|)/|X|, Omega : S^{d-1} -> R^m odd with ||Omega||_{C^2} <= 1 (every K in K(1,2) that is homogeneous of degree -1 has this form up to a constant). Then |p_K| <= C kappa^2 for all pairwise distinct x, y, z.
*Proof.* Take m = 1, and restrict Omega to the circle in the plane of the triangle: omega(theta), odd, with bounded C^2 norm. Let a = |y-z| be the shortest side, b = |x-z|, c = |x-y|, L = max(b,c), so min(b,c) >= L/2. Put x = 0, and choose coordinates with y = (c,0); let h = |z_2| = dist(z, line(x,y)), so kappa = 2h/(ab) and h <= a.
Write omega(theta) = w cos theta + lambda sin theta + omega_2(theta), w = omega(0), lambda = omega'(0). As omega is odd, omega_2 and omega_2' vanish at 0 and at pi, so |omega_2(theta)| <= C sin^2 theta for all theta. Hence K = K_1 + E with K_1(X) = v.X/|X|^2, v = (w, lambda), and E odd, |E(X)| <= C X_2^2/|X|^3; in particular E(+-y) = 0.
*(i)* p_{K_1} = |v|^2 kappa^2/4. In complex notation, (v.u_1)(v.u_2) = (Re(conj(v)^2 u_1 u_2) + |v|^2 Re(u_1 conj(u_2)))/2 with u_1 = 1/conj(x-y), u_2 = 1/conj(x-z). Summed over the three vertices, the first part is Re of conj(v)^2 times the conjugate of sum 1/((x-y)(x-z)) = 0, and the second part is |v|^2 p_R/2.
*(ii)* With x = 0 and oddness, p_K = K(-y)K(-z) + K(y-z)[K(y) - K(z)]. Since K(+-y) = K_1(+-y),
 p_K - p_{K_1} = K_1(-y)E(-z) - K_1(y-z)E(z) + E(y-z)[K_1(y) - K_1(z)] - E(y-z)E(z).
Here |E(+-z)| <= C h^2/b^3, |E(y-z)| <= C h^2/a^3, |K_1(+-y)| <= C/c, |K_1(y-z)| <= C/a, and |K_1(y)-K_1(z)| <= C a/L^2 if a <= min(b,c)/2 (the segment [y,z] has distance >= L/4 from 0), <= C/L otherwise (then a >= L/4). Using h <= a <= L and kappa^2 = 4h^2/(ab)^2 >= 4h^2/(aL)^2, each of the four terms is <= C kappa^2. QED
(Numerics, `code_blind_A/kernels.py`: for Omega = cos 3t, cos 3t + .7 sin 5t + .4 cos t, sin t + cos 7t the ratio |p_K|/kappa^2 stays below 2.3, 11, 16 on 4*10^5 triangles, including very flat and very short ones.)

**4.2 Proposition.** Let K be homogeneous as in 4.1. For every finite nu with growth Lambda and every t >= delta > 0:
 int |T_{K,t} nu|^2 dnu <= C (int |R_delta nu|^2 dnu + Lambda^2 nu(R^d)).
In particular (t = delta) Theorem 3 holds for homogeneous K with M = 2.
*Proof.* For a kernel K with |K| <= C/|X| put D = {|x-y| > t, |x-z| > t}, D_1 = D n {|y-z| > t}, D_2 = D \ D_1. All integrals converge absolutely (nu is finite, |K| <= C/t on D), and nu has no atoms. By symmetry of D_1, int |T_{K,t} nu|^2 dnu = (1/3) int_{D_1} p_K dnu^3 + int_{D_2} K(x-y).K(x-z) dnu^3. On D_2 the sides |x-y|, |x-z| are comparable, so the second integrand is <= C |x-y|^{-2}, and
int_{D_2} <= C int int_{|y-z| <= t} int_{|x-y| > t} |x-y|^{-2} dnu(x) dnu(y) dnu(z) <= C int int_{|y-z| <= t} Lambda/t <= C Lambda^2 nu(R^d).
For K homogeneous, (1/3) int_{D_1} |p_K| <= C int_{all sides > t} kappa^2 dnu^3 <= C int_{all sides > delta} kappa^2 dnu^3 by Lemma 4.1 (kappa^2 >= 0). For the Riesz kernel the same identity gives int_{all sides > delta} kappa^2 dnu^3 <= 6 int |R_delta nu|^2 dnu + C Lambda^2 nu(R^d). QED

**4.3 Corollary (radial factors of bounded variation).** Let K(X) = h(|X|) K_0(X), K_0 homogeneous as in 4.1, h of bounded variation on (0,oo) with V = |h(0+)| + Var h. Then int |T_{K,delta} nu|^2 dnu <= C V^2 (int |R_delta nu|^2 dnu + Lambda^2 nu(R^d)). The same holds for finite sums.
*Proof.* Splitting every jump of h into its left and right part (nu may charge spheres), for |X| > delta we have h(|X|) = h_0 + int 1_{|X| > t} dm_1(t) + int 1_{|X| >= t} dm_2(t) with t > delta, |h_0| <= V and |m_1|, |m_2| of total mass <= 2V. So T_{K,delta} nu is the corresponding superposition of the operators T_{K_0,t} (with > or >=; 4.2 holds for both), and Minkowski's inequality in L^2(nu) gives the claim. QED
Examples: homogeneous kernels truncated smoothly at one scale, or kernels equal to one homogeneous kernel near 0 and to another one near infinity.

## 5. What fails for s = 1

**5.1 Theorem 3 for oscillating kernels cannot follow from a pointwise comparison.** Let K(X) = X |X|^{-2} (1 + eps sin log|X|), eps small; K/C is in K(1,M) for every M. For x, y, z = 0, 1, 2 on a line, p_K = h(1)(h(2) - h(1)) = eps sin(log 2) != 0 (h(r) = 1 + eps sin log r), while kappa = 0. So |p_K| <= C kappa^2 fails. More is true: there is no inequality p_K <= C kappa^2 + E with E >= 0 and int E dnu^3 <= C Lambda^2 nu(R^d) for all nu. Indeed, let nu be Lebesgue measure on [0,1]. At the scales l = e^{2 pi j}, j <= -1, p_K >= c l^{-2} for all collinear triples 0, p, p+q with (p,q)/l in a fixed neighbourhood of (1,1), and these triples have nu^3-measure >= c l^2; so int E dnu^3 >= sum_j c = oo.
On flat pieces of nu the contributions of different scales have to cancel, and the cancellation must be used.

**5.2 The method of Section 2 does not extend to s = 1.** Let psi be phi or any average of its dilates as in 2.1, psi >= 0, g(r) = r^2 psi(r), int g^2 dr/r < oo. For s = 1, kappa_t(X) = |X|^{-1} (X/|X|) g(|X|/t), so int_0^oo kappa_t(X).kappa_t(Y) dt/t = |X|^{-1}|Y|^{-1} cos(X,Y) G(log|X|/|Y|), G(v) = int_0^oo g(e^v r) g(r) dr/r, which is even. For x, y, z = 0, 1, 2 the integrated symmetrized kernel is
F = G(log 2) - G(0) < 0, by the Cauchy-Schwarz inequality (equality would make g log-periodic). So for every phi and every average over scales, the integrated symmetrized kernel of the square function is negative at equally spaced collinear triples. (For s < 1 it was positive after averaging. Numerics for phi = 1_[0,1): F(0,1,2) = -0.039, -0.038, -0.034, -0.028 for eta = 0.01, 0.05, 0.2, 0.5.) In particular no pointwise comparison of kernels shows int |R_delta nu|^2 dnu <= C(int S_nu^2 dnu + Lambda^2 nu(R^d)).

**5.3 What is missing for s = 1.** By 4.2, Theorem 2 for homogeneous K and s = 1 is equivalent (up to constants) to the single estimate int |R_delta nu|^2 dnu <= C(int S_nu^2 dnu + Lambda^2 nu(R^d)) for all delta > 0. For general K in K(1,M) one also needs Theorem 3 for kernels with an oscillating radial factor, for example K(X) = X|X|^{-2+i xi}.
