Curated by Paata Ivanisvili

# N213, claim W2 (Gauss space, rate exactly 2d/p for p >= 2): hostile audit

Audited file: `n213_W2_audit_version.md`, md5 0bbf7e29fba954ec60c5a0e8c3235b11 (checked). Audit started 30 December 2026, 08:02 PT; first skeleton: 30 December 2026, 08:05 PT.
Independence: I am the auditor of the earlier version W (`n213_W_audit_hostile.md`). No blind report and no other report on N213 was opened.

## 0. Verdict table (final, 30 December 2026, 08:31 PT)

| Claim | Verdict | Remarks |
|---|---|---|
| Theorem W2.1 (Gauss space, rate 2d/p, p >= 2, all n) | **VALID** | every step recomputed, constants also by computer algebra; (2.3) and the key lemma confirmed by a second derivation; numerics within 2 % of the sharp constant without violation |
| Theorem W2.2 (convexity of log N*_tau) | **VALID** | Lemma 3.3 and Section 4 complete |
| Optimality of 2/p (n = 1, d -> infinity) | **VALID WITH FIXES** | one estimate in Lemma 6.1 is only quoted from an internal note and the duality step needs a density statement; both are written out in 3.3. Second proof in 3.5 |
| Section 5 (flat case, "the same text") | **VALID WITH FIXES** | (4.1) needs Fejer means instead of dilations on the torus (issue 4) |

Fatal issues: none. The theorem does not settle N213 on the cube; the file says this. It supersedes the constant 1/(p-1) of the earlier claim in Gauss space.

Not checked: the internal notes and the programs of the constructor; the list of papers citing the main references (indexes not reachable).

## 1. Step table (08:07 PT: Sections 1 and 2 of the file)

| Step | What I checked | Result |
|---|---|---|
| (1.1), (1.2), c, v_j, kappa | computer algebra, E = e^(2 tau) as variable, d/dtau = 2E d/dE: all identities hold exactly, also the flat analogue in Section 5 | OK |
| (1.3) | sub-mean value property; K w and its derivatives times polynomials decay like a Gaussian because 1/r < 1; the integral of fK d gamma converges because rA > 1 (A > 1, r > 1) | OK |
| (2.1) | A = 1+B, so x+W has density w_tau; \|K\|^r subharmonic, law of W rotation invariant in R^(2n); Hoelder | OK |
| (2.2), integration by parts | conj(zeta_j) w = -(A d_y - iB d_eta)w; (A d_y - iB d_eta) acts as (A+B)d on K and as (A-B)conj(d) on conj(G); A-B = 1 cancels the derivative term of the Hermite recursion | OK; identity E_w[zeta^m conj H_k(zeta)] = E^k E_gamma[x^m H_k] confirmed exactly for m, k <= 6 |
| (2.2), growth | e^(-2 k tau) times (E_w\|H_alpha\|^p)^(1/p) <= C e^(k tau), k = \|alpha\| >= d | OK: rate d in tau |
| (2.3), choice of D_j | D_j = A d_y + iB d_eta: D_j w = -zeta_j w, D_jF = (A-B)dF = dF, D_j conj(F) = (A+B)conj(dF) = E conj(dF) | OK |
| (2.3), sign | bracket recomputed: -((p-r)/4)(E-1)\|K\|^2 - (p/2-1)E eps, exactly as stated; at E = 1 the coefficient of \|K\|^2 for general a is (p-2a)/(2(p-1)), so a = p/2 is the smallest possible value | OK, and critical |
| (2.3), second proof | special case of Janson's theorem on complex hypercontractivity (3.1 below) | OK |
| W2.2 => W2.1 | F(tau)+d tau convex and bounded above on (0,infinity), hence non-increasing; its limit at 0+ is <= 0 by (2.1); t = p tau/2 | OK |

Sections 3 to 6 of the file (08:18 PT):

| Step | What I checked | Result |
|---|---|---|
| (3.1) | ball of radius 1 around real x with \|x\| <= R/2 lies in Omega_R because R >= 2; 1/w_tau there is <= C e^((\|x\|+1)^2/2A), C uniform for tau in I (B is bounded below); 1/(rA) < 1 gives a majorant independent of R | OK |
| Definition of N*_(tau,R) | truncated functional l_R; it is not zero for f != 0 (test with the conjugate polynomial), so F_R is finite and Lipschitz on I | OK (one line should be added, issue 3) |
| Lemma 3.2 | second order in rho recomputed: (r^2/4)\|q\|^2 - (r/2)phi' Re q + (phi'^2 - phi'')/4 = \|(r/2)q - phi'/2\|^2 - phi''/4; domination by C rho^2(1+\|q\|^2) since 1 < r < 2 | OK |
| 3.3 (a) | u is in the closure of the range of dbar^* on ker dbar, no closed range needed; the functional is continuous in the graph norm; density lemma and the identity of Morrey-Kohn-Hoermander on a ball (Chen-Shaw, Prop. 4.3.1, Lemma 4.3.2); boundary term >= 0; terms k != j dropped | OK |
| 3.3 (b) | completion of squares; T_j alpha_j = kappa K_0; pairing with one compactly supported h; Cauchy-Schwarz with the weights (1, c): bracket >= kappa^2<K_0,h>^2/(c(c\|h\|^2+\|T_j^*h\|^2)) | OK |
| 3.3 (c) | commutator, sign +; delta_j(eps) is dominated by \|d_jK_0\|^2\|K_0\|^(r-2) w; the stated inequality for d_j dbar_j(\|K_0\|^2+eps)^(r/2) is equivalent to eps >= (r/2)eps | OK for all n and all zero sets |
| 3.3 (d) | a^2/(2ca+9m) >= a/(2c) - 9m/(4c^2); with a >= 1-m the loss is C m; (1.1) then gives exactly phi''/4 | OK, no room is lost and none is needed |
| 3.3 (e) | eps -> 0, then R' -> R, weak limit, lower semicontinuity; H is holomorphic with finite weighted norm because phi' is bounded on Omega_R | OK |
| (4.1) | normal family; Fatou; dominated convergence of l_R by (3.1); dilation: w_tau(xi/s) <= w_tau(xi) for s < 1, so N_tau(K_s) <= s^(-2n/r), and K_s has a Gaussian margin that allows tau_j -> tau; masses near the boundary | OK; the extremal functions may depend on tau in any way, no continuity in tau is used |
| (4.2) | mean of log Phi <= log of the mean; harmonic first term; B_R/2 > (C/r)m_R; maximum argument for the convexity criterion | OK |
| Lemma 6.1, Section 6 | potential U: zero real part of the root on the slit, U = D log\|zeta\|+O(1), maximum principle; tail integral; duality; constants | OK with the two additions in 3.3 (issue 1) |

## 2. Issues (08:31 PT)

No fatal issue was found.

1. **To be fixed (completeness, Lemma 6.1).** The estimate M^q <= C_q D^(1/2) int|P|^q d gamma is only quoted from an internal note. A complete proof is in 3.3 (a). Also add the density statement 3.3 (b) to the duality step.
2. **To be fixed (wording of "best possible").** 2/p is the best constant for all d together (infimum over d, already for n = 1). For a fixed d it is not claimed to be sharp, and for d = 1 it is not: [HMO] gives 2(p-1)/(p^2-2p+2) > 2/p for p > 2. Say this in the theorem.
3. **Cosmetic (Section 3).** Say that l_R is not zero (take K(zeta) = conj(f(conj zeta)): then l_R(K) = int over |x| <= R/2 of |f|^2), so that F_R is finite, and Lipschitz on I because w_tau/w_tau~ = 1+O_R(|tau-tau~|) on Omega_R.
4. **To be fixed (Section 5, "the same text").** Two more changes are needed in the flat case, not only (2.2): on the torus there are no dilations, so (4.1) must use Fejer means in y as in W, 6.2; and l_R is the full integral over the torus. With these changes the remark is correct; (1.1) for the flat weights was checked by computer algebra.
5. **Cosmetic (2.2).** C_alpha: |H_alpha(zeta)|^p has w_tau-mean <= C(1+E^(p|alpha|/2)) and E >= 1.
6. **Cosmetic (3.3 (d)).** |dbar_j chi|^2 <= |grad chi|^2/4 <= 9/4; the stated 9m is a correct but larger bound.
7. **Credit.** (2.3) is a special case of Janson's Theorem 2 (3.1); it should be quoted, the short proof can stay. Upper bound: Cortooms, Theorem 5. Convexity theorems: Berndtsson, Berndtsson-Paun. Transfer flat space - Gauss space: Heilman-Ivanisvili.
8. **Optional.** Values in a Hilbert space (3.4) and the implication W2.1 => W1 (3.5) can be added.

## 3. Own derivations (08:30 PT)

### 3.1 (2.3) from a published theorem
Janson (J. Funct. Anal. 151 (1997), 270-280, Theorem 2): for a linear map 𝒜 between complexified Gaussian Hilbert spaces, Gamma(𝒜) is a contraction L^r -> L^r if and only if (r-1)|Re 𝒜xi|^2+|Im 𝒜xi|^2 <= (r-1)|Re xi|^2+|Im xi|^2 for all xi. Here G(x) -> (e^(-a tau N)G)(zeta) is Gamma(𝒜) with 𝒜x_j = e^(-a tau) zeta_j, because E zeta_j^2 = A-B = 1, so the Wick powers of zeta_j are the H_k(zeta_j). For xi = (alpha+i beta)x_j: |Re 𝒜xi|^2 = E^(-a)(A alpha^2+B beta^2), |Im 𝒜xi|^2 = E^(-a)(A beta^2+B alpha^2). The condition is A+(p-1)B <= E^a and A+(r-1)B <= E^a, that is 1+(p/2)(E-1) <= E^a (the second one is weaker). By Bernoulli's inequality it holds for a = p/2; for a < p/2 it fails for E close to 1. This confirms (2.3), the constant a = p/2 and its necessity, independently of the computation in the file.

### 3.2 The key lemma again (whole space, exact form)
psi = phi+(1-r/2)log|K_0|^2, T_j = dbar_j, T_j^* = -d_j+(d_j psi). T_j^*K_0 = -(r/2)d_jK_0+(d_j phi)K_0 has no singularity at the zeros, so T_jT_j^*K_0 = (d_j dbar_j phi)K_0 = cK_0. With T_j alpha_j = kappa K_0:
 |u|^2 <= sum_j <alpha_j,(T_j^*T_j+c)^(-1)alpha_j> = c^(-1) sum_j|alpha_j|^2 - c^(-1) sum_j <kappa K_0,(T_jT_j^*+c)^(-1) kappa K_0> = c^(-1) sum_j|alpha_j|^2 - n kappa^2/(2c^2) = (1/4) int |K_0|^r phi'' w, by (1.1).
So the lemma needs exactly the constant in (1.1); with the test function h = K_0 Cauchy-Schwarz in 3.3 (b) is an equality. For r = 2 one has N*_tau(f) = |e^(-tau N)f|_2, and the inequality is an equality for every K_0 (4.2).

### 3.3 Section 6: the two missing lines
(a) *M^q <= C_q D^(1/2) int |P|^q d gamma* (quoted in the file from an internal note). Let M = |P(x_0)|e^(-x_0^2/2q); |x_0| <= a = (2qD)^(1/2). From log|P| <= log M+U on C, U(x) <= x^2/2q on R and |d_eta U| = |Im (zeta^2-a^2)^(1/2) - eta|/q <= C D^(1/2) for |zeta-x_0| <= D^(-1/2), the function g(zeta) = P(zeta)exp(-(2x_0 zeta-x_0^2)/2q) satisfies |g| <= CM for |zeta-x_0| <= D^(-1/2) and |g(x_0)| = M. By Cauchy |g'| <= C D^(1/2)M on half of this disc, so |g| >= M/2 for real |x-x_0| <= c D^(-1/2), and |P(x)|e^(-x^2/2q) = |g(x)|e^(-(x-x_0)^2/2q) >= M/3 there. QED
(b) *Duality.* The annihilator of the polynomials of degree < d in L^p(gamma) is the closure of the finite sums of H_k, k >= d: approximate by polynomials and subtract the Hermite projection to degrees < d, which is bounded on L^p. So the assumed inequality passes to the closure and dist(e^(-tN)g, P_(d-1)) <= e^(-lambda d t)|g|_q is correct.
The rest of Section 6 was recomputed: |e_a|_q = e^((q-1)a^2/2); |e_b|^q d gamma is |e_b|_q^q N(qb,1); (qb)^2 = (1+delta)^4 2qd; distance of qb from (1+delta)(2qd)^(1/2) tends to infinity; lambda <= 2(q-1)/q = 2/p. OK.

### 3.4 Free extension: values in a Hilbert space
Let f take values in a real or complex Hilbert space (real scalar product), G a standard Gaussian vector in the span of the values, independent of x. Theorem W2.1 for the real functions <G,f>, and E|<G,v>|^(p-2)<G,v><G,w> = m_p|v|^(p-2)<v,w>, E|<G,v>|^p = m_p|v|^p, give E|f|^(p-2)<f,Nf> >= (2d/p)E|f|^p and the bound for e^(-tN)f. (The same averaging is used by Cortooms.) The file does not claim this; it can be added at no cost.

### 3.5 Consistency of 2/p (Gauss) with 1/(p-1) (flat space): W2.1 implies W1 (08:31 PT)
Since 1/(p-1) < 2/p is sharp in flat space, one has to exclude a contradiction. Let F be a trigonometric polynomial on T^m with |k|^2 >= D, 0 < b < s < p'/2 (< 1), R large, H(x) = F(Rx), w = d gamma_s/d gamma_1 (gamma_s: variance s). In L^2(gamma_s) the wave e^(iRk.x) is distributed over the Hermite levels by the Poisson law of mean sR^2|k|^2; so the projection L of H to levels < D' = bR^2D has norm O(e^(-cR^2)). Q = w(H-L) is orthogonal in L^2(gamma_1) to all polynomials of degree < D'. For p > 2: |L(x)|e^(-|x|^2/4s) <= poly(R)|L|_(L^2(gamma_s)), and w^p e^(p|x|^2/4s) d gamma_1 is a finite measure exactly for s < p'/2; so wL and N(wL) tend to 0 in L^p(gamma_1), and NQ = R^2 w(-Lap F)(R.)+O(R). As R -> infinity W2.1 gives Re int|F|^(p-2)conj(F)(-Lap F) >= (2b/p)D int|F|^p. Let b -> p'/2: the constant is (2/p)(p'/2) = 1/(p-1).
So W2.1 implies Theorem W1 with its sharp constant, the two results fit exactly, and any constant larger than 2/p in Gauss space would contradict the sharpness in flat space (Section 3.3 of my audit of W). This is the construction of Heilman-Ivanisvili, used for p > 2. It is a second proof of the optimality of 2/p (for large n).

## 4. Numerical tests (own programs; 08:31 PT)

4.1 *Theorem W2.1, close to the sharp constant (08:27 PT).* Put g = f gamma^(1/p). Then f is a d-tail if and only if g is orthogonal in L^2(dx) to psi_0, ..., psi_(d-1), the Hermite functions of the weight e^(-x^2/2p'), and the quotient is Q = (p-1) int |g|^(p-2)(g'+xg/p)^2 dx/(d int |g|^p dx). In the orthonormal basis psi_j, j >= d, the minimisation is well conditioned for large d. Smallest values found:

| p | 2/p | d = 4 | 16 | 64 | 256 | 1024 |
|---|---|---|---|---|---|---|
| 3 | 0.6667 | 0.863 | 0.784 | 0.723 | 0.691 | 0.677 |
| 4 | 0.5000 | 0.704 | 0.605 | 0.547 | 0.520 | 0.508 |
| 6 | 0.3333 | 0.498 | 0.410 | 0.366 | 0.347 | 0.339 |
| 12 | 0.1667 | 0.261 | 0.208 | 0.184 | 0.174 | 0.169 |

Never below 2/p; Q - 2/p looks like C d^(-2/3) with C > 0 (p = 4: d^(2/3)(Q-2/p) = 0.51, 0.67, 0.75, 0.80, 0.82), which is the natural edge scale of the Hermite functions. The search comes within 2 % of 2/p and finds nothing below it (a minimisation can of course not prove the lower bound). Cortooms reports 0.538 for p = 4, d = 256 with explicit functions, consistent with 0.520. Grid refinement by a factor 4 (p = 3, 4) changes the values by less than 2e-4.

*Artefact, for the record:* for p = 2.2, d = 1 the first run gave 0.971, below the proved bound 0.984 of [HMO]. The reason is the grid: |g|^(p-2) has a sharp cusp at the zeros. With a 16 times finer grid the value is 0.992. For p >= 3 there is no such effect.

4.2 *Lemma 3.3 on the whole plane* (K_0 = random polynomial of degree 1 to 5, 16 for each pair, p = 2.5, 3, 4, 8, 30, tau = 0.05, 0.3, 1): quotient of the two sides between 0.970 and 1. In twelve cases the first run gave values up to 1.018. I refined all of them (degree of H from 14 to 28, grid from 260^2 to 700^2): all are < 1 or = 1.000000; the excess was the quadrature at the integrable singularities |K_0|^(r-2). *Control:* p = 2 gives 1.000000 in all cases; p = 1.3, 1.7 gives values up to 1.038 and 1.017, stable under the same refinement (1.0376, 1.0167), so the inequality really fails for p < 2, as it must.

4.3 *Theorem W2.2 and the bounds of Section 2.* log N*_tau(f) by iteratively reweighted least squares, 20 random f (p = 2.5, 3, 4, 6, 12; lowest degree d = 0, 1, 2, 3), tau = 0.05, 0.15, 0.4, 0.8: all second differences positive (smallest 0.041); in all cases |e^(-(p/2) tau N) f|_p <= N*_tau(f) <= e^(-d tau)|f|_p.

4.4 *Inequality behind (2.3)*: J(tau)/J(0) for 24 functions G (random polynomials and truncated exponentials), p = 2.2, 3, 4, 10, tau = 0.01 to 0.5: at most 1 and decreasing for a = p/2. *Control:* with a = 0.85 p/2 it exceeds 1 in 16 of the 24 cases (up to 1.33). So a = p/2 is needed.

4.5 *More variables (08:29 PT).* The same well conditioned minimisation for radial d-tails on R^n (Laguerre functions of the weight e^(-r^2/p')), p = 4, 2/p = 0.5: d = 16: 0.606, 0.620, 0.638 for n = 2, 20, 200; d = 64: 0.547, 0.550, 0.558; d = 256: 0.520, 0.520, 0.522. p = 3, 2/p = 0.667: d = 256: 0.691, 0.691, 0.694. No violation; the limit 2/p does not depend on n/d. This was the most dangerous case, because in flat space the high-dimensional radial functions bring the constant down to 1/(p-1) = 0.333.

4.6 *d = 1, n = 1*: minimum 0.898 (p = 3), 0.771 (p = 4), 0.586 (p = 6), 0.338 (p = 12); above 4(p-1)/p^2 = 0.889, 0.750, 0.556, 0.306, above the bound of [HMO], and far above 2/p.

## 5. Consistency with known results; is the theorem known? (08:31 PT)

**5.1 Consistency: no contradiction found.**
- *p = 2:* 2/p = 1, the exact rate. The key lemma is then an equality for every K_0 (proved in 3.2, numerically 1.000000). *p -> infinity:* 2/p -> 0, as it must be (no decay on L^infinity for small t).
- *p < 2:* 2/p > 1 would be false already for one Hermite polynomial H_d. The proof fails at two places, as it should: (1-r/2) log|K_0|^2 is not plurisubharmonic for r > 2, and a = p/2 < 1 changes the sign of the eps-term in (2.3). [HI26] (arXiv:2612.36345) excludes every positive rate constant for 1 < p < 2. The numerical control in 4.2 shows the failure.
- *d = 1:* lower bound 2(p-1)/(p^2-2p+2) of Heilman-Mossel-Oleszkiewicz [HMO] (Trans. AMS 369 (2017), 4843-4863, Theorem 1.2), upper bound 4(p-1)/p^2 (Remark 3.4 there). Both are >= 2/p for p >= 2, with equality only for p = 2. My minima for n = 1 (4.6) are slightly above 4(p-1)/p^2.
- *Functions with values in {-1,0,1}* ([HMO], Theorem 1.3, on the cube): rate 2d/p, the same number as here.
- *Meyer; Mendel-Naor* (IHES 119 (2014), Lemma 5.4): c_p d min(t,t^2), weaker. *Eskenazis-Ivanisvili* (Israel J. Math. 253 (2023), 469-485): n = 1 with an unspecified c_p, and constant 1 for analytic polynomials on C^m; compatible.
- *Hypercontractivity:* e^(-d(t-t_0)), t_0 = (1/2)log(p-1), is better for large t and trivial for t < t_0; compatible.
- *Cortooms* (2612.03357v2, Theorem 5): the optimal constant for d-tails on the cube is at most 2/p+O((log(d+1)/d)^(1/2)); the example is built on the Gaussian line. It agrees with Section 6 and with my minima (0.520 against his 0.538 for p = 4, d = 256).
- *Flat space:* best constant 1/(p-1) < 2/p. No contradiction: see 3.5, W2.1 gives exactly this constant after the transfer.
- *Interpolation:* 2/p is the number that Riesz-Thorin would give between L^2 and L^infinity on the tail space. Interpolation is not allowed there (in flat space the resulting statement is false), so this is a coincidence of numbers, not a proof.

**5.2 Is the theorem known?** I found no earlier proof (searches of 30 December 2026 for the sharp Gaussian rate 2d/p, follow-ups of Cortooms, tail spaces, heat smoothing in Gauss space). The Gaussian problem for all n is Problem 2.3/2.4 of the AIM list "Analysis on the hypercube with applications to quantum computing"; for p > 2 the best rate from outside this project that I know is that of Cortooms, d/(log d)^2 up to constants. Citation indexes were not reachable today, so papers citing the main references were not checked.

## 6. The two closing questions of the brief

**(1) Does the theorem answer the question of the sheet?** Not on the cube, which is what N213 asks; there the case p > 2 stays open (from above the constant cannot exceed 2/p + o(1)). In Gauss space the question is now answered completely: for p >= 2 the rate is linear in d, with the best constant 2/p; for 1 < p < 2 it is false by [HI26]. Item (x) of the sheet (rate c_p d/log(ed) in Gauss space) and the constant 1/(p-1) of W2 in the earlier file are superseded.

**(2) Novelty and credit.** New as far as I can tell; credits in issue 7.
