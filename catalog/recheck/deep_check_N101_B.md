Curated by Paata Ivanisvili

# N101 (Reinhardt's conjecture, smoothed octagon): second independent deep reading (B)

Reading of 22 December 2026, 00:10--02:30 PT. The verdict below and Sections 1--9 were put on file at 02:28 PT, before the first report was
opened (comparison: Section 10). Sources and programs only in `/tmp/n101B`.

## 1. Verdict

**VALID WITH FIXES.** Theorem 1 of the text is proved. I found no error in the arguments that the text gives itself; every
lemma was re-derived and every finite computation was repeated with own programs (exact rational arithmetic, or interval
arithmetic with outward rounding). The fixes concern only results that the text *quotes*: several of them are only sketched, only
qualitative, or stated in a slightly wrong form in the quoted sources. Section 5 contains complete proofs of all of them, so the
chain "definition of the density -> theorem" is now complete without any appeal to a formalization or to an unverified computation.
The question of the sheet is answered completely, including the equality case; nothing stays open.

## 2. Text read, provenance, reception

- T. C. Hales, *Streamlining Three Recent Proofs of the Reinhardt Conjecture*, identifier 2611.01057v1 on hexagonmath.org,
  25 November 2026, 39 pages, unrefereed preprint; PDF md5 `705abddc639365becb29459c67043af6`, TeX (2946 lines) md5
  `e8fe808ca2471e094ffaadf7b335458a`. On 22 December 2026 this was the only version (v2 and v3 do not exist).
- Provenance: contributed by T. C. Hales; automated assistance for the text is disclosed by the contributor; the page says that
  some parts, but not all, were checked and understood by a human. The scripts that accompany the text were neither used nor opened.
- Reception: no erratum, no withdrawal, no objection and no published human check were found on 22 December 2026 (page of the
  preprint, arXiv, web search).
- Quoted sources, opened: Hales--Vajjha arXiv:2405.04331v1 (below: HV; md5 `6f4f4003f1f395b262ffb44a92291c89`), Chapters 2--5, Sections
  6.2--6.7, 7.5, 8.1; Vajjha arXiv:2208.04443, Theorem 2.3.15; Hales arXiv:1703.01352, Sections 1.1, 2.1--2.4; Hales arXiv:1103.4518
  (Vietnam J. Math. 39 (2011)), Sections 2--3; L. Fejes Toth, Acta Sci. Math. (Szeged) 12A (1950), 62--67; Schmutz, Zenodo record
  24268922, Section 2. Not opened: Reinhardt 1934 and Mahler 1947 (what is needed from them is proved in 5.1 and 5.2).
- The three other proofs of November 2026 (T.-A. Vu-Le, 9 November; L. Schmutz, 16 November; F. Xue, 16 November, version 2 of
  22 November, 430 pages) were **not** read, except Section 2 of Schmutz, which the text quotes.

## 3. Match with the question

Theorem 1 (verbatim): "Every centrally symmetric planar convex disk K satisfies delta(K) >= delta_oct := (8-4 sqrt2 - log 2)/(2 sqrt2 - 1),
with equality exactly for the invertible affine images of K_oct." Here delta(K) is "the supremum of the densities of packings by congruent
copies of K", and K_oct is the regular octagon of inradius one in which "the corner between sides r, r+1 is replaced by the arc of
dist_{r-1} dist_{r+2} = sqrt2/4 tangent to these two sides".

Question (sheet, verbatim): "Among all centrally symmetric convex bodies K in R^2, the minimum of delta_L(K) is attained exactly by the
affine images of the smoothed octagon (...), and min_K delta_L(K) = delta_oct = (8-4 sqrt2 - ln 2)/(2 sqrt2 - 1) = 0.902414...", with
delta_L(K) = |K|/(4 Delta(K)).

Word by word: same class of bodies, same value, same equality case, same octagon (tangent arc, asymptotes = lines of the two next sides).
The only difference is delta versus delta_L. The proof works with |K|/(4 Delta(K)) throughout, so it proves the lattice statement of the
sheet directly; the theorem of Fejes Toth (delta = delta_L for centrally symmetric discs) is needed only for the version with
congruent copies. **Nothing of the question stays open.**

## 4. Table of statements

"Own derivation" means: derived on paper, and the algebra confirmed by a computer algebra system.

| statement (TeX label) | verdict | what I checked |
|---|---|---|
| Lemma dictionary; margins, control matrices, area density | VALID | p_i = 2 sinh(dist to side i), p0p1+p1p2+p2p0 = 4 det X, alpha = (sqrt3/2)(p0+p1+p2) >= 3; Z_i^2 = I/3, R^{-1}Z_iR = Z_{i+1}; 20 symbolic identities |
| Polar speed (first part of reconstructed-area) | VALID | theta' = tr(B^{-1}(-JX))/tr B from the polar decomposition; Cauchy--Schwarz gives (r+r')theta' <= 2rr' < 2r(r+r'); the advance is = pi/3 mod 2pi, positive and < 2A/3 < 2pi/3, hence pi/3 |
| Reconstruction of a disc from a motion of area < pi | VALID, proof supplied | quoted; in arXiv:1703.01352, Sections 2.2--2.3, the disc D(g) is only asserted to exist. Complete proof in 5.3 |
| Existence and normalization of a least-density disc | VALID, proof supplied | quoted; HV Chapter 2 says "the proofs that we give will be sketches" and refers to Reinhardt 1934 for the details. Complete proof in 5.1--5.2 (existence, every boundary point critical, no corners, frame, Lipschitz state, control law) |
| Compact core, p_i >= 2/15 | VALID, proof supplied | quoted; Vajjha Theorem 2.3.15 is purely qualitative ("there exists a compact subset"); the number is in HV Theorem 5.0.2, whose last step is a numerical remark. Short exact proof in 5.4 (area >= 3.1523 if a margin is < 2/15) |
| Maximum principle, five-dimensional state space, twisted transversality | VALID, proof supplied | quoted; HV works on SL_2 x sl_2, where the condition is empty, and only sketches transversality. 5.5. The costate equations, H = 0 and the twist were also tested numerically on the octagon and on the regular seven-arc walk (errors 1e-10) |
| Lemma casimir-budget (elliptic area bound) | VALID | the control with P_u = -X/2 exists (the coefficients of X in the Z_i are positive), so 2 d_1 r' <= 3r, theta' <= 3r/(d_1+3/2), A >= (d_1+3/2)pi/3 |
| Lemma one-sided-edge | VALID | both expansions of Lambda_R at t_0 (first and second order), separation of the vertex values, both sides; the exceptional configuration X=J, L=Lambda_R=0 forces A >= pi |
| Edge problem (HV Theorem 8.1.4) | VALID, new proof | quoted; the constant in HV Lemma 8.1.5 is wrong (harmless). Own short proof with at most three switches in 5.6 |
| Prop. finite-switching | VALID | transfer matrix of the tangent frame on an edge; splicing; finite subcover |
| Reflection with time reversal, restart at a switch | VALID | substitution: state, both costates, Hamiltonian, area, twist and the closing conditions are preserved, the order of the signs is reversed and each sign keeps its value |
| Lemmas arc, signed-area, tangent | VALID | arc update, the four arc factors, signed area sum, tangent transport, closure equation; tested on three closed walks (area formula = integral up to 1e-15) |
| Lemma switch-form | VALID | conserved form, 12 det S = d, y_{k+N} = +-y_k, det(y_{k-1},y_k) = eps_k/mu_k, edge relation with alternating sum; tested numerically (1e-15) |
| Lemma multiplier | VALID | adjoint identity, contribution of the durations, m_k = 4 mu_k sigma_{k-1,k}, m_k+m_{k+1} = 4 tau_k^2 sigma_k; tested with finite differences for a random momentum on three walks |
| Lemma secant (a),(b),(c) | VALID | inserted visit of duration zero; (master) with both signs and in both versions; tested along the lifts of two extremals (error 4e-10) |
| Lemma stationary, Lemma one-way, Prop. normality | VALID | coefficient comparison; null directions of S rotate monotonically; the abnormal case gives det S < 0 and the sign condition at once |
| Lemma reverse-four | VALID | eq. (reverse-three), the splitting of 4(tau+omega), sum of the first two terms of Omega, Pade bound for log q; all identities exact |
| Lemmas reverse-turn, reverse-run, switch-floor, mixed-elliptic, centre-data | VALID | product inequality, runs of exactly two, floor 3/32, positivity of S, bounds at a reverse centre |
| Lemma elliptic-sheet | VALID | det S <= (1/12)(3A_oct/pi-3/2)^2 = 0.1838088... < 9193/50000; A_oct = 3.12605442884... < 3.12606 (enclosures) |
| Lemma switch-winding | VALID | N > 1; times t'_k = t_{k+1}+r_k t_f; signs of the angle increments; closed formula for the angle sum; needs area < pi (one traversal) |
| Lemma forward-stationarity | VALID | (forward-balance) is an exact consequence of the two stationarity equations, with log h and log q as formal variables |
| Lemma forward-floor, Cor. least-margin | VALID | case m >= 1: exact formula and sign; case m < 1: numerator (2772 terms) and denominator (2783 terms) in the three nonnegative coordinates have only positive coefficients |
| Prop. turn-order | VALID | comparison of f_e(p) and f_x(z) along the two parametrizations, both directions |
| Lemma mixed-loss | VALID | moment bounds, both cases for x; the polynomial gap has least Bernstein coefficient 23/768 on the 5-cube (degree (8,4,4,2,3)); eta re-derived |
| Prop. mixed-short-forced | VALID | derivative formulas, comparison point, duration bounds; b(mu_0,m) is affine in each variable and nonnegative on the three cubes (exact, Bernstein) |
| Lemma centre-scale | VALID | c < 3r/2, monotonicity, two-sided bound for c_0, derivative of b_ctr, 851/4624 > 9193/50000 |
| Prop. mixed | VALID | transport to visit 3, monotonicity of r_3, scale range, and the finite exclusion with an own interval program (Section 6) |
| Lemma forward-angle | VALID | angles < pi/3, slack identity, b_ang, box, certificate: 576 Bernstein coefficients, largest -12977579752000390297/84375000000000000000 |
| Prop. forward-long | VALID | average of two adjacent angles is 2(N-1)pi/(3N) >= 4pi/7 for N >= 7; N = 1 mod 3; N = 1 excluded |
| Lemma four-arc-closure, Lemma four-arc-area, Prop. four-forward | VALID | closure equations, kernel of the twisted return is one-dimensional (2x2 minors are nonzero), area formula, derivative formula, w_c increasing, unique minimum at q = sqrt2 |
| Octagon realization (HV Section 7.5) | VALID, proof supplied | HV describes, but does not prove, that the traced curve is the clipped octagon. Proof in 5.7 |
| Fejes Toth 1950 | VALID, source read | Theorem 1 and its corollary cover congruent copies of centrally symmetric domains (5.8) |
| Theorem 1 (assembly, equality case, converse) | VALID | every minimizer has a trajectory which is, up to the start and a power of R, the octagon trajectory; the image formula g(t_*+t) = g(t_*)R^r g_oct(t)R^{-r} is correct |

## 5. Complete proofs of the quoted inputs

Notation. s_j = R^j(1,0)^T, so s_{j-1}+s_{j+1} = s_j, s_{j+3} = -s_j, det(s_j,s_{j+1}) = sqrt3/2; <A,B> = tr(AB); bodies are compact, convex, with
interior points and symmetric about 0; boundaries are traversed counterclockwise. For traceless X put pi_j := p_{-j}(X)/2 (indices mod 3).
The following identities hold (checked symbolically):

- (I1) X s_j = pi_{j+1}s_{j+1} + pi_{j+2}s_{j+2}, det X = pi_0pi_1+pi_1pi_2+pi_2pi_0, X = -(2/sqrt3) Sum_j pi_j N_j with N_j v = det(s_j,v)s_j.
- (I2) If det X = 1, then V_j := s_j + pi_j X s_j = s_{j+1} - pi_{j+1} X s_{j+1}.
- (I3) If X moves on {det X = 1} and nu_j := det(X s_j, -s_j dt + dX s_j), then Sum_j pi_j nu_j = sqrt3 dt. For dX = [P_i,X]dt one has
  nu_j = 0 for j != -i and nu_{-i} = (sqrt3/pi_{-i})dt.

### 5.1 Critical lattices

Delta(K) is the least determinant of a lattice without nonzero points in int K; it is attained (Mahler's compactness theorem).

**(a)** *If u, v, v-u are in bd K and det(u,v) > 0, then L = Zu+Zv is admissible.* Every nonzero z in L is ka+lb with k,l >= 0 integers and a,b
consecutive in the cycle u, v, v-u, -u, -v, u-v; then b-a is in the cycle too. If k,l >= 1, then b = z/(k+l) + (k/(k+l))(b-a), and
1/(k+l)+k/(k+l) <= 1; so z in int K would give b in int K. If l = 0, then a = z/k. Both are impossible.

**(b)** *A critical lattice L contains u, v with u, v, v-u in bd K and L = Zu+Zv.* Let S be the finite set of nonzero points of L in K; S is in bd K. If S has
at most two pairs, choose p,q in L independent with S contained in {+-p,+-q} and support directions a at p, b at q (arbitrary direction at a
point that is not in S). Lattices T L with T near I and Tp in p+Ra, Tq in q+Rb are admissible, so |det(p+sa,q+tb)| has a minimum at
s=t=0. Hence a || q, b || p, the determinant is det(p,q)+st det(a,b), and the sign of st can be chosen to decrease its modulus:
contradiction. So S has at least three pairs. Let p,q in S be independent, d = |det(p,q)|/det L. If d >= 2, let r = (ip+jq)/d, 0 <= i,j < d, be a
nonzero point of L. Interior points of conv(+-p,+-q) are interior to K, so nonzero lattice points in this rhombus are on its boundary. Applying
this to r, r-p, r-q, r-p-q one gets i,j > 0, i+j = d and i = j. So L/(Zp+Zq) has one nonzero element, d = 2, (p+q)/2 and (p-q)/2 are in S, and
K = conv(+-p,+-q) is a parallelogram, for which (b) is clear (u = p, v = (p+q)/2). If d = 1 for all independent pairs, then for three different pairs +-p,+-q,+-r
one has r = +-p+-q, which is (b). *In particular: if K is not a parallelogram, a critical lattice meets K exactly in 0 and six boundary points.*

**(c)** For u in bd K let N(u) = {v in bd K: v-u in bd K, det(u,v) > 0} and D(u) = max{det(u,v): v in K, v-u in K}. *N(u) is not empty, and det(u,v) = D(u) for all v
in N(u).* Let l(h)|u| be the length of the chord K cap {det(u,.) = h}, 0 <= h <= h_max. l is concave, l(0) = 2, and v,v-u in K with det(u,v)=h exist
iff l(h) >= 1; so D(u) = h* := max{l >= 1}, and l > 1 on [0,h*). If v in N(u) and h = det(u,v) < h*, then the line meets int K, so v and v-u are the two
ends of the chord and l(h) = 1, a contradiction. At h* either l = 1 or the chord is in bd K; both give points of N(u). By (a), D >= Delta(K);
by compactness and uniqueness of the value D is continuous. By (a), (b): **Delta(K) = min D over bd K.**

### 5.2 Least-density discs and their trajectories

**Existence.** delta_L is invariant under GL_2; every K has an image between the unit disc B and sqrt2 B; |K| and Delta are continuous on this compact set
(Blaschke). So a minimizer exists. Let K be a minimizer. It is not a parallelogram (delta_L = 1 there, while delta_L(B) = pi/sqrt12). Write Delta = Delta(K),
E = {u in bd K: D(u) = Delta}; E is closed and symmetric. If u in E and v in N(u), then v-u in N(v), -u in N(v-u), so v, v-u are in E; and every e in E
is in N(p) for some p in E (p = e-z, z in N(e)).

**Step 1: all extreme points are in E.** Otherwise there is an exposed point e with D(e) > Delta. Let f(e) = 1 > f(x) for x in K, x != e, and
K_eps = K cap {|f| <= 1-eps}. By minimality |K_eps|/Delta(K_eps) >= |K|/Delta, so Delta(K_eps) < Delta. By 5.1 there are u,v,v-u in bd K_eps with
determinant Delta(K_eps); not all of them are in bd K, so, after renaming, u is on the cut f = 1-eps. As eps -> 0 a subsequence gives v with
v, v-e in bd K and det(e,v) <= Delta, that is D(e) <= Delta: contradiction.

**Step 2 (monotonicity).** *Let a,b in E, v in N(a), b in the open arc (a,v), v' in N(b). Then v' is not in the open arc (b,v).* In coordinates a = (1,0), v = (0,1)
(determinants divided by Delta) the part of bd K between a and v lies in T = conv(P1,P2,P3), P1 = (1,0), P2 = (1,1), P3 = (0,1): it is outside the interior
of conv(0,a,v), and a point (s,t) with s > 1, t >= 0 together with (1,-1) = a-v and 0 would make a interior; same for t > 1. Here det(P_i,P_j) = 1 for i < j. If b, v' are in T
with barycentric coordinates beta, gamma, then det(b,v') = Sum_{i<j}(beta_i gamma_j - beta_j gamma_i) <= 1 with equality only if b = P1 or v' = P3. So v' in (b,v)
would give D(b) < Delta.

**Step 3: E = bd K.** Suppose (a,b) is a component of bd K \ E. It contains no extreme point, so [a,b] is a segment. Let v be the last point of N(a) and
v' the first point of N(b). All points v, v', v-a, v'-b are in E; since (-a,-b) contains no point of E, v and v' are in the arc [b,-a].
 (i) *v' comes after v and v' != v.* v' is not before v by Step 2 (or trivially if v = b). If v' = v, then v-a and v-b are different points of N(v); at least three
 different points among v-a, v-b, -a, -b lie in bd K on the line det(v,.) = Delta, so this is a support line, [v-a,v-b] is in bd K, and v is in N(u) for all
 u in [a,b]; det(u,v) is affine in u with equal end values, so [a,b] is in E: contradiction.
 (ii) *The open arc (v,v') does not meet E.* Let e be in E there and e in N(p), p in E. If p is before a, Step 2 (base p, point a) puts N(a) after e: false for v. If p is after b,
 Step 2 (base b, point p) puts e after v': false. So p = a or p = b, against the choice of v or v'.
 (iii) *Put w = v-a, w' = v'-b. w' is not before w and the open arc (w,w') does not meet E.* As in (ii), a point e of E in (w,w') with e in N(p) has p in {v,v'}. If p = v, then
 e and w are in N(v), e = w - kv with k > 0, the line is a support line as in (i), and v-x is in E for all x in [w,e]; these points form the segment from a to a+kv,
 which starts at a in the positive direction: contradiction to (a,b) cap E empty. The case p = v' is the mirror image (segment from b-kv' to b).
 (iv) So [v,v'] and [w,w'] are segments of bd K (or points). For 0 <= t <= 1 let u_t, v_t, w_t = v_t-u_t be the convex combinations; all are in bd K, so
 D(u_t) = det(u_t,v_t) = Delta - t(1-t)det(b-a,v'-v). Both segments lie on the arc from a to -a, the second after the first, and the tangent direction turns there by at
 most pi; so det(b-a,v'-v) >= 0 and D(u_t) <= Delta. Hence [a,b] is in E: contradiction.

**Step 4: for every u in bd K the line det(u,.) = Delta is not a support line; N(u) is one point v(u).** Suppose it is a support line. Coordinates with u = (1,0) and
det = Delta(x1y2-x2y1); the face F = K cap {x2 = 1} contains (x,1), (x-1,1) for (x,1) in N(u). Near u the boundary is x1 = phi(x2), phi concave, phi(0) = 1. For
eps > 0 take (x_eps,y_eps) in N((phi(eps),eps)): phi(eps)y_eps - eps x_eps = 1 and y_eps <= 1 give x_eps <= (phi(eps)-1)/eps. For (x',y') in N((phi(-eps),-eps)): y'+eps <= 1 and
phi(-eps)y'+eps x' = 1 give x' >= (1-phi(-eps))/eps + phi(-eps). In the limit N(u) contains (x_+,1), (x_-,1) with x_+ <= phi'(0+), x_- >= phi'(0-)+1 >= phi'(0+)+1. So F contains
(x_+ -1,1) and (x_-,1) and has length >= 2. The chord length in direction u is concave and even with value 2 at height 0, so it is constant and K = conv(F cup -F) is a
parallelogram: contradiction. So the line meets int K, and v, v-u are the two ends of a chord.
Consequently v: bd K -> bd K is continuous, injective (v(u) = v(u') = v gives v-u = v-u' = v(v)), hence a homeomorphism, orientation preserving, and v(v(v(u))) = -u.

**Step 5: K has no corners.** Let w = v-u, v = v(u). By 5.1 the critical lattice meets K only in 0,+-u,+-v,+-w. Let s,t,r be directions of support lines at u,v,w (K is in
u+{det(s,.) >= 0}, etc.). For small x,y with det(s,x) <= 0, det(t,y) <= 0, det(r,y-x) <= 0 the lattice of u+x, v+y is admissible, so det(u+x,v+y) >= Delta. By Farkas' lemma
there are alpha,beta,gamma >= 0 with (*) v = alpha s - gamma r, u = -beta t - gamma r, and hence w = alpha s + beta t. If t || r, both are parallel to u and the
line through v and w is a support line, against Step 4. So beta,gamma are determined by u,t,r. If u were a corner, (*) would hold for two independent directions s1,s2 with the
same gamma, so alpha_1s1 = alpha_2s2 = 0, v = -gamma r, w = beta t: K is in the parallelogram Q = {xv+yw: |x|,|y| <= 1}, and [u,v] = [v-w,v] is in bd K. For
z = v-cw, 0 < c < 1, let xv+yw be in N(z): then x <= 1, y <= 1-c and y+cx = 1, so x = 1, y = 1-c, and v+(1-c)w is in K. With c -> 0: v+w is in K, K = Q is a parallelogram:
contradiction. (For v and w use the triples (v,w,-u), (w,-u,-v).)

**Step 6: the frame.** Now let s,t,r be the unit tangents tau_0,tau_1,tau_2 at u,v,w. In (*) alpha,beta,gamma are positive: if one of them is 0, K is contained in a parallelogram
with a vertex at one of the points w, u, v, which would be a corner (gamma = 0: v || tau_0, u || tau_1, vertex w; alpha = 0: vertex u; beta = 0: vertex v). Any two of the
tangents are independent by Step 4. Scale K so that Delta = sqrt3/2 and let g in SL_2 be the matrix with g s_0 = u, g s_1 = v, g s_2 = w. Let u run through bd K by arc length. If G is the
gauge function of K (it is C^1 off 0), v is determined by G(v) = 1, G(v-u) = 1, and grad G(w).tau_1 != 0, grad G(w).tau_0 != 0; by the implicit function theorem v and w = v(v(u)) are C^1 functions with
positive speed. So g is C^1; let Y = g^{-1}g'. Then g Y s_j = xi_j tau_j with xi_j > 0, and (*) reads s_1 = a Y s_0 - c Y s_2, -s_0 = b Y s_1 + c Y s_2 with a = alpha/xi_0,
b = beta/xi_1, c = gamma/xi_2 positive. Apply Y (Y^2 = -det Y) and compare with (I1): pi_0(Y) = a det Y, pi_1(Y) = b det Y, pi_2(Y) = c det Y. Y != 0, so det Y != 0 and det Y = 1/(ab+bc+ca) > 0.
With the time dt = sqrt(det Y) ds one gets g' = gX, det X = 1, X continuous, **all margins of X positive**, and bounded below by compactness.

**Step 7: X is Lipschitz and satisfies the control law.** The argument theta_j of (g s_j)' is continuous and nondecreasing. X = Phi(x,y) is a smooth function of the directions of
X s_0 || (x,1) and X s_1 || (x-sqrt3(x^2+y^2), 1-sqrt3 x), hence continuous and of bounded variation. With nu_j of (I3) (now measures), nu_j = det((g s_j)', d(g s_j)') =
|(g s_j)'|^2 d theta_j >= 0. By (I3) nu_j <= (sqrt3/min pi)dt. The map dX -> (det(X s_j,dX s_j))_j is injective on the tangent plane, so dX = X'dt with X' bounded. The numbers
c_i := pi_{-i}nu_{-i}/(sqrt3 dt) are in [0,1] and have sum 1, and X' = Sum c_i[P_i,X] by linearity and (I3); this is [P_u,X] with u_i = (c_i/p_i)/Sum_k(c_k/p_k) in U_T.

**Step 8: closing.** Normalize g(0) = I. Let t_f be the time in which g s_0 runs from s_0 to s_1. Then g(t+t_f)s_j = g(t)s_{j+1}, i.e. g(t+t_f) = g(t)R, X(t+t_f) = R^{-1}X(t)R. The area is
(1/2)Sum_{r mod 6} int_0^{t_f} det(s_r,X s_r)dt = int_0^{t_f} alpha(X)dt, and delta_L(K) = |K|/(4 Delta) = A/sqrt12. So K gives an admissible motion of area A = sqrt12 delta_L(K).

### 5.3 Reconstruction

*Let (g,X) be an admissible motion (state in the open triangle) of area A < pi. Then c(t) = g(t)s_0, 0 <= t <= 6t_f, runs once around the boundary of a centrally symmetric convex body K
with Delta(K) = sqrt3/2 and |K| = A.* Extend by g(t+t_f) = g(t)R. c is C^1 with Lipschitz derivative g X s_0 != 0, c(t+3t_f) = -c(t), and det(c',c'') = nu_0/dt >= 0 by (I3); so the tangent
angle is nondecreasing. Its total increase over 6t_f is 2pi: by the polar lemma g = exp(theta J)B with theta advancing by pi/3 per period and B(t+t_f) = R^{-1}B(t)R; the homotopies B -> B^s and
X -> (point at parameter s on the geodesic from X to J) are compatible with the twist and deform the closed curve g X s_0 in R^2\{0} into exp(theta J)J s_0. A closed C^1 curve whose tangent angle is
monotone with total increase 2pi is a simple convex curve (every linear function has one increasing and one decreasing stretch on it). So c = bd K, K = -K. For every t the points c(t),
c(t+t_f) = g(t)s_1 and c(t+t_f)-c(t) = g(t)s_2 = c(t+2t_f) are in bd K with determinant sqrt3/2 > 0, so D = sqrt3/2 on bd K and Delta(K) = sqrt3/2 by 5.1. The area is computed as in Step 8.

Consequence: the least area of an admissible motion is sqrt12 min delta_L, and the motions of minimizing discs are exactly global minimizers (a motion of smaller area would have area < pi and
give a disc of smaller density). The four-arc walk with factors sqrt2 is an admissible motion of area A_oct, so min delta_L <= delta_oct.

### 5.4 The compact core with the constant 2/15

*If an admissible motion of a body K as in 5.2 or 5.3 has a margin p_i(X(t)) < 2/15 at some time t, then |K| > 3.15 > A_oct.* Apply g(t)^{-1}. By (I2) the tangent lines at the six points s_j bound a
centrally symmetric hexagon H containing K with vertices +-V_0,+-V_1,+-V_2 and midpoints s_j; |H| = 4det(s_0,s_1) = sqrt12. *H has least area among all centrally symmetric hexagons (and parallelograms) H' containing K*: H' tiles by a
lattice of determinant |H'|, which is admissible for 2K, so |H'| >= 4Delta(K) = sqrt12. Let s_c be the contact with the least half-margin pi_c =: m < 1/15 and s_a, s_b the two others. The corner triangle of H between s_a and s_b (after a change of sign) has
area T = (sqrt3/4)pi_api_b, and the triangle that must be added to H over the edge at s_c to obtain the parallelogram of the four other edge lines has area T' = sqrt3 pi_c^2 (symbolic check). If T' < T, cut the
parallelogram at the corner between s_a and s_b by a segment parallel to s_as_b which cuts off area T'. This segment meets K, otherwise K would be in a centrally symmetric hexagon of area less than |H|. So K
contains a triangle over s_as_b of area T - sqrt(TT') outside the hexagon conv(s_j), and by symmetry its mirror image. The same construction works for each of the three contacts in the place of s_c, and the triangles over different edges of conv(s_j) do not overlap. Let the other two half-margins be L >= n >= m, x = Ln, y = Lm; then x+y+mn = 1 and

|K| >= (sqrt3/2)(3+F), F = (x-2m sqrt x)_+ + (y-2n sqrt y)_+ .

Claim: F > 16/25 for m <= 1/15. *Case n >= 11/50.* x = n(1-mn)/(m+n) decreases in m and increases in n as long as n^2+2mn <= 1, which holds since L >= n; so x >= x_0 := 8129/10750 (value at m = 1/15,
n = 11/50), sqrt(x_0) < 0.8697, F >= x_0 - (2/15)0.8697 > 0.6402. *Case n <= 11/50.* x <= n/(m+n), y <= m/(m+n), so m sqrt x + n sqrt y <= sqrt(mn)(sqrt m+sqrt n)/sqrt(m+n) <= sqrt(2mn), and
F >= 1-mn-2sqrt(2mn) with mn <= 11/750, so F > 0.6427. Hence |K| >= (91/50)sqrt3 = 3.1523... > 22/7 > pi > A_oct. So a minimizer has p_i(X(t)) >= 2/15 for all i and t.

### 5.5 The maximum principle

State space M = SL_2 x h* (dimension five, h* = open triangle = open subset of the orbit of J), control set U_T compact, vector field and cost smooth in the state and continuous in (state, control), because p_u(X) > 0 on h* x U_T.
By 5.4 the minimizing trajectory stays in a compact subset of M. Boundary condition: (g(0),X(0)) = (I,Y), (g(t_f),X(t_f)) = (R,R^{-1}YR), Y free. Add a state variable in h* that does not move
(it remembers Y): the initial set is {(I,Y,Y)} and the final set {(R,R^{-1}YR,Y)}, both submanifolds of M x h*. The classical principle with free time and transversality at both ends (Pontryagin and coauthors) gives k_0 >= 0 and a covector
(p,p'), not all zero, p' constant, with p_X(0)+p' = 0 and p_X(t_f)(R^{-1}ZR)+p'(Z) = 0 for all tangent Z. So p_X(t_f)(R^{-1}ZR) = p_X(0)(Z). If (k_0,p) vanished at some time it would vanish always, and p' = 0: so (k_0,p(t)) != 0 for all t.
Write p = (Lambda_1,Lambda_2), Lambda_1 left-trivialized, Lambda_2 orthogonal to X (this represents T*_X of the orbit uniquely), Lambda_R = -[X,Lambda_2]. For a tangent vector Z = [X,W] one has <Lambda_2,Z> = <Lambda_R,W>, and
H_u = <Lambda_1,X> + <Lambda_2,[P_u,X]> - k_0 alpha = <L,X> - <Lambda_R,P_u>. The adjoint equation is equivalent to d/dt(<Lambda_1,g^{-1}dg>+<Lambda_R,W>) = k_0 d alpha for all solutions of the linearized system with the same control, and this is
(eq:costates) of the text (checked by direct computation). The end condition for p_X is Lambda_2(t_f) = R^{-1}Lambda_2(0)R, so Lambda_R has the same twist; Lambda_1 has it because g Lambda_1 g^{-1} is constant and
g(t_f) = R. In the formulation of HV on SL_2 x sl_2 the multiplier Lambda_1 = 0, Lambda_2 = X, k_0 = 0 would always be allowed; in dimension five it is the zero covector.

### 5.6 The edge problem (at most three switches)

On an edge, say u_0 = 0, s = u_1-u_2 in [-1,1]: x' = y > 0 and (log y)' = -sqrt3 s y/(1-sqrt3 s x). By the transfer formula of the text the frame and the state at the end of an interval are determined by the initial data and by
x_1, y_1 and int dt/y. Take x as independent variable and e = 1/y. Then de/dx = e phi, where phi = sqrt3 s/(1-sqrt3 s x) runs, strictly increasing in s, through [-1/(a_*+x), 1/(a_*-x)]; int dt/y = int e^2dx; and the area is
(3/2)int[(x^2+1)e^2+1]dx. So the minimizing arc minimizes int x^2e^2dx for given int e^2dx, e(x_0), e(x_1). The maximum principle (fixed interval) gives lambda >= 0, a constant l and an absolutely continuous psi, not all zero,
with psi' = -psi phi + 2(lambda x^2+l)e and psi e phi maximal in s. For Psi = psi e: Psi' = 2(lambda x^2+l)e^2. If lambda = l = 0, Psi is a nonzero constant and there is no switch. Otherwise Psi' changes its sign at most twice and vanishes at
most at two points, so Psi has at most three zeros. Hence the control is s = sign Psi almost everywhere, **bang-bang with at most three switches.** (Numerical test: 40 random edge arcs, none cheaper than the best arc with at most three switches.)

### 5.7 The four-arc body is the smoothed octagon

Let all arc factors be sqrt2 and delta the duration of an arc. All margins at the switches are a permutation of (2(sqrt2-1),2,2)/sqrt(2 sqrt2-1), shifted by one label from switch to switch, so X(t+delta) = R^{-1}X(t)R and g(t+delta) = h g(t)R
with h = g(delta)R^{-1}; h^4 = g(4 delta)R^{-4} = R^{-3} = -I. The boundary c(t) = g(t)s_0 has 24 arcs; c is curved exactly when label 0 is active, that is on every third arc, and straight on the two arcs between. h maps bd K to itself and shifts by three arcs, so
in suitable linear coordinates h is a rotation by 45 degrees, and the eight edge lines are those of a regular octagon. During a visit with label 0 the contacts g s_1 = A+(p/2)qU and g s_{-1} = B+(p/2)q^{-1}W move on the lines L_+, L_- that carry the
sides next but one (time shift +-t_f = +-4 arcs). det(g s_{-1},g s_1) is constant, so B || U and A || W. Hence g s_0 = g s_1+g s_{-1} = (A+B)+(p/2)(qU+q^{-1}W) is an arc of a hyperbola with centre A+B in L_+ cap L_- and asymptotes L_+, L_-. The boundary is C^1. So
the arc between the sides r and r+1 is tangent to both and has the lines of the sides r-1 and r+2 as asymptotes. In the octagon of inradius one the segment cut out of the line of side r by these asymptotes has length sqrt2 and its midpoint is the point of contact; so the product of the
distances is (sqrt2/2)^2 sin 45 sin 90 = sqrt2/4. This is K_oct.

### 5.8 Fejes Toth 1950

Theorem 1 of the paper: if n congruent convex domains lie in a convex polygon with at most six sides without overlapping, then n <= (area of the polygon)/a(6), a(6) = least area of a circumscribed hexagon. The proof enlarges the domains to nonoverlapping convex polygons, uses Euler's formula (average number of sides <= 6) and the
convexity of v -> a(v) (Dowker 1944). For a centrally symmetric domain the least hexagon may be taken centrally symmetric (Dowker, Theorem 3), so the density of an arbitrary packing by congruent copies is at most that of the best lattice packing. The hypotheses are exactly those needed; the paper states this
corollary itself on p. 63.

## 6. Finite computations repeated

All with own programs; none of the programs of the author was used. Items 1--3 and 5 are exact (rational numbers); items 4 and 6 use interval arithmetic with outward rounding. (The tests in Section 4 and Section 7 are ordinary numerical tests and are not part of the proof.)

1. *Forward minimum, m < 1.* The lower bound of the text, written in the coordinates (m-p)/(1-m), p/(1-m), (1+z)(1+m)-4, is a quotient of two polynomials with 2772 and 2783 terms, all coefficients positive (exact rational arithmetic).
2. *Loss at the preceding turn.* Degree (8,4,4,2,3) on [0,1]^5; least Bernstein coefficient exactly 23/768.
3. *Forced short connection.* b(mu_0,m) has degree one in mu_0 and in m; the twelve sign conditions (three cubes, two ends for m, b(1,m) and b(2,m)-b(1,m)) hold; eleven follow from factors of constant sign, one needs four boxes.
4. *Exclusion at the second reverse centre.* With m = (32 sigma_0-3)/xi^2 the quantity e_0/xi is a rational function without singularity at xi = 0; at xi = 0 it equals -(1+v)(1-4 gamma_0) < 0. The dependence on m is affine, which removes this variable. In the four variables
   xi in [0,7/8], u in [0,1/2], w = (p[3]-1)/(p[1]-1) in [0,1], gamma_0 in [1/226,3/20] a branch-and-bound method with rigorous interval gradients (mean value form, combination with a nonnegative multiple of the midpoint condition) excludes the whole region with 154512 terminal boxes; nothing is left over. The formulas were
   compared with the original definitions in 40-digit arithmetic (no violation).
5. *Adjacent angles.* 576 Bernstein coefficients in degree (5,5,3,3), largest value -12977579752000390297/84375000000000000000, as in the text.
6. *Constants.* A_oct in 3.1260544288436697339 +- 3e-20; (1/12)(3A_oct/pi-3/2)^2 = 0.18380886905...; b_ctr(3/20) = 851/4624.

## 7. Attempts to refute

- *Closed walks.* For all sign patterns with at most nine visits (up to rotation and reversal, 6 to 14 random starts each) the area was minimized numerically over closed admissible walks. For at most three visits no closed walk was found; for each number of visits from four to nine the least value found is A_oct,
  attained by the octagon or by the octagon with additional visits of duration zero; no walk below A_oct appeared.
- *Regular walks.* Seven arcs: area 3.138655 > A_oct, det S = 0.186108 above the cap 0.183809: the determinant cap and the angle bound are both needed and consistent. N -> infinity: area pi, the circle.
- *Mixed six-visit family.* Areas tend to A_oct from above, so no uniform gap can exist; the proof does not claim one, it uses stationarity.
- *Circle.* Excluded from the finite-switching argument by A >= pi; the circular disc has density pi/sqrt12 = 0.9069 > 0.9024.
- *Polygons.* Parallelograms and hexagons have delta_L = 1. A regular hexagon shows that D is not constant for general K, so Step 3 of 5.2 really uses minimality (through the extreme points).

## 8. The weakest points and why they hold

1. **The exclusion at the second reverse centre is tight.** The two necessary inequalities are missed only by about 10^{-3} (near xi = 0.25--0.35, where the two midpoint bounds nearly meet). The own interval computation closes it, with a different subdivision, different variables and another enclosure than the author's.
2. **The maximum principle must be used in dimension five and with coupled endpoints.** With the six-dimensional formulation of HV the argument would be empty. 5.5 gives the correct form; the equations were also verified along two explicit extremals.
3. **The number 2/15.** It enters only at the end of the proof of Prop. mixed, through gamma_0 >= 1/226. In Vajjha's thesis there is no number; 5.4 proves it with room to spare (area 3.152 against 3.126).
4. **From discs to trajectories.** That *every* boundary point of a minimizer is the midpoint of a critical hexagon (also on flat pieces) and that there are no corners is only sketched in the preprints; Steps 3--5 of 5.2 prove it.
5. **From trajectories to discs.** Without the homotopy information a closed motion could wind several times; the polar lemma excludes this for area < pi, which is all that is needed.

## 9. Remarks on the sources (none affects the result)

HV Problem 3.6.2 prints the end condition as R X_0 R^{-1} instead of R^{-1}X_0R. HV Lemma 8.1.5: for x_0 != 0 the constant is C = -2x_0/y_0, not -x_0(1+y_0)/y_0^2. HV Theorem 8.3.1 is false as printed in two-sided form; the text uses the one-sided form, which is correct. HV Lemmas 2.2.5--2.2.7 are sketches.
Vajjha Theorem 2.3.15 contains no constant. The numerical statement (p_i >= 2/15) should be quoted from HV Theorem 5.0.2. In the proof of
Lemma "Tangent transport and closure" of the text one sentence is broken ("so / Choose integer representatives for the labels"); the meaning is clear and the computation is correct.

## 10. Comparison with the first report

Report A (`deep_check_N101_A.md`, 22:19 PT on 21 December to 00:27 PT on 22 December) was opened after Sections 1--9 were on file. **Both readings are positive and agree in
every line of the table.** Its label is "SOLVED (preprint)", mine "VALID WITH FIXES"; the content is the same: no gap in the arguments of the text, quoted inputs completed.

*The inputs that A completes in its Section 6 are among those of Section 5 here.* I checked A's proofs too:
- F1 (geometric reduction): correct. The proof is different from mine and shorter at one point: the exact formula |H|/D = 4-(alpha Q-gamma P)^2/(PQ(1-alpha gamma)) for the hexagon of support lines (I confirmed it symbolically, also the resulting equation
  alpha beta(1-gamma) = gamma(1-alpha)(1-beta)) gives at once that there are no corners, no degenerate hexagons and that all margins are positive; the last step uses interlacing and equal side lines. Mine uses the function D(u), Farkas' lemma and,
  for the Lipschitz property, the identity Sum pi_j nu_j = sqrt3 dt instead of touching hyperbolas.
- F2 (margins >= 2/15): correct; same area bound, other elementary estimate (A: F >= 0.640 and 0.651; here 0.640 and 0.642; needed 0.6097).
- F3 (critical determinant of a reconstructed disc): the same argument as 5.1(c), 5.3. F4 (edge problem): the same idea, at most three switches. F5 (maximum principle): same remarks.
- Proved here and not in A: the maximum principle with coupled end points reduced to the classical statement, the closing of the curve with total turning 2pi written out, and that the four-arc body is K_oct (A checked this numerically).

*Finite computations.* The exact ones agree digit by digit (23/768; -12977579752000390297/84375000000000000000; 851/4624; 2772 positive coefficients). The exclusion at the second reverse centre was done by two different programs and
subdivisions (A: 498134 leaves in five variables; here: 154512 boxes in four variables), and A also replayed the author's program; both of us find that the inequalities are missed only by about 10^{-3}. A's negative controls (the exclusion fails if the scale bound, the lower
midpoint bound or the loss eta is dropped) support the conclusion that the computation tests what it should.

*Refutation attempts* were made independently (closed walks up to seven visits in A, up to nine here; A also minimized over polygons with up to 96 sides). Neither found a value below A_oct.

*Open differences:* none.

## 11. Proposed text for the sheet

**Literature status:** SOLVED (preprint). T. C. Hales [Hal26], Theorem 1 (25 November 2026, version 1): every centrally symmetric convex body K in the plane satisfies delta_L(K) >= (8-4 sqrt2-ln 2)/(2 sqrt2-1), with equality exactly for the invertible affine images of
the smoothed octagon. The text combines ideas of three independent proofs of November 2026: T.-A. Vu-Le (9 November, a proof checked by a proof assistant), L. Schmutz [Sch26] (16 November, computer-assisted), F. Xue [Xue26] (16 November, 430 pages, computer-assisted).
Unrefereed; automated assistance disclosed by the authors. The proof in [Hal26] was checked independently twice by this project, its finite computations were repeated with own programs, and quoted inputs that are only sketched in the sources were proved. The three other proofs were not checked by this project.

Bibliography: [Hal26] T. C. Hales, *Streamlining three recent proofs of the Reinhardt conjecture*, preprint 2611.01057v1 (25 November 2026), https://hexagonmath.org/2611.01057v1. [Sch26] L. Schmutz, *A proof of the Reinhardt conjecture*, preprint (16 November 2026), DOI 10.5281/zenodo.24268922. [Xue26] F. Xue, *A proof of the Reinhardt conjecture*, arXiv:2611.21470v2 (22 November 2026). [VuL26] T.-A. Vu-Le, *lean4-smoothed-octagon*, public code repository and registry entry of 9 November 2026.
