Curated by Paata Ivanisvili

# Paper audit 1 of version 2: `paper/barker-larman-counterexample`

"Planar convex bodies are not determined by the lengths of their chords tangent to a disc", version 2, 28 pages. Problem N116, target `barker-larman-analytic`.

Audited file: `main.tex`, md5 f2a4716ca0840132d61f1596fdb6ad52 (1289 lines). 22 December 2026, start 03:32 PT; first version of this report 04:42 PT. `AUDIT_paper_2_v2.md`, `code_audit2_v2/` and the files of the target were not opened before this verdict was saved.

**FIRST VERSION. The proof reading, the citations and the house style are complete. The numerical part (Section 5) and the comparison with the target are being completed.**

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 2.** Both fixes are clauses in Remark 12.4; no theorem and no proof of a theorem changes.

| New in version 2 | Result of this reading |
|---|---|
| Theorem 3 (real-analytic bodies), formula (1.4) | **proof complete and correct** |
| Proposition 11.1, and the proof of Theorem 3 from it | complete and correct |
| Lemma 11.2 (formal solution) and (11.10) | complete and correct |
| Lemma 11.3 (approximate families, time shift), (11.16), (11.17) | complete and correct |
| Lemma 11.4 (linear problem, poles on two arcs), uniformly in the width | complete and correct |
| Lemma 11.5 (one step, quadratic error) | complete and correct |
| Proposition 11.6 (the limit) | complete and correct |
| Lemma 11.7 and the end of the proof | complete and correct |
| Remark 12.4 (f cannot be a trigonometric polynomial) | correct; two clauses should be added (issues 1 and 2) |
| Changed sentences in the abstract and in Sections 1.2-1.5 | correct |
| Sections 2-10 | not changed: lines 218-855 of commit 33850f4c and lines 236-873 of version 2 are byte for byte the same |

## 2. What was checked in Section 11

Every formula was derived again, and every constant and every uniformity was followed through the chain "e, then xi_1 and eta_0, then eps".

**11.1.** (11.1) from g(S) = 2 arctan S - 2 beta. The normalization e(t) = N cos^2(beta)(tan(beta+t/N) - tan(beta)), kappa = tan(beta)/N. R has the period 2 per, holomorphic for |Im u| < 2 rho_0/N, C^2 distance O(eps), so Lemma 2.1 and Theorem 2 apply. The two bodies differ on the half-line u = 3 per/2. The map u -> phi has exactly one solution in |Im u| <= (3/2) rho_0/N for |Im phi| < rho_0/N (Rouche). (1.4) with rho_1 = rho_0/N: the first-order term is (eps/N) sec(beta) tan(beta) sin(N(phi-beta)/2). For N divisible by 4, -1 is a power of Rot^2.

**Lemma 11.2.** T_V + T_V^{-1} - 2 id = VV' + O(eps^4), T_V - T_V^{-1} = 2V + O(eps^3), hence (11.6). The reflection argument for (11.7). In the induction step both half-period integrals of Phi vanish, Psi has double zeros, so X_{M+1} is a trigonometric polynomial, vanishes at 0 and pi and is invariant. X_2 = -(2 kappa/3) sin^2. w^0 is odd with period pi; the derivatives of E[T_V] at 0 and pi agree because lambda + 1/lambda - 2 is invariant under lambda -> 1/lambda, so the difference has double zeros, and (11.10) holds with eps^22.

**Lemma 11.3.** (a) V_i = nu sin(1 + eps r_i sin), the fixed point equation for zeta_i, the domain D_2 inside |Im xi| < pi/2 - c_0/2. (b) (11.13) and the exponent -min{|Re xi|, |Re xi'|}. (c) V_2 - V_1 = -V(theta) - V(-theta) is even and vanishes at 0 and pi, so it is divisible by sin^2; its leading term is (4 kappa/3) eps^2 sin^2. This gives the time shift (11.16) with kappa_1 = 4 kappa/3. (11.17): in both cases the surplus is kappa_1(A_0-A_1)/2 + O(eps) - 2 >= 3 + O(eps), so the printed value 2 is right, and it is uniform in t and h.

**Lemma 11.4.** Step 1: one pole, residue e_{-k}(x_*), orientation of the path, the integral of nu omega^3 is bounded, the factor i/(2 pi) times -2 pi i is one, a_lk appears because p_l(t) - t is constant; sum of e^{-4 pi k} = 3.5e-6. The error e^{-2 pi c_0/nu} uses H_l <= eta_0/nu. Step 2: |k(x,x')| <= C omega^3(nu + 1/|x-x'|); for i = l the poles of f and f^0 are the same points with residue one, for i different from l there are none in the strip; the logarithmic formula needs v_l', v_l'', v_l''', which (11.18) provides (j <= 4); sum over n of omega^3 <= C/nu gives (11.23). Nothing depends on the width, which enters only in the norm: (11.21) holds with the weight e^{2 pi |k| H_l}, which is larger than the weight of the norm, so the operator differs from the identity by at most 1/10 (the paper says 1/5). The solution: the amplitudes are complex, the map is real-linear, the odd part is taken at the end; the frequency 0 does not occur because of the symmetry. Bounds: distance to the poles at least 3/8 of the width, |K| <= C omega^2/(nu width), total Cm/(nu width^2).

**Lemma 11.5.** Both formulas for p agree by (11.19); |p| <= CZ omega^3, |h| <= CZ nu^{-2} omega, |tau| <= CZ nu^{-3}; oddness of tau; the linearized equation (11.28) from (11.27) and the derivative of the error; the disc |mu| <= R = c width nu^3/Z with R >= c/nu^2 >= 2; |G_mu| <= C width nu^2 omega^2 there. Cauchy's estimate: C Z^2 width^{-1} nu^{-4} = C nu^{-6} width^{-5} m^2. The term tau E' is smaller. This is the printed nu^{-7} width^{-5} m^2 for small eps. The trick with mu avoids bounds for derivatives of w, as announced.

**Proposition 11.6.** m_n = nu^20 2^{-10n}, width 2^{-n-1}: nu^{-7} width^{-5} m_n^2 = nu^33 2^{5-15n} <= m_{n+1}; tau_n <= 4 nu^15 2^{-8n}; four derivatives cost 2^{4n}; the sum is below nu^2, so the standing assumption holds in every step. The limits: chi_n maps the final strip into the strip where (11.20) holds, because 1/16 < 9/16. (11.29) with nu^17.

**Lemma 11.7 and the end.** |q'-nu| <= nu/5 in the disc of radius e^{-nu/2} r_1 (Cauchy's estimate loses one power of nu, nu^5 -> C nu^4); the inverse map is defined in the whole disc because (1+0.8 nu)e^{-nu/2} > 1; the Lipschitz constant (1+C nu^2)(1+0.7 nu)^{-1}(1+0.8 nu)^{-2} <= 1 - nu; q_V is a fixed point for w^0 + wbar, so the map preserves the set Q because nu^16 is much smaller than nu^6. Uniqueness on each side of 0 with the weight 1/theta; T is therefore one holomorphic function near 0, and by (11.30) near pi. rho_0 does not depend on eps, because the images of the strips contain a fixed neighbourhood of [delta, pi-delta]. (11.3) follows.

## 3. Remark 12.4

The argument is correct: A(Z_{n-1},Z_n) = i S_n; the map is birational on P^1 x P^1; both parametrizations extend to C; the surface of germs is not hyperbolic; C, C minus a point and tori are excluded by the multipliers; the degrees are at most 4m and exactly mN deg G. In the remaining case N = 4, deg G = 1 the function f has a real pole. The consequence for f_0 (Section 1.4, "It is not zero") is right. Two clauses are missing, see the issues.

## 4. Issues

### FATAL
None.

### MAJOR
None.

### MINOR
The replacement texts are in `code_audit1_v2/fixes.diff`.

**1. Remark 12.4, the multipliers.** The text uses the same number lambda at both fixed points without saying why.

**2. Remark 12.4, the action on germs.** A birational map does not act on the germs of the curves that it contracts. One clause is needed.

## 5. Independent computation
In progress.

## 6. Citations, checked in the originals
- P. Berger, J. Ec. polytech. Math. 10 (2023), 525-547, DOI 10.5802/jep.224 (arXiv:2105.08354). Corollary B: an analytic symplectic diffeomorphism of the closed disc with a stochastic island bounded by four "heteroclinic bi-links", that is, smooth circles formed by two heteroclinic links between saddle points. The method: blow-up, quotient, blow-down and gluing of surfaces. The sentence in Section 1.4 is right.
- S. Ushiki, C. R. Acad. Sci. Paris Ser. A-B 291 (1980), no. 7, 447-449 (zbMATH 0477.58026). The note itself was not available to me; its theorem is stated and proved by the same author in RIMS Kokyuroku 439: an analytic diffeomorphism of R^2 that extends to an automorphism of C^2 has no saddle connection. This is what the paper says.

## 7. House style
Author line and pdfauthor "Curated by Paata Ivanisvili"; the disclosure sentence occurs exactly once; no other product, company, model or assistant names, no e-mail addresses. A copy compiles in three runs without warnings, 28 pages.
