Curated by Paata Ivanisvili

# Paper audit 1 of version 2: `paper/barker-larman-counterexample`

"Planar convex bodies are not determined by the lengths of their chords tangent to a disc", version 2, 28 pages. Problem N116, target `barker-larman-analytic`.

Audited file: `main.tex`, md5 f2a4716ca0840132d61f1596fdb6ad52 (1289 lines). 22 December 2026, 03:32 to 05:19 PT; first version of this report 04:42 PT. `AUDIT_paper_2_v2.md` and `code_audit2_v2/` were not opened. The files of the target were opened only after the verdict was saved (04:42 PT).

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 2.** Both fixes are clauses in Remark 12.4 (`code_audit1_v2/fixes.diff`). No theorem and no proof of a theorem changes. The proof of Theorem 3 can be published as it is.

| New in version 2 | Result of this reading |
|---|---|
| **Theorem 3** (real-analytic bodies), formula (1.4) | **proof complete and correct** |
| Proposition 11.1, and the proof of Theorem 3 from it | complete and correct |
| Lemma 11.2 (formal solution) and (11.7) | complete and correct |
| Lemma 11.3 (approximate families, time shift (11.15)), (11.16) | complete and correct |
| Lemma 11.4 (linear problem, poles on two arcs) | complete and correct, uniformly in the width |
| Lemma 11.5 (one step, quadratic error) | complete and correct |
| Proposition 11.6 (the limit) | complete and correct |
| Lemma 11.7 and the end of the proof | complete and correct |
| Remark 12.4 (f cannot be a trigonometric polynomial) | correct; two clauses should be added (issues 1 and 2) |
| Changed sentences in the abstract and in Sections 1.2-1.5 and Remark 12.1 | correct |
| Sections 2-10 | not changed: lines 218-855 of `main.tex` in commit 33850f4c and lines 236-873 of version 2 are the same byte for byte |

## 2. What was checked in Section 11

Every formula was derived again. Every constant and every uniformity was followed through the order of the choices: the function e; xi_1; eta_0; then eps.

**Section 11.1.** (11.1) from g(S) = 2 arctan S - 2 beta. The normalization e(t) = N cos^2(beta)(tan(beta+t/N) - tan(beta)) gives kappa = tan(beta)/N, and -D[R](u) = E[T](Nu/2)/(N cos^2 beta). R has the period 2 per and C^2 distance O(eps) from tan(beta), so Lemma 2.1 and Theorem 2 apply. The two bodies have different points on the half-line with u = 3 per/2. The map u -> phi has exactly one solution in |Im u| <= (3/2) rho_0/N for |Im phi| < rho_0/N. The first-order term in (1.4) is (eps/N) sec(beta) tan(beta) sin(N(phi-beta)/2), with rho_1 = rho_0/N. For N divisible by 4, -1 is a power of Rot^2.

**Lemma 11.2.** T_V + T_V^{-1} - 2 id = VV' + O(eps^4) and T_V - T_V^{-1} = 2V + O(eps^3) give (11.4). The reflection argument for (11.5). In the induction step both half-period integrals of Phi vanish, Psi is a trigonometric polynomial with double zeros at 0 and pi, so X_{M+1} is one too and has the required properties; X_2 = -(2 kappa/3) sin^2. For (11.7): the derivatives of E[T_V] at 0 and pi agree because lambda + 1/lambda - 2 is invariant under lambda -> 1/lambda.

**Lemma 11.3.** (a) The domain D_2 stays inside |Im xi| <= pi/2 - c_0/2. (b) (11.12) and the exponent -min{|Re xi|, |Re xi'|}. (c) V_2 - V_1 = -V(theta) - V(-theta) is even and vanishes at 0 and pi, so it is divisible by sin^2; the leading term is (4 kappa/3) eps^2 sin^2. This gives (11.15). In (11.16) the surplus is at least kappa_1(A_0-A_1)/2 - 2 + O(eps) >= 3 + O(eps), uniformly in t and h; the printed 2 is right.

**Lemma 11.4.** Step 1: exactly one pole between the two lines, residue e_{-k}(x_*), orientation, (i/2 pi)(-2 pi i) = 1, the integral of nu omega^3 is bounded, the first term gives a_lk because p_l(t) - t is constant; the sum of e^{-4 pi k} is 3.5e-6. Step 2: |k(x,x')| <= C omega^3(nu + 1/|x-x'|); for i = l the poles of f_li and of f_li^0 are the same points with residue one, for i different from l there is no pole in the strip; the logarithmic formula and its two derivatives need four derivatives of v_l, which (11.17) provides; this gives (11.22), and the sum over k in (11.21) is at most C nu. The width enters only in the norm. (11.21) uses the weight e^{2 pi |k| H_l}, which is larger than the weight of the norm, so the constant 1/5 in the text could even be 1/10. The solution: real-linear map, odd part at the end; the frequency 0 does not occur because of the symmetry. Bounds: distance to the poles at least 3/8 of the width, |K| <= C omega^2/(nu width), total C m/(nu width^2), which is (11.19).

**Lemma 11.5.** The two formulas for p agree by (11.18). |p| <= CZ omega^3, |h| <= CZ nu^{-2} omega, |tau| <= CZ nu^{-3}; tau is odd. (11.24) follows from the derivative of the equation for E. The disc |mu| <= R = c width nu^3/Z has R >= c nu^{-2} >= 2, and |G_mu| <= C width nu^2 omega^2 there. Cauchy's estimate gives C Z^2 width^{-1} nu^{-4} = C nu^{-6} width^{-5} m^2; the term tau E' is smaller. No derivative of w is used.

**Proposition 11.6.** nu^{-7} width_n^{-5} m_n^2 = nu^33 2^{5-15n} <= m_{n+1}; tau_n <= 4 nu^15 2^{-8n}; four derivatives cost the factor 2^{4n}; the sum is below nu^2, so the standing assumption holds in every step. chi_n maps the final strip into the strip where (11.19) holds, because 1/16 < 9/16. (11.25) with nu^17.

**Lemma 11.7 and the end.** The inverse map is defined in the whole disc because (1+0.8 nu)e^{-nu/2} > 1. The Lipschitz constant is at most (1+C nu^2)(1+0.7 nu)^{-1}(1+0.8 nu)^{-2} <= 1 - nu. q_V is a fixed point for w^0 + wbar, so Q is mapped into itself (nu^16 against nu^6). On each side of 0 the solution is unique (weight 1/theta), so T is one holomorphic function near 0, and by (11.26) near pi. rho_0 does not depend on eps, because the images of the strips contain a fixed neighbourhood of every compact part of (0,pi). (11.2) follows.

## 3. Remark 12.4

The argument is correct. A(Z_{n-1},Z_n) = i S_n; the map (Z_{n-1},Z_n) -> (Z_n,Z_{n+1}) is birational because A is a Moebius map in each variable; both parametrizations extend to C; so the surface of germs is not hyperbolic; C, C without a point and tori are excluded by the multipliers; the degrees are at most 4m and exactly mN deg G. In the remaining case N = 4, deg G = 1 the function f has a real pole. The consequence for f_0 in Section 1.4 ("It is not zero") is right, and the computation in Section 5 sees the gap.

## 4. Issues

### FATAL
None.

### MAJOR
None.

### MINOR

Each old text occurs exactly once. Both replacements are in `code_audit1_v2/fixes.diff` (`patch -p1` in the paper folder). The patched file compiles in three runs without warnings, 28 pages.

**1. Remark 12.4: the same number lambda at both fixed points.** This is used at the end and is not explained.
Old: `respectively, with some $\lambda\in(0,1)$. The map and its inverse extend them`
New: `respectively, with some $\lambda\in(0,1)$. It is the same number at both points, because $f$ has the period $\per$ and $F_f$ preserves the area. The map and its inverse extend them`

**2. Remark 12.4: why the birational map acts on the surface of germs.** A birational map contracts some curves to points, and it does not act on their germs.
Old: `The birational map acts on $\mathcal S$ as an automorphism that has two different fixed points, with the multipliers $\lambda^{-1}$ and $\lambda$.`
New: `The birational map does not contract $\mathcal S$ to a point, because it is injective on the arc. So it acts on $\mathcal S$ as an automorphism. This automorphism has two different fixed points, the germs at the ends of the arc, with the multipliers $\lambda^{-1}$ and $\lambda$.`

I propose no stronger statement.

## 5. Independent computation

Own programs in `code_audit1_v2/`, written from the statements of the paper, one process, low priority. No proof uses them.

**5.1. Lemma 11.2, exact** (`check_formal.py`, `.txt`). Rational arithmetic with trigonometric polynomials, e(t) = t + kappa t^2 + e_3 t^3 + ... with random rational coefficients, three trials. X_1, ..., X_6 exist and have all the stated properties, X_2 = -(2 kappa/3) sin^2, the error for V = eps X_1 + ... + eps^5 X_5 has the order eps^7, and V_2 - V_1 = (4 kappa/3) eps^2 sin^2 + O(eps^3).

**5.2. The time shift (11.15)** (`check_shift.cpp`, `.txt`). For the true orbits of w = 2 sinh^2(k/2) sin 2 theta the complex times at which the two families pass the same complex point were computed, for (N,p) = (4,1), (8,3), (6,1). The difference agrees with (4/3)(tan(beta)/N)(theta - pi/2). At four points with |Im| up to 2 the largest error for (4,1) is 0.043, 0.0085, 0.0018, 0.00045 for k = 0.2, 0.1, 0.05, 0.025. So the constant 4/3, on which the whole proof depends, is right.

**5.3. The Newton iteration in complex time** (`bodies.cpp`, `run_bodies.cpp`; 290 bits). Unknown is only w = w_0 + z, with w_0 = 2 sinh^2(k/2) sin 2 theta, k = 0.3. In every step z gets new poles at the points which the two families pass at the times of the two arcs, the arcs move up by 0.1 from step to step, and the amplitudes (8 frequencies on each arc) solve the linearized equations of both separatrices. Errors for N = 4, p = 1:

| step | error in the strips, largest scaled Fourier coefficient | error of the two separatrices on the real line |
|---|---|---|
| 0 | 5.95e-3 | 9.4e-14, 3.4e-11 |
| 1 | 1.42e-4 | 4.6e-16, 1.9e-13 |
| 2 | 3.57e-5 | 2.4e-14, 6.7e-16 |
| 3 | 2.32e-7 | 1.9e-15, 4.4e-17 |
| 4 | 1.12e-12 | 3.2e-21, 1.6e-20 |
| 5 | 8.9e-19 | 2.6e-26, 3.4e-30 |
| 6 | 5.2e-25 | 2.9e-32, 5.5e-37 |
| 7 | 5.1e-33 | 4.2e-42, 3.6e-43 |

- *Step 0* shows that the separatrices of f_0 are broken (Remark 12.4), by exponentially small amounts.
- *The matrix* of the linearized problem at step 0 is the identity up to 0.04 on the diagonal; the coupling of the two families is at most 0.31. The entries for different frequencies of the same family are at most 0.24; they come from the start error. The time gap of the two arcs is 0.17 here, and e^{-2 pi 0.17} = 0.35. This is the mechanism of Lemma 11.4. The paper takes a gap of at least 2, so the coupling is below 10^{-5}.
- *The convergence* is quadratic from step 3 to step 4. Afterwards the accuracy of the matrix (double precision) and the 18 discrete poles in place of a continuous density on each arc limit the gain per step to a factor of 10^6 to 10^8.
- *The start error has to be small.* With eta_0 = 1.2 in place of 1.0 the scaled error of step 0 is 0.24, and a simpler version of the iteration did not converge. In the paper the start error is nu^20.
- *A point that I had to learn from the computation, not an issue of the paper.* If the curves are parametrized by the linearization at one fixed point, then for complex times this parametrization differs from the symmetric one by a function of period 1, which is invisible on the real line. The paper works with symmetric functions S_i all the time (Section 11.3) and proves analyticity at the fixed points separately (Lemma 11.7), so it does not meet this difficulty.

**5.4. The bodies** (`bodies_N4.txt`, `bodies_N8.txt`). T is computed from w alone, R(u) = tan(beta + (T(Nu/2) - Nu/2)/N), and the chords are found by geometry only (intersection of the boundary curve with the tangent line).

| | N = 4, p = 1 | N = 8, p = 3 |
|---|---|---|
| eps (first sine coefficient of T - id) | 0.3009 | 0.1497 |
| E[T](theta+pi) - E[T](theta), largest value | 1.3e-41 | 4.1e-40 |
| chord of K minus chord of Rot K, largest value | **1.6e-42** on 40 tangent lines | **4.5e-40** on 24 tangent lines |
| R(phi) - R(phi + 2 pi/N), largest value | **0.2995** | **0.2549** |
| length of the chords | 2.000000 to 2.007698 | 4.828435 to 4.832285 |
| smallest curvature of the boundary | 0.536 | 0.106 |
| Fourier coefficients of T - id | decay geometrically, 1e-14 at n = 100 | decay geometrically, 1e-16 at n = 100 |
| largest error of (1.4) | 7.3e-3 = 0.081 eps^2 | 2.4e-3 = 0.105 eps^2 |

In both columns these are two different convex bodies with analytic boundaries and equal chords, up to the accuracy of the computation. The first column has k = 0.3, eta_0 = 1.0, the second one k = 0.15, eta_0 = 1.3.

*Remark.* For N = 8, p = 3 and k = 0.3 (eps = 0.301) the chords agree up to 2.4e-39 too, but the curve is not convex any more (smallest curvature -0.23, `bodies_N8_eps03.txt`). So the condition that eps is small is needed for the convexity, as the theorem says.

## 6. Citations, checked in the originals

- P. Berger, J. Ec. polytech. Math. 10 (2023), 525-547, DOI 10.5802/jep.224; opened: arXiv:2105.08354. Corollary B: an analytic symplectic diffeomorphism of the closed disc with a stochastic island bounded by four heteroclinic "bi-links", that is, smooth circles formed by two heteroclinic links between saddle points. The method is surgery (blow-up, quotient, blow-down, gluing). The sentence in Section 1.4 is right.
- S. Ushiki, C. R. Acad. Sci. Paris Ser. A-B 291 (1980), no. 7, 447-449 (zbMATH 0477.58026). I could not open the note. Its theorem is stated, with proof, in a text of the same author in RIMS Kokyuroku 439: an analytic diffeomorphism of R^2 that extends to an automorphism of C^2 has no saddle connection. This is what the paper says; the restriction to a fixed point free open arc is the same.
- The other references are those of version 1.

## 7. Comparison with the target (after the verdict)

Theorem 3 is Theorem A with the Addendum in `targets/barker-larman-analytic/AUDIT.md`; (1.4) is formula (1.3) of the blind reconstruction. The sheet N116 has the same theorem. The paper claims nothing beyond them. Central symmetry is claimed only for N divisible by 4, as it must be. With this reading and the second one the sentence on the sheet that the part on real-analytic boundaries "has not passed its paper audits yet" can be changed.

## 8. House style

Author line and pdfauthor "Curated by Paata Ivanisvili"; the disclosure sentence occurs exactly once, in the unnumbered Acknowledgments; no other product, company, model or assistant names, no e-mail addresses. A copy compiles in three runs without warnings and without bad boxes, 28 pages. Figure 3 and the pages of Section 11 are readable. The new parts of the introduction claim no more than the theorems; "As far as we know, Theorems 1 and 3 are new" is justified by the searches recorded in the target (I made no new search).

## 9. Files

`code_audit1_v2/`: `fixes.diff` (md5 2584cf8b89c884fdf6e136f72aa88f95), `check_formal.py`, `check_formal.txt`, `check_shift.cpp`, `check_shift.txt`, `bodies.cpp`, `run_bodies.cpp`, `build.sh`, `bodies_N4.txt`, `bodies_N8.txt`, `bodies_N8_eps03.txt`. Arguments of the runs: `4 1 0.3 1.0 -2 8 0.1 7 40 256`, `8 3 0.15 1.3 -2 4 0.15 5 24 256` and `8 3 0.3 1.0 -2 8 0.1 7 24 256`. `main.tex` at the end: md5 f2a4716ca0840132d61f1596fdb6ad52.
