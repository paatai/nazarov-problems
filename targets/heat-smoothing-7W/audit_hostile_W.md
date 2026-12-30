Curated by Paata Ivanisvili

# N213, constructor W (heat smoothing with the rate d/(p-1) in flat and Gauss space): hostile audit

Audited file: `n213_W_audit_version.md`, md5 e42d52d71356839223a26f50383e9117 (checked). Audit started 30 December 2026, 06:58 PT; first skeleton: 30 December 2026, 06:59 PT.
Independence: only the audited file, the problem sheet and the rules were read; no other report on N213.

## 0. Verdict table (final, 30 December 2026, 07:38 PT)

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem W1 (torus, p >= 2, rate d/(p-1), all n) | **VALID** | complete proof; every step recomputed (Section 1); no gap, only cosmetic additions (issues 2-7) |
| Corollary W2 (Gauss space, all n) | **VALID** | the constant does not change in the limit; complex coefficients allowed. Statement on R^n: VALID, proof only sketched in the file, written out in issue 6 |
| Theorem W3 (convexity of log N*_sigma) | **VALID** | the heart (Lemma 5) was derived a second time in a different way, with the same constants (3.1), and tested with a positive control (4.4, 4.9) |
| Title: "sharp constant 1/(p-1)" | **VALID in flat space with the proof in 3.3; NOT PROVED in Gauss space** | the file only quotes a computation; the wording must be changed (issue 1) |

Fatal issues: none. To be fixed: issue 1 (wording in the title) and issue 8 (credit). The theorem does not settle N213 on the cube (Section 6); the file says this correctly.

Not checked: the files `notes_P` quoted in Remarks 1 and 3, the constructor's own programs, the list of papers citing the main references.

## 1. Step table (step - what I checked - result; 07:31 PT)

| Step | What I checked | Result |
|---|---|---|
| (a) => (b) | d/dt of \|f_t\|_p^p; e^(t Lap)f keeps the spectral condition | OK |
| (F1) | sub-mean value property of \|K\|^p', normal family, sup attained, 0 < N* < infinity | OK |
| (F2) | recomputed: d_sigma gamma/gamma = G_2/2, d_sigma^2 gamma/gamma = G_2^2/4 - \|eta\|^2/sigma^3 + n/(2 sigma^2) | OK |
| Lemma 1 | M(eta) = int \|K(y+i eta)\|^p' dy is subharmonic, gamma_sigma radial, Hoelder | OK |
| Lemma 2, growth | \|K_sigma\|^(2s) gamma_sigma <= C e^(-(1-s)\|eta\|^2/sigma) (as 2s/(4a) = (2s-1)/2). After differentiation one needs in addition 2/(4a) = 1/p < 1/2 | OK, see issue 2 |
| Lemma 2, sign of J' | both terms and the integration by parts recomputed; the bracket is (1-a) eps <= 0 because a(2s-1) = s | OK |
| Lemma 2, sigma -> 0 | eta = sqrt(sigma) u, kernel of integral 1, dominated convergence; slope a k = (p/2)k | OK; a = p/2 is critical (4.8) |
| Lemma 3 | <f,K> = sum f^(-m) a_m, \|-m\| = \|m\|; int e^(-p' m.eta) gamma_sigma = e^(p'^2 \|m\|^2 sigma/2); exponent p'/2 | OK |
| Lemma 4 | bound \| \|1+w\|^(2s)-1-2s Re w \| <= C\|w\|^2 for 1 < 2s < 2, so <\|g\|^2> < infinity suffices at the zeros of K_0; H(t)/t^2 -> s^2; cross terms; mean of l^2 | OK; numerically confirmed (4.6) |
| 5.1 | Var(F+const) <= <\|F\|^2>; right side / 16 sigma^4 = <\|eta\|^2>/(4 sigma^3) - n/(8 sigma^2) | OK, exactly what Lemma 4 needs |
| 5.2 | dbar_j\|eta\|^2 = i eta_j, d_j dbar_k \|eta\|^2 = delta_jk/2, c = 1/(4 sigma); u orthogonal to ker dbar, closed range from the basic estimate; the sup over closed forms is <= the sup over all forms of the domain; density lemma; n = 1 | OK (Hoermander 1965; Chen-Shaw, Prop. 4.3.1 and Lemma 4.3.2; the statements are local and the metric is flat, so they hold in (C/2 pi Z)^n) |
| 5.3 | Bochner-Kodaira-Morrey with gradient term; Levi form of \|eta\|^2 - R'^2 is (1/2) Id > 0; dbar_k alpha_j = -(1/2) delta_jk K_0; completion of squares | OK, (5.3) recomputed |
| 5.4 | sup formula, A = TT^*, (1-theta) factor, Jensen for the concave function t/(t+c), c > 0; commutator = + phi_jj; tangent at tau = c gives 1/2 + sigma(tau-c) | OK |
| 5.4, zeros of K_0 | d_j dbar_j \|K_0\|^(2s) is a locally finite positive measure; its density off the zero set is s^2 \|d_jK_0\|^2 \|K_0\|^(2s-2), hence locally integrable for every n, also at singular points of the zero set; dominated convergence | OK; second proof in 3.1, numerics 4.5 |
| 5.5 | order: K_0, R, sigma fixed; theta = sqrt(m); for each R' first eps -> 0, then R' -> R (diagonal sequence); weak limit; eps_0 -> 0, Q up to Omega_R; C depends on n and I only | OK |
| 6.1, 6.2 | uniform Lipschitz bound; N*_(sigma_j,R_j) -> N*_sigma by Fatou and density of trigonometric polynomials; no mass near the boundary, uniformly in sigma in I | OK |
| 6.3 | log\|<f,K_z>\| is harmonic for small \|z\|; affine functions have circle mean = value, so the maximum argument works with liminf > 0; B_R/2 > (C/p') sqrt(m_R) | OK |
| Section 7 | phi <= 0, phi(0+) = 0, phi(sigma)/sigma is non-decreasing and >= -(p/2)k; upper slope -(p'/2)d | OK: k >= (p'/p)d = d/(p-1) |
| Section 8 | signs in Newton's identities give the monic Hermite polynomials; frequencies of products of \|alpha\| cosines of different variables: \|m\|^2 = \|alpha\|; uniform integrability; complex coefficients | OK; the constant does not depend on M |

## 2. Issues (07:31 PT)

No fatal issue was found. The following points should be changed before the text is used in a paper.

1. **To be fixed (claim in the title, not in the theorems): "the sharp constant 1/(p-1)".** Sharpness is only quoted in Remark 1 ("not rechecked here"). *Flat space:* it is true; a complete proof is in 3.3 below and can be inserted. *Gauss space:* it is not known. The best constant c_G(p) (all n, d) satisfies 1/(p-1) <= c_G(p) <= 2/p; the upper bound is [Cor26, Theorem 5], whose example is constructed on the Gaussian line; 1/(p-1) < 2/p for p > 2. A formal computation for radial functions in high dimension (equilibrium problem as in 3.3, with the Gaussian weight) gives 2/p, for every ratio d/n; this is only a heuristic, but it suggests that 2/p, not 1/(p-1), is the right constant in Gauss space. Text of the fix: "with the constant 1/(p-1), which is best possible in flat space (all n together); in Gauss space the best constant lies in [1/(p-1), 2/p]".
2. **Cosmetic (Lemma 2 (i)).** The file justifies convergence by 2s/(4a) < 1/2. The integrands of J' also contain psi'|dK|^2 and |psi''|U|dK|^2, which are only bounded by C_eps |dK|^2 <= C_eps (1+|eta|)^2 e^(2|eta|^2/(4 a sigma)) (up to a constant). Add: "and 2/(4a) = 1/p < 1/2".
3. **Cosmetic (Lemma 4).** Say why E(z) is finite: int |K_1|^(2s) gamma <= (int |K_1|^2 |K_0|^(2s-2) gamma)^s (int |K_0|^(2s) gamma)^(1-s); and that the zero set of K_0 (K_0 not identically 0) has measure 0.
4. **Cosmetic (5.2, 5.3).** Give the source of the density lemma and of the identity with gradient term; for n = 1 say that beta vanishes on the boundary, so that there is no boundary term.
5. **Cosmetic (5.5).** Choose eps = eps(R') with error <= R-R' and take one sequence R' -> R.
6. **Cosmetic (statement on R^n after W2).** Short proof: for f Schwartz with compactly supported spectrum in |xi|^2 >= d let f_L(y) = sum_k f(L(y+2 pi k)). Its Fourier coefficients are L^(-n) f^(m/L) up to a constant, so it is a trigonometric polynomial with |m|^2 >= dL^2; W1(a) for f_L, divided by L^2, gives (a) for f as L -> infinity (Riemann sums). General Schwartz f: cut the spectrum smoothly from outside.
7. **Cosmetic (6.2).** The extremal function is unique up to a unimodular factor (strict convexity, p' > 1), so m_R(sigma) is well defined; the proof given works for any choice.
8. **To be added (credit).** See Section 5: Planchon, Danchin and Li for flat space; [CGR10] for the warning that one cannot interpolate on a proper subspace; Janson for the relatives of Lemma 2; Berndtsson and Paun; Janson-Peetre-Rochberg for interpolation of Fock spaces.

## 3. The points that decide the validity, own derivation

### 3.1 The heart (Lemma 5): the same constants by a direct computation (07:18 PT)
Whole space, formally R = infinity. Weight e^(-phi) = |K_0|^(2s-2) gamma_sigma, i.e. phi = (1-s) log|K_0|^2 + |eta|^2/(2 sigma) + const; T_j = dbar_j, T_j^* = -d_j + (d_j phi); c = 1/(4 sigma); alpha_j = i eta_j K_0 (as dbar_j |eta|^2 = i eta_j).
1. T_k alpha_j = i (i/2) delta_jk K_0 = -(1/2) delta_jk K_0.
2. T_j^* K_0 = -d_jK_0 + (1-s) d_jK_0 + (d_j |eta|^2/(2 sigma)) K_0 = -s d_jK_0 - (i eta_j/(2 sigma)) K_0. **The singular terms at the zeros cancel**, because the function K_0 is the one that builds the weight. Hence T_jT_j^* K_0 = -(i/(2 sigma))(i/2) K_0 = c K_0: K_0 is an eigenvector of A_j = T_jT_j^* for the eigenvalue c.
3. As (d_j dbar_k phi) >= c Id, the minimal solution u of dbar u = alpha satisfies
 |u|^2 <= sum_j <alpha_j, (T_j^*T_j + c)^(-1) alpha_j> (terms |dbar_k beta_j|^2 with k != j dropped)
 = sum_j [ |alpha_j|^2/c - (1/c) <T_j alpha_j, (A_j + c)^(-1) T_j alpha_j> ] = 4 sigma <|eta|^2> - n * 4 sigma * (1/4) * 1/(2c) = 4 sigma <|eta|^2> - 2 n sigma^2.
This is exactly the right side of (5.1), so Lambda <= 0 in Lemma 4. In the file the eigenvector relation is replaced by Jensen's inequality (needed after regularisation and cut-off); the result is the same. The factor 1/2 is c/(c+c).

### 3.2 Two consistency checks by hand (07:27 PT)
(a) *Perturbation of the constant function* (n = 1, f = 1+eps e^(iy), q = p'). With K = 1+eps(a e^(-i zeta)+b e^(i zeta)) one finds log N*_sigma(f) = eps^2 h(sigma)+o(eps^2), h = q/(q^2 e^(2 sigma) - (2-q)^2 e^(-2 sigma)). h(0) = q/(4(q-1)) = p/4 (this is log|f|_p/eps^2, as it must be), h'' > 0 (with D = the denominator, D'' = 4D and D' > 2D), and h'(0) = -q(q^2+(2-q)^2)/(8(q-1)^2) >= -p^2/4 = -(p/2)k/eps^2. So Theorem W3, Lemma 1 and Lemma 2 are consistent to second order. (The solver of 4.7 confirms h: 0.6630 against 0.6636 for p = 3, sigma = 0.05, eps = 0.03, and five more cases.)
(b) *s = 1 (p = 2).* Then (5.1) without error term is an equality for every K_0: with 3.1, (sum_k T_k^*T_k+c) alpha_j = 2c alpha_j + (1/2) d_jK_0 and (sum_k T_k^*T_k+c) d_jK_0 = c d_jK_0; hence |u|^2 = |alpha|^2/c - n|K_0|^2/(8c^2). Remark 2 of the file is correct.
(c) *Comparison with theorems of the type of Berndtsson and Paun* (plurisubharmonic variation of extremal problems in L^q, q <= 2). |eta|^2/(2 Re z) is plurisubharmonic in (zeta, z). For the weight e^(-|eta|^2/2 sigma) without the normalising factor such a theorem says: log N*_sigma(f) - (n/(2p')) log sigma is convex, that is phi'' >= -n/(2p' sigma^2). In the language of the file: the usual estimate |u|^2 <= 4 sigma <|eta|^2> gives Lambda <= n/(8 sigma^2), and as the circle mean of phi is phi + r^2 phi''/4 + ..., this is phi'' >= -(4/p') n/(8 sigma^2) = -n/(2p' sigma^2). Both agree exactly. This confirms the constants of Lemma 4 and of (5.1), and it shows what is new in Theorem W3: the gradient term compensates exactly the normalising factor of the Gaussian density.

### 3.3 The constant 1/(p-1) is sharp in flat space (complete proof; the file only quotes a computation)
Let q = p', T_a = {f in L^p(R^n): spectrum in |xi| >= a}, 0 < a < 1, nu = (n-1)/q, rho = n/q, w >= 1, S = {| |x|-rho | < w}, b(x) = e^(-(q-1)(r-rho)) h((r-rho)/w), r = |x|, h >= 0 smooth, supported in (-1,1).
1. (q-1)p = q and (r/rho)^(n-1) = e^(q(r-rho)+O(w^2/n)) on S; so |b|^p r^(n-1) is essentially flat on S and -Lap b = -b''-((n-1)/r)b' = (q-1)b+E with |E|_p <= (C_h/w+o_n(1))|b|_p. Note q-1 = 1/(p-1).
2. *Functions with spectrum in |xi| <= a have almost no L^q mass on S.* Let G be such a function, radial (average over rotations), G = g(|x|), int_0^inf |g|^q r^(n-1) dr = 1. g is even, entire, of exponential type <= a. F = g(z) z^nu satisfies int|F(x+iy)|^q dx <= 2e^(qa|y|) in both half planes (Plancherel-Polya); the sub-mean value property on discs of radius 1 gives |g(x)|^q <= C|x|^(-(n-1)) for |x| >= n/10, C independent of n. Let x_0 = nu/a, E = {x real, |x| >= x_0}, W(z) = Re int_(x_0)^z a (x_0^2-t^2)^(1/2) dt/t. W is harmonic outside E and 0, W = 0 on E, W = nu log|z|+O(1) at 0, W = a|Im z|+O(1) at infinity. So V = W-nu log|z| is harmonic in C\E, V = -nu log|x| on E, and log|g|-V-C is subharmonic in C\E, <= 0 on E and O(log|z|) at infinity; hence it is <= 0 (Phragmen-Lindeloef). For 0 < x < x_0: |g(x)|^q x^(n-1) <= C exp(-(n-1) J(x/x_0)), J(y) = int_y^1 (1-v^2)^(1/2) dv/v > 0. On S, x/x_0 <= a(1+o(1)) < 1, so the mass on S is <= Cw e^(-c(a)n).
3. By duality there is f in T_a with |f-b|_p <= eps_n |b|_p, eps_n -> 0. If |e^(t Lap)f|_p <= e^(-lambda a^2 t)|f|_p on T_a for all n, then 1-t(1/(p-1)+C_h/w+o_n(1)) <= |e^(t Lap)b|_p/|b|_p <= e^(-lambda a^2 t)(1+eps_n)+eps_n. Let n -> infinity, w -> infinity, t -> 0, a -> 1: lambda <= 1/(p-1). By periodisation the same holds for the family of all tori. QED
So 1/(p-1) is the best constant in flat space (all n together): the bound of Theorem W1 cannot be improved, and the independent computation of the threshold (x_0 = nu/a) reproduces exactly the constant of W1. This is a strong check of the theorem.

## 4. Numerical tests (own programs, final, 07:32 PT)

4.1 *Theorem W1(a), n = 1, 2* (gradient minimisation of Q(f) = Re int |f|^(p-2) conj(f)(-Lap f) / (d int |f|^p), complex coefficients): no violation. n = 1, smallest value over d = 1, 4, 16, 64: Q = 0.967 (p = 2.5), 0.909 (3), 0.794 (4), 0.625 (6), 0.263 (20); claimed lower bounds 0.667, 0.5, 0.333, 0.2, 0.053. n = 2, d = 1, 2, 4, 8, 16: nearly the same minima. In small dimension the bound is far from sharp, so these tests are weak.

4.2 *Flat space, radial functions, high dimension* (the dangerous case; spectrum |xi| >= 1; L-BFGS with continuation in n): p = 4: min (p-1)Q = 2.04, 1.75, 1.57, 1.47, 1.43 for n = 6, 10, 16, 24, 32; p = 3: 1.77, 1.61, 1.48, 1.40, 1.35, 1.32, 1.30 for n = 6, 10, 16, 24, 32, 40, 50; p = 8: 2.27, 1.86, 1.65, 1.64 for n = 6, 10, 16, 24. The claim is (p-1)Q >= 1: no violation; the values decrease with n as long as the minimisation is reliable (for larger n it is limited by double precision and gives larger values). The limit n -> infinity is treated by hand in 3.3: it is exactly 1.

4.3 *Gauss space, radial functions* (Laguerre basis, n = 1, ..., 4d, d = 4, 16, 40, 80; p = 3, 4, 6): the values of Q reached by the minimisation are between 0.53 and 0.91, always above 1/(p-1); for large d they are only upper bounds for the minima (not converged). (A first version of this program with Gauss quadrature gave negative values. This was an error of the quadrature weights: for real f the numerator is (p-1) E|f|^(p-2)|grad f|^2 >= 0. It is repaired.)

4.4 *Key inequality (5.1) on the whole space.* n = 1 (K_0 with 5 frequencies, maximised over K_0; p = 3, 4, 10; sigma = 0.05, 0.3, 1): left side minus (4 sigma <eta^2> - 2 sigma^2) <= 0 always; equality for exponentials (1e-9). The maximisation (short Nelder-Mead runs from random starts, not converged for sigma = 1) gave values between -0.39 and -0.00000; nothing positive. n = 2 (p = 3, 8; sigma = 0.1, 0.3; K_0 = product with a normal crossing of the zero set, K_0 with a cusp, random K_0 with 9 frequencies): the difference divided by sigma^2 is between -0.02 and -0.21. So the constants 4 sigma and 2 n sigma^2 are right.

4.5 *The zeros of K_0.* The identity |T_j^*K_0|^2 = c |K_0|^2 of 3.1 holds numerically (quotient 1 up to 3e-3) for simple and double zeros (n = 1), for the normal crossing and for the cusp (n = 2).

4.6 *Lemma 4*: circle means of log E divided by r^2 converge to Lambda (six random cases, n = 1, relative error at most 2e-3 at r = 0.01).

4.7 *Theorem W3, n = 1*: log N*_sigma(f) computed by iteratively reweighted least squares for 24 random f, p = 2.5, 3, 4, 6, 15, at sigma = 0.03 ... 0.8: all second differences are positive (smallest 0.25).

4.8 *Lemma 2, n = 1*: J(sigma) for 16 functions f, p = 2.5, 3, 4, 8, sigma = 0.005 ... 0.2: always <= 1 and decreasing for a = p/2. Control: with a = 0.8 p/2 the inequality J <= 1 fails (for example f = e^(cos y), J = 1.025). So a = p/2 is the critical value, as the proof says.

4.9 *Positive control for the key inequality.* The same program as in 4.4 for p on both sides of 2, 24 random K_0 for each p: the difference in 4.4 is positive for all K_0 if p = 1.2, 1.5, 1.8 (s > 1), zero (to 4 decimals) if p = 2, negative for all K_0 if p = 2.2, 3. So the test does detect a false statement, the sign changes exactly at p = 2, and the mechanism agrees with the counterexamples of [HI26] for p < 2.

4.10 *Theorem W1(b), n = 1, 2* (maximisation of |e^(t Lap)f|_p/|f|_p; d = 4, 25 and d = 2, 5; td = 0.05, 0.5, 2, 6; p = 3, 4, 6, 20): the smallest effective rates -log(ratio)/(td) at td = 0.05 are 0.92, 0.83, 0.68, 0.32; they increase to 1 with td. No violation.

## 5. Literature, novelty, comparison of the constant 1/(p-1) (07:32 PT)

**5.1 Is there a contradiction with known results? No.**
- *p < 2.* Heilman-Ivanisvili, arXiv:2612.36345 [HI26]: no rate c_p d for 1 < p < 2, on the cube, in Gauss space and (inside the proof) on tori. The proof of W1 breaks down there at the right place: s = p'/2 > 1, and (1-s) log|K_0|^2 is no longer plurisubharmonic (4.9).
- *Upper bounds for the constant, p > 2.* Cortooms, preprint 2612.03357v2 (17 December 2026) [Cor26], Theorem 5: at most 2/p + o(1), d -> infinity, already on the Gaussian line. 1/(p-1) <= 2/p for p >= 2.
- *d = 1.* Heilman-Mossel-Oleszkiewicz, Trans. Amer. Math. Soc. 369 (2017), 4843-4863 [HMO], Theorem 1.2: rate 2(p-1)/(p^2-2p+2) >= 1/(p-1) for p >= 2. Theorem 1.3 ({-1,0,1}-valued functions, every d): rate 2d/p >= d/(p-1).
- *Meyer* (Sem. Prob. XVIII, LNM 1059 (1984), 179-193) and *Mendel-Naor* (Publ. Math. IHES 119 (2014), 1-95, Lemma 5.4): c_p d min(t, t^2) and |Nf|_p >= c_p d^(1/2)|f|_p for p >= 2; weaker than W2.
- *Hypercontractivity* gives |e^(-tN)f|_p <= e^(-d(t-t_0))|f|_p, t_0 = (1/2) log(p-1): better than W2 for large t, trivial for t < t_0; no contradiction.
- *Eskenazis-Ivanisvili*, Israel J. Math. 253 (2023), 469-485 (arXiv:2011.01359) [EI23], Corollary 2: n = 1, all 1 < p < infinity; Theorem 3: analytic polynomials in all dimensions. The general case in dimension n >= 2 is not treated there; it is Problem 2.3 (semigroup) and Problem 2.4 (generator) of the AIM problem list "Analysis on the hypercube with applications to quantum computing" (aimpl.org/hypercubequantum/2).
- *Low degrees, p >= 2* (the opposite inequality |Nf|_p <= C d|f|_p for degree <= d): Ivanisvili, note of 18 September 2026; Chen-Chewi-Lu-Zhang, arXiv:2609.32851. Independent of W2.

**5.2 Is the theorem already known? I found no such result** (searches on 30 December 2026: heat smoothing, tail spaces, Gauss space, reverse Bernstein inequality, high frequency functions, dimension-free, d-bar method; citation indexes were not reachable, so the list of citing papers was not checked).
- *Flat space, no dimension-free claim for tails* (I read Li; the others only through quotations in Li and in Danchin, Rev. Mat. Iberoam. 21 (2005), 863-888; whether their constants depend on n should be checked in the originals): Planchon, C. R. Acad. Sci. Paris 330 (2000), 21-23 (p >= 2, spectrum outside a ball); Danchin, Comm. PDE 26 (2001), 1183-1233, Lemma A.5; Chen-Miao-Zhang, Comm. Math. Phys. 271 (2007), 821-838; Li, Math. Res. Lett. 20 (2013), 933-945 (arXiv:1212.0183).
- *Warning.* Li states (1.5), (1.11) for the full Laplacian with "an absolute constant" times (q-1)/q^2, for one dyadic block P_N f, and remarks that P_N can be replaced by P_(>=N) in his (1.4) (fractional powers, constant depending on n). The proof for the full Laplacian (Remark 1.4) interpolates between L^2 and L^1 or L^infinity on the subspace of functions with a spectral gap. Riesz-Thorin is not available on such a subspace without a loss (see the remark after (1.4) in Cattiaux-Guillin-Roberto, Electron. Commun. Probab. 15 (2010), 270-280). For the tails |xi| >= N the interpolated statement is false in a dimension-free form: for 1 < q < 2 by [HI26], and for q > 2 because it would give the rate (2/q)N^2, which is larger than the best possible N^2/(q-1) of 3.3. So this paper does not contain W1, but a referee may ask; it should be discussed.
- *Theorem W3.* Convexity without the normalising factor is of the type of Berndtsson-Paun (exponents 2/m: Duke Math. J. 145 (2008), 341-378; arXiv:1002.4145 for the L^(2/m) extension theorem), see 3.2(c); for p = 2 Berndtsson, Ann. of Math. 169 (2009), 531-560. For rotation invariant Gaussian weights on C^n the analogous log-convexity (in the logarithm of the variance) follows from dilations and the three lines theorem: Janson-Peetre-Rochberg, Rev. Mat. Iberoam. 3 (1987), 61-138, Theorem 9.3; dilations do not help for the weights of W3. The sharp form W3 seems to be new.
- *Lemma 2* is a flat relative of complex hypercontractivity (Weissler 1979, Epperson 1989, Janson, J. Funct. Anal. 151 (1997), 270-280). *Section 8* is the transfer of [HI26], Section 2.
- *A consequence worth stating.* W2 gives |grad f|_p >= (d^(1/2)/(p-1))|f|_p on Hermite tails of level d, p >= 2 (Hoelder). By [EI23, Theorem 1] this is equivalent, up to constants depending on p, to a dimension-free Jackson inequality in L^q(gamma_n), 1 < q <= 2: dist(g, polynomials of degree <= d) <= C_q d^(-1/2)|grad g|_q.

## 6. The two closing questions of the brief (07:33 PT)

**(1) Does the theorem answer the question of the sheet?** No, not on the cube, and the file says so. N213 asks for the rate c_p d on the Hamming cube, p > 2. W2 is the same statement in Gauss space (statement (G) of the sheet, item (viii)); it is weaker than the statement on the cube, and no converse is known. In Gauss space W2 replaces the rate c_p d/log(ed) of item (x) by d/(p-1), for all p >= 2 and all n; with [HI26] the Gaussian problem is then decided for every 1 < p < infinity: true for p >= 2, false for p < 2. Open: the cube for p > 2; the best constant in Gauss space (between 1/(p-1) and 2/p); vector-valued functions (the proof uses holomorphic scalar functions; Hilbert space values were not claimed).

**(2) Novelty and credit.** See 5.2: new as far as I can tell, with the credits listed there and in issue 8.
