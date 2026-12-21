# Constructor A — lin-boundary-uniqueness (N100: Lin's boundary uniqueness conjecture in Lipschitz domains)

Curated by Paata Ivanisvili. First pass, 2026-12-20 PT (run started 19:41 PT). Written incrementally; this version 20:25 PT.

Tags: [proved] = complete proof in this file (audit pending); [proved modulo X] = complete proof given the cited
published result X; [known: citation]; [conditional on X]; [failed]; [to prove]; [observation] = elementary remark,
proof indicated in one line.

Notation. Omega in R^d is a Lipschitz domain (any Lipschitz constant), sigma = H^{d-1} restricted to dOmega, nu the
outer unit normal (sigma-a.e.), Delta(x,r) = dOmega ∩ B(x,r). The conjecture (sheet form): h bounded harmonic in Omega,
U ⊂ dOmega relatively open, h = 0 on U, the non-tangential (n.t.) limit of grad h vanishes on E ⊂ U, sigma(E) > 0
=> h ≡ 0.

Tolsa's theorem, used throughout: [known: Tolsa, CPAM 76 (2023), arXiv:2004.10721, Theorem 1.1] there is
tau_0 = tau_0(d) > 0 such that: if Omega is a Lipschitz domain, B a ball centred on dOmega, Sigma = B ∩ dOmega a
Lipschitz graph with slope <= tau_0 (in some orthonormal frame), u harmonic in Omega and continuous on the closure,
u = 0 on Sigma and d_nu u = 0 on a subset of Sigma of positive measure, then u ≡ 0. The statement is LOCAL: only
B ∩ dOmega must have small slope; the rest of the boundary may have any Lipschitz constant.

---------------------------------------------------------------------------------------------------------------------

## 0. Summary and verdict

### 0.1 Verdict

The target statement (Lin's conjecture for the class of N099 Theorem G, every Lipschitz constant, d >= 3) is TRUE,
and the route proposed in the candidate note works (§3.4). But neither the route nor N099 is needed: the statement
is an immediate consequence of Tolsa's local theorem plus two elementary facts proved below (localization, Theorem
2.1; flatness at density points, Lemma 2.2). The same two facts give, in a few lines each, Lin's conjecture for
convex domains (AEK 1995), for the one-sided Hölder class of Adolfsson–Escauriaza (1997), for quasiconvex domains
(Cai 2025), for polyhedral and piecewise C^1 domains, for exteriors of convex bodies, for boundaries that are
differences of convex graphs, and for finite max/min of C^1 graphs. The N100 entry should NOT be upgraded on the
basis of N099. The conjecture remains open only for boundaries whose set of "non-flat points" in U has positive
measure (§4.3).

### 0.2 Results

- (R1) [proved modulo Tolsa 2023, Thm 1.1; standard localization, cf. AEWZ 2014 Remark 11] Theorem 2.1
  (localization). Let K_tau be the set of points of dOmega near
  which dOmega is not a tau-Lipschitz graph in any orthonormal frame (a relatively closed set). If
  sigma(E \ K_{tau_0}) > 0, then h ≡ 0. In particular, Lin's conjecture holds for (Omega, U) whenever
  sigma(U ∩ K_{tau_0}) = 0.
- (R2) [proved] Lemma 2.2 (flatness at density points). Suppose a set A ⊂ dOmega satisfies the uniform one-sided
  star-shapedness condition (y − z)·nu(y) >= −|y − z| eta(|y − z|) for every z in A and sigma-a.e. y near z, where
  eta(0+) = 0 (no Dini condition). Then every point of A that is a sigma-density point of A and a differentiability
  point of dOmega lies outside K_tau for every tau > 0. Hence sigma(A ∩ K_tau) = 0.
- (R3) [proved modulo Tolsa 2023] Corollary 2.3: sigma(K_tau ∩ U) = 0 for every tau > 0, hence Lin's conjecture, if
  near U the boundary is (a) C^1 off a relatively closed sigma-null set (polyhedral, piecewise C^1, ALL explicit
  examples of N099); (b) quasiconvex in the sense of Zhu–Zhuge / Cai (includes convex and C^1); (c) in the whole class
  of N099 Theorem G (stratified uniformly Dini-conical), and in fact with any modulus eta̅(0+) = 0, Dini not needed;
  (d) locally a difference of convex graphs plus a C^1 graph (includes exteriors of convex bodies, semiconcave
  boundaries); (e) a finite max or min of C^1 graphs.
- (R3') [proved modulo Gallegos 2023, Corollary "unique continuation"] The same for divergence-form operators
  div(A grad u) = 0 with A symmetric, uniformly elliptic, Lipschitz (Remark 2.6). In particular Cai's Corollary 1.5
  (Lin's conjecture in quasiconvex domains for such operators) follows from Gallegos' local theorem in a few lines.
- (R4) [proved modulo AE97 Lemma 0.2 / Tolsa 2023 App. C, and modulo the locality check of §3.4] The candidate
  route: N099 Theorem G gives uniformly bounded doubling; the Adolfsson–Escauriaza lemma (Lemma 3.1, valid in every
  Lipschitz domain) turns bounded doubling at ONE density point of E into h ≡ 0. §3 contains a complete proof of
  Lemma 3.1 for every Lipschitz constant, and of the uniform version (doubling => |d_nu h| in B_2 => A_infinity),
  which is [known: AEK 1995, Theorem 1, stated there for every Lipschitz domain].
- (R5) [proved, elementary] Polyhedral domains, any Lipschitz constant: odd reflection across a face plus real
  analyticity (Remark 2.5). No doubling and no Tolsa needed.
- (R6) [proved modulo N099 Corollary iterE and Alexandrov's theorem] Quantitative bonus: if dOmega is locally the graph
  of psi_1 − psi_2 + chi with psi_i convex and chi in C^{1,Dini}, then the boundary doubling index N_h(p, ·) is bounded
  at sigma-a.e. p (pointwise, non-uniform). This is a pointwise, almost-everywhere analogue of N099's question (Q)
  for a class with dense singular sets; not needed for Lin (Remark 2.7).

### 0.3 What failed (route assessment)

- [failed as a novelty claim] "Uniform doubling => A_infinity for every Lipschitz constant": this is [known: AEK
  1995, Theorem 1], stated there for arbitrary Lipschitz domains, d >= 2. The pointwise form is [known: AE97, Lemma
  0.2], restated for every Lipschitz domain in Tolsa 2023 (Lemma "lemAE"); Tolsa notes that the proof of AEK Lemma 1
  is incorrect (as explained in Apraiz–Escauriaza–Wang–Zhang, JEMS 16 (2014), paragraph before Lemma 5) and can be
  replaced by AE97 Lemma 2.2 or by AEWZ Lemma 4, and gives a self-contained proof (Appendix C). For the uniqueness
  statement, convexity (AEK) and C^{1,Dini} (AE97, Kukavica–Nyström 1998) are used ONLY to prove the doubling.
- [failed] The premise of the candidate note that the N099 classes are not covered by known results: by Corollary
  2.3(a),(c), every point of these domains except a sigma-null set is tau-flat for every tau, so Tolsa's local theorem
  plus localization covers them. In addition, the case m = 0 with a Hölder modulus of N099 Definition DC is the
  one-sided condition (x − y)·grad phi(x) − (phi(x) − phi(y)) >= −M|x − y|^{1+alpha}, under which the conjecture was
  already recorded as known in [known: Escauriaza, "The modified Bers conjecture", Current Developments in
  Mathematics 1997, 225–226, https://dx.doi.org/10.4310/CDM.1997.v1997.n1.a14].
- No mathematical failure inside the route itself: Theorem G(a) supplies exactly the doubling AEK Theorem 1 /
  AE97 Lemma 0.2 need, after the continuity reduction of §1.3.

### 0.4 Novelty findings (details in §5)

No source found states the localization principle (R1) FOR LIN'S CONJECTURE, the flatness lemma (R2), or Lin's
conjecture for polyhedral domains, piecewise C^1 domains, exteriors of convex bodies or DC boundaries. The
localization MECHANISM itself is known: the same density-point/countable-cover argument appears for boundary
observability of the heat equation in [known: Apraiz–Escauriaza–Wang–Zhang, JEMS 16 (2014), arXiv:1202.4876,
Remark 11: boundary patches that are real analytic off a null set, and Lipschitz polyhedra via a density point in an
open face] and [known: Chen–Liu–Liu, arXiv:2608.21039v2 (2026), Corollary 5.9: boundary C^{1,1} off a surface-null
set]. So (R1) should be presented as "the standard localization applied to Tolsa's local theorem", not as a new
idea. The 2026 survey of Kenig and Zhao and the 2026 version of Vita's paper (arXiv:2405.04388v4) list exactly:
C^{1,1}, convex, C^{1,alpha}/C^{1,Dini}, C^1 / small constant, quasiconvex, plane. Cai (2025) proves the quasiconvex
case through a structure theorem, which suggests the shortcut (R2) is not common knowledge; (R2) is nevertheless a
short real-analysis lemma. The value of (R1)–(R3) is mainly to correct the sheet and to locate where the conjecture
is really open.

### 0.5 What remains open

Lin's conjecture is open only for (Omega, U) with sigma(U ∩ K_{tau_0}) > 0. By Lemma 2.2, at sigma-a.e. point of such
a set the boundary is not asymptotically star-shaped about that point, so no one-sided or conical criterion of N099
type can reach these points. Such domains exist and are natural test cases (§4.3: cones over Lipschitz curves on
S^2, and cylinders over planar Lipschitz curves, whose slope oscillates near every point of a fat Cantor set). For
the cylinders, §4.3 reduces E to a product set and reformulates the problem as boundary uniqueness on a flat
boundary for a structured rough divergence-form operator [observation]. The smallest missing lemma for the full
conjecture along Tolsa's route: his liminf lemma (Lemma "lemliminf" in the last section of Tolsa 2023, deduced
there from his Key Lemma 3.1), i.e. liminf_{r→0} ∫_{B(x,6r)∩Omega}|h| / ∫_{B(x,r)∩Omega}|h| < ∞ at sigma-a.e. x
in K_{tau_0}, for large Lipschitz constants [to prove].

---------------------------------------------------------------------------------------------------------------------

## 1. What N099 proves, in which form it is used, and the continuity reduction

### 1.1 Statements of N099 used (paper/boundary-doubling-cones/main.tex)

[known: N099] Hypothesis (H): Omega ⊂ R^d a domain; B = B(x,R), x in dOmega, dOmega ∩ B in Lip(L) for some
L in (0, ∞); h in C(closure Omega) harmonic in Omega, h ≢ 0, h = 0 on dOmega ∩ B. Doubling index
N_h(y,r) = log(H_h(y,2r)/H_h(y,r)), H_h(y,r) = ∫_{B(y,r)∩Omega} h^2; S(h) = sup{N_h(x_0,r) : x_0 in dOmega ∩ B/4,
0 < r < R/16}.

[known: N099, Def. eta] For a domain D, p in dD, t > 0: eta_D(p,t) = inf t^{-1} esssup_{|w'|<4t} E_F(w'), the
infimum over orthonormal frames with p = 0 in which D ∩ B(0,17t) = {y_d > F(y')} ∩ B(0,17t), F Lipschitz, F(0) = 0;
E_F(w') = F(w') − w'·grad F(w') (one-sided Euler defect).

[known: N099, Def. DC] Under (H) with x = 0, Omega ∩ B = {y_d > f(y')} ∩ B, Sigma_0 = graph of f over
|y'| <= R/(2 sqrt(1+L^2)); a stratification is a chain of compact sets Sigma_0 ⊃ Sigma_1 ⊃ ... ⊃ Sigma_m,
Sigma_{m+1} = ∅, s_j(q) = min{dist(q, Sigma_{j+1}), R} for q in Sigma_j \ Sigma_{j+1}. Omega is stratified uniformly
Dini-conical in B if eta_Omega(q,t) <= eta̅(t/s_j(q)) for q in Sigma_j \ Sigma_{j+1}, 0 < t <= c_2 s_j(q), with
c_2 in (0, 1/34], eta̅ nondecreasing, eta̅ <= 4/33, ∫_0^{c_2} eta̅(u) du/u < ∞.

[known: N099, Theorem G] (a) (H) with x = 0 and Omega stratified uniformly Dini-conical in B =>
sup{N_h(q,r) : q in Sigma_0, 0 < r < R/16} < ∞. (b) (H), and every p in dOmega ∩ closed B(x,R/4) has R_p in
(0, 3R/4] with Omega stratified uniformly Dini-conical in B(p,R_p) => S(h) < ∞.

Uniformity [observation, from the proof of Theorem G]: for the fixed h the bound is uniform in the base point q and in
the radius r < R/16. It depends on h (through N099 Lemma cont: the maximum of N_h over compact sets of points at
radii bounded below), on L, c_2, eta̅ and the stratification. It is not uniform in h; Lin's conjecture needs nothing
more.

[known: N099, Corollaries F.1 and iterE] pointwise versions: a single point p, Dini-conical (or one-sided Dini Euler
defect) at all scales => N_h(p,·) bounded.

### 1.2 Which doubling is used downstream

- (D_unif) on a patch: there are Q_0, rho, M with H_h(Q,2r) <= M H_h(Q,r) for all Q in Delta(Q_0,rho), r < rho.
  This is the hypothesis of [known: AEK 1995, Thm 1] (B_2 of |d_nu h|). Theorem G(a) gives it with M = exp(sup N_h).
- (D_pt) at one sigma-density point x of E: liminf_{r→0} ∫_{B(x,6r)∩Omega}|h| / ∫_{B(x,r)∩Omega}|h| < ∞. This is
  what the Adolfsson–Escauriaza lemma (Lemma 3.1) contradicts.
- L^2 doubling => L^1 doubling [proved]. If N_h(x,s) <= N for s <= 4r and Delta(x,8r) ⊂ U, then
  ∫_{B(x,6r)∩Omega}|h| <= C(d) e^{2N} ∫_{B(x,r)∩Omega}|h|. Proof: Cauchy–Schwarz and four doublings give
  ∫_{B(x,6r)}|h| <= C r^{d/2} H(x,8r)^{1/2} <= C r^{d/2} e^{2N} H(x,r/2)^{1/2}; the zero extension of |h| is
  subharmonic in B(x,8r) (h vanishes continuously on Delta(x,8r)), so H(x,r/2)^{1/2} <= C r^{d/2} sup_{B(x,r/2)}|h|
  <= C r^{-d/2} ∫_{B(x,r)}|h|.

### 1.3 Continuity reduction (bounded h versus h in C(closure), required by N099 and by Tolsa)

Lemma 1.4 (cylinder subdomain) [proved; elementary]. Suppose that in an orthonormal frame with Q = 0,
Omega ∩ C* = {y in C* : y_d > F(y')}, where C* = {|y'| < 2rho, |y_d| < 2M rho}, F(0) = 0, Lip F <= lambda and
M >= 4 + 6 lambda. Let D = {|y'| < rho, F(y') < y_d < M rho}. Then D ⊂ Omega is a bounded domain, star-shaped with
respect to every point of the ball B(Y, rho/2), Y = (0, M rho/2); hence D is a Lipschitz domain [known: a bounded
domain star-shaped with respect to a ball is Lipschitz; see e.g. Maz'ya, Sobolev Spaces, 2nd ed., the subsection on
domains star-shaped with respect to a ball]. Moreover
D ∩ B(0,rho) = Omega ∩ B(0,rho), and dD ∩ dOmega is the graph of F over the closed disc |y'| <= rho.
Proof. Let P in D, Z in B(Y, rho/2). The set {|y'| < rho, y_d < M rho} is convex and contains P, Z, so it contains
[P,Z]. If Z_d − P_d > lambda |Z' − P'|, then [P,Z] \ {P} lies in the upward cone {P + v : v_d > lambda|v'|}, which
lies above the graph of F because F(P' + v') <= F(P') + lambda|v'| < P_d + v_d. Otherwise P_d >= Z_d − 3 lambda rho/2
>= (M/2 − 1/2 − 3 lambda/2) rho, so every point of [P,Z] has height >= (M/2 − 1/2 − 3 lambda/2) rho > lambda rho
>= F(y') when M > 1 + 5 lambda. The other claims are immediate.

Lemma 1.3 [proved modulo the Hunt–Wheeden representation and Wiener regularity of Lipschitz domains]. Let h be bounded and harmonic
in Omega and suppose its n.t. limit is 0 at sigma-a.e. point of U. Then h extends continuously by 0 to U.
Consequently, for every Q in U and every cylinder domain D as in Lemma 1.4 with dD ∩ dOmega ⊂ U, h|_D is in
C(closure D) and vanishes on dD ∩ dOmega.
Proof. Fix Q in U and a cylinder domain D_Q (Lemma 1.4) with dD_Q ∩ dOmega ⊂ U and D_Q ∩ B(Q,2rho') =
Omega ∩ B(Q,2rho'). In the bounded Lipschitz domain D_Q, the bounded harmonic function h has n.t. limits f
sigma-a.e. and h(X) = ∫ f d omega^X_{D_Q} [known: Hunt–Wheeden, Trans. AMS 132 (1968) and 147 (1970); Dahlberg,
ARMA 65 (1977): omega and sigma are mutually absolutely continuous]. Here f = 0 sigma-a.e. on dD_Q ∩ dOmega and
|f| <= ||h||_∞. Hence |h(X)| <= ||h||_∞ omega^X_{D_Q}(dD_Q \ Delta(Q,2rho')) <= ||h||_∞ u_phi(X), where u_phi
solves the Dirichlet problem in D_Q with continuous data 0 <= phi <= 1, phi = 1 off Delta(Q,2rho'), phi = 0 on
Delta(Q,3rho'/2). Lipschitz domains are Wiener regular (exterior cone condition), so u_phi(X) → 0 as X → Q' in
Delta(Q,rho') (quantitatively, with a Hölder rate: Jerison–Kenig, Adv. Math. 46 (1982)). So h(X) → 0 as X → Q'.
The second statement follows since dD ∩ dOmega is a compact subset of U and the rest of dD lies in Omega.

Remark [observation]. Conversely, continuous vanishing on U gives n.t. vanishing everywhere on U, so the two readings
of "h = 0 on U" agree for bounded h. The reduction must be local: h need not be continuous on the closure of Omega
away from U, and for unbounded domains the global representation fails (h = 1 − |x|^{2−d} on {|x| > 1}, d >= 3, is
bounded, harmonic, vanishes on the whole boundary and is not 0). This is why the bounded subdomains D are used.

### 1.4 Normal derivative versus n.t. limit of the gradient

[known: Tolsa 2023, Appendix A, Theorem "teoap1"; Gallegos 2023, Appendix] If u is harmonic in a Lipschitz domain,
continuous up to Sigma and u = 0 on Sigma, then grad u has n.t. limits sigma-a.e. on Sigma, equal to (d_nu u) nu,
with d_nu u in L^2_loc(Sigma). Hence "the n.t. limit of grad h vanishes on E" implies "d_nu h = 0 sigma-a.e. on E"
[observation: at sigma-a.e. point both approach regions contain the inner normal segment near the point, so the two
limits coincide].

---------------------------------------------------------------------------------------------------------------------

## 2. Localization and flatness at density points

Definition. For tau in (0,1], Q in dOmega is tau-flat if there are r > 0 and an orthonormal frame with Q = 0 in which
Omega ∩ B(Q,r) = {y_d > F(y')} ∩ B(Q,r) with F(0) = 0 and Lip F <= tau. Let G_tau be the set of tau-flat points and
K_tau = dOmega \ G_tau. In the notation of N099/LMNN, Q is in G_tau iff tau_Omega(Q,rho) < tau for some rho > 0
(up to the normalisation of the radius).

[observation] G_tau is relatively open: the frame and graph that work at Q work, translated, at every Q' in
dOmega ∩ B(Q,r/2) with radius r/2. So K_tau is relatively closed, and K_tau ⊂ K_tau' for tau' < tau.

### Theorem 2.1 (localization) [proved modulo Tolsa 2023, Thm 1.1]

Let d >= 2, Omega ⊂ R^d a Lipschitz domain (any constant), U ⊂ dOmega relatively open, h bounded harmonic in Omega,
h = 0 on U (continuously, or as n.t. limit sigma-a.e.), E ⊂ U with n.t. lim grad h = 0 on E. If
sigma(E \ K_{tau_0}) > 0, then h ≡ 0. In particular Lin's conjecture holds for (Omega, U) whenever
sigma(U ∩ K_{tau_0}) = 0.

Proof. E' = E ∩ G_{tau_0} has positive measure; let Q_1 in E' be a sigma-density point of E' (Lebesgue
differentiation for the doubling measure sigma). As Q_1 is in G_{tau_0} ∩ U, there are r_1 > 0 and a frame with
Q_1 = 0, Omega ∩ B(Q_1,r_1) = {y_d > F} ∩ B(Q_1,r_1), Lip F <= tau_0, Delta(Q_1,r_1) ⊂ U. Choose rho > 0 so small
that the cylinder C* of Lemma 1.4 (with lambda = tau_0 <= 1, M = 10) lies in B(Q_1,r_1), and let D be the cylinder
domain. By Lemma 1.3, h|_D is in C(closure D) and vanishes on dD ∩ dOmega. Put B = B(Q_1,rho). Then
B ∩ dD = Delta(Q_1,rho) is a Lipschitz graph with slope <= tau_0, h|_D vanishes there, and d_nu(h|_D) = d_nu h = 0
sigma-a.e. on E ∩ B (n.t. limits are local and D = Omega in B; §1.4); sigma(E ∩ B) > 0 because Q_1 is a density
point. Tolsa's Theorem 1.1 applied to (D, B, h|_D) gives h ≡ 0 in D, hence in Omega (Omega connected, h real
analytic).

### Lemma 2.2 (flatness at density points) [proved]

Let Omega be a Lipschitz domain, A ⊂ dOmega a Borel set, r_0 > 0 and eta : (0, r_0) → [0, ∞) with eta(s) → 0 as
s → 0, such that for every z in A:

  (OS)  (y − z)·nu(y) >= −|y − z| eta(|y − z|)  for sigma-a.e. y in Delta(z, r_0).

Let x in A be a sigma-density point of A at which dOmega has a tangent hyperplane. Then x is in G_tau for every
tau > 0. Consequently sigma(A ∩ K_tau) = 0 for every tau > 0.

Geometric meaning: (OS) says that the tangent hyperplane at almost every boundary point y near z passes (up to
o(|y − z|)) on the far side of z, i.e. the boundary is asymptotically star-shaped about z. For convex domains it
holds with eta = 0 at every point.

Proof. Step 1 (coordinates). Near x, in a fixed frame, Omega = {y_d > f(y')}, Lip f <= L, x = (x', f(x')), and f is
differentiable at x' with grad f(x') = p. For z = (z', f(z')) in A and y = (y', f(y')) with y' a differentiability
point, (y − z)·nu(y) = [(y' − z')·grad f(y') − (f(y') − f(z'))] / sqrt(1 + |grad f(y')|^2). With |y − z| <=
sqrt(1+L^2)|y' − z'| and eta#(s) = sup_{0<u<=s} eta(u) (still → 0), (OS) gives

  (OS')  f(z') >= f(y') + grad f(y')·(z' − y') − (1+L^2) |y' − z'| eta#(sqrt(1+L^2)|y' − z'|)

for z' in A' := {z' : (z', f(z')) in A} and a.e. y' with |y' − z'| small. The exceptional null set of y' depends on
z'; to remove this dependence, replace eta# by the continuous nondecreasing majorant
eta^(s) = s^{-1} ∫_s^{2s} eta#(u) du (>= eta#(s), still → 0), apply (OS') for z' in a countable dense subset of A',
and pass to the limit in z' (both sides are continuous in z'). So there is ONE null set N such that (OS') holds, with
eta^ in place of eta#, for all y' not in N and all z' in A' with |y' − z'| small. Below eta# denotes eta^.

Step 2 (the gradient is almost constant near x). The vertical projection maps the graph bi-Lipschitzly onto R^{d−1}
and distorts measure by a factor in [1, sqrt(1+L^2)], so x' is a Lebesgue density point of A'. Fix eps in (0,1).
There is r(eps) > 0 such that for r < r(eps): (i) every ball B'(v', eps r) with v' in B'(x', 3r) meets A' (otherwise
|B'(x',4r) \ A'| >= c_d (eps r)^{d−1}, contradicting density); (ii) |f(v') − f(x') − p·(v' − x')| <= eps r for
|v' − x'| <= 3r (differentiability). Let y' in B'(x', r) be a differentiability point of f and e a unit vector; put
v' = y' + r e and choose z' in A' with |z' − v'| <= eps r. By Lip f <= L and (OS') (note |z' − y'| <= 2r):
  f(v') >= f(z') − L eps r >= f(y') + r grad f(y')·e − 2 L eps r − 2(1+L^2) r eta#(2 sqrt(1+L^2) r).
By (ii), f(v') − f(y') <= r p·e + 2 eps r. Hence
  (grad f(y') − p)·e <= 2(1+L) eps + 2(1+L^2) eta#(2 sqrt(1+L^2) r).
As e is arbitrary, |grad f(y') − p| <= delta(eps, r) := 2(1+L) eps + 2(1+L^2) eta#(2 sqrt(1+L^2) r) for a.e. y' in
B'(x', r), and delta can be made as small as we like by choosing eps and then r.

Step 3 (tilt). Let n = (−p, 1)/sqrt(1+|p|^2) and g(v') = f(v') − p·v', so Lip g <= delta on B'(x', r). For graph
points P_i = (v_i', f(v_i')), (P_1 − P_2)·n = (g(v_1') − g(v_2'))/sqrt(1+|p|^2), so |(P_1 − P_2)·n| <= delta|P_1 − P_2|
and the orthogonal projection onto n^⊥ satisfies |pi(P_1 − P_2)| >= sqrt(1 − delta^2)|P_1 − P_2|. Thus, in a frame
with e_d = n, the graph over B'(x', r) is the graph of a function with Lipschitz constant <= delta/sqrt(1 − delta^2)
over an open set (invariance of domain) containing pi(B(x, c(L) r) − x), and Omega lies above it (the same argument
as in N099, Lemma at main.tex line 413). So x is in G_tau as soon as delta/sqrt(1 − delta^2) <= tau.
Finally, sigma-a.e. point of A is a density point of A (Lebesgue differentiation) and a differentiability point
(Rademacher), so sigma(A ∩ K_tau) = 0.

### Corollary 2.3 [proved modulo Tolsa 2023 via Theorem 2.1]

In each case below sigma(U ∩ K_tau) = 0 for every tau > 0, hence Lin's conjecture holds on U (d >= 2, any Lipschitz
constant).

(a) Piecewise C^1. dOmega ∩ U \ S is locally a C^1 hypersurface, with S relatively closed and sigma(S) = 0. Then
U ∩ K_tau ⊂ S [observation: a C^1 point is a graph of slope → 0 over its tangent plane in small balls; same tilt
argument as Step 3]. This covers polyhedral and curvilinear polyhedral domains (S = (d−2)-skeleton), cones over C^1
domains of the sphere and their complements (S = vertex), products of these with R^k, and ALL explicit examples of
N099: circular cones of every aperture, their complements and products; twisting cones and logarithmic-spiral cones
(C^2 off the vertex); C^{1,Dini} perturbations of polyhedral cones (C^1 off the image of the (d−2)-skeleton); cones in
R^3 over curvilinear polygons (C^1 off the edges and the vertex); Theorem A cones (tau_T(p,rho) → 0 at every p off the
spine V_T, and dim V_T <= d − 2 unless T is a half-space).

(b) Quasiconvex domains [Zhu–Zhuge, arXiv:2303.02046, Def. 1.1; Cai, arXiv:2405.05044]. By the equivalent form in
Zhu–Zhuge, for each y in dOmega and r < r_0, Omega ∩ B(y,r) ⊂ {(z − y)·n_y <= r omega(r)}, with n_y = nu(y) when
nu(y) exists, omega continuous nondecreasing, omega(0+) = 0. For z in dOmega with |z − y| < r < r_0, z is in the
closure of Omega ∩ B(y,r), so (z − y)·nu(y) <= r omega(r); letting r ↓ |z − y| gives (OS) with A = dOmega and
eta = omega. By Lemma 2.2, K_tau is contained in the set of non-differentiability points, which is sigma-null.
This recovers Cai's Corollary 1.5 (for harmonic functions) and AEK 1995 (convex) directly from Tolsa's theorem.

(c) The class of N099 Theorem G. Under (H) with Omega stratified uniformly Dini-conical in B, sigma(K_tau ∩ Sigma_0)
= 0. Proof. In admissible coordinates at q, for y = q + (w', F(w')),
  E_F(w') = F(w') − w'·grad F(w') = −sqrt(1 + |grad F(w')|^2) (y − q)·nu(y)
(N099 Remark eulergeom; nu(y) = (grad F, −1)/sqrt(1+|grad F|^2) since Omega lies above the graph). Hence
eta_Omega(q,t) <= a means (y − q)·nu(y) >= −a t for sigma-a.e. y in Delta(q, 4t) (note |w'| <= |y − q|); this is
frame independent. Fix j and x in Sigma_j \ Sigma_{j+1}; s := s_j(x) > 0 since Sigma_{j+1} is compact. For q in
A := Sigma_j ∩ B(x, s/2) we have q not in Sigma_{j+1} and s_j(q) >= s/2. For y in Delta(q, c_2 s) with
|y − q| in [2t_k, 4t_k), t_k = 2^{−k} c_2 s (k >= 1), apply (DC) with t = t_k <= c_2 s_j(q):
  (y − q)·nu(y) >= −t_k eta̅(t_k/s_j(q)) >= −|y − q| eta̅(|y − q|/s)/2
(eta̅ nondecreasing, t_k <= |y − q|/2, t_k/s_j(q) <= |y − q|/s). Countably many k, so (OS) holds on A with r_0 = c_2 s
and eta(u) = eta̅(u/s)/2 → 0. Lemma 2.2 shows that sigma-a.e. point of Sigma_j \ Sigma_{j+1} is in G_tau for every
tau. Since Sigma_0 = union over j of (Sigma_j \ Sigma_{j+1}), sigma(K_tau ∩ Sigma_0) = 0. Under the hypothesis of
Theorem G(b), the patches Sigma_0^{(p)} ⊃ Delta(p, R_p/(2 sqrt(1+L^2))) cover dOmega ∩ B(x,R/4), so
sigma(K_tau ∩ B(x,R/4)) = 0, and Theorem 2.1 applies with U = dOmega ∩ B(x,R/4).
Only eta̅(0+) = 0 was used: the Dini condition, the bound eta̅ <= 4/33 and c_2 <= 1/34 are irrelevant here.

(d) Differences of convex graphs. dOmega ∩ B is the graph (Omega above) of phi = psi_1 − psi_2 + chi with psi_i
convex and chi in C^1. Let a(x') = diam ∂psi_1(x') + diam ∂psi_2(x'). If a(x') < tau/2 (tau <= 1) then x is in
G_tau: by upper semicontinuity of the subdifferential [known: Rockafellar, Convex Analysis, Corollary 24.5.1], for eps > 0
there is delta > 0 with ∂psi_i(y') ⊂ ∂psi_i(x') + B(0, eps) for |y' − x'| < delta, so with p_0 = p_1 − p_2 +
grad chi(x') (p_i in ∂psi_i(x')) we get |grad phi(y') − p_0| <= a(x') + 3 eps for a.e. y' in B'(x', delta), and Step 3
of Lemma 2.2 applies. So K_tau ∩ B ⊂ {a >= tau/2} ⊂ {psi_1 or psi_2 not differentiable}, which is Lebesgue-null.
Examples: exteriors of convex bodies (phi concave), semiconvex and semiconcave graphs, C^{1,1} minus convex.

(e) Finite max or min of C^1 graphs. phi = max_i f_i or min_i f_i, f_1..f_k in C^1. At y' where all active f_i have
the same gradient p, the active set near y' is contained in the active set at y', and at a differentiability point
y'' of phi, grad phi(y'') = grad f_i(y'') for an active i (phi − f_i has a local extremum at y''), so
|grad phi(y'') − p| → 0 as y'' → y': flat. Hence K_tau ⊂ union over i < j of {f_i = f_j, grad f_i ≠ grad f_j}, which is
locally contained in finitely many C^1 hypersurfaces of R^{d−1} (implicit function theorem), hence null.

### Remark 2.4 (pointwise one-sided condition) [proved modulo a measurability check]

If (OS) holds at sigma-a.e. z in U with z-dependent r_0(z) > 0 and eta_z(0+) = 0, then Egorov's theorem gives Borel
sets A_k, covering U up to a null set, on which r_0 and the modulus are uniform, and Lemma 2.2 gives
sigma(U ∩ K_tau) = 0. The measurability of z ↦ sup_{0<s<1/m} eta_z(s) has not been checked.

### Remark 2.5 (polyhedral domains, elementary) [proved]

If dOmega ∩ U contains a relatively open piece F of a hyperplane, then h ≡ 0 as soon as sigma(E ∩ F) > 0, for every
Lipschitz constant and without Tolsa: by Lemma 1.3, h is continuous up to F with h = 0 there, so the odd reflection
h* of h across the hyperplane is harmonic near F (Schwarz reflection), hence real analytic; d_nu h = −d_{x_d} h* on F
is real analytic on F and vanishes on a set of positive (d−1)-measure, so it vanishes on the component of F. Then h*
and d_{x_d} h* vanish on F, Delta h* = 0 gives d_{x_d}^{k+2} h* = −Delta' d_{x_d}^k h* = 0 on F for all k, all
derivatives of h* vanish on F, h* ≡ 0 near F, and h ≡ 0 by unique continuation. For a polyhedral domain the
(d−2)-skeleton is sigma-null, so sigma(E ∩ open faces) > 0.

### Remark 2.6 (divergence-form operators) [proved modulo Gallegos 2023]

[known: Gallegos, Calc. Var. PDE 62 (2023), no. 4, 113, arXiv:2201.12307, Corollary "unique continuation"] For
div(A grad u) = 0, A symmetric, uniformly elliptic and Lipschitz, Sigma = B ∩ dOmega a Lipschitz graph with slope
< tau_0(d, ellipticity), u ≢ 0 continuous on the closure and vanishing on Sigma, the set {d_nu u = 0} ∩ Sigma is
H^{d−1}-null. Since Lemma 2.2 is purely geometric and gives flatness for EVERY tau at a.e. point, the proof of Theorem
2.1 goes through verbatim for such operators (assuming u continuous on the closure, as in Gallegos and Cai, which
avoids Lemma 1.3). With Corollary 2.3(b) this gives Cai's Corollary 1.5 (Lin's conjecture for quasiconvex domains and
such operators) in a few lines. Cai's Theorem 1.3 (sign-definite balls, Minkowski dimension bound) is NOT recovered.

### Remark 2.7 (pointwise bounded doubling a.e. for DC + C^{1,Dini} boundaries) [proved modulo N099 Corollary iterE
and Alexandrov's theorem]

Let dOmega ∩ B be the graph of phi = psi_1 − psi_2 + chi, psi_i convex, chi in C^{1,Dini} with modulus omega. At an
Alexandrov point p' of psi_2 (a.e. p'), with F(w') = phi(p' + w') − phi(p') in the vertical frame (admissible):
E_F = E_{psi_1,p} − E_{psi_2,p} + E_{chi,p} (additivity, N099 Lemma euler(a)); E_{psi_1,p} <= 0 by convexity;
|E_{chi,p}(w')| <= |w'| omega(|w'|) (N099 Lemma euler(c)); and −E_{psi_2,p}(w') = (1/2) w'^T H w' + o(|w'|^2) by the
second-order expansion of psi_2 at p' together with the subgradient expansion
sup_{q in ∂psi_2(p'+w')} |q − grad psi_2(p') − H w'| = o(|w'|) [known: equivalent forms of Alexandrov's theorem;
direct proof from the subgradient inequality with test step (o(s^2)/s^2)^{1/2} s]. So eta_Omega(p,t) <= C_p t +
4 omega(4t), a Dini function, and N099 Corollary iterE bounds N_h(p,·) near 0. The bound is not uniform in p.

---------------------------------------------------------------------------------------------------------------------

## 3. Doubling => uniqueness for every Lipschitz constant (the "A_infinity step")

### 3.0 Where AEK / AE / KN use convexity or smoothness

[known: AEK 1995; AE97; KN98] In AEK 1995 convexity is used only in Theorem 2, to prove the doubling property (via
the frequency function of star-shaped domains); Theorem 1 (doubling => |d_nu u| is a B_2 weight) is stated and proved
for every Lipschitz domain, d >= 2. In AE97 and Kukavica–Nyström 1998 the C^{1,Dini} hypothesis is used to prove the
doubling (flattening change of variables and almost monotone frequency); the passage doubling => uniqueness (AE97
Lemma 0.2) is stated for every Lipschitz domain. The proof of AEK Lemma 1 has a gap (AEWZ 2014, paragraph before
Lemma 5), repaired by AE97 Lemma 2.2 or AEWZ Lemma 4; Tolsa 2023, Appendix C, gives a self-contained proof [known:
Tolsa 2023, remark after Lemma "lemAE"]. Below is a complete proof using only tools valid for every Lipschitz
constant.

### Lemma 3.1 (Adolfsson–Escauriaza) [known: AE97 Lemma 0.2 as restated in Tolsa 2023; proof below complete modulo
the standard estimates (3.1)–(3.3)]

Let D ⊂ R^d, d >= 3, be a Lipschitz domain, V ⊂ dD relatively open, v ≢ 0 harmonic in D, continuous on the closure,
v = 0 on V, d_nu v = 0 sigma-a.e. on E ⊂ V. Then at every sigma-density point x in V of E,
  lim_{r→0} ∫_{B(x,r)∩D}|v| / ∫_{B(x,6r)∩D}|v| = 0.
(d = 2 is the same with the logarithmic kernel; the conjecture is classical in the plane anyway.)

Standard inputs (constants depend only on d and the Lipschitz character):
- (3.1) [known: Tolsa 2023, App. A] Let Delta(x, R_0) ⊂ V and let v~ be v on D and 0 on B(x,R_0) \ D. Then |v~| is
  subharmonic in B(x,R_0) and Delta v~ = −(d_nu v) sigma restricted to Delta(x,R_0), in the sense of distributions.
- (3.2) [known: Rellich–Nečas identity plus Caccioppoli; Tolsa 2023 App. C; Kenig, CBMS 83, §1] For
  B(x,8r) ⊂ B(x,R_0): ∫_{Delta(x,2r)} |d_nu v|^2 dsigma <= C r^{−3} ∫_{B(x,4r)∩D} v^2. (Integrate
  div(beta|grad v|^2 − 2(beta·grad v) grad v) = (div beta)|grad v|^2 − 2 grad v·(D beta) grad v over D with
  beta = phi e, e the axis of a coordinate cylinder, phi a cutoff; on the boundary grad v = (d_nu v) nu and
  −e·nu >= (1+L^2)^{−1/2}.)
- (3.3) [known: exterior corkscrew condition of Lipschitz domains; propagation of smallness for harmonic functions,
  e.g. Alessandrini–Rondi–Rosset–Vessella, Inverse Problems 25 (2009)] There are c_0 = c_0(L) and Z_r with
  B(Z_r, c_0 r) ⊂ B(x, r/2) \ closure D, and theta = theta(d, L) in (0,1) such that every w harmonic in B(x,2r)
  satisfies sup_{B(x,r)}|w| <= C (sup_{B(Z_r, c_0 r/2)}|w|)^theta (sup_{B(x,3r/2)}|w|)^{1−theta}.

Proof. Fix small r. Let mu = −(d_nu v) sigma restricted to Delta(x,2r), P = Gamma * mu (Gamma the fundamental solution,
|Gamma(y)| = c_d |y|^{2−d}), w = v~ − P, harmonic in B(x,2r) by (3.1). Let eps(r) = sigma(Delta(x,2r) \ E) /
sigma(Delta(x,2r)) → 0, A(r) = (r^{−d} ∫_{B(x,4r)∩D} v^2)^{1/2}, J(s) = s^{−d} ∫_{B(x,s)∩D}|v|.
(i) Mass: ||mu|| = ∫_{Delta(x,2r) \ E}|d_nu v| <= sigma(Delta(x,2r) \ E)^{1/2} (∫_{Delta(x,2r)}|d_nu v|^2)^{1/2}
    <= C eps^{1/2} r^{(d−1)/2} r^{−3/2} r^{d/2} A = C eps^{1/2} r^{d−2} A, by (3.2).
(ii) Exterior ball: v~ = 0 on B(Z_r, c_0 r), so on B(Z_r, c_0 r/2), |w| = |P| <= c_d (c_0 r/2)^{2−d} ||mu||
    <= C eps^{1/2} A.
(iii) Interior: ∫_{B(x,2r)}|P| <= C r^2 ||mu|| <= C eps^{1/2} r^d A, so by the mean value property
    sup_{B(x,3r/2)}|w| <= C r^{−d} ∫_{B(x,2r)}|w| <= C J(2r) + C eps^{1/2} A.
(iv) Subharmonicity of |v~|: A <= C sup_{B(x,4r)}|v~| <= C J(6r); also J(2r) <= 3^d J(6r).
(v) By (3.3): sup_{B(x,r)}|w| <= C (eps^{1/2} J(6r))^theta (J(6r))^{1−theta} = C eps^{theta/2} J(6r). Hence
    J(r) <= r^{−d}(∫_{B(x,r)}|w| + ∫_{B(x,r)}|P|) <= C (eps^{theta/2} + eps^{1/2}) J(6r).
Since ∫_{B(x,r)∩D}|v| / ∫_{B(x,6r)∩D}|v| = 6^{−d} J(r)/J(6r) and eps(r) → 0, the ratio tends to 0. (The integrals are
positive because v ≢ 0 and v is real analytic in the connected D.)

### Corollary 3.2 [proved modulo Lemma 3.1]

If, at one sigma-density point x of E, liminf_{r→0} ∫_{B(x,6r)∩D}|v| / ∫_{B(x,r)∩D}|v| < ∞, then v ≡ 0. In
particular (§1.2) bounded L^2 doubling N_v(x, r) <= N for small r at one density point of E forces v ≡ 0.

### Corollary 3.3 (uniform version: B_2 and A_infinity) [known: AEK 1995, Thm 1; proof from the same estimates]

Assume (D_unif) on Delta(Q_0,rho) with constant M. Then for Q in Delta(Q_0, rho/2) and r < c rho,
  (avg_{Delta(Q,2r)} |d_nu v|^2)^{1/2} <= C(M, L, d) avg_{Delta(Q,2r)} |d_nu v|.
Proof. Run (i)–(v) at Q without using E, with kappa := ||mu|| / (r^{d−2} A(r)) in place of eps^{1/2}, mu =
−(d_nu v) sigma on Delta(Q,2r): J(r) <= C(kappa^theta + kappa) J(6r). Doubling gives J(6r) <= C_M J(r) (§1.2), so
kappa >= kappa_0(M) > 0, i.e. ∫_{Delta(Q,2r)}|d_nu v| >= kappa_0 r^{d−2} A(r), while (3.2) gives
∫_{Delta(Q,2r)}|d_nu v|^2 <= C r^{d−3} A(r)^2; divide. The same two bounds and (D_unif) show that |d_nu v| dsigma is
doubling, and a weak reverse Hölder inequality for a doubling weight gives A_infinity(sigma) [known: Gehring;
Coifman–Fefferman, Studia Math. 51 (1974)]. Hence {d_nu v = 0} ∩ Delta(Q_0, rho/4) is null unless d_nu v = 0 a.e.
there, in which case v~ is harmonic across Delta by (3.1) and vanishes on an open set, so v ≡ 0. Only doubling at the
centre Q, at scales r to 8r, is used for the inequality on Delta(Q,2r).

### 3.4 The candidate route, completed (R4) [proved modulo AE97 Lemma 0.2 and N099 Theorem G, and modulo the
locality check below]

Let (Omega, U, h, E) be as in the conjecture and suppose every point of U has a ball in which Omega is stratified
uniformly Dini-conical (in the sense of Theorem G(b)). Let x be a sigma-density point of E and D a cylinder domain at
x (Lemma 1.4) with h|_D in C(closure D) (Lemma 1.3). Theorem G gives sup N_h(q,r) < ∞ for q near x and small r;
by §1.2 the L^1 ratio in Corollary 3.2 is bounded at x; Lemma 3.1 in D (D = Omega near x) gives h ≡ 0.
Locality check [to prove, routine]: Theorem G is stated under (H), which requires h in C(closure Omega). Every
quantity in its proof (N_h(q,r) with B(q,2r) ⊂ B, eta_Omega(q,t) with B(q,17t) ⊂ B, N099 Lemmas cont, shift,
compactLip) involves h only in Omega ∩ B, so h in C((Omega ∩ B) ∪ (dOmega ∩ B)) should suffice; this is what Lemma 1.3
provides. If an auditor prefers, apply Theorem G to the cylinder domain D in a ball where D = Omega; the restriction
of a stratification to a smaller ball must then be re-checked against (DC), since s_j can increase. Either way R4 is
superseded by Corollary 2.3(c), which needs neither N099 nor the Dini condition.

---------------------------------------------------------------------------------------------------------------------

## 4. Which domains are new, which are on the sheet, and where the conjecture is open

### 4.1 Status by class (d >= 3, any Lipschitz constant unless stated)

| Class | On the N100 sheet? | Status | Via |
|---|---|---|---|
| C^{1,1} | yes | known: Lin 1991 | reflection, frequency |
| convex | yes | known: AEK 1995 | doubling + B_2 |
| C^{1,alpha}, C^{1,Dini} | yes | known: AE97, KN98 | doubling + B_2 |
| C^1, small local Lipschitz constant | yes | known: Tolsa 2023 | Logunov–Malinnikova type combinatorics |
| quasiconvex (also divergence form) | yes | known: Cai 2025; also Cor. 2.3(b), Remark 2.6 here | structure theorem / Tolsa (Gallegos) + Lemma 2.2 |
| planar (any Lipschitz, chord-arc) | yes | known: classical; Vita 2026 | conformal map |
| one-sided Hölder Euler defect (e.g. C^{1,alpha} + convex) | no | known: AE97, recorded by Escauriaza CDM 1997 | doubling + B_2 |
| polyhedral, real-analytic faces | no | elementary (Remark 2.5) [proved]; same face-density-point reduction as AEWZ 2014 Remark 11(ii) | reflection + analyticity |
| piecewise C^1 with sigma-null singular set (all explicit N099 examples) | no | new as a statement, short (Cor. 2.3(a)) [proved modulo Tolsa] | Tolsa + localization |
| N099 Theorem G class (stratified, any modulus → 0) | no | new as a statement (Cor. 2.3(c)) [proved modulo Tolsa]; also via R4 | Tolsa + Lemma 2.2 |
| exteriors of convex bodies, DC boundaries, max/min of C^1 graphs | no | new as a statement (Cor. 2.3(d),(e)) [proved modulo Tolsa] | Tolsa + localization |
| sigma(U ∩ K_{tau_0}) > 0 (e.g. §4.3) | "general Lipschitz, d >= 3" | OPEN | — |

"New as a statement" means: not found in the literature searched (§5); each is a short corollary of Tolsa 2023.

### 4.2 What N099 still contributes [observation]

Quantitative statements that Tolsa's qualitative method does not give: by Theorem G and Corollary 3.3, |d_nu h| is a
B_2 weight on whole boundary patches containing singular strata (edges and vertices of C^{1,Dini} perturbations of
polyhedral cones, curvilinear polygon cones in R^3, circular cones), and by Remark 2.7 the doubling index is bounded
at a.e. point of DC + C^{1,Dini} boundaries. Novelty of these quantitative statements was NOT checked; for polyhedral
domains the asymptotic theory of Kondratiev and Maz'ya–Rossmann near edges and vertices may already imply them.

### 4.3 Where the conjecture is open: domains with sigma(K_{tau_0}) > 0 [observation, proof sketched]

Example. d = 3, T = {y_3 > |y'| psi(theta)} with psi Lipschitz on the circle, psi' = 1 a.e. on a fat Cantor set
C ⊂ S^1 (positive length, empty interior), and every complementary arc containing a sub-arc where psi' = −1 (adjust
on the arcs to keep psi periodic and Lipschitz). At every point of a ray over theta_0 in C, every neighbourhood
contains boundary pieces with tangent slopes differing by a fixed amount, so the rays over C lie in K_tau for small
tau, and they carry positive area. Similarly the cylinder Gamma × R over a planar graph curve with the same property.
By Lemma 2.2, (OS) fails at a.e. point of K_tau for every modulus: these boundaries are not asymptotically star-shaped
about a.e. point of the oscillation set, so no one-sided Euler-defect or conical criterion (N099 Theorems A, E, F, G)
can reach them. Natural test cases for Lin's conjecture beyond all known cases.

Cylinders over planar curves: a reformulation [observation, proof sketched, not audited]. Let Omega = D × R near
the patch, D ⊂ R^2 Lipschitz, U ⊃ gamma × I with gamma ⊂ dD an open arc.
(i) Tangential analyticity: E may be assumed to be a product P × I'. Translations in x_3 preserve Omega, so
difference quotients and Caccioppoli's inequality on nested boxes (h vanishes on gamma × I) give
||grad d_3^k h||_{L^2} <= C^{k+1} k! near a compact piece of gamma × I; each d_3^k h is harmonic and vanishes
continuously there, (3.2) gives ||d_3^k (d_nu h)||_{L^2(gamma' × I')} <= C^{k+1} k! (d_3 commutes with the zero
extension and with Delta, so d_nu(d_3^k h) = d_3^k(d_nu h) via §1.4); summing (C'^k k!)^{-2}||.||^2 over k and using
Fubini, x_3 ↦ d_nu h(p, x_3) is real analytic on I' for a.e. p in gamma'. If sigma(E) > 0, then P = {p : the
fibre of E over p has positive length} has positive length and d_nu h = 0 on P × I'.
(ii) Flattening: with a conformal map Phi of D near gamma onto a half-disc (Phi(gamma) on the real axis),
H(w, x_3) = h(Phi^{-1}(w), x_3) solves div(diag(1, 1, rho(w)) grad H) = 0, rho = |(Phi^{-1})'|^2, vanishes on the
flat boundary, and its normal derivative vanishes on Phi(P) × I' (Phi(P) has positive length: harmonic measure and
arc length are mutually absolutely continuous on Lipschitz curves). If rho were Lipschitz and bounded below,
Gallegos' local theorem (Remark 2.6, flat boundary) would give H ≡ 0. For a Lipschitz curve, log rho is harmonic
(its conjugate is twice the tangent angle, bounded by 2 arctan L), and rho may degenerate or blow up at corners
(rho ~ |w|^{2(alpha−1)} at a corner of opening alpha·pi). So Lin's conjecture for cylinders over planar Lipschitz
curves is equivalent to boundary uniqueness on a FLAT boundary for a divergence-form operator whose coefficients
depend on two of the three variables, with exactly this structured roughness. Not pursued further.

Smallest missing lemma [to prove]: Tolsa's liminf lemma for large Lipschitz constants at a.e. point of K_{tau_0}:
for sigma-a.e. x in K_{tau_0} ∩ Delta, liminf_{r→0} ∫_{B(x,6r)∩Omega}|h| / ∫_{B(x,r)∩Omega}|h| < ∞. With Theorem
2.1 and Lemma 3.1 it implies Lin's conjecture. (Tolsa's Lemma "lemliminf" is stated as liminf h(x,12r)/h(x,r) < ∞
with h(x,r) the mean of u^2 over the sphere dB(x,r); since the zero extension of u^2 is subharmonic, h(x,12r)/h(x,r)
>= c (∫_{B(x,12r)}|u| / ∫_{B(x,2r)}|u|)^2, so that form also contradicts Lemma 3.1 at scale 2r [observation].)

---------------------------------------------------------------------------------------------------------------------

## 5. Novelty check (searches 2026-12-20)

Sources read (third-party TeX kept in /tmp only):
- Tolsa, CPAM 76 (2023), arXiv:2004.10721: Theorem 1.1 is local (only B ∩ dOmega needs small slope); Lemma "lemAE"
  is AE97 Lemma 0.2 for every Lipschitz domain, with the remark on AEK Lemma 1 and AEWZ; Appendix A (n.t. limits),
  Appendix C (self-contained proof). The abstract says "small local Lipschitz constant", i.e. G_{tau_0} = dOmega; no
  localization to K_{tau_0} null is stated.
- Gallegos, Calc. Var. PDE 62 (2023) 113, arXiv:2201.12307: local variable-coefficient version (Theorem 1.1,
  Corollary "unique continuation"); asks whether the estimates hold for general Lipschitz domains; "even the
  conjecture of Lin is still open".
- Zhu–Zhuge, arXiv:2303.02046: quasiconvex Lipschitz domains (Definition 1.1, equivalent half-space form), nodal sets;
  Appendix A.1: a quasiconvex curve nowhere convex or C^1 (convex + C^1; its non-flat set is finite, consistent with
  Lemma 2.2).
- Cai, J. Math. Phys. 66 (2025) 021502, arXiv:2405.05044: Lin's conjecture for quasiconvex domains (Corollary 1.5)
  through a structure theorem (Theorem 1.3); final remark: Tolsa's route (key lemma + AE97 Lemma 0.2) also works.
- AEK, Rev. Mat. Iberoam. 11 (1995) 513–525, https://doi.org/10.4171/rmi/182: Theorem 1 (doubling => B_2 on every
  Lipschitz domain), Theorem 2 (convex, C^{1,1}).
- Escauriaza, Current Developments in Mathematics 1997, 225–226, https://dx.doi.org/10.4310/CDM.1997.v1997.n1.a14:
  conjecture known under the one-sided condition (x − y)·grad phi(x) − (phi(x) − phi(y)) >= −M|x − y|^{1+alpha}, in
  particular for C^{1,alpha} + convex.
- Kenig–Zhao, La Matematica 5 (2026), art. 34, https://doi.org/10.1007/s44007-026-00218-9 (survey): lists C^{1,1},
  convex, C^{1,Dini}, C^1 / small constant (Tolsa), Gallegos' example; nothing on localization, polyhedral or
  exterior domains.
- Vita, arXiv:2405.04388v4 (March 2026): list of known cases including quasiconvex; "the conjecture in its
  generality is still open".
- McCurdy, arXiv:1907.02640 (convex domains, structure of the singular set).
- Burq–Zuily, arXiv:2110.14282 (quantitative version for smooth boundaries; describes Tolsa's result as "Lipschitz
  domains with small local Lipschitz constant"; no localization).
- arXiv:2608.01683 (smooth failure of the Bers-type problem in the half-space; on the sheet already) and
  arXiv:2612.11442 (December 2026, sharp bounds for interior critical sets; a different "Lin conjecture", name clash
  only).
- Apraiz–Escauriaza–Wang–Zhang, JEMS 16 (2014) 2433–2475, arXiv:1202.4876 (heat-equation observability from
  measurable boundary sets): Remark 11 (i) allows boundary patches that are real analytic off a null set, (ii) Lipschitz
  polyhedra, by passing to a boundary density point inside an open face. Same localization mechanism as Theorem 2.1,
  for a different (quantitative, parabolic) problem; their elliptic tools are global eigenfunction expansions, and no
  local statement for Lin's conjecture is made.
- Chen–Liu–Liu, arXiv:2608.21039v2 (Sept. 2026), Corollary 5.9: observability when dOmega is C^{1,1} off a
  surface-null set, by covering the regular set with countably many patches; they describe Tolsa's theorem as a result
  for "Lipschitz graph patches with sufficiently small slope" (i.e. local), but do not combine it with localization.
Web searches: "boundary unique continuation" with polyhedral / polytope / piecewise smooth / exterior of a convex /
localization / large Lipschitz constant / 2025–2026. No statement of (R1) for Lin's conjecture, of (R2), or of Lin's
conjecture for polyhedral, piecewise C^1, exterior-of-convex or DC domains was found. No 2025–2026 progress for large
Lipschitz constants was found.

---------------------------------------------------------------------------------------------------------------------

## 6. Suggested corrections (for the curator; nothing applied)

- N100 sheet, "Previous results": add that Tolsa's theorem is local, so (Theorem 2.1 here) the conjecture holds
  whenever the set of boundary points without a neighbourhood of small Lipschitz slope has surface measure zero; this
  covers polyhedral and piecewise C^1 domains, exteriors of convex bodies, DC boundaries, quasiconvex domains and the
  stratified classes of N099 (Lemma 2.2). The conjecture is open exactly when that set has positive measure.
- targets/FOURTH_PASS_CANDIDATES.md, section "1. N100": the N099 → N100 route is sound but yields nothing beyond
  Tolsa + localization; the "uniform doubling => A_infinity" step is AEK 1995 Theorem 1. Do not move N100 on this
  basis.

## 7. Audit checklist

1. Lemma 2.2, Step 2: density point + differentiability + (OS) => ess-oscillation of grad f near x tends to 0.
2. Corollary 2.3(c): E_F = −sqrt(1+|grad F|^2)(y − q)·nu(y) and the dyadic choice of t (signs, scale ranges).
3. Lemma 1.3: Hunt–Wheeden representation in D_Q; boundary Hölder decay.
4. Lemma 1.4: star-shapedness constants (M >= 4 + 6 lambda).
5. Theorem 2.1: Tolsa's Theorem 1.1 applied to the auxiliary domain D (continuity on the closure; flat frame).
6. Lemma 3.1: steps (i)–(v), in particular that (3.3) holds with the exterior ball inside B(x, r/2).
7. Corollary 2.3(d),(e): upper semicontinuity of subdifferentials; active-set argument.
8. Lemma 2.2, Step 1: a single exceptional null set of y' for all z' in A' (continuous majorant eta^ and a countable
   dense subset of A').
9. Corollary 2.3(b): the passage from the Zhu–Zhuge half-space form to (OS) with A = dOmega.
