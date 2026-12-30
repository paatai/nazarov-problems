Curated by Paata Ivanisvili

# Paper audit 2 (symmetry), N110: paper/constant-maximal-sections-symmetry/main.tex

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue; 4 minor, 1 cosmetic. main.tex md5 e7a0b8b9bc6c6bbd82f8df10e5105765, commit d4617d178. Started 30 December 2026, 01:36 PT; finished 01:59 PT.
All proofs were derived again, also the local proof for SO(3), Section 6 and Section 8, which only the integrator had read before.
The report of the other auditor of this paper was not opened.

## 1. Table of statements
| Statement | Verdict |
|---|---|
| Theorem 1.1, Theorem 1.2, Corollary 1.3 | VALID |
| Theorem 1.4 | VALID; one step of the proof needs a sentence (change 1) |
| Section 1.2, comments (1)-(4), Sections 1.3, 1.4 | VALID WITH FIX (changes 2, 3); (4) is numerical and is labelled so |
| Lemmas 2.3, 2.5; 3.2, 3.3; facts (i)-(iii) | VALID |
| Lemmas 4.4, 4.8; (4.5)-(4.7); Proposition 4.9 => Theorem 1.2 | VALID |
| Lemmas 5.2, 5.4, 5.9 | VALID |
| (6.1)-(6.4), Sections 6.2, 6.3 (SU(3)) | VALID |
| (7.1)-(7.8), Lemmas 7.6, 7.9 | VALID |
| Section 8: (8.1), (8.2), Lemma 8.3 | VALID |
| Lemmas 9.3, 9.8; case alpha > 0; Section 9.5 (kappa <= 0.02) | VALID |
| Lemma 9.11 (computer-assisted) | VALID (first program complete; second one after change 4) |
| Lemma 10.1; Section 11 | VALID |

## 2. Necessary changes
**1. (minor, missing reason)** Section 10, main.tex l. 868. That every level set, also each focal set, is ONE orbit is used for "-x in Gamma_0 x for all x", but no reason is given.
Old: `So the orbits of $\Gamma_0$ in $S(E)$ are the level sets of $\Phi$.`
New: `Every level set of $\Phi$ in $S(E)$ is the image of one orbit of codimension one under the map that moves its points by a fixed distance along the normal great circles, and this map commutes with the elements of $\Gamma_0$. So the orbits of $\Gamma_0$ in $S(E)$ are exactly the level sets of $\Phi$, including the two focal sets.`

**2. (minor, credit)** Section 1.2, l. 109. For a body with a centre of symmetry the theorem is known as well (Aleksandrov, as said in Section 1.1).
Old: `For $F\ne\{0\}$ Theorem~\ref{t:large} is new, except for bodies with a mirror hyperplane.`
New: `For $F\ne\{0\}$ Theorem~\ref{t:large} is new, except for bodies with a mirror hyperplane or a centre of symmetry.`

**3. (minor, claim not supported)** The two programs use the same order of tests (i = 2, 3, 1), the same threshold 0.05 kappa and the same names (T2, J, L, G), and by STATUS.md the author of the second one had also read the reconstruction from which the first one comes (whether before or after writing it, I do not know). The programs are different, but I cannot confirm "independently".
 (a) l. 778. Old: `We have verified this with two programs, which were written independently of each other.` New: `We have verified this with two programs, which use different arithmetics and different algorithms for the elliptic integrals.`
 (b) l. 133. Old: `There we verify it by a computer, in two independent ways, with ball arithmetic and with interval arithmetic.` New: `There we verify it by a computer, with two programs, one with ball arithmetic and one with interval arithmetic.`
 (c) Sheet N110, problem.tex l. 323. Old: `(two independent programs)` New: `(two programs with different arithmetics)`
 If the author of the second program had not seen the first one, keep the old text.

**4. (minor, rigour of a program)** `code/pair_inequality.cpp`: the range starts at the double 0.02, which is larger than 0.02 by 4.2e-19.
Old: `for(double k1=0.02;k1<top;)` New: `for(double k1=dn(0.02);k1<top;)`
I ran the changed program: again 6532 intervals and 375623 boxes, so no number in the paper changes.

**5. (cosmetic)** `code/check_su3.py`, second line. Old: `coefficients (6.5)` New: `coefficients (6.4)`

## 3. Checks made, section by section
**Section 2 (l. 142-185), derived again.** (2.1): divergence theorem on {<x,u> > t}, sign correct; (2.2): the other half gives -a(u,0). Jacobian of the projection of n^perp to F: det(1 - N_F N_F^T) = 1-|N_F|^2 = |N|^2, so |N| (also for F = {0}). Boundary of a slice over an interior point y = slice of the boundary; uniqueness of the normal of K_y by extension of supporting planes: correct. Lemma (slices) (b): radial map bi-Lipschitz; {x = 0} has dimension d-e < d-1 because e >= 2. (c) correct (S(E) connected for e >= 2). Lemma (even): correct.
**Section 3 (l. 187-253), derived again.** (i) Sard, dimensions correct. (ii) rank bound dim H + max dim Gs = dim E - 1. (iii) used in Lemma (chamber)(b) inside the open chamber: correct. Lemma (chamber): sign of the reflection inequality, uniqueness of the maximizer (eta - w eta is a nonzero nonnegative combination of inner normals), density argument: correct. Lemma (test): factor 2c_0/varpi recomputed; the integrand vanishes for N = 0; mollification keeps evenness, homogeneity and the Lipschitz bound; dominated convergence is justified. Theorem 1.1: existence of a regular xi in Sigma follows from (ii); integrand G-invariant; c_0 = 0; conclusion correct. No gap found.

**Section 4 (l. 255-367), derived again.** q, q' orthonormal; entries, det x(theta) = -sin(3 theta)/(3 sqrt6), root formulas, w_0: recomputed, correct. Lemma (angles): commutator argument valid also for F = R (skew-symmetric matrices). (4.5) nonnegative; averaging gives |N| W(theta,theta';eps,t/|x|) with the SAME g for x and N. (4.7): needs no atoms and E Y = 0, both given. Lemma (measure): product of roots = cos(3 theta)/sqrt2, density <= 2 rho^n, n = 3m+1 >= 4, constants uniform in y: correct. Proof of Theorem 1.2 from the proposition: homogeneity used correctly when tau_j = t_j/|x|; minorant C kappa^{-3/2}(1+|x|^{-2}) integrable for m = 1, 2; Step 2: usc of A_K, uniqueness of the maximum at q; Step 3: eps_* = 0 excluded by c > 0; the case D = infinity is consistent. Only directions u_eps near q are used. No gap found.

**Section 5 (l. 369-441), derived again.** Critical values cos(theta - k pi/3), nonzero for |theta| < pi/6. Parity under g -> g w_0. All derivatives of R and W recomputed: d_tau^2 W = cos(a)A - sin(a)A', d_eps d_tau W = sin(a) Psi', D as in (5.6), d_eps^2 f = 2 E[X_1^2 delta] - E|X_0|. Lemma (evenY) correct (one even gets eps^2/4). No error.
**Section 6 (l. 442-499), derived again by hand.** (6.1): constant 4 from 2!/(Delta Delta') with Delta = cos(3 theta)/sqrt2; signs of the six permutations. A = 1/cos, Psi = -tan/2, E|X|, mu, 2h = 9 mu - (8/3) cos; c, b, D, sin^2(alpha) identity, ratio 4/9: all correct. Walls: theta -> pi/3 - theta sends vartheta_k to vartheta_{1-k} and flips the sign; f is C^2 in eps up to the wall; gradient 0 there because f is even in eps. (Q3): third derivatives of U Lipschitz, all (eps,tau)-derivatives of order <= 3 are O(kappa); the three terms and the bound C/kappa are correct; the case |tau| >= 1 is trivial. No error.

**Section 7 (l. 500-589).** Derived by hand: (7.1), the density (7.2) (normalization 8*(1/4)/(4 pi) = 1/(2 pi)), C_0, the four products in (7.3), Legendre relation (7.4), (7.5) with the moduli k, k', all equations (7.7), variation of constants, wall lemma (hyperbolic region of measure ~ s log(1/s); case eps_* = 0; transfer to theta' = -pi/6 by (4.7): c even, b odd). Own program (`n110_paper_symmetry_audit2_code/check_sec7.py`): both polynomial identities = 0 symbolically; eight relations at three angles with residuals < 2e-29; Monte Carlo with 4 million rotations at theta = 0.3 agrees with mu, A, Psi, Xi. No error.
**Section 8 (l. 590-679), derived again.** D_ij X = 2(x_i-x_j)M_ij; formula for d_eps^2 R; sign in the integration by parts; Lemma (gradient): order of the constants c_4, c_1, then kappa_1 is consistent; (8.4), (8.5), B^2; conditional density 2/(pi delta_0 B)(1-s^2)^{-1/2}; monotonicity of s in l_2 also shows that {|s| < 1} is an interval; final integral <= (C/kappa)log(2/kappa). The constants r_0, c_5 are independent of kappa. No error.

**Section 9 (l. 680-855), derived again by hand.** (9.1), (9.2); mu_0 = 2/(sqrt3 pi); Lemma 9.3 (a)-(d) including delta(2A-delta) = 3A mu - 3/pi^2, both formulas (9.4), the contradiction argument for eta > 0; N_c for both signs of alpha; the case alpha > 0 (0.2217 > 0.1622; 0.1706 > 0.1622); substitution s = pi/6-t; Lemma 9.8 with (9.9): csc^2 series, 13/30, 4/pi^2+5/18 = 0.6831 < 0.866, the three integrals and T. Part (i): k'^2 <= 0.02309, 1.01175 <= 1.012, 0.18823 <= 0.1883, 14.0146 <= 14.02. (ii): 0.14132 <= 0.1414, 0.000399 <= 0.0004, eta <= 0.00097, delta <= 0.55224, 0.15619, 0.14105, 0.0363 <= 0.037. (iii): 0.36056 <= 0.361, v <= -0.389a. (iv): 2.6/sqrt3 = 1.5011 >= 1.5, sum 2.63 <= 2.65, factor 4/9 on both sides. (v): 3.2644 <= 3.27, 0.13082 <= 0.1309, 0.42804 <= 0.43, 2.58263 >= 2.58, 6.54077 >= 6.54. (vi): 1.65399 <= 1.654, 0.06704 <= 0.068, 1.0433, 0.6288, 0.13325, 0.003216, 0.6412, 0.3695: all correct. Remark at the end (quotient -> 1): confirmed from the leading terms, (2/3)mu_0 delta_* = mu_0^2. No error.

**Section 10 (l. 856-874).** Lemma 10.1 derived again: <X gamma, gamma'> constant because <X gamma', gamma'> = 0 and <X gamma, gamma> = 0; shortest geodesic argument correct; transitive case needs S(E) connected (dim E >= 3). j = 1: level sets are SO(E_2)-orbits, dim E_2 >= 2; j even: -x in the orbit; j = 3: spectrum determined by tr x^2, tr x^3. **One step is asserted without reason** (l. 868): that ALL level sets, also the two focal ones, are single orbits of Gamma_0. True (the normal exponential map of one orbit is equivariant and onto each level set), but needed for "-x in Gamma_0 x for all x"; see change list.
**Section 11 (l. 876-882).** (3): irreducible crystallographic types without -1 are A_n (n >= 2), D_n (n odd, n >= 5, D_3 = A_3), E_6: correct.

## 4. Programs (all read line by line and run in a copy)
- `verify_bulk.py` (python-flint 0.9.0): formulas = (7.3), Lemma 9.8, (9.10); parameter m = k^2 for Arb correct; radius +1e-15 covers the float rounding; a-range [0, pi/3-kappa] covered (margins 1.1e-14, 1.2e-14 checked with 60 digits). Result: 4083 intervals, 204663+2269+12571 = 219503 boxes, as printed in the paper.
- `pair_inequality.cpp` (g++ -O2): interval operations rounded outward; library functions with 4.5 ulp margin; AGM bounds for K and K-E with the correct pairing (m.l with m1.h); k'^2 = 2t/(sqrt3+t) correct; F intersected from two formulas. Result: 6532 intervals, 283273+54288+38062 = 375623 boxes, as printed. **Defect (minor):** the first interval starts at the double 0.02 = 0.02 + 4.16e-19, so the numbers in (0.02, 0.02+4.2e-19) are not covered by this program (they are covered by the other one, and kappa <= 0.02 by hand). See change list.
- Own scan (`scan_margin.py`, floating point): minimum of the quotient of the two sides of (9.10) with the best i: 1.0359 at kappa = 0.02, a = 1.027. "At least 3.5 percent" is correct.
- `check_identities.py`: all zero. `check_su3.py`, `check_expansion.py` with `loc.py`: agree with (6.4), (7.8) within the expected discretization error. `check_other_groups.py`: reproduces the output file.

## 5. Quotations, credits, sheet N110
- **Opened and compared:** ANRY23 (authors' preprint, p. 22, Problem 1) and NRZ13 (arXiv version, p. 2): both quotations are verbatim. GRYZ12, Section 4 (p. 16): Bonnesen's question for n >= 3 and "Problem 8.9(ii)": correct.
- **Companion papers (repository):** CPMS Theorems 1, 3, 4, Section 8 and (8.2); CS Theorems A, D; RAP Theorem 1.4: numbers and contents are described correctly.
- **Not opened by me:** Dad85 (the publisher's page asked for a browser check), so "Proposition 6 and the remark after it" is NOT confirmed; PT88, Hum90, Roc70, Gro96, Sch14, Mun80, Mun81, Car39, IZ80, HC57, Bon26, RYZ12, NRZ14, Gar06, Gar26, Joh17. For Bon26 (p. 271), RYZ12 and Gar26 (p. 37) the paper agrees with the sheet.
- **Sheet N110:** item (ix), its consequence, the header and "Still open" agree with Theorems 1.1, 1.2, 1.4 and with Section 11; the case F = {0}, dim E = 14, 26 is referred to (vi) there and to [N110] in the paper, consistently. Only change 3(c).
- **Formal points:** compiled three times: 19 pages, no warnings, no undefined references; pdfauthor and first page correct; acknowledgments sentence present; no other company or product names; no e-mail addresses.

## 6. Optional improvements
1. Proof of Theorem 1.1: say why a regular xi in Sigma exists (by (ii), almost every orbit is regular, and it meets Sigma).
2. After Theorem 1.1: Aleksandrov's theorem covers F = {0} only for constant P_K, not for constant P_K-M_K; "The main new case is" would be more exact.
3. Dad85: confirm the locator, or quote only PT88 for the reflection group W. If Proposition 6 rests on the classification, "not this classification" in Section 1.2 needs PT88 as the source.
4. Section 9, first lines: mention that c and D do not change and b changes its sign under (theta,theta') -> (-theta,-theta').
5. Lemma 9.11: the smallest margin is 3.59 percent, at kappa = 0.02, a = 1.027 (own scan).

**Own programs** (`n110_paper_symmetry_audit2_code/`): `check_sec7.py`, `scan_margin.py`, `test_q3.py` (attempt to refute (Q3): the negative part grows more slowly than 1/kappa for kappa from 0.2 to 0.0125; not a proof), with outputs.
