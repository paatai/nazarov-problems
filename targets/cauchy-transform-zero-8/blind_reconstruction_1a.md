Curated by Paata Ivanisvili

# N054, complex measures, part 1a (every item is a solution): blind reconstruction

Input: blind_inputs/n054_C1a_blind_statements.md (md5 0fe7914b2fec371b4793361077b9a627). No other file about this theorem was opened.

| claim of Theorem 1 | verdict | level |
|---|---|---|
| (0.1) is well defined (Z_phi not 0 a.e., Z injective modulo iota) | PROVED (sections 1-6) | 1 |
| F = Cc nu, nu = (1/2pi)(D_phi+iD_psi)1_{M_+} o Z^{-1}, finite, nu(C) = 0 | PROVED (section 7) | 1 |
| nu has no atoms | PROVED (7.5) | 1 |
| C(nu) = 0 at nu-a.e. point | PROVED (sections 8-10; black box [B2]) | 1 |

## 0. Plan

1. Windows: at every point y of the phi-segment of a generic x the squares of size r around y are, by (S), asymptotically flat squares as r -> 0. Compactness: rescaled maps Z converge to constants or to holomorphic maps C -> S^2.
2. A normalization makes the limit non-constant. At density points of {Z_phi = 0} the limit would have derivative 0: so Z_phi is not 0 a.e.
3. Area formula: Z is injective modulo iota, F is well defined. Partial integration along the orbits, with the sets A_k of (N), gives F = Cc nu.
4. No overlap of small windows with their images under iota; so the limits are Moebius maps. Comparing the scales r and r/2 (contractions) excludes a pole and shows that Z is asymptotically affine at every point of a generic segment.
5. A lemma in the plane: at nu-a.e. point F, blown up, tends to c(rho) times a constant sign or the sign function of a half-plane. At jump points of eps the line of this half-plane passes through the centre: otherwise the jump points on the neighbouring orbits would all lie on one side, for a set of base points of positive measure, which is impossible.
6. Then C_r nu(z) = o(|nu|(B(z,r))/r) at nu-a.e. z, and [B2] gives C(nu) = 0.

Result: Theorem 1 is proved completely (level 1), with [B2] as the only black box. Started 12:03 PM, finished 1:25 PM Pacific time, Dec 30, 2026.

## 1. Conventions and generic points

sg : C u {oo} -> S^2 in R^3 is the stereographic projection (conformal; area of S^2 = 4 pi). h_t(s) = phi_s psi_t x, k_s(t) = psi_t phi_s x as in (S). lam_phi(B) = int_M #{0 < s <= 1 : eps(phi_. x) jumps at s, phi_s x in B} dmu(x), a finite measure of mass Var_phi(eps) on M; lam_psi in the same way. If a property holds at all jump points of eps on the phi-orbit of mu-a.e. x, then it holds lam_phi-a.e. "Generic x" means: outside a mu-null set.

**1.1 Orbits miss points.** *For every z_0 in S^2 and mu-a.e. x: Z(phi_s x) is not z_0 for all s in R; the same for psi.* Let rho(z) = 1/(d log(e/d)), d = dist(z,z_0) < 1, rho = 0 elsewhere; rho in L^2(S^2). By (E2) and the invariance of mu, int_{-n}^n rho(Z(phi_s x))^2|Z_phi(phi_s x)|^2ds < oo for a.e. x and all n. If the continuous curve Z(phi_. x) takes the value z_0 but is not constant, there is a bounded interval (s_2,s_3) with Z = z_0 at one end and Z not z_0 inside; near this end log log(e/d) has an integrable derivative (<= rho|Z_phi|, Schwarz), but tends to oo: a contradiction. So the orbit misses z_0 or Z = z_0 on it, and by (E3) the second case has measure 0. In particular Z(phi_s x) is in C for all s, for a.e. x. []

**1.2 Approximate continuity.** Let g : M -> 𝒳 be measurable, 𝒳 a separable metric space. For a.e. x t -> g(psi_t x) is approximately continuous at t = 0: |{|t| < r : d(g(psi_t x),g(x)) > dl}| = o(r) for all dl > 0 (Lebesgue on the orbits, Fubini). We use it for g(x) = Z(phi_. x) in C([-l,l],S^2), for g(x) = 1_B(phi_. x) in L^1(-l,l), B measurable, and for the number and the positions of the jumps of eps(phi_. x) in (-l,l).

**1.3 Windows.** Let x be generic and l in N. By (S) (with the radius r/om and om^2 in place of om) and a diagonal argument there is om(r) -> 0 with r/om(r) -> 0 such that for small r there are T = T_r in (-r/om,r/om) and Sig = Sig_r in (-l,l) with complements of measure <= om(r)r, for which (S1)-(S3) hold on |s| < l, |t| < r/om(r) with all bounds <= om(r)r. For |s_0| < l and w = s+it (small letters s, t now in units of r), |s|,|t| < 1/om(r), put
W_r(w) = W_{x,s_0,r}(w) = phi_{s_0+rs}psi_{rt}x = h_{rt}(s_0+rs), rt in T_r.
By (S2) W_r is injective and mu(W_r(E)) = r^2|E| for small r. On every fixed square the set of the w with rt not in T_r has measure -> 0; functions of W_r(w) may be defined arbitrarily there. W_{r/2}(w) = W_r(w/2).

**1.4 Density.** *Let B in M be measurable. For a.e. x (and s_0 = 0) |{w in (-L,L)^2 : W_r(w) in B}| -> 4L^2 1_B(x) as r -> 0.* Let f = 1_B, f*_a(p) = sup_{0<r'<a}(1/2r')int_{-r'}^{r'}|f(phi_s p)-f(p)|ds; f*_a -> 0 a.e. as a -> 0. For Lr < a the mean of |f(phi_s psi_t x)-f(x)| over |s|,|t| < Lr is <= (1/2Lr)int_{|t|<Lr}(f*_a(psi_t x)+|f(psi_t x)-f(x)|)dt, whose upper limit as r -> 0 is f*_a(x) for a.e. x and all rational a. []

**1.5 Generic crossings.** Z^phi(p) denotes the value at p of the continuous version of Z on the phi-orbit of p, Z^psi(p) in the same way; both are defined on orbits of a.e. point and Z^phi = Z^psi = Z outside a null set. On single curves this says nothing at first: a crossing point of h_t and k_s could lie in the exceptional null set. Therefore: *Let N in M be mu-null, x generic. For small r there is T'_r in T_r with |(-Lr,Lr)\T'_r| = o(r) for every L, such that for t in T'_r, |t| < Lr, and every interval I in (-l,l), |I| <= Lr, the set of the s in I for which*

(1.5) *s in Sig_r and there are s',t' with |s'-s|,|t'-t| <= om r and k_s(t') = h_t(s') not in N*

*has measure >= |I| - o(r), with o(r) independent of I and t.*

Proof. For p in M let a_*(p) be the largest a such that (S) holds at p for this l and a given om with some del >= a and for all radii < a (a_* > 0 a.e.; {a_* >= a} is the projection of a Borel set of pairs (p;T,Sig), so it is measurable for the completed measure). By 1.2 for the indicator functions of {a_* >= a}, a = 1/j, there is a = a(x) > 0 such that a_*(psi_t x) >= a for all t in (-Lr,Lr) but a set of measure o(r); let T'_r be the set of these t in T_r for which also h_t(s') is not in N for a.e. s' (Fubini). Fix t in T'_r and put q = psi_t x, r < a. For small r |I| <= Lr < min(a,del)/2. Let J be the set of the s' in I with h_t(s') not in N and h_t(s') = k_s(t') for some s = s(s') in Sig_r, |s-s'|,|t'-t| <= om r. By (S3) at x |I\J| <= om r. By (S2) at q with the set Sig^q of the point q, (s',u) -> psi_u phi_{s'}q is injective and measure preserving on (J n Sig^q) x (-r,r), so
2r(|I|-2om r) <= mu(psi_{(-r,r)}h_t(J)).
But psi_u h_t(s') = psi_u k_s(t') = k_s(t'+u), and k is injective and measure preserving on (I' n Sig_r) x (t-2r,t+2r), I' the om r-neighbourhood of I, by (S2) at x (radius r/om). So the right side is <= |s(J)|*2(1+om)r (outer measure). Hence |s(J)| >= (|I|-2om r)/(1+om) >= |I|-(L+2)om r; s(J) lies in I' and all its points satisfy (1.5). As om is arbitrary, this is the claim (the constants are independent of I and t). [] 

The same holds with phi and psi exchanged. From now on x is generic for a countable list of null sets N which contains {Z^phi, Z^psi not both defined or different}. So at the crossings (1.5) Z^phi(h_t(s')) = Z^psi(k_s(t')); we write Z for both.

## 2. Compactness of blow-ups

**Lemma 2.** *Let x be generic, r_k -> 0, s_k in (-l,l) with |s_k| <= l' < l, W_k = W_{x,s_k,r_k}, and let M_k be Moebius maps. Then a subsequence of U_k = sg o M_k o Z o W_k converges in L^p_loc(C;R^3), p < oo, to a map Y : C -> S^2, which is constant or a rational map of degree <= 2; d_sU_k -> d_sY weakly in L^2_loc.*

Proof. (a) *Energy.* Units: s,t are divided by r_k. Let Y_k = sg o M_k o Z : M -> S^2 and V_k(s,t) = Y_k(psi_{r_kt}phi_{s_k+r_ks}x) for s_k+r_ks in Sig (V_k = const for the other s, a set of measure o(1)). By (S2) and (E2) (with h = the conformal factor of sg o M_k)
int int |d_sU_k|^2 <= int_M |(Y_k)_phi|^2dmu <= 2*4pi, int int |d_tV_k|^2 <= 8pi on (-L,L)^2.

(b) *Theta.* By (S3) k = h o Theta_k on a set G_k in (-L,L)^2 of measure 4L^2-o(1), Theta_k injective and measure preserving (h, k are), |Theta_k(w)-w| <= om -> 0. So V_k = U_k o Theta_k on G_k.

(c) *Compactness.* Let t_1 < t_2 be in (1/r_k)T'_{r_k}, 0 < dl < 1. For s in (-L,L) take the s~ in (s-dl,s+dl) for which k_{s~} has crossings (1.5) with h_{t_1} and with h_{t_2}; their measure is >= dl for large k. Going from (s,t_1) along h_{t_1} to the first crossing, along k_{s~} to the second one and back along h_{t_2}:
|U_k(s,t_1)-U_k(s,t_2)| <= sum_{i=1,2} int_{|s'-s|<2dl}|d_sU_k(s',t_i)|ds' + int_{t_1-om}^{t_2+om}|d_tV_k(s~,t')|dt'.
Take the mean over these s~, integrate over s in (-L,L) and over t_1 in (-L,L), t_2 = t_1+t_0. With (a) and Schwarz
limsup_k int int_{(-L,L)^2}|U_k(s,t+t_0)-U_k(s,t)|dsdt <= C_L(dl+|t_0|) for all dl > 0.
The horizontal differences are <= C_L|s_0| directly. By Riesz-Kolmogorov a subsequence converges in L^1_loc and a.e. to some Y : C -> S^2; |U_k| = 1 gives L^p_loc. By (a) d_sU_k -> d_sY weakly in L^2_loc, int|d_sY|^2 <= 8pi.

(d) *Cauchy-Riemann equation.* Since Z_psi = iZ_phi and sg o M_k is conformal, (Y_k)_psi = kap Y_k x (Y_k)_phi a.e. on M, kap = +1 or -1 fixed. Let chi in C_c^oo(C), a_k = d_sU_k. By (b) and change of variables with Theta_k
int V_k chi = int U_k (chi o Theta_k^{-1})+o(1) -> int Y chi, int d_tV_k chi = kap int (U_k x a_k)(chi o Theta_k^{-1})+o(1) -> kap int (Y x d_sY)chi,
because chi o Theta_k^{-1} -> chi uniformly, U_k -> Y strongly and boundedly, a_k -> d_sY weakly in L^2; the parts outside G_k are O(|(-L,L)^2\G_k|^{1/2}). Hence d_tY = kap Y x d_sY in L^2. Then Y x d_sY = kap d_tY and Y x d_tY = -kap d_sY, so d_s(Y x d_sY)+d_t(Y x d_tY) = 0 in the sense of distributions: Y is a weakly harmonic map into S^2 of finite energy, so it is smooth (Helein). By the first equation Y is holomorphic as a map C -> C u {oo}. Its energy is finite, so oo is a removable singularity, Y is rational, and 4pi deg Y = int|d_sY|^2 <= 8pi. []

The same lemma holds for windows W^psi(w) = psi_{t_0+rt}phi_{rs}x at the points of psi-segments (the roles of phi, psi are exchanged; orientation as in w = s+it).

## 3. Normalization; Z_phi is not 0 a.e.

**3.1.** *For generic x, |s_k| <= l' < l, r_k -> 0 there are Moebius maps M_k such that every limit Y in Lemma 2 is non-constant.* Let Q = (-1,1)^2, m_k = min_{b in S^2} med_{w in Q}|sg(Z(W_k(w)))-b| (med = lower median of the distribution on Q), attained at b_k; m_k <= sqrt 2, because for two antipodal points b, -b every value is within sqrt 2 of one of them. m_k > 0: otherwise Z = z on a set of positive measure in the image of W_k, against (E3). Let R_k be a rotation of S^2, read as a Moebius map, which carries b_k to the point 0 of C, and M_k = R_k/m_k. If Y = c in C, then Z o W_k would be at distance o(m_k) from the point R_k^{-1}(m_kc) on almost all of Q, against the minimality of m_k. If Y = oo, then |R_k Z W_k|/m_k -> oo in measure on Q, but |R_kZW_k| <= m_k on at least half of Q (the chordal distance 2|z|/(1+|z|^2)^{1/2} <= m_k <= sqrt 2 gives |z| <= m_k). []

**3.2.** *Z_phi is not 0 mu-a.e.* Let B = {Z_phi = 0}, mu(B) > 0, x in B generic (so 1.4 holds for B), s_0 = 0, r_k -> 0 and M_k as in 3.1. By 1.4 d_sU_k = 0 on (-L,L)^2 outside a set of measure o(1); since ||d_sU_k||_2 <= C, the weak limit d_sY is 0. So the holomorphic map Y is constant, against 3.1. []

## 4. No overlap with the image under iota

**4.1.** *mu{x : iota x in phi_R x} = 0.* Let E be this set, mu(E) > 0, and c : E -> R measurable (uniformization theorem) with iota x = phi_{c(x)}x. Let x in E be generic, c = c(x), l > |c|+3, and let r be small. By 1.2 psi_tx in E and |c(psi_tx)-c| < del/8 for all t in (-2r,2r) but a set D of measure o(r). For u in (-1,1), t in (r/2,r) consider the point
p = iota psi_t phi_u x = psi_{-t}phi_{-u}iota x = psi_{-t}phi_{c-u}x = k_{c-u}(-t).
By (S3), for all (u,t) but a set of measure o(r), k_u(t) = h_{t*}(u*) and k_{c-u}(-t) = h_{t'}(u') with t*,t' in T, and t*-t, u*-u, t'+t, u'-(c-u) all O(om r). Since (u,t) -> (u*,t*) is measure preserving (locally injective, finitely many pieces), t* is not in D for all (u,t) but a set of measure o(r). For a pair (u,t) without these exceptions
p = iota phi_{u*}psi_{t*}x = phi_{-u*}iota psi_{t*}x = phi_{c(psi_{t*}x)-u*}psi_{t*}x = h_{t*}(c(psi_{t*}x)-u*), and p = h_{t'}(u').
The two s-coordinates differ by less than del/2, and t* > r/4 > -r/4 > t'. This contradicts the injectivity in (S2). []

**4.2.** *For generic x and every l: let R_r be the set of the t in T_r, |t| < r, for which there are t* in T_r, |t*| < r, |s| < l with iota psi_tx = phi_s psi_{t*}x. Then |R_r| = o(r).* Suppose |R_{r_k}| >= e_0r_k, r_k -> 0. Choose s(t), t*(t) measurably on R_{r_k}. Let B_1,B_2,... be Borel sets that separate the points of M. By 1.2 (for x generic) the functions s -> 1_{B_i}(phi_s psi_tx) and s -> 1_{B_i}(iota phi_s psi_tx) in L^1(-3l,3l) are approximately continuous in t at t = 0. If D in T_{r_k} is a set of measure o(r_k), then the set R' = {t in R_{r_k} : t*(t) in D} has measure o(r_k): the points phi_{-u}iota psi_tx = iota phi_u psi_tx, 0 < u < del, t in R', form a set of measure del|R'| by (S2), and it lies in the union of the h_{t'}((-3l,3l)), t' in D, of measure <= 6l|D|. So there are t_k in R_{r_k} such that both t_k and t*(t_k) are good for i <= k with error 1/k. From
iota phi_s psi_{t_k}x = phi_{-s}iota psi_{t_k}x = phi_{s(t_k)-s}psi_{t*(t_k)}x
and s(t_k) -> c_0 (subsequence) we get 1_{B_i}(iota phi_sx) = 1_{B_i}(phi_{c_0-s}x) for all i and a.e. |s| < l. So iota phi_sx = phi_{c_0-s}x for some s, and iota x = phi_{c_0}x. This is excluded for generic x by 4.1. []

## 5. Z is asymptotically affine at every point of a generic orbit

Let x be generic, s_0 in R arbitrary, l > |s_0|+2, y = phi_{s_0}x, z_0 = Z(y) (in C, by 1.1), W_r = W_{x,s_0,r}, Q_L = (-L,L)^2.

**5.1 Multiplicity one.** Let E_{r,L} be the set of the w = s+it in Q_L with rt in T_r\R_{Lr} (R from 4.2 with 2l+2 in place of l). |Q_L\E_{r,L}| -> 0. If W_r(w) = iota W_r(w'), w,w' in E_{r,L}, then iota psi_{rt'}x = phi_{2s_0+rs+rs'}psi_{rt}x, so rt' in R_{Lr}: impossible. So W_r(E_{r,L}) and its image under iota are disjoint. Since Z o iota = Z and |Z_phi| o iota = |Z_phi|, (E2) gives for Borel h >= 0
(5.1) int_{E_{r,L}} h(Z(W_r(w)))|rZ_phi(W_r(w))|^2dw <= int h dA.
Hence in Lemma 2 (with these windows) int|d_sY|^2 <= 4pi: *every non-constant limit is a Moebius map.*

**5.2.** *For every eta > 0 and r < r_eta there is a Moebius map T_r with |{w in Q_8 : |T_r^{-1}(Z(W_r(w)))-w| > eta}| < eta.* Otherwise there is a sequence r_k -> 0 of exceptions; but by 3.1, Lemma 2 and 5.1 M_k o Z o W_{r_k} -> T in measure on bounded sets for a subsequence, T Moebius, and T_{r_k} = M_k^{-1} o T is a good choice. We take eta = eta(r) -> 0.

**5.3 Comparison of scales.** Since W_{r/2}(w) = W_r(w/2), the Moebius map A_r = T_r^{-1} o T_{r/2} satisfies A_r(w') = w/2+O(eta) for points w' = w+O(eta), where w runs through Q_8 without a set of measure 5eta. A Moebius map is determined by three values, continuously; so A_r -> (w -> w/2) uniformly on |w| <= 4 and, in the spherical metric, on S^2. Let |A_r(w)-w/2| <= eta'(r) on |w| <= 4, eta' -> 0 monotonically; by Cauchy |A_r'-1/2| <= C eta' on |w| <= 3. So the sets A_rA_{r/2}...A_{r2^{-n}}({|w| <= 3}) are nested with diameters <= 6(1/2+C eta')^{n+1}; their intersection is one point xi_r, xi_r = A_r(xi_{r/2}), |xi_r| <= 2eta'(r). As T_rA_r = T_{r/2}, the value T_r(xi_r) is the same for r, r/2, r/4,...

*It is z_0.* By 1.2 for g = Z(phi_. x) in C([-l,l],S^2) and the continuity of Z(phi_. x) there are for r_n = r2^{-n} points w_n in Q_1 with Z(W_{r_n}(w_n)) -> Z(phi_{s_0}x) = z_0 and u_n = T_{r_n}^{-1}(Z(W_{r_n}(w_n))) in Q_2. But T_{r_n}(u_n) = T_r(A_r...A_{r_{n-1}}(u_n)) -> T_r(xi_r).

**5.4 The pole goes to infinity.** Let p(r) = T_r^{-1}(oo); p(r) is not xi_r because z_0 is not oo; p(r) = A_r(p(r/2)). If |p(r/2)| <= 3 then |p(r)-xi_r| <= (1/2+C eta')|p(r/2)-xi_{r/2}|. So along r, r/2, r/4,... the distance to xi grows by a factor > 3/2 until |p| > 3 for the first time; |p(r)| > 3 implies |p(r/2)| > 3 (A_r maps |w| <= 3 into |w| <= 2). As A_r^{-1} -> 2w uniformly on S^2, p(r2^{-n}) -> oo. To have this for r -> 0 (not only along r2^{-n}) we need p(r) not in a neighbourhood of xi_r for r in some interval [r_1/2,r_1]: the maps w -> Z(W_r(w)) depend continuously on r (in measure: dilations of one function of (s,t)) and are not constant on sets of positive measure (E3), so by 5.2 the T_r, r in [r_1/2,r_1], stay in a compact set of the Moebius group. []

**5.5 Affine asymptotics.** *There is a continuous function a(r) (not 0, a(r) -> 0) such that for every L*
(5.5) Z(W_r(w)) = z_0+a(r)(w+o(1)) *in measure on Q_L as r -> 0, and a(la r)/a(r) -> la uniformly for la in [1/2,1].*
Proof. T_r(xi_r) = z_0, xi_r -> 0, p(r) -> oo: so T_r(w) = z_0+a(r)(w+o(1)) uniformly on compact sets, a(r) = T_r'(xi_r). This gives (5.5) on Q_8; on Q_L, L > 8, limits of T_r^{-1} o Z o W_r (which exist by Lemma 2) are Moebius maps equal to w on Q_8. Since W_{la r}(w) = W_r(la w), (5.5) with r and la r gives a(la r) = la a(r)(1+o(1)); uniformity because one can take la = la_k -> la_oo. So replacing a(r)/r by the piecewise linear interpolation of its values at r = 2^{-n} changes a only by a factor 1+o(1). [] For small rho > 0 there is r = r(rho) with |a(r)| = rho, r(rho) -> 0.

**5.6 Strong convergence.** *Let Zh_r(w) = (Z(W_r(w))-z_0)/a(r). Then d_sZh_r -> 1 in measure on Q_L, and |d_sZh_r|^2 -> 1 in L^1 on {w in E_{r,L} : |Zh_r(w)| <= 4L}.* Proof. U_r = sg o Zh_r -> sg in measure, d_sU_r -> d_s sg weakly in L^2_loc(C) (Lemma 2), and by (5.1) ||1_{E_{r,L'}}d_sU_r||^2 <= 4pi = ||d_s sg||^2_{L^2(C)} for every L'. The scalar product of 1_{E_{r,L'}}d_sU_r and d_s sg tends to int_{Q_{L'}}|d_s sg|^2 >= 4pi-e(L'), e(L') -> 0. So limsup_r ||1_{E_{r,L'}}d_sU_r-d_s sg||^2 <= 2e(L') for all L', and for L' -> oo 1_{E_{r,L}}(d_sU_r-d_s sg) -> 0 in L^2(Q_L) (sets E_{r,L'} instead of E_{r,L} differ by o(1) in measure; we take L' = L'(r) -> oo slowly and use E_{r,L'} n Q_L as E_{r,L}). On {|Zh_r| <= 4L} sg^{-1} is smooth with bounded derivatives, so d_sZh_r-1 -> 0 in L^2 there; {|Zh_r| > 4L} has measure o(1). []

**5.7.** *For mu-a.e. x (s_0 = 0): a(r)/r -> Z_phi(x).* By 1.4 for the sets {Z_phi in D}, D rational discs, Z_phi(W_r(w)) -> Z_phi(x) in measure, and d_sZh_r(w) = rZ_phi(W_r(w))/a(r) -> 1 in measure. []

**5.8 psi-orbits.** Everything in 5.1-5.6 holds with phi and psi exchanged: for generic x and all t_0, for W_r^psi(w) = psi_{t_0+rt}phi_{rs}x, w = s+it, we get Z(W_r^psi(w)) = Z(psi_{t_0}x)+a(r)(w+o(1)) in measure with a function a of the same kind (Z_psi = iZ_phi gives the orientation).

## 6. Area formula, definition of F, blow-up of F^2

**6.1 Charts.** *Countably many charts h^{(x_j)} : I_j x T_j -> M (x_j generic, I_j an interval of length del(x_j) around 0, T_j = T for one small radius) cover M up to a null set.* Take a countable union U of maximal measure (for a finite measure equivalent to mu). If mu(M\U) > 0, then by 1.4 for B = M\U and a generic x in B the chart at x covers a part of B of positive measure: contradiction.

**6.2 Approximate differentiability.** Let G(s,t) = Z(h(s,t)) in the chart at x_j. For a.e. t_1 in T_j the point q = psi_{t_1}x_j is generic, and W_{q,s_1,r}(w) = phi_{s_1+rs}psi_{t_1+rt}x_j = h(s_1+rs,t_1+rt). So 5.5 holds for G at (s_1,t_1), for all s_1; and if (s_1,t_1) is a point of approximate continuity of Z_phi o h (a.e. point), then a(r)/r -> Z_phi(h(s_1,t_1)) as in 5.7. Thus G is approximately differentiable a.e. with the differential dw -> Z_phi dw and the Jacobian |Z_phi|^2.

**6.3 Area formula.** Hence (Federer 3.1.8, 3.1.16, 3.2.3: outside a null set G is Lipschitz on each of countably many sets) there is M' in M, mu(M\M') = 0, with
(6.1) int_E|Z_phi|^2dmu = int_C #(E n Z^{-1}(z))dA(z) for all measurable E in M'.
We may take M' = iota M' without fixed points of iota. By (E2) int_D #(M' n Z^{-1}(z))dA <= 2|D| for all Borel D, so #(M' n Z^{-1}(z)) <= 2 for a.e. z; the number is even, because Z o iota = Z. *So for a.e. z the fibre M' n Z^{-1}(z) is empty or exactly {x,iota x}.* As Z_phi is not 0 a.e., M' n Z^{-1}(D) is mu-null if |D| = 0. Since Z_phi o iota = -Z_phi and eps o iota = -eps, the function eps/Z_phi has the same value at x and iota x. So F(z) = eps(x)/Z_phi(x) (z in Z(M'), fibre {x,iota x}), F = 0 off Z(M'), is defined a.e.; another choice of M' changes F only on a null set by (6.1). **F is well defined.** For g >= 0
(6.2) int_{Z(M')} g dA = (1/2) int_M g(Z)|Z_phi|^2dmu.

**6.4 Transfer.** Let y = phi_{s_0}x be any point on the phi-orbit of a generic x; z_0, W_r, a(r), Zh_r as in section 5. By (5.1) and 5.6 |{w in Q_L : Zh_r(w) in D}| <= |D|+o(1) uniformly in D in Q_{2L}. By (6.1) with multiplicity one on E_{r,L}, for E' in E_{r,L} n {|Zh_r| <= 4L}: |Zh_r(E')| = int_{E'}|d_sZh_r|^2 = |E'|+o(1); as Zh_r(w) = w+o(1) in measure, Zh_r(E_{r,L}) covers Q_L up to a set of area o(1). For a.e. w
(6.3) (a(r)/r)F(z_0+a(r)Zh_r(w)) = eps(W_r(w))/d_sZh_r(w) = eps(W_r(w))+o(1) in measure on Q_L.
The set of the w' in Q_L with |(a/r)^2F(z_0+aw')^2-1| > dl is, up to area o(1), contained in the image under Zh_r of {w in E_{r,L} : |(d_sZh_r)^{-2}-1| > dl}; the area of this image is o(1). So
(6.4) (a(r)/r)^2F(z_0+a(r)w)^2 -> 1 *in measure on every Q_L, r -> 0.*
Moreover: if f_r is a precompact family in measure on Q_{2L}, then f_r(Zh_r(w))-f_r(w) -> 0 in measure on Q_L (approximate the limits by continuous functions and use the first estimate). (6.5)
The same holds at the points of psi-orbits (5.8).

## 7. F = Cc nu; nu is finite, nu(C) = 0, no atoms

**7.1 Partial integration.** Let g : M -> R be bounded, integrable, with locally finitely many jumps on orbits, piecewise constant along the phi-orbits, Var_phi(g) < oo, and let u = f o Z, f in C_c^oo(C). Then
(7.1) int_M g u_phi dmu = -D_phi g(u).
For a.e. x: int_0^1 (g u_phi)(phi_sx)ds = g(phi_{1+}x)u(phi_1x)-g(phi_{0+}x)u(x)-sum_{0<s<=1}[jump of g(phi_.x) at s]u(phi_sx). Here u_phi in L^2(M) by (E2), g in L^2, so we may integrate over M; the first two terms cancel since phi preserves mu. In the same way with psi. For f = 1 the same computation gives D_phi g(1) = 0.

**7.2 The sets A_k.** Take A_k from (N); after passing to a subsequence sum_k(Var_phi(1_{A_k})+Var_psi(1_{A_k})) < oo. Put g_k = eps 1_{A_k} (integrable, Var < oo) and F_k = F 1_{Z(A_k n M')}. By (6.2) int|F_k|^2dA = mu(A_k)/2 < oo. From Z_psi = iZ_phi
(f o Z)_phi+i(f o Z)_psi = [f_zZ_phi+f_{z^-}conj(Z_phi)]+i[if_zZ_phi-if_{z^-}conj(Z_phi)] = 2f_{z^-}(Z)conj(Z_phi).
So by (6.2) and (7.1)
int F_k d_{z^-}f dA = (1/2)int_M (g_k/Z_phi)f_{z^-}(Z)|Z_phi|^2dmu = (1/4)int_M g_k[(f o Z)_phi+i(f o Z)_psi]dmu = -(1/4)(D_phi+iD_psi)g_k(f o Z).
Hence d_{z^-}F_k = pi nu_k with nu_k = (1/4pi)Z_*((D_phi+iD_psi)g_k), a finite complex measure, nu_k(C) = 0.

**7.3 F_k = Cc nu_k.** e = F_k-Cc nu_k is in L^1_loc and d_{z^-}e = 0, so e is entire. int_{|z|<R}|F_k|dA <= (pi R^2)^{1/2}||F_k||_2 and int_{|z|<R}|Cc nu_k|dA <= 2pi R|nu_k|(C). So the mean of |e| over |z| < R is O(1/R), and e = 0.

**7.4 Limit.** For a.e. x sum_k #(jumps of 1_{A_k}(phi_.x) in (-1,2]) < oo and 1_{A_k}(phi_sx) -> 1 for a.e. s. So for k >= k(x) 1_{A_k}(phi_.x) = 1 on (-1,2), i.e. g_k = eps there. By dominated convergence (majorant: twice the number of jumps of eps, and Var_phi(1_{A_k}) -> 0) ||D_phi(g_k-eps)|| -> 0; the same for psi. As D_phi eps = 2D_phi 1_{M_+}, nu_k tends in total variation to
nu = (1/4pi)Z_*((D_phi+iD_psi)eps) = (1/2pi)Z_*((D_phi+iD_psi)1_{M_+}).
So nu is finite, nu(C) = 0, and Cc nu_k -> Cc nu in L^1_loc. On the other side F_k -> F a.e. (for a.e. z in Z(M') with fibre {x,iota x}: 1_{A_k}(x) -> 1; null sets of x have null images). **So F = Cc nu a.e., and int f dnu = (1/2pi)(D_phi+iD_psi)1_{M_+}(f o Z).**

**7.5.** The jumps of eps are +2 or -2, so
(7.2) |nu| <= (1/2pi)Z_*(lam_phi+lam_psi).
**No atoms:** by 1.1 the orbits of a.e. x miss a given z_0, so (lam_phi+lam_psi){Z = z_0} = 0 and |nu|({z_0}) = 0.

## 8. A lemma in the plane

nu is a finite complex measure on C, F = Cc nu, nu = u|nu|, |u| = 1, m(rho) = |nu|(B(z_0,rho)), B_rho = B(z_0,rho).

**Lemma 8.** *For |nu|-a.e. z_0 the following holds. Suppose there is a continuous c(rho) in C\{0}, 0 < rho < rho_0, with*
(8.1) (F(z_0+rho zeta)/c(rho))^2 -> 1 *in measure on bounded sets, rho -> 0.*
*Then F_rho(zeta) = F(z_0+rho zeta)/c(rho) is precompact in L^1_loc(C), m(rho) <= C rho|c(rho)|, and every limit of F_rho (rho_k -> 0) is*
(8.2) F^oo(zeta) = sgn(Re(conj(v)zeta)-d), |v| = 1, -oo <= d <= oo (d = -oo, oo: constants 1, -1).
*If all limits have d = 0 then C_rho nu(z_0) = o(m(rho)/rho).*

Proof. We take z_0 such that m(rho) > 0 for rho > 0 and int_{B_rho}|u-u(z_0)|d|nu| = o(m(rho)) (Besicovitch); so |nu(B_rho)| >= m(rho)/2 for small rho.

(a) By (8.1) at rho and 2rho |c(2rho)|/|c(rho)| -> 1. So for small rho_1: |c(2^jrho)| <= 2^{j/2}|c(rho)| if 2^jrho <= rho_1, and rho/|c(rho)| -> 0.

(b) For a.e. rho' nu(B_{rho'}) = (1/2pi i)int_{|z-z_0|=rho'}F dz (Fubini). Mean over rho' in (rho,2rho): m(rho) <= (1/pi rho)int_{B_{2rho}}|F|dA.

(c) *Small sets.* Let A in B_{2rho}, |A| <= e rho^2, e <= 1. Write F = Cc(nu|B_{4rho})+h. Then int_A|Cc(nu|B_{4rho})|dA <= 2(pi|A|)^{1/2}m(4rho). On B_{2rho} |h'| <= 4int_{|w-z_0|>=4rho}d|nu|/|w-z_0|^2, so osc h <= S(rho) = C sum_{j>=2}4^{-j}m(2^{j+1}rho)/rho. There is a point z_1 in B_{2rho} with |F(z_1)| <= 2|c(rho)| and |Cc(nu|B_{4rho})(z_1)| <= Cm(4rho)/rho (Chebyshev), so |h| <= 2|c(rho)|+Cm(4rho)/rho+S(rho) on B_{2rho}. As m(4rho)/rho <= CS(rho),
(8.3) int_A|F|dA <= Ce^{1/2}rho^2(|c(rho)|+S(rho)).

(d) *m(rho) <= C rho|c(rho)|.* Let A be the set where |F| > 2|c(rho)| in B_{2rho}; |A| <= e(rho)rho^2, e(rho) -> 0. By (b), (c) m(rho)/rho <= C|c(rho)|+Ce(rho)^{1/2}S(rho). Put g(rho) = m(rho)/(rho|c(rho)|). By (a) the terms of S(rho)/|c(rho)| with 2^{j+1}rho <= rho_1 are <= C2^{-j/2}g(2^{j+1}rho); the other ones have the sum <= C rho|nu|(C)/(rho_1^2|c(rho)|) = o(1). So g(rho) <= C+(1/2)sup_{rho<=rho'<=rho_1}g(rho') for all rho <= rho_1, if rho_1 is small. The supremum is finite (c is continuous), hence g <= 2C on (0,rho_1].

(e) *Compactness.* By (d), (a) S(rho) <= C|c(rho)|, so (8.3), used at the scale Rrho, shows that F_rho is uniformly integrable on B(0,R) for every R; with (8.1): |F_rho| -> 1 in L^1_loc. Let nu_rho(E) = nu(z_0+rho E)/(rho c(rho)); d_{zeta^-}F_rho = pi nu_rho and |nu_rho|(B(0,R)) = m(Rrho)/(rho|c(rho)|) <= C_R. F_rho = Cc(nu_rho|B(0,2R))+(holomorphic and bounded in L^1(B(0,2R))), so F_rho is precompact in L^1(B(0,R)). Let F_{rho_k} -> F^oo in L^1_loc; F^oo = 1 or -1 a.e. After passing to a subsequence |nu_{rho_k}| -> th weakly*, and |c(rho_k)|u(z_0)/c(rho_k) -> v, |v| = 1. By the choice of z_0 nu_{rho_k} -> v th weakly*. So
(d_1+i d_2)F^oo = 2pi v th, th >= 0, F^oo real:
the distributional gradient of F^oo is 2pi th times the constant unit vector v. So F^oo is a nondecreasing function of Re(conj(v)zeta) alone with the values 1, -1: this is (8.2). If d is finite, th = (1/pi)H^1 on the line {Re(conj(v)zeta) = d}. (8.4)

(f) *Circle means.* For a.e. rho the mean of F over |z-z_0| = rho is C_rho nu(z_0), since the mean of 1/(z-w) over this circle is 1/(z_0-w) for |w-z_0| > rho and 0 for |w-z_0| < rho.

(g) Suppose that all limits have d = 0. Let 0 < dl < 1. The mean over rho' in (rho,(1+dl)rho) of C_{rho'}nu(z_0) is c(rho) times the value at F_rho of a continuous functional on L^1(B(0,2)) (mean over 1 < |zeta| < 1+dl with the weight 1/|zeta|, normalized), which vanishes at the functions (8.2) with d = 0. So it is o(|c(rho)|). For rho < rho' < (1+dl)rho
|C_{rho'}nu(z_0)-C_rho nu(z_0)| <= |nu_rho|({1 <= |zeta| <= 1+dl})|c(rho)| <= (2dl/pi+o(1))|c(rho)| by (8.4).
As dl is arbitrary, C_rho nu(z_0) = o(|c(rho)|). Finally m(rho)/rho = |c(rho)||nu_rho|(B(0,1)) >= (2/pi-o(1))|c(rho)|. []

**8.1 Points to be considered.** Let Y^phi be the set of the pairs (x,s_0), x generic, 0 < s_0 <= 1 a jump point of eps(phi_.x), with the measure Lam_phi(B) = int_M #{s : (x,s) in B}dmu(x), B in Y^phi. The image of Lam_phi under (x,s_0) -> Z(phi_{s_0}x) is Z_*lam_phi. Y^psi and Lam_psi are defined in the same way. Let (x,s_0) in Y^phi, z_0 = Z(phi_{s_0}x), W_r = W_{x,s_0,r}. For small rho take r = r(rho) with |a(r)| = rho (5.5) and c(rho) = r/a(r); with zeta = (a(r)/|a(r)|)w
(8.5) F_rho(zeta) = (a(r)/r)F(z_0+a(r)w) =: f_r(w),
and (6.4) is (8.1). (|a| may be taken increasing, by an interpolation as in 5.5; so r(rho), c(rho) are continuous.) Let N_1 be the |nu|-null set of Lemma 8. *If z_0 is not in N_1, then the functions e_r(w) = eps(W_r(w)) are precompact in L^1_loc(C) as r -> 0, e_r-f_r -> 0 in measure on every Q_L, and the limits of e_r are the functions (8.2) (in w, with the same d).* Indeed f_r is precompact by Lemma 8, so f_r(Zh_r(w))-f_r(w) -> 0 in measure by (6.5), and f_r(Zh_r(w)) = e_r(w)+o(1) by (6.3).

## 9. The boundary line passes through the centre

Let Y_1 be the set of the pairs (x,s_0) in Y^phi for which e_r is precompact in L^1_loc with all limits of the form (8.2), and Y_2 the set of the pairs in Y_1 for which some limit has d not 0 (d = oo, -oo included).

**9.1.** *If (x,s_0) in Y_2, then there is sig in {1,-1} with e_r -> sig in measure on every Q_L as r -> 0.*
Let H be the (compact) set of the functions (8.2) and D(h) = |d| in [0,oo]. Take h_r in H next to e_r in L^1(Q_8); ||e_r-h_r||_{L^1(Q_8)} -> 0. The function min(D,3) is continuous on H in the metric of L^1(Q_8). As e_{la r}(w) = e_r(la w) for la in [1/2,1],
min(D(h_{la r}),3) >= min(D(h_r)/la,3)-o(1), r -> 0.
Let a limit along r_k have |d| > 0, kap = min(|d|,1)/2. For a large k D(h_{la r_k}) >= kap for all la in [1/2,1]; by the inequality with la = 1/2 the number min(D,3) grows along r, r/2, r/4,... by a factor >= 3/2 until it is >= 2.9, and then it stays >= 2.9. So for all small r h_r is constant = sig(r) on Q_1, ||e_r-sig(r)||_{L^1(Q_1)} -> 0; sig(la r) = sig(r) for la in [1/2,1], so sig(r) = sig. Finally ||e_r-sig||_{L^1(Q_L)} = L^2||e_{Lr}-sig||_{L^1(Q_1)} -> 0. []

**9.2.** *Lam_phi(Y_2) = 0.* Suppose Lam_phi(Y_2) > 0. For p in M (l = 3) let s_1(p) < ... < s_n(p) be the jump points of eps(phi_.p) in (-3,3), n = n(p). By the definition of Lam_phi there is a set X of positive measure such that for x in X there is i with 0 < s_i(x) <= 1 and (x,s_i(x)) in Y_2; by passing to a subset of positive measure, i, n, sig and the sign of the jump do not depend on x. Say eps(phi_.x) jumps at s_i(x) from sig to -sig (case A); in the case B, from -sig to sig, the argument is the same with reversed inequalities. By 1.2 for the map p -> (n; s_1,...,s_n; signs of the jumps) for all t in (-r,r) but a set of measure o(r) the function eps(phi_.psi_tx) has the same number of jumps, with the same signs, and |s_j(psi_tx)-s_j(x)| = o(1). So near s_i(x) (in a neighbourhood independent of r) eps(phi_s psi_tx) = sig for s < s_i(psi_tx) and = -sig for s > s_i(psi_tx). By 9.1, for all t in (-r,r) but a set of measure o(r), eps(phi_{s_i(x)+s}psi_tx) = sig for some s in (r/2,r). Hence
(9.1) s_i(psi_tx) >= s_i(x)+r/2 for all t in (-r,r) but a set of measure <= r/10, if r < r_2(x).
By passing to a subset X_2 of X of positive measure we have r_2(x) >= r_2 > 0 on X_2. Take a generic x_* in X_2 and r < r_2 such that K = {t in (-r,r) : psi_tx_* in X_2} has measure >= 2r-r/100. Put q(t) = s_i(psi_tx_*), t in K, and
Pi = {(t,t') in K x K : |t-t'| < r}, |Pi| >= 3r^2-r^2/20; P = {(t,t') in Pi : q(t') >= q(t)+r/2}.
By (9.1) for the points x = psi_tx_* (psi_{t'-t}psi_tx_* = psi_{t'}x_*) |Pi\P| <= |K|r/10 <= r^2/5. The reflected set {(t,t') : (t',t) in P} lies in Pi, has the measure |P| and is disjoint from P. So 2|P| <= |Pi| and |Pi| <= 2|Pi\P| <= 2r^2/5: contradiction. []

(All sets here are measurable for the completed measures: limits r -> 0 can be taken along rational r, because dilations act continuously in L^1_loc.)

**9.3.** The same holds for psi: with W_r^psi of 5.8, Y^psi, Lam_psi and the analogous set Y_2^psi, Lam_psi(Y_2^psi) = 0. (Exchange phi and psi; 1.2, 5.8, 6.4 are symmetric.)

## 10. Conclusion: C(nu) = 0 at |nu|-a.e. point

Let B' be the set of the z not in N_1 which are neither Z(phi_{s_0}x) with (x,s_0) in Y^phi\Y_2^phi nor Z(psi_{t_0}x) with (x,t_0) in Y^psi\Y_2^psi. The preimage of B' in Y^phi lies in Y_2^phi, the one in Y^psi in Y_2^psi. So by (7.2), 9.2, 9.3 |nu|(B') = 0. For |nu|-a.e. z_0 we therefore have (8.1), and by 8.1 all limits (8.2) are limits of e_r for a pair which is not in Y_2: they have d = 0. By Lemma 8
(10.1) C_rho nu(z_0) = o(|nu|(B(z_0,rho))/rho), rho -> 0, *for |nu|-a.e. z_0.*
So the second set in [B2] has full |nu|-measure. As nu has no atoms, |nu| = nu_1+nu_2, nu_1 = sum_i g_iH^1|_{Gam_i}, and |nu| has zero linear density at the points of nu_2. The upper linear density of a finite measure is finite outside an H^1-null set, and nu_1 << H^1; so |nu|(B(z_0,rho))/rho is bounded as rho -> 0 at |nu|-a.e. z_0, and (10.1) gives C_rho nu(z_0) -> 0. **Hence C(nu) = 0 |nu|-a.e.** []

(At nu_2-a.e. point the density and C(nu) are 0, so nu_2 = 0 by [B1]: nu is carried by countably many rectifiable curves.)

## 11. Remarks for an auditor

- *Used:* (S1) not at all, (S2) and (S3) everywhere (the crossings are taken from (S3), see 1.5); the measures of phi_{(0,1)}(P\H), psi_{(0,1)}(H\P) in (S3) are not used; (N) only in section 7; (E3) in 1.1, 3.1, 5.4; "iota has no fixed points" only in 6.3, the relations iota phi_s = phi_{-s}iota, iota psi_t = psi_{-t}iota in 4.1, 4.2, 5.1, 6.3.
- *Black boxes:* [B2] (second set) in section 10. [B1] only for the last remark. [B3] and [Q] are not used. Property (P) is not used.
- *Quoted theorems:* Besicovitch differentiation; Riesz-Kolmogorov; Helein's theorem (weakly harmonic maps from a plane domain into S^2 are smooth), C. R. Acad. Sci. Paris 311 (1990); area formula for approximately differentiable maps (Federer 3.1.8, 3.1.16, 3.2.3); measurable uniformization; Weyl's lemma.
- *Non-constancy of the blow-ups comes only from the jumps of eps.* For nu = g dA condition (8.1) can hold with constant limits; there Lemma 8 gives nothing.
- *Points that need care:* 1.5 (without it Z^phi and Z^psi could differ at all crossings), 4.1, 5.3-5.4, 9.2.
- No numerical tests were made; none are needed for the proof.
