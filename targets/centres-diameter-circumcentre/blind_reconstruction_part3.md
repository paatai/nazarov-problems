Curated by Paata Ivanisvili

# N121 DO3 (d = 4, stability at the circumradius constant): blind reconstruction

Started: Wed Dec 30 10:19:47 AM PST 2026. Only source: blind_inputs/n121_DO3_blind_statements.md (md5 9e65cff46bf576186411022b93b98028) and my own report on T10/DO2.

| statement | verdict | level |
|---|---|---|
| 1 stability | PROVED (with exact certificates and numerical verification of explicit inequalities, margins stated) | 1 |
| 2 diam K >= (2-eps_0)R | PROVED (uses 1) | 1 |
| 3 maximizing generalized body | PROVED (uses 2 and D4) | 1 |

Idea in one line: cylindrical coordinates about the line through two points of K reduce the problem to a planar one; limit bodies are at most 3-dimensional; contact sets without an antipodal pair are excluded by two exact certificates (far from a pair) and by explicit inequalities (near a pair); statement 2 is a second order expansion at the extremal body.

Log (Pacific time): started 10:19; plan 10:19; interrupted 10:20-10:52 for T2; numerical exploration until 11:34; proofs written 11:35-11:38; second check of the constants and of the certificates 11:40.

---
# Proofs

Notation: d = 4, B unit ball, o = 0, R = 1. "Known" = the two facts given in the statements file: |g| < c_4 for every convex body with o = 0, R = 1, and c_4 is best possible.

## 0. Tools

**(Z) Cylindrical coordinates.** y_1, y_2 in K, l = line through them, f its direction, n the foot of the perpendicular from 0, x = n+sigma f+rho u, u unit vector orthogonal to f, rho >= 0. The volume element is rho^2 dsigma drho du. For each u the section K_u = {(sigma,rho)} is convex and contains the segment [y_1,y_2] (rho = 0). So every estimate for the plane measure rho^2 dsigma drho on convex sets containing the segment gives an estimate for K.

**(P) Planar lemma.** H = {sigma^2+rho^2 <= 1, rho >= 0}; for 0.6 < c < 0.8 let Om_c = conv({(-1,0),(1,0)} cup {points of the unit circle with rho >= 5c/4}); let c be the number with J(Om_c) = 0, J(Om) = int_Om (rho-c)rho^2; c = 0.68964163.... Om_* := Om_c. *For every convex Om in H that contains (+-1,0): J(Om) <= 0, with equality only for Om = Om_*.*
Proof. (sigma_m,T_m) a highest point of Om. Cut Om by the line sigma = sigma_m; treat the right part with rays from (1,0) (angle phi to the base), the left part with rays from (-1,0). Along a ray of length r with end height h: int_0^r (s sin phi-c)(s sin phi)^2 s ds = sin^2 phi (r^4/5)(h-5c/4); it is <= 0 for h <= 5c/4 and increasing in r once h > 5c/4. Rays below the chord from (1,0) to (sigma_m,T_m) fill the triangle with vertices (1,0),(sigma_m,0),(sigma_m,T_m) completely. The other rays contribute at most their value for the largest possible length in H cap {rho <= T_m} if this is positive, else at most 0. If T_m >= 5c/4 then (sigma_m,T_m) in Om_*, and the sum of these bounds (right and left) is J(Om_* cap {rho <= T_m}) = J(Om_*)-int_{Om_* cap {rho > T_m}}(rho-c)rho^2 <= 0, equality only if T_m = 1 and all these rays are full (up to null sets), i.e. Om = Om_*. If T_m < 5c/4, the triangles give 2 T_m^3(T_m/20-c/12) < 0 and the other rays <= 0. QED
So the maximal rho-coordinate of the centroid (weight rho^2) is c. Thin bodies around Om_* show c_4 >= c. (The proof below gives c_4 = c; until then I only use c_4 >= c.)

**Function Lam.** For beta_-, beta_+ in [0,1] and (a,b), a^2+b^2 = 1, b >= 0: Lam(beta_-,beta_+;a) = sup of a s'+b r' over the centroids (s',r') (weight rho^2) of convex Om in H containing [-beta_-,beta_+]. The supremum is attained in the two-parameter family H cap (two half planes through the ends of the segment): removing the part of Om where a sigma+b rho < C (C = the supremum) outside the convex hull of the ends and the rest, and filling up the part above the line up to the two tangent lines, does not decrease int(a sigma+b rho-C)rho^2. So Lam is an explicit maximum over two angles.
(PB) *Lam <= c+0.032(x+y)+0.13|a||x-y|-0.07a^2, x = 1-beta_-, y = 1-beta_+, for x,y in [0,0.25], |x-y| <= 0.17, |a| <= 0.3.* Checked numerically (maximum over the two angles, 4454 grid points): difference of the two sides >= 6.7e-4 (x+y+a^2). (PT) Lam(1,1;a) <= c-0.009 for |a| >= 0.29 (numerically).
For b replaced by b cos psi: Lam is convex, increasing in the second argument and positively homogeneous, so with L(psi) = min(1-cos psi,1), lam_0 = b c-(0.8-0.2 beta)|a|, beta = min(beta_-,beta_+): sup (a s'+b cos psi r') <= Lam-lam_0 L(psi), because Lam(beta_-,beta_+;a) >= Lam(1,1;a) >= b c and |s'| <= 0.8-0.2 beta (star-shapedness about an end point). (0.62 for beta >= 0.9, 0.63 for beta >= 0.853, 0.65 for beta >= 0.75.)

**(SB) Segment bound.** Let y_1 = n+s_1 f, y_2 = n-s_2 f in K (s_i >= 0), a = <f,v>, b = (1-a^2)^{1/2} > 0, v' = (v-af)/b, u a direction orthogonal to f, cos psi = <u,v'>, kap = <n,u>, kap_- = max(-kap,0). For x = n+sigma f+rho u in B: sigma^2+rho^2+2 kap rho <= 1-|n|^2, hence |(sigma,rho)| <= R(u) := kap_-+(1-|n|^2+kap_-^2)^{1/2}. So K_u/R(u) lies in H and contains [-s_2/R,s_1/R], and with (Z), if the parameters are in the range of (PB):
<g,v> <= <n,v> + E_K[ R(c+0.064-0.07a^2) - 0.032(s_1+s_2) + 0.13|a||s_1-s_2| - R lam_0 L(psi) ],
E_K = mean over K, psi = psi(x). Note (1-|n|^2)^{1/2} <= R <= 1+kap_-+kap_-^2/2-|n|^2/2.

**(L) Loss lemma.** Let p in K have offset z_p from the axis R f+n, w = component of z_p along a unit vector orthogonal to f and v'. Then E_K L(psi) >= (1/2)(1+|n|)^{-2} w^2 kapp(|z_p|), kapp(D) = A_0-A_1^2/A_2, A_i = 4 int_0^1 t^{3+i}(1-t)^{2-i} ((1-t)D+t)^{-2} dt. (kapp is decreasing: kapp(0) = 2/9, kapp(.2365) = .1044, kapp(.32) = .0893, kapp(.36) = .0834, kapp(.42) = .0760, kapp(.5) = .0679, kapp(.62) = .0584, kapp(.65) = .0564, kapp(.815) = .0474, kapp(1) = .04.)
Proof. L(psi) >= (1/2) sin^2 psi for |psi| <= pi/2 and L = 1 otherwise. K is star-shaped about p; on a ray from p with end y_e the density is 4t^3 dt, the offset is (1-t)z_p+t z_e, |z_e| <= 1+|n|, so sin^2 psi >= ((1-t)w+t w_e)^2/((1-t)|z_p|+t(1+|n|))^2; minimise the quadratic polynomial in w_e.
If in addition <z_p,v'> = -eta < 0, then psi > pi/2 on the part t < eta/(eta+1+|n|) of every ray, so E_K L >= (eta/(eta+1+|n|))^4.

**Limit bodies.** Let K_i, o = 0, R = 1, |g_i| -> c_4 (statement 1). Take a subsequence with K_i -> K (Hausdorff), normalized Lebesgue measures nu_i -> nu weakly, g_i -> g, v = g/c_4. K contains a set of contact points with 0 in its convex hull, so o(K) = 0, R(K) = 1. supp nu = K (for x in K and r > 0, nu_i(B(x_i,r)) >= (r/4)^4, x_i -> x). If dim K = 4, then nu is the normalized Lebesgue measure and |g(K)| = c_4 contradicts "Known". So K lies in a subspace of dimension k <= 3 (0 in K); k = 1 is impossible (a segment in B: |g| <= 0.6). All inequalities (SB), (L) hold for (K,nu) with y_1,y_2,p in K (approximate the points by points of K_i; the integrands are bounded and continuous off the axis, and the axis has nu-measure 0 because k >= 2).

## 1. Statement 1, case A: K has two antipodal contact points e, -e
(Z) with y_1 = e, y_2 = -e and (PB),(PT) with x = y = 0: c <= c_4 = <g,v> <= c-min(0.07a^2,0.009)-E lam_0 L(psi) for |a| <= 0.3, and <= c-0.009 for |a| > 0.3. Hence c_4 = c, a = 0 (v orthogonal to e) and psi = 0 nu-almost everywhere: supp nu = K is contained in the half plane {sigma e+rho v, rho >= 0}. By (Z) for K_i (axis through points e_i -> e, e_i' -> -e), nu is a limit of mixtures of the normalized measures nu_Om = rho^2 dsigma drho|_Om/m(Om) of convex sets Om containing (nearly) [-1,1]; since the rho-mean of the mixture tends to c, and since by (P) and compactness sup{r'(Om): Om at Hausdorff distance >= eps from Om_*} < c (degenerate limits Om = [-1,1] have r' = 0), the mixtures concentrate at Om_*: nu = nu_{Om_*}, K = supp nu = Om_* = conv{e,-e, {|x| = 1, <x,v> >= (5/4)c_4}}. This is the asserted limit.

## 2. Statement 1, case B: K cap S contains no antipodal pair. Contradiction.

**Far contact sets.** Let lambda be a probability measure on finitely many points p_j of K cap S with sum lambda_j p_j = 0, M = sum lambda_j p_j(x)p_j. The certificates of D3 in the report T10/DO2 (d = 4, l_j = 1+<x,p_j>+(1-|x|^2)/2 >= 0, no diameter condition) apply to nu (limits). Two exact certificates (do3cert.py, do3_cert_a.npz, do3_cert_b.npz in the folder n121_T10_DO2_blind_code; verified again in exact arithmetic by the independent program verify_do3.py):
(a) M <= 0.98 I implies |g| <= 0.689443; (b) sum lambda_j <p_j,v>^2 >= 0.01 implies |g| <= 0.689470. (In (b) the squares are multiplied by sum lambda_j <p_j,v>^2-0.01 >= 0.) Both numbers are < c-1.7e-4. So every such lambda has largest eigenvalue mu_1(M) > 0.98 and sum lambda_j<p_j,v>^2 < 0.01.

**N1.** Fix such a lambda with minimal support (2 excluded, so n = 3 or 4 points, n <= k+1). e' = top eigenvector of M, P_+-: points with <p,e'> > 0 or <= 0, Y = sum_{P_+} lambda_j p_j = -sum_{P_-} lambda_j p_j, e = Y/|Y|, beta_+- = |Y|/lambda(P_+-) <= 1. |Y| >= (1/2)sum lambda_j|<p_j,e'>| >= mu_1/2, so beta_++beta_- >= 4|Y| > 1.96. K contains [-beta_- e, beta_+ e]. a_0 = <v,e>: a_0^2 (lambda_+beta_+^2+lambda_-beta_-^2) <= sum lambda_j <p_j,v>^2, so |a_0| <= 0.1021. v = a_0 e+b_0 v', and w^ a unit vector of span K orthogonal to e, v' (if k = 3). Coordinates of p: (s,h,w).
(SB) with this segment (n = 0, R = 1): 0 <= 0.032*0.04+0.13*0.1021*0.04-lam_0 E L, lam_0 >= 0.6227, so E L <= 0.00291. By (L) for every p in K: w^2 kapp((h^2+w^2)^{1/2}) <= 0.00582 and h >= -0.3026.

**N2.** *Every p in K cap S has h >= -0.025.* (SB) for the segment from p to the end +-beta e on the other side, without the mean value: the maximum over psi of the right side minus c must be >= 0. This is an explicit elementary function of (h,w,a_0,beta), n2.py: over all h in [-0.3026,0], w allowed by N1, |a_0| <= 0.1021, beta in [0.96,1] it is negative for h <= -0.025 (grid with step 0.0005 near this value; the largest admissible depth is 0.0245). Consequences: |w| <= 0.2365 if h <= 0.027; always |w| <= 0.3815.

**N3.** The ray from 0 in direction -v leaves conv(supp lambda) at -tau_0 v, tau_0 >= 0, in the relative interior of a face with vertex set P', |P'| <= 3. |P'| = 1 would give -v in K, against N2. By N2 tau_0 b_0 <= 0.025.
*Signs.* If all points of P' had s <= 0 (or all s >= 0), then sum lambda'|s| = tau_0|a_0| <= 0.003, so points with |s| <= 0.1 have weight >= 0.97; they have h^2 >= 1-0.01-0.146, h >= 0.91 by N2, and the mean height would be positive: contradiction. So P' = {p_1,p_2}, or {p_1,p_2,p_3} with s_1 > 0 >= s_2, s_3 (or mirrored).
*Two points.* p_1 != -p_2, so tau_0 > 0 and the chord has n = -nu v'_f with nu = tau_0 b > 0. (SB) with s_1 = s_2 = (1-nu^2)^{1/2}: 0 <= -nu(b-c-0.064-0.033nu)-0.07a^2, |a| <= 0.14: contradiction.
*Three points.* The line through p_1 and q_0 = -tau_0 v meets [p_2,p_3] in q'. f = (p_1-q')/L, L = |p_1-q'|, a = <f,v>, n = -nu v'_f, nu = tau_0 b <= 0.0252, l = (1-nu^2)^{1/2}: p_1 = n+l f, q' = n-(l-eps)f, d_j = |p_j-q'| > 0, eps = d_2d_3/L (power of q'). Let p_3 be the point with <p_3-q',v'_f> <= 0, that is p_2-q' = d_2 tau, p_3-q' = -d_3 tau, tau = -cos(om) f+t_v v'_f+t_w w_f, t_v >= 0 (w_f orthogonal to f, v'_f).
(i) *Position.* r_1 := lambda'_1/(1-lambda'_1): h(q') = -(r_1h_1+(1+r_1)tau_0b_0) lies in [-0.025, 0.025 r_1], and r_1 s_1 = |s(q')| up to 0.0026(1+r_1). r_1 > 1.05 would give h_1 <= 0.024, s_1 >= 0.971, r_1 <= 1.04; so r_1 <= 1.05. A point of height h_2 > 0 has share <= 0.0513/(h_2+0.025) in q'; with N1 |s(q')| >= 0.918. So r_1 >= 0.91, h_1 <= 0.0275, |a| <= 0.165, L = (1+r_1)|p_1-q_0| >= 1.907. From |p_j| = 1: (l-eps)cos(om) = (d_3-d_2)/2+nu t_v, so |cos(om)| <= |d_2-d_3|/1.86+0.01.
(ii) *Axis bound.* (SB) for [q',p_1]: 0 <= -nu(b-c-0.064-0.033nu)+(0.032+0.13|a|)eps-0.07a^2-l lam_0 E L. The first bracket is > 0.2. With (L) for the farther one of p_2,p_3, D = max(d_2,d_3), offset length D t, t^2 = t_v^2+t_w^2 = 1-cos^2(om) (<= D):
t_w^2 kapp(D) <= (2(1+nu)^2/(l L)) max_a{((0.032+0.13|a|)eps-0.07a^2)/(lam_0(a)eps)} d_min/D =: r(eps) d_min/D; r(eps) is increasing, r(.054) = .0596, r(.068) = .0621, r(.083) = .065.   (A)
(iii) *Chord bound.* (SB) for [p_3,p_1] (n_13 = (p_1+p_3)/2, |n_13| <= 0.239, s_1 = s_2, |a_-| <= 0.165, lam_0 >= 0.572), with E kap_- <= |n_1|+|n_2|E|sin psi|, E L >= (E|sin psi|)^2/2: |n_1|(b_--0.7537-0.0325|n_1|) <= 0.544 n_2^2, so H := -<n_13,v> <= 2.43 n_2^2 if H > 0. Inserting n_13 = -(nu+d_3t_v/2)v'_f+A_f f-(d_3t_w/2)w_f, 0 <= A_f <= 0.27d_3^2+0.54nu d_3t_v (up to nu-terms absorbed by b nu): for d_3 <= 0.75: nu+d_3t_v/2 <= 0.894 d_3^2, so t_v <= 1.79 d_3.   (C)
(iv) *No high points.* If p_2 has offset (h_2^2+w_2^2)^{1/2} >= 0.62, then h_2 >= 0.533 (N1), its share is <= 0.092, d_3 <= 0.092|p_2-p_3| <= 0.14, and (C) gives <tau,v> <= 0.25+0.165*0.75 < 0.38; but over all positions allowed by N1, N2 <p_2-p_3,v>/|p_2-p_3| >= 0.543. Contradiction. (The same for p_3 is impossible, h_3 <= h(q')+...<= 0.027.) So all offsets are <= 0.62, D+d_min = |p_2-p_3| <= 0.815, and |<p_2-p_3,w_f>| <= 0.62 (w_f differs from w^ by an angle with tangent <= 0.246, n3hand.py).
(v) *End.* h(q')-h(p_3) <= 0.0513 gives d_3t_v <= (0.0597+0.165d_3|cos(om)|)/0.986 =: delta, with (C): t_v^2 <= 1.79 delta (for d_3 > 0.75 directly t_v <= delta/0.75). Table (n3hand.py), using t_w^2 >= 1-cos^2(om)-t_v^2, d_min <= min(D,0.62/t_w-D,0.815-D):

| D in | t_w^2 >= | left side of (A) >= | right side of (A) <= |
|---|---|---|---|
| (0,.32] | .841 | .0751 | .0596 |
| (.32,.36] | .828 | .0691 | .0621 |
| (.36,.42] | .806 | .0613 | .0578 |
| (.42,.50] | .772 | .0524 | .0430 |
| (.50,.65] | .692 | .0391 | .0318 |
| (.65,.815] | .590 | .0280 | .0150 |

So (A) is violated in all cases. Case B is impossible. As an independent check the function min(bound (SB) for the axis, for the two chords)-c, divided by eps, was maximised numerically over all triangles allowed by N1, N2 (n3e.py): largest value -0.035.

Hence every subsequence of (K_i) has a further subsequence that converges, after rotations, to conv{e,-e,arc}. **Statement 1 is proved** (exact certificates (a),(b); numerical verification of the explicit inequalities (PB), (PT), N2 and of the constants, with the stated margins).

## 3. Statement 2
Suppose it is false: K_i with o = 0, R = 1, D_i = diam K_i = 2-eta_i, eta_i -> 0, |g_i| >= (c_4/2)D_i = c-(c/2)eta_i. By "Known" eta_i > 0. |g_i| -> c, so by statement 1 (and its proof) after rotations K_i -> Om_*, nu_i -> nu_* := nu_{Om_*}, v_i = g_i/|g_i| -> v. I drop the index i. t = <x,e>, s = <x,v>, W = orthogonal complement of span(e,v).

*Contact points.* K cap S accumulates only at e, -e and the arc A. Let lambda be a contact measure (sum lambda_j p_j = 0), P_+, P_-, P_0 the points near e, -e, A, lambda_0 = lambda(P_0). Heights: the points of P_0 have <p,v> >= 0.8, those near +-e have <p,v> -> 0; so lambda_0 -> 0, lambda(P_+-) = 1/2+O(lambda_0+V). Here V = V_w+V_h, V_w = Var_+(w)+Var_-(w), V_h = Var_+(h)+Var_-(h) are the sums of the variances of the W-components w_j and of the heights h_j in P_+ and P_- (normalized weights). For p in P_+, p' in P_-: |p+p'|^2 = 4-|p-p'|^2 >= 4-(2-eta)^2. The mean of |p+p'|^2 over P_+ x P_- is V+o(V+lambda_0) (barycentre condition; the e-components have fourth order). So
V >= 4eta-eta^2-o(V+lambda_0).   (1)

*Chords.* For p_i in P_+, p_j in P_-, n_ij = (p_i+p_j)/2 = (height h_ij, W-part w_ij), (Z) and scaling give |g|-c <= E_nu[Lam_ij(u_ij(x))-c]. The planar supremum with chord half-length l and disc centre at depth kap below the chord is a C^2 function near (kap,l,a,cos psi) = (0,1,0,1), because the maximum over the two arc angles is non-degenerate; it is even in a. First derivatives: -b_1 in kap, c in l, c in cos psi; b_1 = 0.71500 (numerically, do3s2.py). The second order term in a is negative (PB). With u_W = W-part of u: kap = h_ij+<w_ij,u_W>+(third order), l-1 = -|n_ij|^2/2, so
Lam_ij-c <= (1-b_1)h_ij-b_1<w_ij,u_W>-(c/2)(|u_W|^2+|w_ij|^2)+C h_ij^2+o(..),   (2)
u_W = (w(x)-l_ij(t))/s+o(..), l_ij(t) = ((1+t)w_i+(1-t)w_j)/2.
Average (2) over (i,j) with weights proportional to lambda_i lambda_j(1-S(h_i+h_j-means)), S a large constant. The terms linear in w(x) have coefficient O(SV)+o(lambda_0) and are absorbed by -(c/2)|w(x)|^2/s^2. For fixed s >= s_0 > 0 the W-terms give
(1/4)[ (b_1(1+t)/s-c(1+t)^2/(2s^2)-c/2)Var_+(w)+(b_1(1-t)/s-c(1-t)^2/(2s^2)-c/2)Var_-(w) ];
for s < s_0 the right side of (2) is at most (1-b_1)h_ij+C|n_ij|^2, and nu(s < s_0) is small. The mean of h_ij is <= -(S/2)V_h-0.7lambda_0+o(V+lambda_0) (sum over P_+ and P_- of lambda_j h_j is <= -0.8 lambda_0). By nu -> nu_* and the symmetry of nu_* in t:
|g|-c <= -(k_*-o(1))V_w-(0.14 S-C')V_h-0.19 lambda_0+o(V+lambda_0), k_* = (1/4)[(c/2)(E_*((1+t^2)/s^2)+1)-b_1E_*(1/s)].
Numbers: E_*(1/s) = 1.67854, E_*((1+t^2)/s^2) = 4.78858, k_* = 0.19896. With S large and (1): |g| <= c-(k_*-o(1))4eta = c-(0.7958-o(1))eta. But |g| >= c-(c/2)eta = c-0.3449 eta. Contradiction. **Statement 2 is proved.**

## 4. Statement 3
Generalized body: a pair (K,nu), K = Hausdorff limit of convex bodies K_i, nu = weak limit of their normalized Lebesgue measures; g = barycentre of nu. Let Delta_4 > c_4/2 and let K_i be a maximizing sequence, o(K_i) = 0, R(K_i) = 1, |g_i|/D_i -> Delta_4. By the quoted statement (statement 4 of Part D, proved in my report T10/DO2) D_i^2 > 2.8 for large i, and by statement 2 D_i < 2-eps_0 for large i. By Blaschke's selection theorem a subsequence converges to (K,nu); o, R, the diameter and the barycentre are continuous, so o(K) = 0, R = 1, 2.8 <= D^2 <= (2-eps_0)^2, |g|/D = Delta_4. No limit body has a larger quotient. **Statement 3 is proved.**
