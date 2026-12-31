Curated by Paata Ivanisvili

# N213, negative results (general reversible chains, arbitrary speeds): hostile audit no. 1

Audited files (folder `n213_negative_audit_version/`): `COUNTEREXAMPLE_GENERAL.md`, md5 ce627a41008e7d033601f6919e24841c; `NO_FIELD_AND_SPEEDS.md`, md5 bcede345826e46e463d9980fb46d922f; `NOTES_T6.md`, md5 cbc8e59918b5ffaf3fe90fdfc98225a3 (only Sections 1-4). Checksums compared: identical. Audit started Thursday 31 December 2026, 00:02 PT.
Independence: I audited W, W2, SC/STAR and P4/P4b of N213 before. No blind report and no other report on these three texts was opened.

## 0. Verdict table (final, 00:32 PT)

| Text | Statement | Verdict |
|---|---|---|
| COUNTEREXAMPLE_GENERAL | Theorem 1 (density in L^p, finite chains), (i), (ii) | **VALID** |
| COUNTEREXAMPLE_GENERAL | Theorem 2 (curvature >= 1) | **VALID WITH FIXES**: statement true, proof only a sketch; Fix 1 |
| COUNTEREXAMPLE_GENERAL | Consequences 1-3; "What a proof must use" | **VALID WITH FIXES**: Fix 2 (integer levels), Fix 4 (last sentence) |
| NO_FIELD_AND_SPEEDS | Theorem 1: c_p(L log eL)^(-(1-2/p)) <= c(L) <= C_p(log eL)^(-2) (Jensen's formula; Turan, harmonic measure) | **VALID** |
| NO_FIELD_AND_SPEEDS | Theorem 2 (curvature >= 1 is not enough) | **VALID** |
| NO_FIELD_AND_SPEEDS | Theorems 3, 4 (arbitrary speeds; forms (ii), (iii) on the cube) | **VALID** |
| NO_FIELD_AND_SPEEDS | Theorem 5 (transfer; (H_alpha), alpha < 1; one logarithm for alpha = 1) | **VALID** |
| NO_FIELD_AND_SPEEDS | Theorem 6 (Gauss space); quotation of the convexity theorem | **VALID**; quotation exact; numerics after it: Fix 5; sharper form in Section 3.6 |
| NO_FIELD_AND_SPEEDS | (S_C) implies the linear rate; 8.2 (positive functions) | **VALID** ((S_C) itself is open) |
| NO_FIELD_AND_SPEEDS | Theorem 7 (tensor powers), all equivalences | **VALID** |
| NOTES_T6 | Section 1 (chain), Section 2 (triangle rule, narrow band), Section 3 (cigar) | **VALID** (Fix 7 cosmetic) |
| NOTES_T6 | Section 4 (tree) | **VALID WITH FIXES**: density proof missing; Fix 3 |

No GAP that touches a theorem, nothing FALSE except the printed numbers "<= 1.17, <= 1.27" (Fix 5); the numbers in Fix 8 are correct but not minimal. Statements marked [heuristic], [by hand] or [numerical] in the texts were not audited, except where a test in Section 4 says so.

## 1. Step tables (first complete reading, 00:09 PT; every line derived again by hand)
### 1.1 COUNTEREXAMPLE_GENERAL, Theorem 1
| Step | What I checked | Result |
|---|---|---|
| chain | detailed balance; f(-1) = f(0) is the condition at 0; norms on L^p at most 2 | OK |
| Step 1 | A, B from psi(0) = psi(-1) = 1; Jacobi matrix with off-diagonal -s; no eigenvalue outside [l_-, l_+] since A = 0 needs z = q^(-1/2) < 1; Ne_k satisfies the same recursion, so e_k = psi_N(k)e_0 is a polynomial in N applied to e_0; the support of mu_0 is the spectrum | OK |
| Step 2 | A, B bounded on the ellipse \|z\| = q^eta (z = +-1 is not on it); maximum principle for polynomials; Hoelder sum converges iff eta < 1/2-1/p | OK |
| Step 3 (density) | L^(p') in L^2 in L^p because all atoms are >= 1; g annihilates => E_[d,oo)g = 0 in L^2 => G = 0 mu_0-a.e. on [d, l_+]; every interval has positive mass, so zeros accumulate at an interior point of the ellipse; real functions: the space is invariant under conjugation | OK |
| Step 4 | N bounded on L^p, so the quotient is continuous away from f = 0; test function: main term R*lambda_p, two boundary terms O(1) | OK |
| Step 5 (finite chains) | N_M h = Nh if supp h in [0,M-1], hence N_M^j h = N^j h for j <= M/2; \|\|u(N)f'\|\| <= \|\|f'-f\|\|_2; 1_[0,d-2eps) <= u; level d-2eps instead of d is harmless because the inequality is strict; N_M bounded uniformly in L^p | OK |
| (i), (ii) | derivative at t = 0; two-point inequality with p^2/(4(p-1)), for opposite signs through \|a\|, \|b\| | OK |

### 1.2 NO_FIELD_AND_SPEEDS, Theorem 1
| Step | What I checked | Result |
|---|---|---|
| (1.1) | psi_k'-psi_k = -(xi+1/xi) sin(xi r); norms; cross term 0 | OK |
| Lemma 1.1, constant term | c_0 e^r has norm <= 1, so B_1 has norm <= 2 and 2^(p') <= 4 | OK |
| size on R | number of terms < R Xi/pi; beta <= 4 Xi^(1/2) because 1/p'-1/2 < 1/2 | OK |
| half plane, Jensen | t^2/9 <= (t-x)^2+y^2 <= 4t^2 for t >= 3; w >= y/(24 pi) needs R >= 6; (1/w)(y/pi)4 <= 96; (2-p')/p' = kappa | OK |
| circle mean | mean of \|sin\| = 2/pi; (kappa/2pi^2)(60 Xi/kappa - log 3) >= 3 Xi; end -Xi-1 | OK |
| upper bound (1)-(4) | Hahn-Banach; sector \|arg z\| <= pi/p by Stein interpolation; \|a_k\| <= C e^(kappa R) against e^(-4R); number of levels <= R^2; L = R^2 | OK |
| lower bound (2) | 0 <= (phi(x)-phi(y))(x-y) <= 2(psi(x)-psi(y))^2 for all signs: same sign with constant 1, opposite signs with 2 | OK |
| lower bound (3) | Turan's first theorem with b_i = c_i e^(-mu_i R): sum = Q(R), powers = Q(R-l tau), 0 <= R-l tau < L tau; dR = 1+m/L runs through a grid of step 1/L, fine enough for the choice of m | OK |
| lower bound (4), (5) | z^(p/2) maps the sector to the half disc, the arc to \|arg\| <= pi/4; Hopf's lemma gives c_0 x; case t >= R excluded by (2) at R | OK |

### 1.3 NO_FIELD_AND_SPEEDS, Theorem 2 (curvature) (00:14 PT)
| Step | What I checked | Result |
|---|---|---|
| Lemma 4.1 | Hoelder: exponent s < 1/p'-1/2 = kappa/2; formula for 2i xi psi_xi; relation (xi-i/2)b(-xi)+(xi+i/2)b(xi) = 0; the two pieces agree in \|Im xi\| < kappa/2, pole -i/2 outside since kappa < 1; bounded by \|\|B\|\|_1 in both half planes, so constant, so 0 | OK |
| 4.2 scaling | y = x_1(x_1-x); V_eps = (1-eps y)^2/4-eps/2; boundary terms: +F(0)^2/2 at 0, nothing at 1/eps because (log m)' = 0 there; m >= e^(y/2) | OK |
| 4.2 resolvents | bounded in H^1; weak limit identified with test functions in C_c([0,oo)); energies converge, both parts lower semicontinuous (tail >= -eps\|\|u\|\|^2/2), so strong convergence; h(H) = g(resolvent), g(0) = 0 | OK |
| 4.3 | f_eps is a finite sum of eigenfunctions with levels in supp h, so >= D; uniform bound in H^1; majorant e^(-(p-2)y/4); quotient of norms <= 8\|\|N phi_0\|\|/\|\|phi_0\|\|, independent of D | OK |
| meaning | [0,x_1] with e^(-x^2/2): V'' = 1, convex interval, reflecting ends: curvature >= 1, log-Sobolev constant 1 | OK |

### 1.4 NO_FIELD_AND_SPEEDS, Theorems 3-5
| Step | What I checked | Result |
|---|---|---|
| Th. 3 (1) | monomials contain a.alpha different variables, so Hermite degree a.alpha; Newton's identities, moments bounded by hypercontractivity | OK |
| Th. 3 (2), (3) | real a >= 0 approximated from above by positive rationals; the convex set is closed (compact + cone); separating functional is >= 0 | OK |
| torus with speeds | F(k_1 theta_1,...) and Theorem 1.2(a) of the paper, which is stated for real d | OK |
| Th. 4 | x_i = product of m_i signs; degree a(S); empty set in the support gives a trivial inequality; separation | OK |
| Th. 5(a) | rho(t) > 0; conditional expectation = rho(t)x because E x = 0; iteration t/m with log(1/rho(t)) = Et+o(t) | OK |
| Th. 5(b) | \|gamma_k\| = 2/(pi\|k\|); energy (8/pi^2) sum over odd k of k^(alpha-2), finite iff alpha < 1; alpha = 1: C t log(e/t); 1 < alpha <= 2: C t^(1/alpha); constants do not contain n, d | OK |
| real d in (H_alpha) | the transfer needs only integer d: for f in T_d the support of F has sum \|m_j\|^alpha >= \|S\| >= d because \|m_j\| >= 1 | OK |

### 1.5 NO_FIELD_AND_SPEEDS, Section 8 (Theorems 6, 7)
| Step | What I checked | Result |
|---|---|---|
| quotation | (Conv) = Theorem 1.4 of the paper (every polynomial f with complex coefficients, 1 < r < 2, tau > 0); (Low) = Lemma 3.3 there; same A, B, same density | OK, exact |
| (Low) for G of polynomial growth | density of polynomials in L^r(gamma), Mehler kernel in L^p(gamma) locally uniformly in zeta, Fatou | OK |
| 8.1 (1) | e^(sN)K = E K(e^s x+i(e^(2s)-1)^(1/2)g); A-A' = B-B' = (e^tau-1)^2/2; subharmonicity | OK |
| 8.1 (1), entire K | Taylor series for small sigma; growth exponents 1/(Ar) < 1, A'/(Ar) < 1, B'/(Br) < 1 | OK |
| 8.1 (2) | g(0+) = log\|\|f\|\|_p; difference quotients >= -(p/2)I_p-o(1); a convex function lies above its tangent at 0 | OK |
| 8.2 | relative entropy rate rho log rho-rho+1; antisymmetry; Jensen | OK |
| Th. 7, first statement | I_p(f^(x m)) = mI; \|\|Pi_k h\|\|_p <= e^(k x_1)\|\|h\|\|_p; sum of at most nm+1 terms e^(-delta m); \|\|N\|\| <= nm; h is in T_d with integer d >= k_0, h not 0; contradiction with (1+eps)mI | OK |
| (ii) => (i) | Prop. 3.1 of REDUCTION.md at x = 1 (proof read: Stein interpolation, hypercontractivity, triangle) | OK |
| (i) => (iii) => (i) | k = C'I+1 gives 1-e^(-2) of the mass; for d < 2C the known case d = 1 | OK |

### 1.6 NOTES_T6, Sections 1-4
| Step | What I checked | Result |
|---|---|---|
| Section 1 | eigenvalues; P_j with P_(-1) = P_0; kappa_p(q) = (log q)^2/(pp')+...; Fact 2: weak limit satisfies \|\|N^k g\|\| <= D^k, so spectrum in [0,D] | OK |
| Section 2 | tau-D = gamma < gap; tau < 2D iff q+1 < 6 sqrt q (true for q < 33.9); j = 0 only for a = b because the levels are simple; integer levels: all rates positive for N+eps(I-E), so a small change of the levels is allowed | OK |
| Section 2, certificates | the three identities follow from Gamma(f,g) = (fNg+gNf-N(fg))/2 | OK |
| Section 3 | cigar: K = 2 sech^2 s, Hess phi = -2 sech^2 s times the metric in both directions; L = 4 x hyperbolic Laplacian with r = 2s, spectrum [1,oo); energy 4(p-1)/p^2 = 4/(pp') | OK |
| Section 4 | tree: spectrum (3 +- 2 sqrt 2)/2; numbers .0645, .022, .044; density is only stated | OK with the proof in Section 2 below |

## 2. Issues and exact text of the fixes (00:22 PT)
No fatal issue. In the three texts every theorem is true as stated. Fixes 1, 3 and 5 complete arguments, the others correct side remarks.

**Fix 1 (to be fixed; COUNTEREXAMPLE_GENERAL, Theorem 2, proof).** The proof is a sketch: convergence of the resolvents, the bound from L^2 to L^oo that is uniform in R, and density in the norm of the graph are only named. Shortest repair: replace statement and proof by
> **Theorem 2.** Let I_R = [-R,0] with the Gauss measure restricted to I_R and N = -d^2/dx^2+x d/dx with reflecting ends. For every p > 2 there is C_p such that for every D >= 1 the best constant c in E f_pNf >= c d E|f|^p on Spec[d,oo), d = DR^2, satisfies c <= C_p/D for all R >= R(p,D). *Proof:* NO_FIELD_AND_SPEEDS, Theorem 2 and Section 4, after x -> -x.

If the interval [-2R,-R] and the constant 4(p-1)/(p^2D) are kept, add these three facts (I checked them; m = weight in y, m >= 1):
> (a) For |I| = 1, y in I: |u(y)|^2 <= 2 int_I(|u|^2+|u'|^2)dy. As m >= 1, ||u||_oo^2 <= 2(||u||_2^2+<Nu,u>) for N = N_R and N = N_oo. So ||g(N)h||_oo <= (2 sup(1+x)|g(x)|^2)^(1/2)||h||_2; in particular e^(-sN) maps L^2 to L^oo, by duality L^1 to L^2, and by interpolation L^(p') to L^2, with norms that do not depend on R.
> (b) With F = m^(1/2)f, N_R becomes H_R = -d^2/dy^2+(2-y/R^2)^2/4-1/(2R^2), F'(0) = F(0). The functions F in C_c^oo([0,oo)) with F'(0) = F(0) are a core of H_oo (limit point case at oo), lie in the domain of H_R for large R, and H_RF -> H_ooF. So g(H_R) -> g(H_oo) strongly for bounded continuous g.
> (c) If eta in L^(p') annihilates e^(-sN_oo)Spec[D,oo), then e^(-sN_oo)eta in L^2 has the transform e^(-s(1+xi^2))eta^(xi), which is analytic in the strip and 0 for 1+xi^2 >= D; so eta = 0. Since N e^(-sN_oo) is bounded on L^p, the functions e^(-2sN_oo)f_0, f_0 in Spec[D,oo), approximate e^(-sN_oo)phi together with N. Then take f_R = g(N_R)(f_0 1_[0,T]) with g(x) = e^(-2sx)v(x), v = 0 on [0,D-2eps], v = 1 on [D-eps,oo): convergence in L^2 by (b), uniform bound by (a), hence convergence in L^p, also for Nf_R.

**Fix 2 (to be fixed, one sentence; COUNTEREXAMPLE_GENERAL, Consequence 1).** The levels of the cube are integers, those of the chain are not. After "c(L) -> 0" insert:
> This is also true for sets of positive integers as levels: replace N_M by N_M+eps(I-E), change the levels slightly into rational numbers (all rates stay positive) and multiply by the denominator (NOTES_T6, Section 2). The eigenfunctions do not change, and the quotient changes as little as we like.

**Fix 3 (to be fixed; NOTES_T6, Section 4).** "T_D is dense in L^4 for every D < 2.9142" has no proof there. Insert:
> *Proof.* Let p' = p/(p-1) < 2 and let g in l^(p') annihilate T_D. Then g is in l^2 and E_[D,oo)g = 0. Fix a vertex x. With phi_z = spherical function, |phi_z(n)| <= C(n+1)2^(-n/2)e^(|Im z|n) and 3*2^(n-1) vertices at distance n >= 1, Hoelder's inequality shows that G_x(z) = Sum_y g(y)phi_z(d(x,y)) converges and is holomorphic for |Im z| < (1/2-1/p)log 2. For Borel sets B in [D,oo), 0 = (E_Bg)(x) = int_B G_x dmu, mu = spectral measure of delta_x, whose support is the whole spectrum. So G_x = 0 on an interval, G_x = 0 everywhere, and g(x) = int G_x dmu = 0. []

**Fix 4 (to be fixed; COUNTEREXAMPLE_GENERAL, "What a proof for the cube must use", last sentence).** "It must use j <= a+b" suggests that this rule is enough. NOTES_T6, Section 2, shows that it is not. Replace the sentence by
> It must use more than positivity for all j. The rule |a-b| <= j <= a+b for the levels a, b of f alone is not enough: it holds in the top band of the chain (NOTES_T6, Section 2). The rule must also be used for products with a low level, for example (f_af_b)^(j) f_c with small j.

**Fix 5 (to be fixed; NO_FIELD_AND_SPEEDS, end of Section 8, numerics).** The values "<= 1.17 for p = 4, <= 1.27 for p = 6 (degree <= 10)" are too small. For t -> oo the quotient log(||f||_p/||P_tf||_p)/(tI_p(f)) tends to l/I_p(f), l = lowest level of f. One variable, degrees 4 to 10: 1.300 (p = 4), 1.497 (p = 6); degrees 12 to 20: 1.373, 1.550. Replace the last sentence by
> *The constant.* p cannot be replaced by a number smaller than p/2 in Theorem 6: as the rate 2d/p is best possible (Theorem 1.1(c) of the paper), for every eps > 0 there are d and real f with levels >= d and I_p(f) <= (2/p+eps)d; let t -> oo. In the same way C >= p/2 is necessary in (S_C), because on the cube no rate larger than (2/p+o(1))d is possible (Cortooms, Theorem 5). So the values up to 1.204 for n <= 7 say nothing about large n. In Gauss space the best constant is between p/2 and p. (Section 3.6 of this report: p-1 is enough.)

**Fix 6 (cosmetic; citations).** (i) COUNTEREXAMPLE_GENERAL, Literature: the theorem of Heilman, Mossel and Oleszkiewicz for all symmetric Markov semigroups on finite spaces with a spectral gap is their Theorem 1.17 (1.2 is the case of the cube); for values in {-1,0,1} the general case is a remark after Theorem 1.3. (ii) NO_FIELD, Section 3 (3): cite P. Turan, On a New Method of Analysis and Its Applications, Theorem 6.1, exponent L-1. (iii) NO_FIELD, Section 8.1: (Conv) is Theorem 1.4, (Low) is Lemma 3.3 of the paper. (iv) NO_FIELD, Section 8.3: h is in T_d with the integer d = ceil(k_0), and h is not 0 because ||h-g||_p < ||g||_p.

**Fix 7 (cosmetic; NOTES_T6, Section 2).** "levels in the top band (D,tau)": T_D contains also the level D; either write [D,tau) (all inequalities remain strict) or take D slightly larger than 4 sqrt q.

**Fix 8 (cosmetic; NO_FIELD_AND_SPEEDS, end of Section 4, numerics).** ".660, .573, .491, .427, .356 for L = 15, 29, 57, 113, 225 levels, minimum over the drift" is the minimum over the drift only when 30 percent of the modes are removed (this is fixed in the script). If this fraction is varied too, the values are lower. Add:
> If the number of removed modes is varied as well, one gets .618, .521, .447, .386 for L = 7, 15, 29, 57; this is 1/(1.30+.082(log L)^2) up to 2 percent.

## 3. The points that decide the validity: own derivations (00:23 PT)
**3.1 Density, by another way (Theorem 1 of COUNTEREXAMPLE_GENERAL).** Let x be a real point inside the ellipse of Step 2, left of l_-. Then psi_x is in L^p (|psi_x(k)| <= Cq^(-k/2+eta k), eta < 1/2-1/p), so it is a true L^p eigenfunction: N psi_x = x psi_x, and its quotient E f_pNf/E|f|^p is exactly x.
*Claim: psi_x is an L^p limit of functions from Spec[d,oo), for every d < l_+.* Let K be the set of transforms G of all g with ||g||_(p') <= 1. By Step 2 K is bounded on the ellipse, so it is relatively compact in C([d,l_+] union {x}). On the closure of K consider the continuous functions F_h(G) = int_[d,l_+] G h dmu_0, h in L^2(mu_0), and F_x(G) = G(x). If F_x were not a uniform limit of functions F_h, there would be a measure m on this compact set with int F_h dm = 0 for all h and int F_x dm not 0. The barycentre G* = int G dm(G) is a bounded analytic function on the ellipse with G* = 0 mu_0-a.e. on [d,l_+]; so G* = 0 and int F_x dm = G*(x) = 0, a contradiction. So there are h_n with sup_K |int_[d,l_+] G h_n dmu_0-G(x)| -> 0. Put f_n(k) = int_[d,l_+] psi_y(k)h_n(y)dmu_0(y), an element of Spec[d,oo). Then ||f_n-psi_x||_p = sup_K|...| -> 0. []
The left end of the ellipses for eta -> 1/2-1/p is 1-s(q^eta+q^(-eta)) -> 1-(q^(1/p)+q^(1/p'))/(q+1) = lambda_p(q). **This is the same number as in Step 4**, found without test functions. So the theorem says: for p > 2 the L^p spectrum reaches below the L^2 spectrum, and high frequencies see it.

**3.2 Order of the constants, two-sided bound (NO_FIELD, Theorem 1).** Upper bound: p -> phi_0, t_0 -> Xi -> R = e^(60 Xi/kappa) -> L = R^2. The error e^(-Xi) in L^p and the cut at frequency 2(R/t_0)^(1/2) do not depend on f_0 except through ||f_0||_p <= C. Lower bound: dR = 20 L log(eL) is enough in (3) for |alpha| <= pi/4: (L-1)log(2e dR)+1 <= (0.707-0.25)dR since log(40e)+3 <= 0.457*20. If k = 0, then h(t) = 1 for all t by (1) and (2), against (3); so no division by 0.

**3.3 Theorem 6.** With g(tau) = log N*_tau(f): log||f||_p-(p/2)tau I_p(f) <= g(tau) <= log||P_(tau/2)f||_p. The left inequality needs convexity on the whole half line, the right one only subharmonicity. The factor p comes from the two different times p tau/2 and tau/2. Consistency: for p = 2 the times are tau and tau/2, and one gets 2 in place of the true constant 1.

**3.4 Theorem 7.** Order: f, t, delta -> eps -> m. Errors: ||h-g||_p <= (nm+1)e^(-delta m)||g||_p, and |I_p(h)-mI| <= C_p(nm+1)^2e^(-delta m) -> 0, while the gain is eps m I. The constant of the linear rate is used only for the one function h, with the integer level ceil(k_0) >= (1+eps)mI/c. No circularity.

**3.5 Reduction (H_alpha).** sgn cos has mean 0, |sgn cos| = 1, frequencies +-1, +-3, ...; sum of gamma_k^2 = 1. The number 1/E = pi^2/(8 sum over odd k of k^(alpha-2)) is positive for alpha < 1 and tends to 0 for alpha -> 1 like 1-alpha. For alpha = 1 one has 1-rho(t) <= C t log(e/t) (numerically C = 0.5 for t <= 0.1, asymptotically 4/pi^2). So exactly one logarithm is lost, and it comes from the one function sgn cos, not from n or d.

**3.6 Addition: a sharper form of Theorem 6 (00:26 PT; my proof, not checked by anybody else; not needed for the verdicts).**
> **Theorem 6'.** Let p >= 2 and let f be a polynomial on R^n, f not 0 (complex coefficients). For all t >= 0
> ||P_tf||_p >= (1+(2(p-1)/p)(e^(2t)-1))^(-p I_p(f)/4) ||f||_p >= e^(-(p-1)t I_p(f)) ||f||_p.

For p = 2 this is Jensen's inequality with the exact constant 1. For t -> oo the exponent is (p/2)t+O(1), so the factor p/2 is best possible (Fix 5). For f with levels >= d it gives I_p(f) >= 2d/p, the sharp Theorem 1.1(b) of the paper; Theorem 6 gives only d/p. The best C in ||P_tf||_p >= e^(-CtI_p(f))||f||_p is therefore between p/2 and p-1.

*Proof.* Let p > 2, r = p', X = e^(2 tau), u(tau) = (1/2)log(1+(r/2)(X-1)), so u' = rX/(2-r+rX) is in (0,1].
*Step 1: ||e^(uN)K||_(L^r(gamma)) <= N_tau(K) for polynomials K.* Let G be a polynomial, K = e^(-u(tau)N)G, Q = |K|^2+eps, J(tau) = int Q^(r/2)w_tau. Repeat the computation in the proof of Lemma 3.3 of the paper with u' in place of p/2, but estimate from above: Re d_jK D_j(Q^(r/2-1)conj K) <= Q^(r/2-2)|d_jK|^2 {X((r/2)|K|^2+eps)+(1-r/2)|K|^2}. This gives
  J' >= r int Q^(r/2-2)|dK|^2 {[(1-u')Xr/2-u'(1-r/2)]|K|^2+(1-u')X eps} w_tau >= 0,
because the bracket [ ] is 0 by the choice of u'. So int(|G|^2+eps)^(r/2)dgamma = J(0+) <= J(tau); let eps -> 0.
*Step 2: N*_tau(f) <= ||P_(u(tau))f||_p.* For polynomials K, |E fK| = |E(P_uf)(e^(uN)K)| <= ||P_uf||_p N_tau(K). Let K be entire, N_tau(K) < oo, 0 < sigma < 1, K_sigma = K(sigma .). Substitution gives N_tau(K_sigma) <= sigma^(-2n/r)N_tau(K). With phi = |y|^2/2A+|eta|^2/2B the growth bound (2.2) of the paper gives |K_sigma|^2 <= C exp((2/r)(1+delta)sigma^2 phi). So K_sigma is in L^2(e^(-lambda phi)) for some lambda < 2/r. Polynomials are dense in the space of entire functions in L^2(e^(-lambda phi)) (scale to lambda = 1; an entire K orthogonal to all H_alpha(zeta) in L^2(w_tau) satisfies E K H_alpha = 0 on R^n for all alpha by (3.1) of the paper, so K = 0). By Hoelder's inequality convergence in L^2(e^(-lambda phi)) implies convergence in N_tau. So |E fK_sigma| <= sigma^(-2n/r)||P_uf||_p N_tau(K); let sigma -> 1.
*Step 3.* By Section 8.1 (2), log||f||_p-(p/2)tau I_p(f) <= log N*_tau(f). Take tau with u(tau) = t, that is e^(2 tau) = 1+(2/r)(e^(2t)-1), 2/r = 2(p-1)/p. The second inequality is Bernoulli's: 1+b(x-1) <= x^b for b >= 1, x >= 1. []
(K = e^(a zeta) shows that u(tau) in Step 1 is the largest possible.) *Numerics* (`theorem6_sharper.py`): Step 1 holds for p = 2.5, 4, 8 and fails with 1.1u in place of u; Theorem 6' holds with left/right side <= .65.
On the cube the inequality of Theorem 6' would give the linear rate with the best possible constant 2/p. The table of the text (values <= 1.204 for p = 4, n <= 7; here p/2 = 2) is consistent with it. My own search (`cube_sharper.py`; all real f for n <= 5, symmetric f for n = 8, 16, 40; local search, so only lower bounds for the maximum) gives left/right side <= .70, .56, .45 for p = 3, 4, 6. Open.

## 4. Numerical tests (own programs, folder n213_negative_audit_hostile_1_code; one core) (00:23 PT)
| Program | Test | Result |
|---|---|---|
| `chain.py` | drift chain, p = 4, low modes with 120 digits; q = 2, D = 4 gamma, C = 3/4, M = 40, 80, 160 | .982, .849, .733: the numbers of NOTES_T6 |
| `chain.py` | q = 9, d = .783, C = 0 and 3/4, M = 24, 48, 96, 160 | .560 .482 .439 .416 and 1.045 .930 .856 .818: the numbers of COUNTEREXAMPLE_GENERAL up to .001 |
| `chain.py` | top band, q = 9, D = 12, lam = 3; 9, 19, 38, 77 levels | 1.430, 1.299, 1.094, .978; text 1.299, 1.088, .977 for 19, 39, 78 levels |
| `cL.py` | constant drift, p = 4, C = 0, exactly L levels kept, minimum over q and M | .618, .521, .447, .386 for L = 7, 15, 29, 57 (see Fix 8). The value for L = 15 was confirmed with a second parametrisation. So c(15) <= .521 for p = 4, in agreement with (log L)^(-2) |
| `cL.py` | two-point inequality of the lower bound, 10^6 random (x, y, p) | (phi-phi)(x-y) <= 1.48 (psi-psi)^2, claimed 2 |
| `theorem6_sharper.py`, `cube_sharper.py` | Section 3.6 | see there |
| `small.py` | triangle rule in the top band, q = 1.3, 4, 20, 32 | no violation; spread of the levels < gap in all cases |
| `small.py` | Gamma_2 of the drift chain at every state | Gamma_2 >= 0, best kappa = 0; down-rates 1+0.02(j-1), 1+0.1(j-1): kappa = .023, .105 |
| `curvature.py` | half-line Gauss measure on [0,x_1], p = 4, level d = x_1^2, x_1 = 5, 7.1, 10, 14.1, 20 | minimal quotient .685, .582, .451, .363, .306 (limit 3/16). It falls below 1/2, the sharp constant of full Gauss space. For d = 2x_1^2: .787 ... .350 (limit 3/32) |
| `small.py`, `gauss_ratio.py` | Theorem 6, one variable, real and complex f, p = 3, 4, 6 | always below p; see Fix 5 for the size |
| `small.py` | (S_C) on the cube, p = 4, n = 1, ..., 5 | 1.000 1.000 1.133 1.133 1.168 (text 1.178 for n = 5, a better maximum) |
| `small.py` | 8.2, 3000 random reversible chains, p in [2,9] | no violation |

Not tested: Lemma 1.1 of NO_FIELD directly (R = e^(60 Xi/kappa) is far too large); there I rely on the derivation by hand.

## 5. Final statements
**(1) Question of the sheet.** Not answered, and the texts say so. The question is the rate c_p d on the cube for p > 2. The negative theorems concern the class of all reversible chains and the class of all diffusions with curvature >= 1; they show that a proof must use more than these properties. They say nothing about the cube itself. Positive: Theorem 3 (all speeds in Gauss space) and Theorem 6 are theorems about Gauss space; Theorems 4, 5, 7 are equivalences or reductions. Still open: the cube for every p > 2, (H_alpha) for alpha < 2 (as far as I know), (S_C).
**(2) Novelty and credit (short search, four queries, 00:28 PT).** I found no earlier statement that heat smoothing fails for general symmetric Markov semigroups when p > 2, and no two-sided bound for c(L). The two preprints of December 2026 (Heilman and Ivanisvili 2612.36345; Cortooms 2612.03357v2) contain nothing on general chains. The mechanism is known: the L^p spectrum of the Laplacian on hyperbolic space depends on p (Davies, Simon and Taylor 1988; Taylor 1989; named from memory, not opened), and for p > 2 its interior consists of eigenvalues with eigenfunctions in L^p (stated in the introduction of arXiv:2511.12561); transforms of functions in L^(p') are holomorphic in a strip. This should be cited. Positive results for all symmetric Markov semigroups: Heilman, Mossel and Oleszkiewicz, Theorem 1.17 and the remark after Theorem 1.3. The papers of Strichartz and of Mohanty, Ray, Sarkar and Sitaram were not opened.
**(3) Not checked.** Sections 5-7 of NOTES_T6, the other files of the folder, REDUCTION_2 to REDUCTION_4, the priority statements. The convexity theorem itself (Theorem 1.4 of the paper) was audited by me earlier (W2).
