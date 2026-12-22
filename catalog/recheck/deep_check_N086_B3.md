Curated by Paata Ivanisvili

# N086, dimensions n >= 3 (negative answer): second deep reading, reader B3

Version 3 (21 December 2026, 23:03 PT). Sections 1-10 were finished at 23:01 PT, before the first report was opened. Added afterwards: Section 11 (comparison), the sentence marked (*) in Section 10,
the tests of the dimension-four identities in Section 9, the example without fullness in Section 8, and small clarifications of wording. No verdict changed. (md5 of the version before the comparison: 054d300e52e61b4ff507aa907d3454a2.)
Another reader treats n = 2; nothing here depends on that case.

## 1. Verdict

| statement | verdict |
|---|---|
| [A1] Theorem 1.1 (S^3, metrics C^infinity-close to the round one, H^2(Z)/sqrt(lambda) -> infinity) | **VALID**; complete proof read line by line, no gap, no repair needed |
| all n >= 4 by products with a closed manifold | **VALID**; one sentence in [A1], complete proof in Section 3 below |
| [A1] Theorem 1.2 (S^2 x T^2, n = 4) | **VALID**; complete proof read line by line, no gap |
| [A2] Theorem 1.1 (S^4 x S^1, excess lambda^{1/2+eps_0}) and Corollary 5.6 (n > 5) | **VALID**; complete proof read line by line, no gap |

Consequence for the sheet: **Yau's upper bound H^{n-1}(Z_u) <= C(M,g) sqrt(lambda) is false for C^infinity metrics in every dimension n >= 3**, and for
n >= 5 even C lambda^{1/2+eps} fails for small eps > 0. No proof-assistant formalization and no numerical output is used as an argument.

## 2. Sources and match

[A1] *Smooth counterexamples to Yau's nodal upper bound in dimensions three and four*, manuscript without named human authors, dated 23 September 2026,
released 6 October 2026, 60 pages, DOI 10.83295/duty-da3s; PDF md5 54fcf6ed6f0c5c357c2441d58df56b73.
[A2] *Power-law violations of Yau's nodal upper bound*, same source and dates, 34 pages, DOI 10.83295/pfjx-26d3; PDF md5 34fb50258a68923ec1aeba6444940586.
TeX of both taken from the public source tree; I compiled it and compared the text with the PDFs (identical up to text-extraction artefacts).
On 21 December 2026 the files of the current public version still have these md5 sums; there is one version of each, no erratum, no withdrawal.

Theorem 1.1 of [A1], verbatim: "Let g_* be the round metric on S^3. Every neighborhood of g_* in the C^infinity topology contains a smooth Riemannian
metric g_infinity for which there are nonzero smooth real functions u_j and positive numbers lambda_j satisfying -Delta_{g_infinity} u_j = lambda_j u_j,
lambda_j -> infinity, H^2_{g_infinity}(Z_{u_j})/sqrt(lambda_j) -> infinity."

Question of the sheet (precise restatement): "Let (M,g) be a closed C^infinity Riemannian manifold of dimension n and Delta_g u + lambda u = 0, u not 0,
Z(u) = {u=0}. Conjecture [Yau, upper bound]. H^{n-1}(Z(u)) <= C(M,g) sqrt(lambda) for every eigenfunction u with eigenvalue lambda >= 1."

| item | sheet | theorem |
|---|---|---|
| object | closed C^infinity manifold, any n | S^3 (closed, connected), n = 3; products for n >= 4 |
| regularity | C^infinity | C^infinity (g_infinity is a C^infinity limit) |
| operator | Laplace-Beltrami, no weight, no potential | the same |
| quantifier | C depends on (M,g), not on u, lambda | one fixed metric, infinitely many u_j: every C(M,g) is violated |
| functions | every real eigenfunction | exact real eigenfunctions of g_infinity (not quasimodes) |
| measure | H^{n-1} of the whole zero set | H^2 for the Riemannian distance, whole zero set |

So the conjecture is refuted for each n >= 3 (for some metric in each dimension). It stays true for real-analytic metrics, and n = 2 is not touched.
*Still open for n >= 3*: the optimal exponent alpha(n) in H^{n-1}(Z) <= C lambda^alpha (Logunov: some alpha(n) > 1/2); whether C_eps lambda^{1/2+eps}
holds for n = 3, 4. Not addressed by the manuscripts: whether every closed manifold of dimension n >= 3 carries such a metric; generic metrics.
The doubling-index statements quoted in the sheet from the review of Logunov-Malinnikova are about surfaces and are not affected.

## 3. Dimensions n >= 4 from n = 3 (complete proof)

Let (N,g_N) be closed of dimension m = n-3, for example a flat torus, M = S^3 x N, g = g_infinity + g_N, U_j(x,y) = u_j(x). Then -Delta_g U_j = lambda_j U_j and
Z_{U_j} = Z_{u_j} x N. Let B be a coordinate cube of N, F_j the sign functional of step j ((3.14) in [A1]). For the direction e_i and a slab of thickness d_P, the set of
transverse points (x without x_i, y), y in B, with opposite signs at the two ends is contained in the image of (Z_{u_j} ∩ slab) x B under the map that forgets x_i.
This map is Lipschitz for the distance of g with a constant independent of j, so the Lebesgue measure of the set in dimension 2+m is at most C H^{n-1}_g of
(Z_{u_j} ∩ slab) x B. Summation over the disjoint slabs, averaging over the position of the slabs and summation over cubes and directions, exactly as in
Proposition 3.3, give |B| F_j(u_j) <= C H^{n-1}_g(Z_{U_j}). Since F_j(u_j) > C_area j sqrt(lambda_j) by (6.2) and its proof, the ratio H^{n-1}(Z_{U_j})/sqrt(lambda_j) tends to infinity.
(Alternatively H^{n-1}(Z x N) = H^2(Z) vol(N), because Z_{u_j} is a smooth surface up to a closed set of dimension at most 1.) With u_j(x)v(y), -Delta v = mu v, mu fixed,
the zero set contains Z_{u_j} x N and the eigenvalue is lambda_j + mu, so the ratio tends to infinity as well.

## 4. [A1] Theorem 1.1: the proof in my words

Background: g_* on S^3, w_n = Re(x_1+ix_2)^n = r^n cos(n theta), eigenvalue Lambda_n = n(n+2). A profile phi with phi > log r for r < t and phi < log r for r > t is
fixed; near every point of r <= t_1 one places complex packets e^{nS}V with Re S <= phi (quadratic contact). This is possible at a point if a = grad phi and
H = Hess phi satisfy H(a,a)+H(b,b) > 0 for *some* b orthogonal to a with |b|^2 = 1+|a|^2 ("strict"). In dimension 3 there is a circle of such b, and corrugation
in two variables transverse to a raises the integral of |grad phi| above any T at arbitrarily small cost in C^0. A real Gaussian sum U_n of packets, plus w_n, has
(i) weighted residual O(n^{-D}), (ii) |U|+|grad U|/n >= n^{-110} W_n everywhere, (iii) nodal area >= c n int_Omega (1+|grad phi|^2)^{1/2}, c independent of phi.
By (i), (ii) a C^k-small change of the metric makes U_n/v (v > 0) an exact eigenfunction. The eigenvalue is made simple without changing the eigenfunction; (iii) is lower
semicontinuous, so it holds for all metrics in an open set; nested open sets give one smooth metric.

| statement ([A1]) | verdict | what I checked (all computations redone by hand) |
|---|---|---|
| Lemma 2.3 (patches, averaging) | VALID | Lebesgue number and grid cubes; push-forward of the density under a submersion is in L^1, so averaging of a periodic indicator applies; finitely many patches, common N |
| Lemma 2.4 (preparation) | VALID | psi_N = phi + C N^{-2} chi h(Ns), ds annihilates a and the strict direction v; new Hessian C chi h''(Ns) ds^2 vanishes on the test line and is O(N^{-2}) on the new gradient, also where h'' < 0; Schur complement with M^2/m+m gives fullness where h'' > 1; mass factor (1-e)/(4(1+e)) p_h >= p_h/8 for e <= 1/3 |
| Lemma 2.5 (radial corrugation) | VALID | <a,b_N> = -<e_N,b_N>, hence \|d_T(b_N)\| >= L_N/4; constants 288 = 32*9, 9216 = 288*32; \|d chi\| <= C sqrt(chi), so \|E_N\| <= C(t+sqrt(t)+1/N) with t = chi f'; two regimes t <= t_0 (old full margin) and t >= t_0 (new term >= N delta A t_0/(32R)); delta and g_0 depend only on F |
| Prop. 2.2 (amplification) | VALID | 1-e_r+theta g_0/2 >= 1+3t_*/8, then (1-t_*/16)(1+3t_*/8) >= 1+t_*/4; the gain does not depend on the incoming profile; finitely many cycles |
| Prop. 2.6 (profiles on S^3) | VALID | Hess(r^2) = 2(dx_1^2+dx_2^2)-2r^2 g_*, eigenvalues 2-2r^2, 2-4r^2, -2r^2; strictness -\|a\|^2/2+1+\|a\|^2 > 0 stable in C^2; sign of log t+r^2-t^2-log r on (0,1] for t in [1/5,3/10]; critical circle r = 0 (Hessian of rank 2, independent of the metric) |
| Lemma 3.1 (phase Hessian) | VALID | (U+iD)(a+ib) = 0 iff Db = Ua, Da = -Ub; symmetric D exists iff U(a,a)+U(b,b) = 0; U = H - alpha Id; case a = 0; continuation Q' = P^T Q P, P = Id+z'z'^T kills z' since z'.z' = -1 |
| choice of b_0, b_1, z_2 | VALID | compactness of {(p,nu): a(p) = \|a(p)\|nu} gives uniform margins although the choice is not continuous and a vanishes on r = 0 |
| Lemma 3.2 (packets) | VALID | right inverse of z.grad on homogeneous polynomials; degrees N_j = K+J-j, L_S = N_0+1 suffice for all equations; exponents 2+m-(K-m)/2 = -D-1 and m-J = -D-1; linear term n^{-1/2}\|x\| costs only a constant factor |
| Prop. 3.3 (sign functional) | VALID | Fatou; slicing in slabs, zeros between opposite signs, measurability (sigma-compact), Lipschitz projection for the Riemannian distance; no regularity of Z is used; upper bound (6n/eps) int L |
| Lemma 3.4 (jet bound, B = 110) | VALID | region r^n > n^6 e^{n phi}: w_n dominates; region E_n in K_1: 4x6 matrix with least singular value c n^{-1/2}, density n^{26}, small ball n^{28-4B}, net n^{3(B+10)}, total n^{58-B}; Lipschitz constant n^6 |
| Lemma 3.5 (expected score) | VALID | covariance Re(conj Z(x) Z(y)); the *same* weights for the three axes, so sum(1-rho_i) >= c_0 eps^2/128 even if one direction dominates; the mean w_n/sigma_n is exponentially small on Omega; constants depend only on coordinates and metric neighbourhood |
| Prop. 3.6 (realization) | VALID | E[F 1_G] >= (c_sign - C_sign P(G^c)) A_n; no independence needed |
| Lemma 4.1 (scalar correction) | VALID | div(b grad U)+Lambda s U = R - (R/D)D = 0; D >= n^{2-2B}W^2/2; all powers of W cancel, W is never differentiated; Q_h = (2B+21)(h+2)+10 |
| Lemma 4.2 (conductivity) | VALID | det(d A^{-1}) = d^2, volume density d, inverse A/d |
| (4.10)-(4.12), Lemma 4.3 (factor v) | VALID | d_v = q_v^3 is equivalent to -Delta_b v+Lambda b^3 v^5-Lambda s v = 0; linearization -Delta+4Lambda > 0, multiplier (1+mu)/(mu+4Lambda) <= 1; contraction with P_1 = P_2+8 |
| Prop. 4.4 (exactification) | VALID | cutoff of v changes d-q^3 only in an annulus where U = w_n, g = g_*, b = s = 1 and grad u is nonzero; A = q[Id+(sqrt(d/q^3)-1)P_perp] has A grad u = q grad u, det A = d; loss n^k of P_perp is paid by P_2 = P+k+10 |
| Lemma 5.1, Prop. 5.2 (simple eigenvalue, u fixed) | VALID | maximal rank argument; if P grad v = 0 on the annulus then v = F(u), n^2F''(r^{2n-2}-u^2)+Lambda(F-uF') = 0, d/dr gives F'' = 0, F(0) = 0, unique continuation; trace-free K with K grad u = 0; A_tau = e^{tau K}; H^1 compactness |
| Lemma 6.1 (persistence) | VALID | min-max for three consecutive eigenvalues; Sobolev bounds with fixed Delta_{h_0} and absorption; simplicity gives C^infinity convergence |
| Prop. 6.2, proof of Theorem 1.1 | VALID | 4C A n >= 2C A(n+1); lambda < Lambda_n+1 = (n+1)^2; nested closed balls in the complete metric (6.4) |

## 5. [A1] Theorem 1.2 (S^2 x T^2)

| statement | verdict | what I checked |
|---|---|---|
| Lemma 7.1 | VALID | eigenvalue k(k+1)+k^2; \|du\|^2 = k^2(sin^{2k}p+sin^{2k-2}p-2u^2); f_0 = log sin p is strict (value cot^2 p) |
| Lemma 7.2 (amplification in dimension 4) | VALID | e_2 is reserved for the old test, corrugation in (e_3,e_4), epsilon = eta^3; T >= T_0: angular test t+O(eta)e_1; T <= T_0: test e_2+O(eta)e_1, where Q(e,e) = 0 exactly; \|E\|+eta^2 N <= C eta^{1/2}(1+T); gain d_* = beta gamma/4. No preparation step is needed because of the extra dimension |
| Lemma 7.3, Prop. 8.1, Lemma 8.2 | VALID | gaps f-f_0 = +-tau; orders M, d, n_m, N; background and commutator residuals exponentially small in W |
| Lemma 8.3 (exponent 200) | VALID | five columns, determinant k^{-1/2} k^{-40}; 832+41-1000 = -127; interpolation k^{6-208} |
| Def. 9.1 - Prop. 9.4 | VALID | sweeping of coverings; arccos formula; kappa independent of the envelope |
| Lemma 10.2 (weighted correction) | VALID | cutoff gamma_0(k^{200}u/W) separates division by u and by \|du\|^2; identity re-derived; exponents 206j, 200+206j, 398+411j |
| (10.8)-(10.12), Lemma 10.3 | VALID | conjugation by w^{1/2}; Delta(Z^2 h_1) in dimension 4; linearization Delta-2Lambda, coercive |
| Lemma 10.4, 10.1 | VALID | det(A'h_1) = rho^2, volume rho; three tangent directions; H^s in C^{p+2} for s > p+4 |
| Lemma 11.1, 11.2, Prop. 11.3, theorem | VALID | \|du\|^2 is not a function of u; multiplicity drops strictly at each step; nested balls |

## 6. [A2] Theorem 1.1 (S^4 x S^1) and Corollary 5.6

| statement | verdict | what I checked |
|---|---|---|
| Lemma 3.1 (seed) | VALID | Hess(-a_* t) = 2a_*(t g_0-dy.dy); kernel of dy has dimension >= 1; a_*^2 <= 1/8; perturbation near t = 1 |
| Lemma 3.2 (repeatable corrugation) | VALID | order F, a, packing, cores, cutoff, C_p, c_p, nu; sup nu^2 b/(X+nu^2) -> 0 by compactness; intersection of two 2-planes in the 3-space ker dv (needs base dimension 4); mass on *children* >= (1+zeta) times mass of the *whole* parent |
| Prop. 3.3 (envelope) | VALID | increments add, no product of derivative constants; one C_* for all orders; m = floor(theta log k), gamma = theta log(1+zeta) > 0 is independent of derivative orders |
| Lemma 4.1 | VALID | both regimes b >= k^{-12 delta} and b < k^{-12 delta}, including b = 0; Schur complement k^{-6 delta} against k^{-2 delta} |
| Lemma 4.2, Prop. 4.3, Lemma 4.4 | VALID | nilpotent right inverse; scale r_0 = k^{-100 delta}; localization k^{-106 delta}; tail exp(-2k^{1/4}); jet span k^{-3/4} at the centre, k^{-1} nearby |
| Lemma 5.1 (exponent 500) | VALID | 260-5D+4D+192 = 452-D |
| Lemma 5.2 (certificates) | VALID | conditional covariance, H^5 in C^2 in dimension 4, fixed success probability per ball, sum R_x^3 >= c k^{1+gamma}; no independence |
| Lemma 5.3 (tensor and density) | VALID | F = -r/(u^2+\|du\|^2); exponents 1000+1088q, 2129+1088R |
| Lemma 5.4, Prop. 2.2, Lemma 5.5, proof of Theorem 1.1 | VALID | nonnegative tensor with kernel span{u}; budgets eta_j; warped product g = G+q^2 dphi^2 with q = rho dmu/dvol_G; eps_0 = gamma/4 |
| Corollary 5.6 | VALID | product with a box, projection argument as in Section 3 |

Remark: the proof gives an extremely small eps_0 (gamma <= 10^{-6} log(1+zeta)), so there is no conflict with Logunov's exponent.

## 7. The points of special attention

1. *Smoothness of the limit.* Metrics are nested in closed balls of a complete metric that induces the C^infinity topology of tensors; centres are Cauchy in every C^m. No
   disjoint supports are needed: step j is small in C^{k_j}, k_j -> infinity, because the frequency n_j is chosen last. The limit is positive definite since it lies in the open set V.
2. *Exact eigenfunctions, survival of earlier ones.* Each step gives an exact eigenfunction with a simple eigenvalue. All later metrics and the limit lie in the open set W_j where
   the eigenpair continues; u_j is the eigenfunction *of g_infinity*, with eigenvalue in (Lambda_{n_j}-1, Lambda_{n_j}+1). These intervals are disjoint.
3. *Stability of the nodal area.* Not the area but the sign functional F is continued. F is lower semicontinuous in C^0, invariant under positive factors, and F <= C_area H^2(Z)
   for every metric in V with one constant. Transversality is not needed.
4. *Size.* At stage j, H^2(Z) >= c n_j int_Omega (1+|grad phi_j|^2)^{1/2} dx; the bound kept for g_infinity is H^2(Z_{u_j}) > j sqrt(lambda_j). The profile phi_j is fixed before n_j, so the ratio may grow arbitrarily slowly in lambda. This is
   compatible with C lambda^alpha (Logunov), with the Hardt-Simon bound, and trivially with the lower bound c sqrt(lambda).
5. *Doubling index.* At a fixed scale it is at most C sqrt(lambda), uniformly in j, because phi_j is uniformly bounded: this is the Donnelly-Fefferman growth bound. At scale 1/n (heuristic
   remark, not used in the proof) it is typically of order 1+|grad phi_j(x)|, whose mean over Omega tends to infinity: the large nodal area comes from an unbounded mean doubling index at the wavelength scale.
6. *Real-analytic metrics.* g_infinity equals g_* for r >= 3/10. If it were real-analytic (in any analytic structure), its curvature would be constant 1 everywhere, so (S^3,g_infinity) would be the round
   sphere, for which Yau's bound holds; so g_infinity is not analytic. Donnelly-Fefferman use the
   holomorphic extension to a tube of fixed width with bound e^{C sqrt(lambda)}; the perturbation of step j has size n_j^{-P} but frequency n_j and is not bounded in such a tube.
7. *Surfaces.* In dimension two b is unique up to sign and, where grad phi is nonzero, strictness is equivalent to div(X) > 0, X = (1+|a|^2)^{1/2} a/|a| (checked symbolically). Testing with chi^2(phi-inf phi) gives
   int chi^2 |grad phi|^2 <= C(osc phi + osc^2 phi) for profiles without critical points: the mean gradient is bounded by the oscillation, and amplification at small C^0 cost is impossible. So the mechanism stops exactly at n = 2.

## 8. Weakest points, and why they hold

1. *Amplification without loss of strictness (Lemma 2.5).* The negative radial part f'' of the new Hessian acts on the new gradient only with weight (delta A f')^2, the positive tangential part f'/s
   with weight 1+|a|^2; (f')^2 <= S_0 f'/s makes delta independent of |a|. Where chi f' is small only the old margin helps, and there fullness is needed. Without it the lemma is false. Example: a = e_3,
   H = diag(1,-1,0), wells in (x_1,x_2). Near the outer edge of a well, on its x_1-axis, there are for every large N points with N delta f'/s < 1 < N delta |f''|, f'' < 0; there H_new(a_N,a_N) <= 0 and H_new(b,b) < 0 for
   every admissible b. The preparation lemma supplies fullness on a fixed fraction of the gradient mass. Independent test: a *full* profile in dimension 3 satisfies div((1+|a|^2)a/|a|) > 0 and hence a
   Caccioppoli bound, so the output cannot be full everywhere; indeed the lemma claims only strictness.
2. *Constants of the area bound do not depend on the profile (Lemma 3.5, Prop. 3.3).* The order is A, then phi, then derivative orders, then n. Only thresholds for n see the size of phi.
3. *Exponentially small functions.* The residual is small relative to W_n, not absolutely; the correction divides by |U|^2+|grad U|^2/n^2, which could vanish. The random sum gives n^{-110}W_n with an exponent
   that does not depend on the requested accuracy; in the quotients all weights cancel, so accuracy D_* can be chosen afterwards.
4. *From conductivity and density to a metric.* Two free coefficients must satisfy d = q^3. The semilinear equation has the good sign (Lambda b^3v^5-Lambda sv, linearization +4 Lambda), so no resonance occurs. The
   cutoff of v destroys d = q^3 only in the clean annulus, where the plane orthogonal to grad u is available; there grad w_n does not vanish because r < 1.
5. *Infinite iteration.* Every step needs a round exterior and a clean annulus: R_j = 3/10 - 2^{-j}/10 leaves room; the constants C_area, c_wave belong to the fixed neighbourhood V.

Attempts to refute: (a) three-ball inequality and almost monotone doubling index applied to the limit profiles: corrugations have amplitude at most C|a|/N at widely separated frequencies N, which is
compatible; (b) Logunov's counting lemma forbids many subcubes whose doubling index is comparable to that of the parent cube; here a subcube of relative side 1/A has about (1+g_0)/A times the index of the parent, no
conflict; (c) the Gevrey bound C lambda^{s/2}, s > 1 (Hezari), allows an unbounded ratio, and g_infinity - g_* has compact support in r <= 3/10, so quasianalytic classes are excluded; (d) perturbation theory of the round eigenspace: u_j differs from a spherical harmonic by n^{-P} in norm, while the large nodal area sits where u_j is
exponentially small. No contradiction found.

## 9. Cited theorems and numerical tests

Opened and compared: Aronszajn 1957, pp. 235-236 (principal part C^{2,1}, bounded lower order coefficients, zero of infinite order: satisfied); lecture notes of Dyatlov (elliptic estimate, spectral theorem; in the version of 1 December 2026
the numbers are 16.7, 17.1 and 16.1 instead of 15.7, 16.1 and 15.1); notes of Canzani, Theorem 60 (min-max); Taylor, chapter 4, Section 1, Exercise 6 and Proposition 3.3 (algebra, embedding); Logunov, upper bound Theorem 6.2 and lower bound
Theorem 1.1; Hezari Theorems 1.1, 1.2. Not opened: Evans' book (Sobolev and interior estimates, standard), Charalambous-Lu (the warped product formula was re-derived), Hardt-Simon and Donnelly-Fefferman (context only, not used in the proof).

Tests with my own programs (sanity only): jet arithmetic on random curved metrics for the identities of Lemmas 4.1, 4.2, the division step, (10.1), (10.9), (10.11), (10.18), the metric of Lemma 10.4, the correction of Lemma 5.3 in [A2] and the warped
circle (all errors at rounding level); a full run of Lemmas 4.1 and 4.3 on a flat 3-torus: the new conformal metric has
u = U/v as eigenfunction with the same eigenvalue, relative residual 7e-13, same signs; one amplification cycle on random data with |a| from 0.01 to 100 (193440 positions, strictness always kept, gain >= g_0); random tests of both phase Hessian lemmas;
least singular value of the 4x6 matrix = 0.26 n^{-1/2}.

## 10. Provenance, reception, text for the sheet

Manuscripts without named human authors; automated assistance disclosed by the authors; unrefereed. Machine-checked formalizations are reported by the authors (for the dimension five result only the weaker divergence over sqrt(lambda)); they are not used
here. As of 21 December 2026 I found no objection, erratum or withdrawal, and no published line-by-line check by a named specialist. A later preprint on Steklov eigenfunctions (Xie-Zhang, arXiv:2610.28391) relies on [A1] in its introduction without saying that it was checked.
(*) H. Liu, L. Tian, X. Yang, arXiv:2611.21193v1 (16 November 2026), p. 1, say that the smooth counterexamples on S^3 and S^2 x T^2 were "reported" (opened by me; found through the first report).

Proposed text (n >= 3):

> **Dimensions n >= 3: solved in the negative (preprint).** Yau's upper bound fails for smooth metrics in every dimension n >= 3. Every C^infinity neighbourhood of the round metric on S^3 contains a
> metric g with eigenfunctions u_j, lambda_j -> infinity, such that H^2(Z_{u_j})/sqrt(lambda_j) -> infinity [A1, Theorem 1.1]; the functions u_j(x) on (S^3,g) x T^{n-3} give the same for all n >= 4. For n >= 5 there are a fixed
> metric and eps_0 > 0 with H^{n-1}(Z_{u_j})/lambda_j^{1/2+eps_0} -> infinity [A2, Theorem 1.1, Corollary 5.6]. Preprints of 23 September 2026 (public since 6 October 2026), no named human authors, automated assistance disclosed by the
> authors; proof checked independently twice by this project. Real-analytic metrics (Donnelly-Fefferman) and Logunov's bounds are not contradicted. Open for n >= 3: the best exponent alpha(n) in H^{n-1}(Z) <= C lambda^alpha, and whether
> C_eps lambda^{1/2+eps} holds for n = 3, 4.

Bibliography: [A1] *Smooth counterexamples to Yau's nodal upper bound in dimensions three and four*, manuscript without named human authors, 23 September 2026 (public 6 October 2026), DOI 10.83295/duty-da3s; preprint, automated assistance disclosed.
[A2] *Power-law violations of Yau's nodal upper bound*, same source and dates, DOI 10.83295/pfjx-26d3; preprint, automated assistance disclosed.

## 11. Comparison with the first report (deep_check_N086_A.md), opened at 23:01 PT after the verdict was on file

- *Verdicts.* The same for every statement with n >= 3: all definitions, lemmas, propositions and theorems of [A1] and [A2] are VALID in both reports; no gap and no repair in either. The first report also treats n = 2, which I did not read.
- *Computations.* Constants and exponents found independently agree: 288 and 9216 in Lemma 2.5, n^{58-B}, k^{832+41-1000}, 452-D, 2129+1088R, 398+411j, least singular values 0.26 n^{-1/2} (S^3).
- *Products.* The first report uses H^{n-1}(Z x N) = vol(N) H^2(Z) for rectifiable Z; Section 3 above uses the sign functional and needs no regularity of Z. Both are correct.
- *Surfaces.* Both reports found the same divergence identity independently; the first report also comments on isolated critical points. This is a consistency remark and not part of any proof.
- *Additional checks only in the first report.* (i) An exact example: u = e^{ksz}J_m(kappa r)cos(m theta), kappa^2 = k^2(1+s^2), solves Delta u + k^2 u = 0 and has nodal density 2 kappa/pi for r < m/kappa, twice that of the plane
  wave with the same envelope on r = m/kappa. I verified it (J_m has no zero in (0,m]); its envelope satisfies H(a,a)+H(b,b) = 0, the borderline case of strictness. It is a good independent sign that a gain of nodal area by a fixed
  factor is possible in dimension 3. (ii) A test of the packets of Lemma 3.2 with the true metric of S^3. (iii) The covering conjecture for n = 2.
- *Additional checks only here.* Hypotheses of the cited theorems at the source; the Caccioppoli bound for *full* profiles in dimension 3 (Section 8, item 1); a complete numerical exactification on a torus; proof for products without regularity of Z.
- *Differences of substance:* none.

Both conditions of the project rule for a solution in the literature (two independent complete readings, no gap) are met for the statement "false for every n >= 3".
