Curated by Paata Ivanisvili

# N213, Line P (second version): report of the hostile auditor

Target: n213_P2_audit_version/constructor_P.md (md5 c442b7f11aa2d5d975b7b93aef23d64f, "the text"). No blind reconstruction and no other audit of this target was opened. Notation as in the text.

## 0. Verdicts
| Statement | Verdict |
|---|---|
| Theorem 7 (cube = special case of matrix valued flat space) | VALID. The embedding is known (Section 6) |
| Theorem 8 and its Corollary (p = 4, flat space, two functions a, beta) | VALID as an implication. Whether a, beta exist for all levels >= 1 is open, as the text says |
| Theorem 9 (p = 4, cube, three functions) | VALID as an implication |
| Theorem 1 (entropy inequality for the Schroedinger group) | VALID |
| Theorem 2 with Lemma 2.1 (constant <= 1/(p-1) in flat space) | VALID WITH FIXES (F1: one justification in Lemma 2.1) |
| Theorem 3 | VALID. By Proposition 6 convexity of M_f does not hold for all f, so the announced application is empty (F2, wording) |
| Theorem 4 (a), (b), (c) | VALID WITH FIXES (F3: one normalisation has to be written down) |
| Proposition 6 (Conjecture 5 is false for 0 < alpha < 1) | VALID, also confirmed numerically with explicit functions |
| Proposition 10 with its Lemma | VALID |
| Lemma 11 | VALID (identity checked symbolically) |
| Numerical values in Sections 7 and 8 | TO BE CORRECTED (F4, F5): the flat values are too large, three cube values are not optimal, the explicit beta fails for larger sets, the "upper bounds" of Section 8 hold only for analytic certificates |

No fatal error. The conjecture N213 is not proved in the text, and the text does not claim it.

## 1. Table: step - what I checked - result
| Step | What I checked | Result |
|---|---|---|
| Thm 7 (a) | X(y)^2 = 1, X* = X, eigenvalues 1, -1 once each; shorter: X(y) = D(y)X(0)D(y)* with D(y) = diag(e^{iy},1), so F(y) = D(y)F(0)D(y)* is a unitary conjugate of the multiplication by f | correct |
| Thm 7 (b), (c) | each j in S contributes a frequency +-1, so abs(xi)^2 = abs(S) on the whole Walsh term | correct |
| Thm 8, (0) | the two invariances already contain beta'' = beta and a'' = a (their product is the double shift); all kernels in (1), (2) are symmetric | correct |
| Thm 8, sums | Re of the energy = sum (S/4) tr(...) by cyclicity and conjugation; G+G(shift; v,u) = a+a' = S/2-2c; second sum = same kernel condition for (xi_2,xi_1), fixed xi_2-xi_3 | correct |
| Thm 8, kernel | v = S/2-u/2-2 zeta.zeta~; delta_p = zeta.eta; P_u = {triangle inequality for s_1^{1/2}, s_2^{1/2}, u^{1/2}}; Schur's lemma; eta = 0 needs beta >= 0 on pairs (s,s): follows from (1) for small u | correct |
| Corollary of Thm 8 | scaling (d a(./d), beta(./d)); d/dt int tr abs(F_t)^4 = -4 Re int tr abs(F)^2F*(-Lap F) | correct |
| Thm 9 | union = S/2-k; t and t' ; sum over T of chi chi' ; (A1), (A2), (A3); sets A, B empty exactly if s_1+s_2 = t; last claim with sum k tr(...) = sum_j E tr abs(D_jf)^4 | correct |
| Thm 1, (1.1), (1.2) | Plancherel in y; Gaussian tilt with mean -2 sigma xi; relation of E and H | correct |
| Thm 1, (1.3) | d/dz-bar acts on conj(R) and gamma only; Lap_eta/4 = -sum d^2/d(zeta_j-bar)^2 under the integral because the y-derivatives integrate to 0; (U^2Phi'')'' | correct; Phi must have polynomial growth (F6) |
| Thm 1, limit | abs(Phi_eps(U)-U log U) <= C (eps U)^{1/2}, and int int abs(R) gamma is finite | correct |
| Thm 1, step 2 | E >= -log C_R-n/2 on the half plane; barrier delta log abs(z+1) >= 0; monotone limit in M | correct |
| Thm 1, step 3 | marginal = abs(R)^2 * N(0,sigma); Costa: N(sigma) <= N(0)+sigma N'(0), N'(0) = N(0) I/n; I = 4 norm(grad abs(R))^2 | correct |
| Thm 1, equality | variance v+tau^2/v; Poisson integral of log(1+tau^2/v^2) = 2 log(1+sigma/v) | correct |
| Lemma 2.1 | comparison function U_m: harmonic, boundary values 0, m log abs(z)+O(1) at 0, abs(Im z)+O(1/abs(z)) at infinity; increasing on (0,m) | correct, except for one justification (F1) |
| Thm 2 | quotient of F -> 1/((p-1)(1-2 delta_1)^2); annihilator; exponentially small distance against polynomial factors | correct |
| Thm 3 (a) | E u >= 2^{-n/2}; power series in rho, coefficients of degree <= l; Cauchy estimates uniform in u, v | correct |
| Thm 3 (b) | derivative at 0 (points with R = 0 do not contribute); two-point inequalities for equal and opposite signs | correct |
| Thm 4 (a) | abs(P_zu) <= P_sigma abs(e^{-i tau N}u); sub-mean value property at every point; reducible case | correct |
| Thm 4 (b), (c) | second order expansion recomputed; elimination of zeta, then xi; third order; ground state substitution also with signed weights | correct with F3; confirmed with 60 digits |
| Remark after Thm 4 | Q = (1-alpha)+alpha tanh(sigma(L_s+L_o))+tanh(sigma(L_s-L_o)) recomputed, also without commutation | correct |
| Prop 6 | Hermite expansion of cos(xi x); low part e^{-c xi^2}; branch point of cosh^alpha at i pi/2b, exponent alpha not an integer; central limit theorem (u = cosh is unbounded, but the exponential moments converge) | correct |
| Prop 10, Lemma | Taylor coefficients at a diagonal point as Gram matrix; uniform radius on compact sets; identity of analytic continuations first in p, then in q | correct |
| Prop 10 | P_u contains a neighbourhood of (s,s) for s > u/4; then c <= s_0/3 by scaling Theorem 2 | correct |
| Lemma 11 | (1-x)/(1-theta x) = 1-(1-theta)x/(1-theta x), x = tau tau' | correct (symbolic) |

## 2. Issues and complete fixes

**F1 (to be fixed; Lemma 2.1, second paragraph of the proof).** The text says: "e^{p'(v(z)-Im z)} is subharmonic of polynomial growth, hence <= the Poisson integral of e^{p'v} on R (Phragmen-Lindelof)". This inference is not valid: Im z itself is harmonic, of polynomial growth, with boundary values 0. The statement is true; the argument must be made for the logarithm. *Text:* "Let w = v-Im z in the upper half plane; w is subharmonic, w <= m log^+ abs(z)+C, and v(t) <= m log^+ abs(t)+C on R. For A > 0 let h_A be the Poisson integral of the continuous function max(v,-A) (it converges, since log(2+abs(t))/(1+t^2) is integrable); h_A >= -A. Then w-h_A is subharmonic, its upper limits at real points are <= 0, and w-h_A <= m log^+ abs(z)+C+A = o(abs(z)). By the Phragmen-Lindelof principle w <= h_A. Let A -> oo: w <= P[v], and by Jensen's inequality e^{p'w} <= P[e^{p'v}]." The rest of the proof is unchanged (its second use of Phragmen-Lindelof is for w <= C_2 and is correct for the same reason).

**F2 (to be fixed; wording around Conjecture 5).** (a) The title and the title of Section 3 announce "a convexity statement that implies heat smoothing for all p > 2". By Proposition 6 this statement is false, so the implication is empty. Say so in the title or in the first lines, and move Proposition 6 directly behind Theorem 3. What remains from Section 3 is the pair (SC) => E abs(f)^{p-2}f Nf >= (2/p)d E abs(f)^p, and (SC) is open. (b) Section 5 says "Errors are allowed in Conjecture 5: it is enough that 2M_f(s) <= M_f(0)+M_f(2s)+C 2^{i(1-eps)} for s = 2^i c/k". This weaker statement is refuted by the same example. *Proof.* Let f be the function of Proposition 6 and D(s) = (M_f(s)-M_f(0))/s. As f differs from cos(xi x) by O(e^{-c xi^2}) together with its derivative, its p-energy k is comparable with xi^2, that is, with d. Take T of the form 2^i c/k in [1/2,1]. The inequality with errors gives D(s) <= D(2s)+(Ck/2c)2^{-i eps}, and D(s) -> values <= -d for s -> oo (Theorem 3(a)). Summation over the scales >= T gives D(T) <= -d+C''k(kT)^{-eps} <= -d+C'''d^{1-eps}. But D(T) >= -C_T d^{1/2}. This is a contradiction for large d. QED Add this sentence to Section 5a.

**F3 (to be fixed, one line; Theorem 4(b)).** Before the expansion write: "The quotient is invariant under scaling of u and v, so we may assume <xi> = <zeta> = 0." Without this the last term is not -<alpha A+B>^2/2 but -<alpha(xi-A)+(zeta-B)>^2/2+alpha<xi>^2+<zeta>^2.

**F4 (to be corrected; numerical values in Section 7).** Own programs (300 bits; the solutions were tested again with separate code):
| Set | text | own value |
|---|---|---|
| Theorem 8, {1,1.5,2} | .52553 | at most .525246 |
| Theorem 8, {1,1.25,1.5,2} | .46629 | at most .464714 |
| Theorem 8, {1,1.25,1.5,1.75,2} | .44313 | at most .440751 |
| Theorem 8, {1,1.5,2,3,4} | .51053 | at most .510510 |
| Theorem 9, {4,...,7}: c/d | .99782 | .997817 |
| Theorem 9, {4,...,8} | .98736 | .987693 |
| Theorem 9, {8,10,12,14} | .87201 | .873031 |
| Theorem 9, {8,10,12,14,16} | .85435 | .855440 |
| Theorem 9, {1,...,5}, {1,...,6}, {2,...,5} | exactly d | exactly d (15 digits; {1,...,6}: 7 digits) |
In Theorem 8 the four values of the text are too large (by .0003, .0016, .0024, .00002 in the order of the table): the hypothesis is required for *every* u > 0, and my upper bounds come from a refined set of values u; so the values of the text can only belong to a coarser sample of u ("violations <= 10^{-13}" refers to the sampled u). In Theorem 9 the values of the text are correct lower bounds, but not optimal. *The explicit beta* of the text, beta = 1/2+mu tau tau', does not survive larger sets. d = 1: c = 1 for {1,...,6} for all tested mu from .5 to 1.0, for {1,...,7} from .45 to .9, for {1,...,8} from .45 to .65, for {1,...,9} for .45 and .5; for {1,...,10} c = 1 is not reached (c = .48, .06, -.72 for mu = .42, .45, .5, and c <= .9994 for mu = .4, .977 for mu = .3 already on {1,...,4}). The printed range .72 to .83 fails for {1,...,8} (mu = .75: c = .70). d = 2: {2,...,7} gives at most c/d = .896 (mu = .65). The free beta gives c = d for {1,...,8} and {2,...,8}.

**F5 (to be corrected; "numerical upper bounds" in Section 8).** The values .3907, .3632, ... are obtained by requiring the Taylor conditions for ALL u > 0. This is justified by Proposition 10 only for functions that are real-analytic on (s_0,oo)^4. I reproduce .39063 and .36316 (m = 2, 3). For functions that are only smooth near s = 1 one has the conditions for 0 < u < 4 only, and then the bounds are .4590, .3988, .3531, .3239 (m = 2, 3, 4, 5); these are also the limits of the values for clusters {1, 1+h, ...} with arbitrary functions a, beta (m = 2: .4670, .4617 for h = .03, .01; m = 3: .4184, .4070 for h = .05, .02). So write "upper bounds for analytic certificates". For arbitrary certificates the bounds of the text are not valid; the proved bound is c <= 1/3 (Theorem 2), the best local value is .3239.

**F6 (cosmetic).** (1.3) needs polynomial growth of Phi and its derivatives. In (0) the condition beta'' = beta follows from the two invariances. Proposition 6: u = cosh is not bounded; say that the exponential moments of (x_1+...+x_n)/n^{1/2} converge. "Meaning for N213" at the end of Section 1 (first order in p-2) and the Remarks (a), (b) after Theorem 2 refer to notes and are not proved in the text; mark them as such. Theorem 2 needs n >= 2.

## 3. The deciding points, own derivation

**D1 (Theorem 8, in a stronger form).** Put p = (s_1,s_2), q = (s_4,s_3), delta_p, delta_q, S, P_u as in the text.
*Theorem 8+.* Let a, beta, gamma be functions on Lev^4 (Lev = set of levels, S = s_1+s_2+s_3+s_4) that have the two invariances of (0), a+a' = S/2-2c, gamma+gamma' = 0, and put b_u = beta-u gamma. Assume for every u > 0 on P_u
 (1+) b_u >= 0, (2+) a+u beta'-(1/2)(S-u)b_u+(2/u)b_u delta_p delta_q >= 0 (positive semidefinite kernels),
and a-(1/2)beta S >= 0 on {(s,s)}. Then Re int tr abs(F)^2F*(-Lap F) >= c int tr abs(F)^4 as in Theorem 8. (gamma = 0 is Theorem 8.)
*Proof.* For xi_1-xi_2+xi_3-xi_4 = 0 let u = abs(xi_1-xi_2)^2, v = abs(xi_2-xi_3)^2, T = tr F_1*F_2F_3*F_4, and G(s;u,v) = a+beta'u-beta v+gamma uv. As beta'' = beta, G(s;u,v)+G(s';v,u) = a+a'+(gamma+gamma')uv = S/2-2c, s' = (s_2,s_3,s_4,s_1). By cyclicity and conjugation the energy is sum (S/4)T, so 2(energy-c int tr abs(F)^4) = sum G(s;u,v)T+sum G(s';v,u)T. Fix eta = xi_1-xi_2 = xi_4-xi_3. With A(xi) = F(xi)*F(xi-eta) we have T = tr A(xi_1)A(xi_4)*, so the first sum is >= 0 if G is a positive semidefinite kernel in (xi_1,xi_4). With zeta = xi_1-eta/2, zeta~ = xi_4-eta/2: s_1+s_2 = 2abs(zeta)^2+u/2, delta_p = zeta.eta, hence v = (S-u)/2-2delta_p delta_q/u-2zeta_perp.zeta~_perp, and
 G = a+u beta'-b_u v = [the kernel (2+)]+2b_u zeta_perp.zeta~_perp.
Both terms are positive semidefinite (Schur). For eta = 0: G = [a-beta S/2]+2beta xi_1.xi_4, and beta = lim b_u >= 0 on the pairs (s,s). For the second sum fix xi_2-xi_3 = xi_1-xi_4 and use B(xi) = F(xi)F(xi-eta)*: T = tr B(xi_2)B(xi_1)*; the kernel is the same G at (s_2,s_3,s_4,s_1). QED
*Theorem 9+.* In the same way one may add kappa abs(T)abs(T') with kappa' = -kappa to M in Theorem 9; then beta is replaced by b_t = beta-t kappa in the part that comes from abs(T'): (A1) b_t >= 0, (A2) 2b_t+gamma-1 >= 0, (A3) a+t beta'-(1/2)(S-t)b_t+(2/t)b_t delta_p delta_q >= 0. (Identity tested on the cube n = 4.)
*Gain* (optimal c, same programs): flat {1,1.5,2}: .5252 -> .5365; {1,1.25,1.5,2}: .4647 -> .4766; {1,2,4}: .5948 -> .6062; cube {8,10,12,14}: c/d .87303 -> .87414. Local bounds near s = 1 for m = 2, 3, 4, 5: .4590, .3988, .3531, .3239 become .4631, .4114, .3626, .3355 (upper bounds with a residual violation of about 10^{-4}).
*Consequence for the further work.* Theorem 8 is the lowest step of a hierarchy: any polynomial G = sum g_jk(s)u^jv^k with g_00+g_00' = S/2-2c and g_jk(s)+g_kj(s') = 0 otherwise can be used; the conditions are that all coefficients of the powers of zeta_perp.zeta~_perp are positive semidefinite on P_u. If two functions turn out not to exist for all levels >= 1, this does not refute the matrix inequality.

**D2 (Theorem 7).** With D(y) = diag(e^{iy_1},1) x ... x diag(e^{iy_n},1): F(y) = D(y)F(0)D(y)*, and F(0) is the matrix of the multiplication by f in the Walsh basis. So all norms are independent of y. Each off-diagonal entry of the j-th factor carries the character e^{+-iy_j}, so -d^2/dy_j^2 acts as D_j. Hence -Lap F belongs to Nf, and the statement on the semigroups follows. Only functions F of this special form are needed for the cube; a proof for them alone would be enough.

**D3 (Theorem 2: why 1/(p-1)).** For a radial function r^{-(n-1)/p}chi((r-rho)/L) with rho near m = (n-1)/p' the logarithmic derivative is -(n-1)/(p rho) = -p'/p = -1/(p-1), and (n-1)/rho = p'. So locally -Lap F = (p' (p'/p)-(p'/p)^2)F = F/(p-1): in high dimension the closure of the functions with spectrum in abs(xi) >= 1 contains functions which are locally eigenfunctions with the lower eigenvalue 1/(p-1). Lemma 2.1 is the exact form: functions G in L^{p'} with spectrum in the unit ball are exponentially small for abs(x) < (1-delta)m, because log abs(G(z theta))+m log abs(z) is below the harmonic function U_m+const, and U_m(x) = -m(arccosh(m/x)-(1-x^2/m^2)^{1/2}). This also explains Proposition 10: a certificate that is analytic down to s_0 cannot distinguish the levels > s_0 from the eigenvalue s_0/3.

**D4 (Theorem 1).** The density rho_z for real z = sigma is the Husimi density of R. The proof consists of two inequalities, both sharp for Gaussians: Poisson mean of S_tau <= E(sigma) (subharmonicity of H in z), and E(sigma) <= S_0+n log(1+4 sigma g/n), g = norm(grad R)^2 (marginals, Costa). I checked both separately (Section 4).

## 4. Numerical tests (own programs, folder n213_P2_audit_hostile_code)
| Test | Result |
|---|---|
| Theorem 7: random complex f, n = 2, 3, 4: normality, spectrum = values of f, tr abs(F)^3 = E abs(f)^3, -Lap F = F_{Nf} | exact up to 10^{-14} (Laplacian by finite differences: 10^{-9}) |
| Theorem 8: random matrix polynomials on tori of dimension 1, 2, 3 (L = 2, 3), random a, beta with (0): both integrals (frequency sum against grid), 2(energy-c int) = S1+S2, kernel identity, membership in P_u | errors <= 2*10^{-11} relative to 4*10^3 |
| Theorem 9: random f on n = 3, 4, L = 2, random a, beta, gamma: all five identities of the proof, also the one with sum_j E tr abs(D_jf)^4 | exact up to rounding |
| conclusion of Theorem 9 with c = d (what the numerical certificates claim): minimization over matrix valued f, n <= 6 | minimum of the quotient / d = 1.000000, never below |
| Theorem 1, dimension 1, sums of 1 to 6 Gaussians, sigma = .05, .4, 3: Poisson mean <= E(sigma) <= S_0+log(1+4 sigma g) | 15 cases, no violation; equality for one Gaussian |
| (1.3) with Phi_eps | both sides .26188199, .27234112 (agreement 10^{-8}) |
| Theorem 3(b), Lemma 11, (U^2Phi'')'' | symbolic |
| Theorem 4(b), (c): random reversible chains with 2 to 5 states, maximizers with 48 digits | M', M'', M''' agree with the formulas (relative error 10^{-6} to 10^{-3} of the difference quotients) |
| Proposition 6: explicit functions f = part of cos(xi x) of level >= d, u ~ cosh(beta x), v = 1, 50 digits | p = 4, d = 40, T = .8 (xi = 11, beta = 4): -17.14 > -32; p = 4, d = 16 (7, 3): -12.57 > -12.8; p = 3, d = 40: -14.39 > -32; p = 2.5, d = 16: -8.36 > -12.8 |
| Hypotheses of Theorems 8, 9 | see F4, F5 and D1 |

## 5. What the results mean for the sheet N213
The status of the conjecture on the cube for p > 2 does not change. Usable for the sheet (after the fixes and after a blind reconstruction):
- *Flat space:* the constant 1/(p-1) of the theorem on flat space is optimal (Theorem 2); it is smaller than the constant 2/p that limits the cube and Gauss space.
- *Reduction for p = 4:* Theorems 7 to 9. This is an implication with an open hypothesis. Honest summary of the evidence: for the cube the value c = d is reached for the tested sets {1,...,k}, k <= 8, and {2,...,k}, k <= 8 (with free beta), but c/d decreases when more levels lie in a fixed ratio (.998, .988, .937, .873, .855 in F4 and D1), and near s = 1 the local values go down with the order (.459, .399, .353, .324). No lower bound that is uniform in the number of levels is known, not even numerically. So one cannot say that the reduction is likely to succeed.
- *Negative results:* Proposition 6 (no functional containing (P_su)^alpha), Proposition 10 (no analytic certificate).
- *A positive target:* (SC), that is E R NR+alpha E abs(R) N abs(R) >= d E R^2 for f in T_d, is not touched by Proposition 6. By Theorem 3(b) it gives the rate (2/p)d. It also gives sum_j(norm(f)_p^p-norm(E_jf)_p^p) >= d norm(f)_p^p for all p > 2, because of the inequality 4G_p(a,b) >= abs(h_0(a)-h_0(b))^2+alpha(abs(a)^{p/2}-abs(b)^{p/2})^2 (Lemma 1 of Task D1 with the optimal constant 1-2/p, see the audit of D1). So (SC) contains both sharp forms of the conjecture.

## 6. Novelty, credit, wording (short search, 30 December 2026)
- **Theorem 7: known embedding.** The matrix X(y) is cos(y)Q-sin(y)P with the Pauli matrices Q, P. The *-representation of the functions on the cube by the matrices Q_j and the trace preserving rotations Q_j -> cos(t)Q_j+sin(t)P_j are the main tool of F. Lust-Piquard, *Riesz transforms associated with the number operator on the Walsh system and the fermions*, J. Funct. Anal. 155 (1998), 263-285 (Section 2), and of L. Ben Efraim, F. Lust-Piquard, *Poincare type inequalities on the discrete cube and in the CAR algebra*, Probab. Theory Related Fields 141 (2008), 569-602, Sections 2.1, 2.2 (one angle for all coordinates; here one angle for each). In the language of cocycles, with the intertwining of the two heat semigroups: M. Junge, T. Mei, J. Parcet, *Smooth Fourier multipliers on group von Neumann algebras*, Geom. Funct. Anal. 24 (2014), 1913-1980 (introduction and Section 1); the cube as an example in their paper on noncommutative Riesz transforms (J. Eur. Math. Soc. 20 (2018)). The text calls the embedding "well known" but gives no reference: add these. The use for heat smoothing (reduction to matrix valued flat space) was not found elsewhere.
- **Theorem 1: no reference found.** Neighbours that should be named: rho_sigma is the Husimi density and E(sigma) a Wehrl entropy; with tau = sigma tan(theta) the Poisson mean is the mean over all angles of the entropies of the rotated quadratures (fractional Fourier transforms), S_tau = h_theta-n log cos(theta). So the first half of the theorem says: mean of h_theta+n log 2 <= E(sigma). For such means only *lower* bounds were found (e.g. V. I. Man'ko and coauthors on tomographic entropies, arXiv:1208.5695, after Hirschman and Beckner). The method is the usual one of Stein's interpolation, differentiated at p = 2. Costa's theorem is quoted correctly.
- **Theorem 2:** not found. **Theorem 3, (SC):** elementary; (SC) seems to be a new question.
- **Theorem 4(a)** belongs to the convexity theorems for positive kernels (J. F. C. Kingman 1961, T. Kato 1982: log-convexity of spectral radii); the proof by abs(e^{-zN}u) <= e^{-sN}abs(e^{-i t N}u) is of Stein-Hadamard type. Cite one of them.
- **Theorems 8, 9:** certificates of the form "sum of hermitian squares modulo commutators" (compare I. Klep, M. Schweighofer, Adv. Math. 217 (2008), 1816-1837). The concrete reduction was not found elsewhere.
- **Lemma in Proposition 10:** propagation of positivity for analytic kernels; compare K.-H. Neeb, arXiv:1002.4792 (extension of local analytic positive definite functions), and Buescu, Paixao, Oliveira (Z. Anal. Anwend. 2018). A reference would be fair; the proof in the text is complete.
- **Wording to be changed:** title and Section 3 (F2); "What is numerical" (F4) and "upper bounds" (F5); the explicit beta: it fails for {1,...,10} and for {2,...,7} (F4), so it must not be presented as a pattern; "No separate literature search was made" should be replaced by the references above.

*Not checked:* the notes (sections 39 to 56) to which the text refers, the theorems of Lines W and V, Theorem 5 of Cortooms, the double-precision certificates for given (n,d), the programs of the author.

## Working log
- 2026-12-30 14:14 PST: first reading of the whole text finished, no error found in the first pass; numerical tests of Theorems 7, 8, 9 start now.
- 14:15 PST: Theorems 7, 8, 9: every line recomputed by hand and every identity tested with random complex matrix data (tori of dimension 1, 2, 3; cubes n = 3, 4): all identities hold up to rounding. No error. Next: own SDP for the hypotheses of Theorems 8 and 9 (are they satisfiable for small level sets? are the printed values right?).
- 14:21 PST: Theorem 1: every step recomputed; numerics in dimension 1 (15 cases): Poisson mean <= E(sigma) <= S_0+log(1+4 sigma g), no violation; identity (1.3) confirmed to 10^-8 (relative). Own SDP (double precision) reproduces c = 1 for {1..5}, {1..6}, c = 2 for {2..5}, .99782 for {4..7}; the flat values need multiprecision (running).
- 14:28 PST: multiprecision SDP (own code, exact test of the solutions with a second code). Theorem 9: optimum c/d = .997817 {4..7}, .987693 {4..8}, .873031 {8,10,12,14}, .855440 {8,...,16}: the last three printed values (.98736, .87201, .85435) are valid but not optimal. Theorem 8: optimum <= .525246 {1,1.5,2} and <= .464714 {1,1.25,1.5,2}: the printed .52553 and .46629 are too LARGE (the condition "for every u > 0" was apparently only sampled).
- 14:37 PST: Theorem 4 (b), (c) confirmed with 60 digits on random chains; Lemma 11 and the constants in Theorem 3(b) symbolically; Proposition 6 confirmed with explicit functions (p = 4, d = 40, T = .8: f = part of cos(11x) of level >= 40, u ~ cosh(4x), v = 1 gives -17.14 > -32). Section 8, "numerical upper bounds": the value for m = 2 is .3907 only if the kernels are required for ALL u > 0 (functions analytic on the whole half line); for functions that are only smooth near s = 1, and for arbitrary functions on clusters of two levels, the bound is .4590 (m = 3: .3988).
- 14:45 PST: (mine, possibly useful) Theorems 8 and 9 can be strengthened at no cost by one more function: G = a+beta'u-beta v+gamma u v with gamma' = -gamma. Conditions: replace beta by b_u = beta-gamma u in the part that comes from v. The optimal c increases (flat {1,1.5,2}: .5252 -> .5365; {1,1.25,1.5,2}: .4647 -> .4766). Local bounds for ARBITRARY functions a, beta near s = 1 (u in (0,4) only): .4590, .3988, .3531, .3239 for m = 2, 3, 4, 5. Literature for Theorem 7: Lust-Piquard 1998, Ben Efraim-Lust-Piquard 2008 (rotations of Pauli matrices), Junge-Mei-Parcet 2014.
- 14:49 PST: the weaker conjecture "with errors" of Section 5 is refuted by the example of Proposition 6 as well (own argument, written in Section 2 of the final report). Explicit beta: c = 1 for {1..6} for all mu between .5 and .9 (own SDP). Writing of the final report starts.
- 14:55 PST: free beta: c = d also for {1..7}, {1..8}, {2..7}, {2..8} (double precision, solutions tested). The EXPLICIT beta of the text fails for larger sets: {1..8}, mu = .75: c = .70; {2..7}: c/d = .89. So it is not a candidate for all levels.
- 15:01 PST: all sections written locally; last scans (explicit beta with mu = 1/2 for {1..10}) running.
- 15:09 PST: explicit beta fails for {1,...,10}. FINAL after one re-reading.
