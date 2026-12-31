Curated by Paata Ivanisvili

# N162, blind reconstruction of parts B12 and B13 (level 1)

Started Wed Dec 30 03:04:55 PM PST 2026 (statements opened 02:44 PM PST). Rules: EX/briefs/CHECK_BRIEF.md (blind reconstructor), EX/briefs/OWN_VM_RULES.md.
Inputs: EX/blind_inputs/n162_B12.md (md5 18b76d6967f1613b4f727c9267b49e85), n162_B13.md (md5 b90511709e37e75edf80f2f6cb57a635),
n162_B11.md (md5 2bdfe09ae5fdb8139177ff00cbd1dbd4; only notation and the quoted lemma on sinks).
Also used: my own earlier reports EX/n162_U_blind_reconstruction_1.md and EX/n162_B8_blind_reconstruction.md, and the inputs EX/blind_inputs/n162_U_level2.md that I was given for them. Nothing else on the target was opened.

## Table of verdicts

| claim | verdict | level | place |
|---|---|---|---|
| B12: continuum with connected complement, point x_0, exp(-c (log n)^{5/4}(loglog n)^{-1/2}) for infinitely many n, and the bound for Lambda_n | PROVED, using Claim 2 of B11 (logarithmic sinks) as quoted, not re-proved | 1 | Sections 7-14 |
| B13: for every A >= 1 a continuum with connected complement, bounded turning C_b <= A^2/c, exponent A | PROVED, same remark | 1 | Sections 7-14 (choice of parameters and bounded turning: Section 14) |
| Lemma F (all tips of a star are visited first, for every set of visited tips; own lemma) | PROVED | 1 | Section 5 |

Sections 1-4 and 6 are the working record (heuristics, first attempts, plan); the proof is Section 5 (model case) and Sections 7-14. Section 15: constants, inputs, checks, weak points for an auditor.

## 1. Where the exponent 5/4 comes from (heuristic bookkeeping; notation of the uniformly perfect construction "U" of my first report)

Construction U: M layers with p sites each, layer thickness P_0/p, corridor of opening about p^{-1/2}. It gives log n ~ C M/sqrt p + (terms for the number of nodes per cluster), depth ~ M, i.e. depth ~ sqrt p * log n.
For fixed p this is polynomial growth. To get more, p has to grow with n. Which p is allowed?
 * A disturbance at a distance of k layers is damped only by (1+P_0/p)^{-k}. To make the influence of missing nodes at the layer that is being filled <= 1 one needs that K_0 ~ C p log p further layers are complete.
 * Levels: in the state "layer lambda is being filled" the layer lambda+k lies lower by about h k^2, h = O(1) (own report, II.3, formula (U)). Over K_0 layers the levels differ by about p^2 log^2 p.
 * A missing node of the crystal in a layer which is complete otherwise has the advantage log(1/relative spacing) = log Theta. So completeness of K_0 layers needs log Theta >= C p^2 log^2 p, and log Theta <= log n.
Hence p ~ c (log n)^{1/2}/loglog n is the largest possible value, and depth ~ sqrt p log n ~ (log n)^{5/4} (loglog n)^{-1/2}. This is exactly the bound of B12. For B13: p ~ A^2 fixed; two neighbouring layers are
at relative distance ~ 1/p and are joined only on the side opposite to the corridor, so C_b ~ p ~ A^2. Also this agrees with the statement.

## 2. What has to be added to U

(2a) Quantitative dependence on p: all constants "C(p)" of U must be replaced by explicit ones. The Harnack chains over K_0 layers of my proof of Prop. 8 of U cost exp(C sqrt p log p) and are too expensive; the lemma on
     logarithmic sinks (B11, Claim 2) replaces them: it is applied at the scale R = distance of the visited site from the nearest missing node.
(2b) Continuum: leaves have to be joined. Inside a domain bounded by the crystal the complete polynomial W has |W| ~ |H| (prescribed level), so joining arcs inside are "wrong places" of the level |H|, while a missing node x
     has the value |W'(x)| ~ 2 pi |H|/spacing. So K = (simply connected domain with a comb of hairs whose tips are the zeros of W = Q - H) + (sites in small rooms). x_0 must be a tip: this explains the role of x_0.

## 3. The first phase on a continuum (exact statement needed, partial results)

Notation: T = set of the N tips = zeros of W = Q - H; V = visited tips, U = T \ V missing tips, w_t = W/prod_{x in U}(z-x), value(z) := log|w_t(z)|. "Wrong" points: all points of K that are not missing tips.
**(FPL) wanted:** for every non-empty U and every wrong z: value(z) < max_{x in U} value(x). Then every Leja sequence starting at a tip fills exactly the tips first, and w_N = W exactly.

(3a) PROVED, exact case. Let K be ANY compact set with {z^N = 1} contained in K contained in the closed unit disc, N = 2^m, x_0 = 1. Then the first N points of every Leja sequence of K are the N-th roots of unity.
   Reason: for t < N the maximum of |w_t| on the closed disc is attained only at N-th roots of unity (binary structure w_t = prod_j (z^{2^{s_j}} - rho_j), maximum where z^{2^{s_j}} = -rho_j for all j), so max_K = max_disc.
   Here the interior of K is arbitrary, but the level is constant (|W| = 1 inside), and the construction needs levels that decrease outwards by about h k^2/2 per k layers.
(3b) PROVED, criterion. Let k(x,y) = log 1/|x-y|, k(x,x) = log(|W'(x)|/|H(x)|). If for every z (tip or wrong point) there is a probability measure P_z on T\{z} with sum_x P_z(x)k(x,y) >= log 1/|z-y| for all y in T\{z} and
   sum_x P_z(x) log|H(x)| >= log|H(z)| (>= log|W(z)| for wrong z), then (FPL) holds with "<=": run the chain P from z until it hits U; k(X,y) is a submartingale for every y in U.
(3c) PROVED for tips on one straight line or on one circle with equal spacing: the simple random walk to the two neighbours satisfies the criterion for tips, because log|x-y| is concave along the line (circle) and k(x,x) = log 2pi > log 2
   (spacing 1). For tips on several curves the walk to the neighbours fails for y in the normal direction (error + spacing^2/(2|z-y|^2)), and jumps to other walls with exact cancellation of all multipoles are needed.
(3d) NUMERICAL: for the star with N rays (H = 1) (FPL) holds for all V, N <= 12 (exhaustive), and for random V, N = 20, 40, 80 (code: star.py).
(3e) Soft version (sketch): normalize value(z) = 0 at the selected wrong z and Y := v_U + const = log|W| - log|w_t|. Then Y >= -C off small discs about U, regularized Y >= 0 at every x in U, Y(z) <= 0. If the nearest missing tip has distance
   p * spacing, p >= C_2 absolute, and the crystal is a smooth curve at this scale, then Harnack gives Y(z) >= c max(log p, number of missing tips nearby) - C > 0, a contradiction. Not covered: p bounded (sharp constants), and points z
   whose nearest missing tips are farther away than the local geometry.

## 4. More on the first phase (level 1 work, status: strategy with proved pieces, not a complete proof)

Let K = (closed Jordan domain D^-) u (hairs from D^- to the tips), D^- at depth C_0 * spacing below the curve Gamma through the tips. Suppose a wrong z is selected: f := log|w_t| - log|w_t(z)| <= 0 on K, f(z) = 0.
(4a) z is not an interior point of D^- (strong maximum principle; f is harmonic there and not constant). So z lies within C_0 spacings of Gamma.
(4b) Let S = distance from z to the nearest VISITED tip y. F := -f + (overshoot between tips) is positive and harmonic in the part of B(z,S/2) inside Gamma, F >= c near depth S (mass of y), F(z) = overshoot. If S >= C_3 spacings,
     Harnack/Hopf gives a contradiction: the outward slope of f at z is >= c/S, the overshoot is only of second order in spacing/S. So dense missing sets make no trouble near z.
(4c) If S < C_3 spacings, blow up at the scale of the spacing: the limit is a function F_1 = lim w_t/w_t(z) of exponential type with spectrum in [0,1], zeros exactly at the visited integers, |F_1| <= 1 at the missing integers and on
     {Im <= -C_0} and the hairs, |F_1(z)| = 1 at a wrong point. What is needed is the statement "this is impossible" for the straight comb (then compactness gives a uniform margin, and nearly straight combs follow). It is the only place
     where sharp constants enter: a visited neighbour tooth has the level |H|, a single missing tip the level 2 pi |H|, two missing neighbours of a visited tip give the margin log pi (walk to the two neighbours, (3c)).
(4d) Not needed for levels: value(z) = log|w_t(z)| does not contain H. H enters only when the number of missing tips is small.
(4e) After the first non-tip visit: with the balayage of my B8 report (crude diagonal) #U * g_U(z,infinity) <= C + osc log|H|, so the number of missing tips is <= N^{small} as soon as the visited place is accessible from outside; this is the
     hypothesis "#sigma <= Theta^{c_1}" of the lemma on sinks.

## 5. First-phase lemma for the star, for EVERY set of visited tips: PROVED

**Lemma F.** N >= 2, T = N-th roots of unity, V a non-empty proper subset of T, U = T\V, w = prod_{y in V}(z-y). If z = rho*omega, omega in T, 0 <= rho < 1, then |w(z)| < max_{x in U}|w(x)|.
(So on K = {r omega : 0 <= r <= 1, omega in T} every Leja sequence starting at a tip visits all tips first, for every N, in whatever order.)
Proof. Position s in R/NZ stands for e(s) := exp(2 pi i s/N); T = integers. Subtract a constant so that max_U log|w| = 0 and put h(s) := -log|w(e(s))|. So h >= 0 on U, h = +infinity on V.
 (1) h'' = sum_{y in V}(pi/N)^2/sin^2(pi(s-y)/N) > 0: h is convex on every interval without points of V.
 (2) Let 0 and j >= 2 be consecutive points of U (after a rotation; j = N if #U = 1). v := sum_{x in U}log|e(s)-x| = log|2 sin pi s| + h, and v^{(x)}(x) = log N + h(x) >= log N for x in U (own term omitted). The function
   v(s) - log(2 sin(pi s/N)) - log(2 sin(pi(j-s)/N)) is concave on [0,j] with end values >= log N - log(2 sin(pi j/N)). With x cot x <= 1: h(s) >= H_j(s) := log(2 pi s(j-s)/j) - log|2 sin pi s| on (0,j).
   (#U = 1: h(s) = log(2N sin(pi s/N)) - log|2 sin pi s| >= H_N(s), because sin(pi t) >= pi t(1-t).)
 (3) For integers 1 <= p <= j-1 and 0 < b <= j-p: int_p^{p+b} H_j > 0. Indeed int_p^{p+b}log|2 sin pi s|ds <= 0.1616 and it is <= 0 if the fractional part of b is <= 1/2; and log(2 pi s(j-s)/j) >= log pi on [1,j-1], while on
   [j-1,j-1+t] its integral is >= 0.52 for 1/2 <= t <= 1 and positive for t <= 1/2.
 (4) Claim: I(b) := int_{n-b}^{n+b} h >= 0 for every integer n and 0 < b <= N/2. Go from n to the right. Starting at a visited point, up to the next missing point x the integrals are positive by (3). Let x,...,x' be the following run of
   missing points; h is convex on (x-1,x'+1) and >= 0 at its integers. So h can be negative only in one unit cell [l,l+1] of this interval, and only if q := -h'(l) > 0; then h(l+t) >= -qt, h(l-t) >= qt for 0 <= t <= 1, h >= 0 on the
   part of the run before l, and int_{l-1}^{l+t}h >= q/2 - qt^2/2 >= 0. After this cell h >= 0 up to the next visited point. So all partial integrals to the right of a visited n are >= 0; the same to the left. If n is in U, let h'(n) <= 0
   (reflection). To the left h >= 0 up to the next visited point and h(n-t) >= |h'(n)|t; so if the negative cell is [n,n+1] it is compensated by the left side: h(n+t)+h(n-t) >= 2h(n) >= 0.
 (5) log|w(z)| = -int h dP_z, and the Poisson kernel of z = rho*omega is even and decreasing on both sides of omega, i.e. a mixture of the uniform measures on the intervals [n-b,n+b]. By (4) the integral is >= 0; it is > 0 because h is not
   identically 0 near the visited points. QED
**Robustness.** The proof uses only: harmonic measure from z on the curve through the tips, convexity of -log|w_t| along the curve between visited tips, and |W| ~ |2 sin pi s| in the arc parameter. All three hold approximately on nearly
straight pieces of a general crystal, and visited tips near z give a uniform positive margin. So (4c) above is settled for the straight comb, and the first phase on a general continuum of the form in Section 4 is a perturbation of it.

## 6. Plan of a complete level 1 proof (all steps have an argument; to be written out below, one by one)

 (P1) Geometry: thin simply connected domain D (one tube per layer with p buds = sites, a spine opposite to the corridor, a central part), corridor of opening ~p^{-1/2}, local smoothness scale rho(z) >= p^{-C}|z|.
 (P2) Polynomial W = Q - L of degree N, W = H(E-1) near the boundary curve Gamma, |E| = 1 on Gamma, |E| < 1 inside, log|H| = prescribed levels (harmonic in D). Tips = zeros of W. K = {|E| <= e^{-2 pi C_0}} u {E in (0,1]}.
 (P3) First phase. Let z be a selected point which is not a missing tip; spacing delta(z). (i) z is within C_0 spacings of Gamma (maximum principle). (ii) If there is no visited tip within N^{0.3} spacings: gradient against second derivative, with
      a three circles argument: contradiction. (iii) If there are a visited and a missing tip within N^{0.3} spacings: Lemma F with errors N^{-0.7}: contradiction. So no missing tip within N^{0.3} spacings.
      (iv) up to the smoothness scale: Harnack through the gap in the set of missing tips. (v) Then the number of missing tips is <= N^{small}, and Claim 2 of B11 (sinks), with log N >= C p^2 log^2 p, gives: all tips x with |x| <= p^{C'}|z| are visited.
 (P4) Second phase: by (P3) the potential of the missing tips is constant up to 1 near the layer that is being filled; Lemmas 4 and 5 of U with explicit dependence on p give: exactly one visit per bud, layer after layer.
 (P5) After the last bud: |w_n'(x_k)| <= e^{-M}||w_n|| for tips x_k of the central part. log n ~ C(M/sqrt p + p^2 log^2 p), M = p^{5/2} log^2 p.
 (P6) Iteration of (P1)-(P5) near a point of the previous continuum, fixed first point x_0; for B13 with fixed p.

# PROOF

## 7. Main Proposition, parameters, sites, levels

C, c: absolute constants (they may depend on the absolute constants g, g_1, P_0, C_0 fixed below). "p large" means p >= p_0. From my report 1 (U) I use Lemmas 1-4 there (nodes of a layer, gain for every subset).
**Data.** g_1 >= 10 and g := 2g_1 + 10 absolute, P_0 := P_0(g) (U, Lemma 4), p even, alpha = 2p^{-1/2}, X = 1 + P_0/p, h := p log X in [P_0/2,P_0]. Lam = {e^{it_r}} nodes of a layer (arc alpha < t < 2pi-alpha),
d_r in [p^{-2},p^{-1}]. Layers Lam_l := r_l Lam, r_l := X^{l-M}, 0 <= l < M; d(c) := r_l d_r for c = r_l e^{it_r} ("site"). P_l(z) := prod_{c in Lam_l}(1-z/c). kappa(z) := log(|z|/r_0)/log X (harmonic for z != 0; kappa = l on layer l).
**State** (l,S): 0 <= l < M, S a proper subset of Lam_l; VV := Lam_0 u ... u Lam_{l-1} u S; Pi(z) := sum_{c in VV} log|1-z/c|, u_S := prod_{c in S}(1-z/c), U_S := max_{Lam_l \ S}log|u_S|, y := -2l - U_S.
**Sizes.** (pM)^{C_*} <= N^{c_*} (C_* a large, c_* a small absolute constant; also exp(C p^2) <= N^{c_*}, exp(P_0M/p) <= N^{c_*}, which follows from the next condition), Cp^2 <= M/4, 1.2 log N <= M/2, and log N >= C_3( P_0 M/sqrt p + p^2 log^2(p R_out) + C_out ), C_3 a large absolute constant; R_out >= 2 is the size of the outer part (Section 14; R_out = 2 without outer part).
**Main Proposition.** There is a comb continuum K (Section 9) with N tips such that for every Leja sequence starting at a tip x_0 the first N + pM points are: every tip once, and one point in each of pM small sets ("buds", one per
site), and at the time n = N+pM-1 one has |w_n'(x_k)| <= e^{-M}||w_n||_K for some k < n, log n <= log N + 1.

**Lemma 1 (levels).** Psi(z) := max over all states of [ y + Pi(z) + |kappa(z)-l| ]; for c in Lam_m: beta_c := -2m + sum_{l<m}log|P_l(c)|.
 (a) Psi is subharmonic in C\{0}. (b) Psi(c) = beta_c. More precisely beta_c - Pi(c) - y = U_S - log|u_S(c)| >= 0 if l = m, c not in S (with 0 for some c), and >= (g-2)(m-l) if l < m.
 (c) If c in VV and Pi^{(c)} is Pi without the term of c: beta_c - Pi^{(c)}(c) - y >= 2|m-l| - C p^2.
 (d) If |z-c| >= |c|e^{-Cp^2} for all sites c and k := kappa(z)-l >= -M-1, then for every state
     Psi(z) - Pi(z) - y = q(k) + O(p^2),  q(k) := (h/2)k^2 + a_S k (k >= 0), q(k) := 2|k| (k < 0), a_S := h/2 - h#S/p - 2.
Proof. (a) Pi is subharmonic, |kappa - l| = max(kappa-l,l-kappa). (b) l = m: all terms of earlier layers cancel. l < m, j = m-l: the left side is -2j + sum_{l<l'<m}log|P_l'(c)| + log|v_S(c)| + U_S, v_S = P_l/u_S; by the gain lemma (|c|/r_l = X^j)
 log|P_l'(c)| >= g and log|v_S(c)|+U_S >= g. So Psi(c) <= beta_c (g >= 3), equality for the state (m,empty). (c) l = m: U_S - log|u_S^{(c)}(c)| >= log(d_r/12) (U, (1.2)). l > m, j = l-m: the left side is 2j + U_S - log|P_m^{(c)}(c)| -
 sum_{m<l'<l}log|P_l'(c)| - log|u_S(c)|, with |P_m^{(c)}(c)| = b^{p-1}/d_r <= p^2, U_S >= -p (U, (G)), log|1-z/c'| <= |z/c'|, so the sums are <= p sum_i X^{-i} <= C p^2. (d) For |z| = r_l'X^i: log|P_l'(z)| = p log^+(|z|/r_l') + O(p|log(1-X^{-|i|})|) if
 |i| >= 1 (the sum of these errors over the layers is O(p^2)), and the terms with |i| < 1 are O(p^2) by the hypothesis. Hence Pi(z) = h sum_{l'<l}(kappa-l')^+ + h(#S/p)k^+ + O(p^2) = h[GG(kappa) - GG(k)] + h(#S/p)k^+ + O(p^2), GG(x) := sum_{i>=0}(x-i)^+ = (x^2+x)/2 + O(1) for x >= 0, 0 for
 x <= 0. The maximum over the states is attained for |kappa-l| = O(1) up to O(1): Psi = h GG(kappa) - 2kappa^+ + O(p^2) (for kappa < 0 the state l = 0). Subtract. QED
Supplement to (d) (outer part): for kappa >= M-1 put J := M-1-l. The maximum in Psi is then attained at l = M-1, #S = p-1, and Psi - Pi - y = q(J) + (hJ + h(1-#S/p) + 1)(kappa-M+1) + O(p^2 + log R_out). Write qq(kappa) for the function
q(kappa-l), continued in this way for kappa >= M-1. For kappa-l >= 0 it is convex with qq'' <= h, increasing for kappa-l >= C, and qq = 2|k| for k < 0. So for all kappa, kappa' (with an error O(h|kappa'-kappa|) if they lie on different
sides of l or of M-1):  qq(kappa') <= qq(kappa) + qq'(kappa)(kappa'-kappa) + (h/2)(kappa'-kappa)^2.                                                       (7.1)

## 8. The domain D and the levels beta

**D** is the interior of the closure of the union of: *tubes* {rho e^{it} : r_mX^{0.4} < rho < r_mX^{0.6}, 3alpha/4 < t < 2pi-3alpha/4}, -1 <= m <= M-1; the *spine* {|t-pi| < 1/(4p), r_{-1}X^{0.4} < rho < r_{M-1}X^{0.6}} (the two sites next to
the angle pi have distance >= 2/p from it); for every site c = r_me^{it_r} a *channel* {|t-t_r| < d_r/100} from the tube m inwards to |z-c| = d(c)/8 and then the cone {|arg((z-c)/c)| < 1/20, |z-c| > s_c/p^3}, s_c := d(c)exp(-C_4p^2); and,
if wanted, a fixed C^4 Jordan domain (*outer part*) in {1.5 < |z| <= R_out}, joined to the end of the spine by a tube along the negative axis so that D stays simply connected (the right side of |z| <= 1.5 stays accessible from infinity). All corners are rounded at the local scale. Different sites have distance >= max(d(c),d(c')), so the
channels are disjoint; D is tree-like: D and the complement of its closure are connected, 0 is not in D. Facts (elementary, by inspection; C_out depends only on the outer part):
 (R) Gamma := dD is a C^4 Jordan curve; there is a scale rho_0(z) >= c min(|z|p^{-2}, |z-c|+s_c/p^3 (c the nearest site)) (>= 1/C_out on the outer part) such that in B(z,rho_0(z)), z in Gamma, rescaled to radius 1, D is {y < psi(x)} with |psi|_{C^4} <= 1/100.
 (H1) Two points of D, at distance >= d from Gamma, are joined in D by a Harnack chain of length <= p^CM + C log(1/d) + C_out.
 (H2) If om' is the density of the harmonic measure of Gamma from infinity, then om'(z)rho_0(z) >= exp(-C(P_0M/sqrt p + p^2) - C_out): go from infinity through the corridor |t| < alpha/2 (steps of relative length ~ p^{-1/2}, total length
 log(1/r_0) = M log X), then into the gap between two tubes (length/width <= Cp), between the channels (<= Cp steps), to the scale of the cone (<= Cp^2 steps).
**Levels.** rho(z) := rho_0(z)(pM)^{-C_7}, C_7 absolute and so large that beta, phi, and Pi (off the discs B(c,s_c)) vary by <= 1/100 at the scale rho. Let Psi~ be Psi mollified on Gamma at the scale rho/100; |grad Psi| <= CpM/rho_0, so |Psi~-Psi| <= 1/100. On Gamma: beta := g_1 + 1/20 + Psi~, except that beta := beta_c for |z-c| <= s_c/p, with a smooth
transition in s_c/p <= |z-c| <= 2s_c/p (there Psi = beta_c + O(1/100), because Pi changes by O(pM e^{-p^2}) without the term of c and that term only lowers Psi). beta := harmonic extension to D.
**Lemma 2.** (a) beta >= g_1 + Psi - 1/20 on D outside the discs B(c,s_c/p^{1/2}); beta <= g_1 + Psi + Cp^2 on D. (b) beta_c - 1/10 <= beta on D n B(c,s_c), and beta <= beta_c + 1/10 on D n B(c,s_c/p^2). (c) |grad beta| <= p^CM^2/rho_0.
Proof. Psi is subharmonic on D and beta >= g_1 + Psi on Gamma except near the ends of the cones, where it is lower by at most g_1 + 1. In a cone of opening 1/10 the influence of the end decays with the power >= 30 of the distance: this gives the lower
bounds, and also (b). Upper bound: Psi = h GG(kappa) - 2kappa + O(p^2) (or its continuation); the harmonic extension of a function F(kappa) with F'' <= h (up to O(1)) is <= F(kappa(z)) + h E(|kappa(W)-kappa(z)|+1)^2, because kappa is harmonic in D, and for
the exit point W of Brownian motion from z the expectation is <= C (D has width <= C layers for |z| <= 1.5; in the outer part the expectation is <= Cp^2 by Beurling's estimate, since the complement of D is connected and reaches from |z| <= 3 to infinity). (c) interior and boundary estimates at the scale rho. QED
**Consequences.** Ups(z) := beta(z) - Pi(z) - y (state (l,S)). (8.1) Ups >= g_1 + |kappa-l| - 1/10 on D outside the B(c,s_c/p^{1/2}), and Ups = qq(kappa) + O(p^2) on D outside the B(c,s_c), c in VV.
 (8.2) c not in VV, z in D n B(c,s_c): Ups(z) >= beta_c - Pi(c) - y - 1/5 (>= -1/5; >= g-3 if c is not in Lam_l); and Ups <= beta_c - Pi(c) - y + 1/5 for |z-c| <= s_c/p^2.

## 9. The crystal W and the comb continuum K

phi := -beta on D, phi := bounded harmonic extension of -beta|Gamma to the exterior; g := Green function of the exterior of D (pole infinity), g := 0 on D. nu := (1/2pi)(d_n phi_ext - d_n phi_int)ds on Gamma (total mass 0, int log|z-x|dnu = phi(z)-phi(infinity)).
**tau := N om + nu** (om = harmonic measure from infinity). By Schauder and boundary Harnack estimates in the discs B(z,rho): |d_s^j nu'| <= M^C rho^{-1-j}, |d_s^j om'| <= C om' rho^{-j} (j <= 2), and N om' >= N^{0.97}/rho_0 by (H2) and the size of log N. So tau has a
positive density; put **delta := 1/tau'** ("spacing"). Then delta <= N^{-0.95}rho, delta >= N^{-1.1}, delta = (1+o(1))/(N om'), and derivatives of delta along Gamma cost 1/rho. Let s in R/NZ be the tau-length on Gamma, z(s) the point with parameter s,
s(x_0) = 0 for the given x_0 in Gamma. **Tips**: x_l := z(l), l in Z/NZ. W := const * prod_l (z-x_l), log const = -N log cap D + phi(infinity).
**Lemma 3.** Let z^ = z(s) be the point of Gamma nearest to z, |z-z^| = |eta|delta(z^) (eta >= 0 in D). If |eta|delta <= N^{-1/2}rho: log|W(z)| = N g(z) + phi(z) + log|1 - e^{2 pi i s - 2 pi|eta|}| + O(N^{-1/3}); otherwise
log|W| = N g + phi + O(N^{-1/3}). |W'(x_l)| = e^{-beta(x_l)} (2pi/delta(x_l)) (1+O(N^{-1/3})).
Proof. log|W(z)| - N g(z) - phi(z) = sum_l [F(l) - int_{l-1/2}^{l+1/2}F], F(s') := log|z-z(s')|. Terms with |z-x_l| >= N^{-0.4}rho(z^): they are <= C(delta_l^2/|z-x_l|^2 + delta_l^2/(rho_l|z-x_l|)); rho is Lipschitz, so delta_l <= N^{-0.5}|z-x_l|, and since
Gamma n B(z,R) has length <= p^CMR, sum_l delta_l/|z-x_l| <= p^CM log N; the sum is <= N^{-0.45}. The other terms belong to one nearly straight piece, |l-s| <= L := CN^{-0.4}rho/delta. With the second Taylor polynomial Z of z(.) at s, extended to complex
arguments, z = Z(sig), sig = s + i eta(1+O(|eta|delta/rho)), F(s') = log|sig-s'| + (function with second derivative O((delta/rho)^2)). The second part contributes <= CL(delta/rho)^2, the first one gives
sum_{all l}[log|sig-l| - int log|sig-s'|ds'] + O(1/L) = log|1-e^{2 pi i Re sig - 2 pi|Im sig|}| + O(1/L). QED
**K.** C_0 >= 3 absolute. D^- := {z in D : dist(z,Gamma) >= C_0 delta(z^)}, hair of x_l := segment from x_l of length C_0delta(x_l) in the direction of the inner normal, **K := D^- u all hairs.** K is a continuum with connected complement (Gamma minus tips and
the gaps between the hairs belong to the exterior), diam K <= 2R_out. By Lemma 3:
 (9.1) log|W| <= -beta + 10^{-6} on K, log|W| >= -beta - 10^{-6} on D^-;  (9.2) log|W(z(s))| = -beta + log|2 sin pi s| + O(N^{-1/3}) on Gamma;
 (9.3) g_K <= C/N on {dist(z,D) <= delta(z^)} and g_K <= g + C/N everywhere. [m := sup_Gamma g_{D^-}. Linear growth at the boundary: g_{D^-}(z) <= C(delta/rho)(rho om'(z) + m) <= C/N + N^{-0.9}m on Gamma, so m <= C/N; maximum principle.]
     So every polynomial w of degree <= 2N is <= C||w||_K at distance <= delta from D.

## 10. Selected points that are not tips: the neighbourhood is complete

**Setting.** Leja sequence with tip x_0; 1 <= t <= N+pM; V, U = visited, missing tips at the time t. K_1 := C_5 p log(pR_out). *Induction hypothesis (IH):* the non-tips selected before t are one point z_c in K n B(c,s_c p^{-1/2}) for each c in VV = VV(l,S), (l,S) a state
(none for (0,empty)), and if there is one, in the layers l' <= l_1 say, then all tips with |x| <= X^{9K_1}r_{l_1} are visited. Let z := x_t be NOT a tip. P_Z := prod_{c in VV}(1-./z_c), v := sum_{x in U}log|.-x|, v^{(x)} := v without the term of x,
f := log|w_t| - log|w_t(z)| = log|W P_Z| - v - const. So f <= 0 on K, f(z) = 0, f <= C at distance <= delta from D (9.3).
 (10.1) |log|P_Z| - Pi| <= 1/10 outside the discs B(c,s_c), c in VV. Hence, with (9.1), log|W P_Z| <= -Ups - y + 1/5 on K and >= -Ups - y - 1/5 on D^-, outside these discs.
 (10.2) z lies on dD^- or on a hair: f is subharmonic, and not constant in the interior of D^- (strong maximum principle). Let z(s_z) be nearest to z on Gamma, eta_z in (0,C_0] the depth in spacings delta = delta(z). Either s_z is an integer or eta_z = C_0.
 (10.3) If a missing tip lies within distance |z|/4 of z, then z has distance >= |z|/2 >= rho from all z_c, by (IH).
**Lemma 4.** All tips within distance N^{0.1}delta(z) of z are visited.
*Part II: there is a visited tip within N^{0.03} spacings.* Suppose not. S' := N^{0.03}delta/4; f is harmonic in B(z,4S') (10.3). z_1 := point at depth S' below z(s_z), A := -f(z_1). (a) A >= e^{-L_1}, L_1 := p^CM^2 + C log N + C_out: otherwise, by Harnack chains (H1) in
int D^-, where -f is positive and harmonic (all zeros of w_t lie on hairs and dD^-), -f <= N^{-4} at depth >= 2C_0 spacings; then w_t/w_t(z) = e^{Phi} there with |Re Phi| <= N^{-4}, |Phi'| <= N^{-1} at depth >= 3C_0, so |w_t/w_t(z) - 1| <= N^{-1/2} at depth >= 3C_0
(normalize Im Phi), and by the argument for (9.3) also at x_0 up to a factor C; but w_t(x_0) = 0. (b) -f >= 0 in D^- n B(z,3S'), so -f <= C(S'/d)A at depth d >= 2C_0delta, and |f| <= CN^{0.03} in B(z,3S') (f <= CN^{0.03} by (9.3) and Harnack). The three circles theorem
with centre z_1 and radii S'-S'/L_2, S'+S'/L_2, 2S', L_2 := C(L_1+log N), gives |f| <= L_2^C A in B(z,S'/L_2), so second derivatives of f are <= L_2^C A/S'^2 in B(z,S'/(2L_2)). (c) -f(z_2) >= c(delta/S')A for the point z_2 at depth 4C_0 (linear growth of
positive harmonic functions in D^-). If 0 < eta_z < C_0, then z is an interior maximum of f on its hair, the derivative along the normal vanishes at z, and -f(z_2) <= Cdelta^2L_2^CA/S'^2: contradiction, as S'/delta = N^{0.03}/4 >> L_2^C. If eta_z = C_0 and z is not on a
hair, grad f(z) = a n (n outer normal), a >= (c/2)A/S' by z_2, and the nearest tip x above z (missing) has f(x) >= aC_0delta/2 - Cdelta^2L_2^CA/S'^2 > 0: contradiction. If z is the end of a hair, then d_n f(z) >= a > 0 in the same way, again f(x) > 0.
*Part I: no missing tip within N^{0.1} spacings.* Suppose there is one. Write positions on Gamma near z in the parameter s; J := {|s-s_z| <= N^{0.3}}, h(s) := -f(z(s)); h = infinity at visited integers, h >= 0 at missing integers, h >= -C on J.
 (i) *Convexity.* h + e_1s^2 is convex on intervals of J without visited integers, e_1 := N^{-0.8}: h = -sum_{y in V}log|z(s)-y| - (P_Z) + const; for y = z(l) on the same nearly straight piece (|z(l)-z| <= c rho) -d_s^2 log|z(s)-z(l)| >= (s-l)^{-2} - C(delta/rho)^2,
 at most C rho/delta such terms; every other y and every z_c contributes at most C(delta/rho)^2 <= N^{-1.9}, and there are <= 2N of them.
 (ii) *Lower bound.* By (9.2), h = v(z(s)) - log|2 sin pi s| + a_0 + O(N^{-1/4}) on J (beta and log|P_Z| are constant up to N^{-0.5} there), and h(l) = v^{(x_l)}(x_l) + log delta - log 2pi + a_0 + O(N^{-1/4}) >= 0 for missing l. As in Lemma F (2): between two
 consecutive missing integers l, l+j of J: h(l+s) >= H_j(s) - e_3, e_3 := N^{-0.2}. If on one side of the missing l there is no missing integer up to the end of J, then the same concavity argument with the end value v >= -C - a_0 near the end of J (h >= -C there)
 gives h(l+-s) >= log(2 pi s) - log|2 sin pi s| - e_3 for 0 < s <= N^{0.15}.
 (iii) *Positivity.* P(s) := (1/pi)eta_z/(eta_z^2+(s-s_z)^2). Claim: int_{|s-s_z| <= N^{0.15}/2} hP ds >= c eta_z N^{-0.06}. Let s_z = n be an integer. The proof of Lemma F (4) with the errors e_1, e_3 gives int_{n-b}^{n+b}h >= -C e_1 for b <= 1, >= -Ce_3b for all b, and
 >= c - Ce_3b as soon as [n-b,n+b] contains a visited integer y: the half cell at y on the side of n (both half cells if y = n) has integral >= c by (ii), and in the proof of Lemma F (4) it is never used to compensate a negative cell. By Part II this holds for b >= N^{0.03}+1. Integrate against -dP(b).
 If s_z is not an integer, then eta_z = C_0 >= 3 and P changes at most by the factor 0.6 from a cell to the next one; a cell with two missing ends and end slopes -q_1, q_2 has negative part <= (q_1+q_2)/8, its neighbours have integrals >= q_1/2, q_2/2, and a cell
 with a visited end has integral >= 1/2 - e_3 by (ii). So the claim holds too.
 (iv) *Conclusion.* G := D n B(z,N^{0.3}delta/2). f is subharmonic: 0 = f(z) <= int_{dG}f dom_z. On Gamma the density of om_z in the parameter s is P(s)(1+O(N^{-0.2})) + O(eta_zN^{-0.6}) (G is a half disc up to relative errors N^{0.6}delta/rho). On the circular part f <= 0, except
 within C_0 spacings of Gamma, where f <= C and the measure is <= Ceta_zN^{-0.6}. The part N^{0.15}/2 <= |s-s_z| <= N^{0.3}/2 has measure <= Ceta_zN^{-0.15} and h >= -C there. The negative part of h satisfies int h^-P <= Ceta_z log N (1 + int hP) in the window (near an
 integer n in U the slope of h is <= C(1+h(n)) in absolute value, because h >= 0 at n+-1 or (ii) holds there). So 0 <= -(1-N^{-0.1})ceta_zN^{-0.06} + Ceta_zN^{-0.14} < 0, a contradiction. QED (Lemma 4)
Consequence: before the first non-tip selection, and also later near missing tips, exactly the tips themselves are selected; every tip is selected at most once.

## 11. The scale rho, and the number of missing tips

**Lemma 5.** All tips within distance c_0 rho(z) of z are visited, c_0 = 1/200.
Proof. Suppose that the nearest missing tip x_1 has distance R <= c_0rho(z); R >= N^{0.1}delta/2 by Lemma 4. In B(z,50R) beta, phi, log|P_Z| vary by <= 1. For z' in D^- n B(z,50R): v(z')-v(z) = log|WP_Z(z')| - log|WP_Z(z)| - f(z') >= -C. For missing x there:
 v^{(x)}(x) - v(z) >= log|W'(x)P_Z(x)| - log|WP_Z(z)| >= log(1/delta(x)) - C. For z' outside D: f(z') <= t g_K <= Ng + pMg + C <= Ng + C, log|W| = Ng + phi + O(1), so again v(z')-v(z) >= -C. In the remaining strip of width C_0delta around Gamma use the
 minimum principle outside the discs B(x,delta(x)/4), x in U: if -m is the infimum and is attained at |z'-x| = delta/4, then u := v - log|.-x| is harmonic in B(x,0.7delta) and Harnack's inequality between |.-x| = 0.7delta, x and z' gives m <= C. So
 Y := v - v(z) + C >= 0 in B(z,40R) outside these discs, Y(z) = C, Y harmonic in B(z,R). The mean of v over |.-x_1| = s is >= v^{(x_1)}(x_1) + log s, so the mean of Y over the ring R/4 <= |.-x_1| <= R/2 is >= 0.09 log N. U n B(z,40R) lies on the nearly straight curve Gamma.
 On either side of Gamma, at distance >= delta/2, Y is positive and harmonic, and by the Poisson representation its integral over a parallel curve is <= CR Y(x_1 +- (R/4)n); the strip itself is controlled by subharmonicity. So Y >= c log N at x_1 + (R/4)n or at
 x_1 - (R/4)n. A Harnack chain of bounded length parallel to Gamma (at distance >= R/8, no missing tips there) leads to B(z,R/2), where Y <= 3Y(z) = C. Contradiction for large N. QED
**Lemma 6.** #U <= N^{c_1/100} (c_1: Claim 2 of B11), if C_3 is large and c_* is small.
Proof. Let e_0 := (min distance of tips)^2/100 and UU := union of the discs B(x,e_0), x in U. v(z) = E v(W_T) + #U g_UU(z,infinity), T = hitting time of UU for a Brownian motion from z. On |.-x| = e_0: v >= v^{(x)}(x) + log e_0 - C N^{c_*} >= v(z) - |Ups(x)-Ups(z)| - CN^{2c_*}
 >= v(z) - CN^{3c_*}. So #U g_UU(z,infinity) <= CN^{3c_*}. By Lemma 5 UU does not meet B(z,c_0rho/2); from z the Brownian motion reaches the exterior point z^ + (c_0rho/4)n before UU with probability >= c, and there g_UU >= c rho om'(z^) >= N^{-C/C_3-2c_*} by (H2). QED

## 12. Completeness over K_1 layers (here log N >= C_3 p^2 log^2(pR_out) is used)

**(12.0) Lower bounds off K.** Let F(z') be a function of kappa(z') with |F''| <= h, 0 <= F' <= Ch(1+(kappa-l)^+) up to O(1). If v(z') - v(z) >= -F(z') - E on D^- and v^{(x)}(x) - v(z) >= log(1/delta(x)) - F(x) - E at the missing tips, then v - v(z) >= -F - E - Cp^2 for all z' outside the
 discs B(x,delta(x)/4): v is harmonic off U and ~ #U log|z'| at infinity, so v(z') >= E v(W_T), T = hitting time of D^- u discs. D^- is a continuum that meets all circles |.| = r, r_0 <= r <= R_out, so P(|log(|W_T|/|z'|)| > u) <= Ce^{-u/2} (Beurling), the second moment of
 kappa(W_T)-kappa(z') is <= Cp^2, and |E kappa(W_T) - kappa(z')| <= Cp G(z',0) for the part that hurts (E log|W_T| - log|z'| = G(z',0) - g(z',infinity), Green functions of the domain off D^-). G(z',0) <= C exp(-c kappa(z')/sqrt p) (corridor of width p^{-1/2}), so F' p G(z',0) <= Cp(1+k)e^{-ck/sqrt p} <= Cp^2, k = (kappa-l)^+. Discs: as in Lemma 5. The same holds if the hypotheses are known only for |kappa-kappa(z)| <= 2K and the claim is wanted for <= K, K >= p.
**(12.1) Use of Claim 2 of B11.** Let Y be subharmonic in B(z*,64eta), Delta Y = 2 pi sum_{x in U}delta_x there, eta <= dist(z*,U) <= 2eta, eta >= N^{-0.3}|z*|, Y >= 0 outside the discs B(x,delta(x)/4), and Y^{(x)}(x) >= log(1/delta(x)) for x in U. Then Y(z*) >= c_2 log N, c_2 > 0
 absolute. (Claim 2 with Theta = N^{0.4}, delta_* = eta N^{-0.4} >= delta(x), #sigma <= #U <= Theta^{c_1}, mu_e = 0.)
**Lemma 7.** (a) kappa(z) <= l + K_1. (b) All tips with |x| <= X^{9K_1}r_l are visited. (c) |v(z')-v(z'')| <= 1/10 for |z'|,|z''| <= X^{2K_1}r_l.
Proof. (a) Suppose kappa(z) > l + K_1. By (7.1), (8.1), (10.1) and f <= 0, with the tilt T(z') := qq'(kappa(z))(kappa(z')-kappa(z)), (12.0) gives Y := v - v(z) + T + Cp^2 >= 0 for |z|/64 <= |z'| <= 64|z| off the small discs (there |kappa-kappa(z)| <= Cp), and Y^{(x)}(x) >=
 log(1/delta(x)); T is harmonic there; Y(z) = Cp^2. dist(z,U) >= c_0rho(z) >= N^{-0.1}|z| (Lemma 5). By (12.1) with z* = z: dist(z,U) > |z|/1000 (otherwise Cp^2 >= c_2 log N). Harnack: Y <= 3Y(z) on B(z,|z|/2000); repeat with the points of this disc as new z*, etc.: after a bounded number
 of steps all tips in |z|/2 <= |x| <= 2|z| are visited and Y <= C_9p^2 there. v is subharmonic, so v - v(z) <= C_9p^2 for |z'| <= |z|. But for z' in D^- on the tube l: v(z')-v(z) >= Ups(z)-Ups(z')-1 >= qq(kappa(z)) - Cp^2. So qq(kappa(z)) <= Cp^2. With J = M-1-l: if
 J >= K_1/2, qq(kappa(z)) >= q(K_1/2)-C >= hK_1^2/16, a contradiction (C_5 large); if J < K_1/2, then kappa(z) > M + K_1/2 - 1, impossible since |z| <= R_out.
 (b) Y := v - v(z) + ChK_1^2 is >= 0 for |z'| <= X^{10K_1}r_l off the small discs, with Y^{(x)}(x) >= log(1/delta(x)): for kappa(z') >= l-2 because qq <= ChK_1^2 there and Ups(z) >= -Cp^2, (12.0); for smaller |z'| because v is harmonic there: either there was a non-tip before, then by (IH) v is harmonic for |z'| < X^{9K_1-1}r_l, or l = 0 and D has no points with kappa < -1. (Ups(z) >= -Cp^2 also if z lies in a visited disc B(c,s_c), by Lemma 1 (c).) Y(z) = ChK_1^2 =: Y_0. As in (a): the tips in |z|/2 <= |x| <= 2|z| are visited and Y <= C_9Y_0 for |z'| <= 2|z| (log N >= C_3p^2log^2(pR_out)). A missing tip x with |x| < |z|/2: by Lemma 6 there is z* with |z*-x| <= |x|/2, dist(z*,U) >= N^{-0.2}|x|, and
 (12.1) gives C_9Y_0 >= c_2 log N, a contradiction. So R_U := min_U|x| > 2|z|. If R_U <= X^{9K_1}r_l, Y is positive and harmonic in B(0,R_U), Y <= 9Y_0 for |z'| <= R_U/2, and (12.1) with z* = x/2, |x| = R_U, eta = R_U/3 gives 9Y_0 >= c_2 log N: contradiction.
 (c) Y is positive and harmonic for |z'| < X^{9K_1}r_l, Y(0) <= CY_0, so the oscillation is <= CX^{-7K_1}Y_0 <= 1/10, because X^{K_1} >= (pR_out)^{C_5P_0/2}. QED

## 13. The second phase and the end of the proof of the Main Proposition

**Lemma 8.** z lies in B(c,s_cp^{-1/2}) for a site c in Lam_l \ S. So (IH) holds for the next non-tip, with the state (l,S u {c}), or (l+1,empty) if S u {c} = Lam_l.
Proof. Let c* in Lam_l \ S with beta_{c*} - Pi(c*) - y = 0 (Lemma 1 (b)) and z* in D^- with |z*-c*| <= s_{c*}/p^2; Ups(z*) <= 1/5 by (8.2). f(z*) <= 0 = f(z), (10.1) and Lemma 7 (c) (|z| <= X^{K_1+1}r_l) give Ups(z) <= Ups(z*) + 1 <= 2, if z is in no disc B(c,s_c), c in VV. If z is outside all
 discs B(c,s_cp^{-1/2}), then Ups(z) >= g_1 - 1/10 > 2 by (8.1). If z is in B(c,s_c) with c in Lam_m, c not in VV, m > l, then Ups(z) >= g-3 > 2 by (8.2). If z is in B(c,s_c), c in VV: log|P_Z(z)| <= log|2s_c/c| + Pi^{(c)}(c) + 1, so by Lemma 1 (c) and beta >= beta_c - 1/10
 -log|WP_Z(z)| - y >= log(|c|/(2s_c)) - Cp^2 - 2 > 2 for C_4 large (s_c = d(c)e^{-C_4p^2}), again a contradiction. Only c in Lam_l \ S remains; Lemma 7 (b) gives the completeness statement of (IH). QED
**End.** By induction the non-tips are: one point per bud, layer after layer, until all pM buds have one point. (After all tips have been used, only non-tips can be selected, so this does happen.) Let x_n be the non-tip number pM; the state before is (M-1,S), Lam_{M-1} \ S = {c}. By Lemma 7 (b)
 all tips have been visited before (X^{9K_1-1} >= R_out), so n = N+pM-1. With U empty, w_n = const * W P_Z. ||w_n||_K >= |w_n(z*)| for z* in D^- near c as above: log >= log const - Ups(z*) - y - 1/5 >= log const + 2(M-1) + U_S - 1 >= log const + 2M - 2p. For a tip x_k of the tube -1: beta(x_k) >= Psi(x_k) >= 0 (state (0,empty)),
 log|P_Z(x_k)| <= Pi(x_k) + 1 <= Cp^2, |W'(x_k)| <= 7/delta(x_k), so log|w_n'(x_k)| <= log const + Cp^2 + 1.1 log N + C. Hence log(|w_n'(x_k)|/||w_n||_K) <= -2M + Cp^2 + 1.1 log N + C <= -M (sizes, Section 7). log n <= log N + 1. This proves the Main Proposition. QED

## 14. Iteration: proof of B12 and B13

**One step.** Let K' be [0,1] with x_0 = 0, or a comb continuum (Section 9) with tip x_0; eta > 0. There is a C^4 Jordan domain D_1 with x_0 on its boundary, closure within eta/4 of K' and conversely (a thin smooth neighbourhood of K', shortened near the end point x_0 of a hair so that its boundary
passes through x_0). Take a_0 in dD_1 away from x_0 and rho_0 <= eta/100 so small that dD_1 is nearly straight in B(a_0,10^4rho_0). In coordinates with unit rho_0, centre a_0 + 2.5 rho_0 (outer normal), D_1 is an outer part as in Section 8 (R_out, C_out depend on K', eta only), and x_0 lies on Gamma. The
Main Proposition gives a comb continuum K'' (scaled back) with tip x_0 and d_H(K',K'') <= eta, such that every Leja sequence of K'' starting at x_0 satisfies min_{k<n}|w_n'(x_k)| <= rho_0^{-1}e^{-M}||w_n|| <= e^{-M/2}||w_n||, log n <= log N + 1, as soon as p, M, N satisfy the sizes of Section 7.
 *Choice for B12:* p -> infinity, M := [p^{5/2}log^2 p], N := [exp(C_3(P_0M/sqrt p + p^2log^2(pR_out) + C_out))]. For p >= p_1(K',eta): log n <= Cp^2log^2 p, all size conditions hold (M/log N ~ sqrt p), and M >= c(log n)^{5/4}(loglog n)^{-1/2}.
 *Choice for B13:* p fixed, even, 12C_3P_0A <= sqrt p <= CA (and p >= p_0), M -> infinity, N by the same formula. For M >= M_1(K',eta): log N <= 2C_3P_0M/sqrt p <= M/8, all size conditions hold, and e^{-M/2} <= n^{-2A}.
**Iteration.** K^{(0)} := [0,1], x_0 := 0. Let K^{(j)} and, for j >= 1, n_j and e_j (= exp(-c(log n_j)^{5/4}(loglog n_j)^{-1/2}), resp. n_j^{-2A}) be given with min_{k<n_j}|w'(x_k)| <= e_j||w|| for all Leja sequences of K^{(j)} with first point x_0. Choose eta_{j+1} <= min(2^{-j-4},eta_j/4) so small that
 (i) for every compact K~ containing x_0 with d_H(K~,K^{(j)}) <= 2eta_{j+1} all Leja sequences with first point x_0 satisfy min_{k<n_j}|w'(x_k)| <= 2e_j||w|| (compactness: a limit of Leja sequences with first point x_0 is the beginning of one; report 1, II.6);
 (ii) every point at distance >= 2^{-j} from K^{(j)} can be joined to infinity at distance > 3eta_{j+1} from K^{(j)} (the complement of K^{(j)} is connected). K^{(j+1)} := K'' for K' = K^{(j)}, eta = eta_{j+1}, with n_{j+1} > n_j.
 The Hausdorff limit K is a continuum, contains x_0, d_H(K,K^{(j)}) <= 2eta_{j+1}. Its complement is connected: if dist(z,K) = 3e > 0, take j with dist(z,K^{(j)}) >= 2e >= 2^{-j} and use (ii). By (i) every Leja sequence of K with first point x_0 satisfies min_{k<n_j}|w'(x_k)| <= 2e_j||w_{n_j}||_K for all j. This is the claim of
 **B12** (with c/2), and Lambda_n >= ||w_n||/(diam K |w_n'(x_k)|). For B13 it gives n_j^{-A}. QED (B12)
**Bounded turning (B13).** Claim: if K' has bounded turning with constant B', then K'' has it with max(C_15 p, (1+e)B'), e -> 0 as eta -> 0. (1) D (Section 8), |z| <= 1.5: the worst cases are neighbouring tubes, or the end of a channel and the next inner tube (distance >= cr/p, joined through the
 spine, diameter <= Cr: ratio Cp), neighbouring channels (distance >= cr/p^2, joined through the tube at distance <= P_0r/p: Cp), the two ends of a tube at the corridor (C sqrt p); cones, spine, smooth boundary: C. (2) D_1: at scales below some s_0(K') K' is a smooth domain or a smooth hair or their corner, and D_1 has the local
 constant C; at scales >= s_0 join nearby points of K' and thicken: (1+e)B'. (3) Hairs: points on different hairs have distance >= c delta, and going down to D^- costs a diameter <= C C_0 delta: factor 1+e for distances >> delta, and C else. So all K^{(j)} have the constant 2C_15p, and so has K (limits of continua E_j with
 diam E_j <= 2C_15p|a_j-b_j|). 2C_15p <= A^2/c. QED (B13)

## 15. Constants, inputs, checks

**Order of constants.** g_1 (>= 10), g = 2g_1+10, P_0 = P_0(g), C_0 >= 3, C_4 (size of the buds), C_7; c_1 (from Claim 2 of B11), c_*; C_5 (K_1); C_3; then K', eta, D_1, rho_0, hence R_out, C_out; then p (B12: p -> infinity, M = p^{5/2}log^2 p; B13: p ~ A^2 fixed, M -> infinity); then N. All the first ones are absolute.
**Inputs.** (1) Lemmas 1-4 of the construction U (nodes of a layer, gain for every subset), proved in my report 1, II.1-II.2. (2) Claim 2 of B11, quoted, used only in (12.1), always with mu_e = 0 and #sigma <= N^{c_1/100}. (3) Standard facts: Harnack, boundary Harnack and Schauder estimates in C^4 domains, Beurling's projection estimate,
 three circles theorem, Bernstein-Walsh. No use of (3a)-(3e), which are part of the working record.
**Where the exponent is decided.** Only (12.1): log N >= C K_1^2, K_1 = C_5 p log(pR_out), because the levels differ by h k^2/2 over k layers and a disturbance is damped by X^{-k}. A smaller K_1 would improve the power of loglog n only.
**Weak points for an auditor.** Lemma 4 (sharp constants near one spacing; Part I = Lemma F with errors); (12.0), lower bounds in the corridor; the elementary but only sketched facts (R), (H1), (H2) on the explicit domain and the existence of the thin domain D_1 through x_0; the bounded turning count in Section 14.
**Numerics (sanity only; folder n162_B12_blind_reconstruction_code).** star.py: Lemma F, exhaustive for N <= 12, random for N = 20, 40, 80. comb.py: comb continua over a C-shaped tube, tips equally spaced for tau = N om + nu, prescribed non-constant level beta (amplitude 0 to 4), N = 600 to 1500, greedy sequence from a tip. For beta = 0, 1.5, 2 the first N
 selected points are exactly the tips. For amplitudes 3, 4 (too large for these N) a few non-tips are selected at the very end, all at places of high |H|, 4 to 200 spacings away from the few missing tips, as Lemma 4 predicts.
Not checked: novelty, optimality of 5/4, the proof of Claim 2 of B11. No forbidden file was opened; no git write commands.
Finished: Wed Dec 30 04:07:19 PM PST 2026
