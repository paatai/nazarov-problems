Curated by Paata Ivanisvili

# Hostile audit A — target `cauchy-pv-zero-density` (N054)

Object audited: `targets/cauchy-pv-zero-density/constructor_A.md`, md5 aa9c4303c6a252d5848c6f7918e52070 (checked 14:07 and 14:39 PT); code
`code_A/`; sheet `problems/N054-*/problem.tex`. Not opened: `AUDIT.md`, `blind_statements_A.md`, `blind_reconstruction_A.md`, `code_blind_A/`.
Own code: `code_audit_A/` (README there). Date: 21 December 2026.

**OVERALL VERDICT: VALID WITH FIXES.** I found no mathematical error. Every statement is correct as written, and every proof closes. The fixes
F1–F6 change credits and wording only. One credit is substantial: the log identity and the strategy of Theorem 1 come from the work of Carleson
(1985) and of Jones and Wolff (1988) on harmonic measure. The report does not cite them.

| Claim | Verdict | Note |
|---|---|---|
| Lemma 1 (log identity and lower bound) | VALID | re-derived twice (§2.1); credit must change (F1, F2, F4) |
| Lemma 2 (regularization) | VALID | every constant re-derived (§2.2) |
| Theorem 1 | VALID | Step 1 and Step 2 (§2.3); novelty only for the singular part (F3) |
| Theorem 2 | VALID | Tolsa's Theorem 1.1 is quoted with its exact hypotheses (§2.4) |
| Theorem 2' | VALID | both directions (§2.5) |
| Corollary | VALID | §2.6 |
| Corollary 2 | VALID | §2.6 |
| Theorem 3 | VALID | both directions, parametrization, uniqueness (§2.7); "compactly supported" is redundant (R1) |
| Literature, §8 | VALID WITH FIXES | F1–F4 |
| Sheet text, §10 | VALID WITH FIXES | F6; patch `code_audit_A/n054_sheet.diff` |

## 1. Fixes (all minor; the replacement text is exact)

**F1 (§8, "Verdicts", Lemma 1).** Replace the sentence that begins "Lemma 1 (identity and inequality): NEW AS FAR AS WE CAN TELL" and ends
"(compare Christiansen, arXiv:1104.1915, (4.2))." by

> Lemma 1: the identity is not new in kind. For Green's functions it is the formula (1/2pi) int dG/dn log(dG/dn) ds = gamma + sum_j G(z_j), z_j
> the critical points of G, of Carleson (Ann. Acad. Sci. Fenn. Ser. A I Math. 10 (1985), 113-123) and Jones-Wolff (Acta Math. 161 (1988),
> 131-144, (0.1)); for finite-gap subsets of the line it is a classical relation from the theory of Parreau-Widom sets (compare Christiansen,
> arXiv:1104.1915, (4.2)). For general U it is the identity (1.6) of Alessandrini-Magnanini for Laplacian(log|grad U|), integrated against U.
> Jones and Wolff (Lemma 3.1) also bound their integral from below by counting components of level sets. The lower bound for arbitrary smooth
> positive nu: NEW AS FAR AS WE CAN TELL.

**F2 (§8, "Credit").** Replace "The use of the absence of maxima to get a one-sided bound, and its application to the Cauchy transform, are what
we did not find." by

> The strategy of Theorem 1 is that of Jones and Wolff for harmonic measure: regularize, bound the log integral from below by counting components
> of level sets, and conclude that little mass lives where the gradient is small. What we did not find is the lower bound for arbitrary positive
> nu and its use for principal values.

**F3 (§7, bullet "Compared with Tolsa-Verdera (2006)").** Append

> For every complex mu the set {C(mu) = 0} is null for the part of mu that is absolutely continuous with respect to area
> (Melnikov-Poltoratski-Volberg, Corollary 4.4; see also Ambrosio-Ponce-Rodiac, Rev. Mat. Iberoam. 36 (2020), 2033-2072, Theorem 1.1). So the
> new part of Theorem 1 is the singular part of mu.

**F4 (introduction).** Replace "The new tool for Theorem 1 is an exact identity (Lemma 1)" by "The main tool for Theorem 1 is an exact identity
(Lemma 1), which extends the formula of Carleson and of Jones and Wolff for Green's functions,".

**F5 (§7, last bullet).** Positivity enters twice, not once. Replace "Positivity of rho is used only in Lemma 1, Claims B and C (sign of the
trace, maximum principle);" by "Positivity is used in Lemma 1, Claims B and C (sign of the trace, maximum principle), and in (5.2) (the set
{Phi <= s/4} has nu_s-measure at least mu(W), and log|C nu_s| is bounded above on the rest);".

**F6 (sheet).** Use `code_audit_A/n054_sheet.diff` instead of the text of §10. Changes against §10:
(a) the credits of F1–F3; (b) the mass is spread "by a smooth radial bump", not "uniformly" (Lemma 1 needs a smooth density); (c) "U is its
logarithmic potential" is said only for compactly supported mu; (d) Corollary 2 is a separate item (4); (e) Section 2 of the sheet records
Corollary 4.4 of Melnikov-Poltoratski-Volberg; (f) Section 2 of the sheet says that Tolsa's ICM 2026 survey "does not mention the problem". That is
not accurate. The survey (arXiv:2607.16457, after Question 4.10) says that Melnikov, Poltoratski and Volberg "study the measures mu in R^d such
that the Cauchy transform of mu vanishes mu-a.e. in the principal value sense". It gives no result.

Optional remarks (no action needed):
* **R1.** In Theorem 3 the words "compactly supported" can be dropped. Let nu >= 0 satisfy (ii), m = nu(C) > 0. Then
  R^{-1} int_{R<|z|<2R} |C nu - m/z| dA -> 0, so z^2 P/Q -> m^2 at infinity, and P/Q has a holomorphic root g = m/z + ... near infinity. There
  C nu = g(2 1_E - 1), and {R<|z|<2R} minus E has relative area o(1). In the coordinate zeta = (1/m) int g dz, positivity of
  nu = (2/pi) g dbar(1_E) says that 1_E is a nondecreasing function of Re zeta = log|z| + O(1/|z|). So E is full near infinity, and nu = 0 there.
* **R2.** Claim A holds for finitely many critical points, possibly degenerate: int log|C nu| dnu = - sum_k I(z_k) U(z_k) + m log m - m, I the index.
  This is (1.6) of Alessandrini-Magnanini integrated against U.
* **R3.** Lemma 1 gives a quantitative form of Theorem 1: if nu is as in Lemma 1, supp nu in B(0,R), S = sup|C nu| and 0 < delta < 1, then
  nu{|C nu| <= delta} <= m (log^+ S + log^+(2eR/m)) / log(1/delta).
* **R4.** "Holomorphic" in Theorem 1 cannot be replaced by "real analytic": for area measure on the unit disc C(mu)(z) = pi conj(z) in the disc.

## 2. What I checked by hand

### 2.1 Lemma 1
*Claim A, first route.* I redid Green's identity with all terms. At a zero with alpha = df, beta = dbar f = pi rho the small circle gives
-(1/2) U rho J with J = int_0^{2pi} dt/(alpha e^{2it} + beta), which is 2pi/beta if beta > |alpha| and 0 if beta < |alpha|. So each minimum
contributes -4pi U(z_j) to int U Lap log|f|, each saddle 0. The term -int U d_n log|f| gives +2pi U(z_j) for both types. The circle |z| = R gives
2pi m log m: the terms m log R cancel. The sum is Claim A. A saddle with rho(z_j) = 0 is covered (beta = 0, J = 0).
*Second route.* (1.6) of Alessandrini-Magnanini reads Lap v - div(Lap u grad u/|grad u|^2) = -2pi sum I(z_k) delta_{z_k}, v = log|grad u|. Test with
u = U on a large disc. The divergence term gives -int Lap U = -2pi m, the boundary gives 2pi m log m, the point masses give -2pi sum I(z_k) U(z_k).
This is Claim A again, with the same constants.
*Special cases.* (i) Radial nu: both sides are m log m - m - U(0). (ii) n unit charges smeared over tiny discs around the zeros of a polynomial p:
the identity becomes sum_j log|p'(z_j)| = n log n + sum_{p'(c)=0} log|p(c)|, the classical discriminant formula. (iii) A thin layer around the equilibrium measure of
a finitely connected set: it becomes the Carleson–Jones–Wolff formula. All constants agree.
*Claim B.* det D^2U = beta^2 - |alpha|^2, trace 2 beta. Correct.
*Claim C.* I checked: regular levels, finiteness of the number of components, disjoint closures of the components, the argument that a bounded
component H of the complement of K would carry an interior maximum of U, Poincaré–Hopf with an outward field, and the summation formula with
#M - #S = 1. N(t) >= 1 for every regular t > min U is all that is needed.
*General case.* The three fields g_i span C over R at every point, including the points p_i. So (z,t) -> f_t(z) is a submersion in t, and for a.e.
t all zeros of f_t are nondegenerate. The limit t -> 0 uses min U_{nu_t} -> min U, uniform convergence of f_t, and Fatou for (L - log|f_t|) rho_t >= 0. The direction
of Fatou's inequality is the right one: int log|f| dnu >= limsup.

### 2.2 Lemma 2
Mass, support in B(0,2R) and smoothness are correct (R >= 1, s <= 1). The kernel identity k_a(z) = P(|z-a|/r(a))/(z-a) gives (4.2). Far part: r(a) <= (5/16)|a-y| <
(3/4)|a-y| <= |z-a|, so the smearing is invisible, and the tail integral is (8/3) int_4^infty v^{-2} eta(vd) dv. Near part: this is where a hostile
mu could concentrate near points outside W. It cannot hurt: if |a-z| <= d/2, then r(a) >= d/8 because Phi is 1-Lipschitz, so |k_a(z)| <= 8 a_chi/d wherever the mass is;
the total mass there is at most mu(B(y,4d)) <= 4d eta(4d). omega does not depend on s. (4.1) follows from Egorov: on W the suprema over
0 < t <= s are finite, nondecreasing in s, and tend to 0; for t > 1/n they are at most n mu(C). It holds for all s > 0 and all y in W.

### 2.3 Theorem 1
*Step 1.* nu_s has mass m and support in B(0,2R), so (5.1) is uniform in s. {Phi <= s/4} has nu_s-measure at least mu(W), and there |C nu_s| <= omega(5s/4).
So (5.2) tends to -infinity. Contradiction. Nothing else is used.
*Step 2.* The harmonic measure of the exterior of the disc reproduces 1/(z-w) for |w| > R > |z|, because zeta -> 1/(z-zeta) is harmonic there and vanishes at
infinity. The Fourier coefficients of g give C sigma_3 = -h; the constant max|g| makes sigma_3 positive and does not change C sigma_3 in the disc. For eps < R - |z| one has
C_eps mu'(z) = C_eps mu(z) - h(z). Correct.
*Measurability.* Right-continuity in the radius reduces all suprema to rational radii. Correct.

### 2.4 Theorem 2
I read Tolsa's paper in the author's version (cx5.ps on his page). Theorem 1.1: "Let mu be a finite Radon measure on the complex plane and set E = {z in supp(mu) : C_* mu(z) < infinity}.
Then mu|E can be decomposed as mu|E = mu_d + mu_r + mu_0", with the three parts as quoted; mu is positive by the first lines of the paper; the sigma_i
"are measures with finite curvature such that Theta_{sigma_i}(z) = 0 for sigma_i-a.e. z". The report quotes this correctly. All parts are positive,
so sigma_i <= mu. If sigma = q mu, then sigma(B)/mu(B) -> q > 0 at sigma-a.e. point (Besicovitch), so zero density of sigma gives zero density of mu there.
Existence of the principal value gives C_* mu < infinity. The remark on countably many values uses Theorem 1 with constant h. Correct.

### 2.5 Theorem 2'
(a) => (b): the blow-up is correct. The tail beyond radius T is C_{rT} mu(x) + O(M_x/T); the inner part converges in L^1 because 1/zeta is in L^1_loc and the masses are
bounded; the limit integral is -i pi sgn(v) conj(tau). So V_± = ± pi g n. (b) => (a): the mean of the limit field over each circle is conj(V_+ + V_-)/2 = 0, C_t mu(x) is the circular
mean for a.e. t, and the density bound controls the gaps between good radii. The example dx on [0,1] is right.

### 2.6 Corollary and Corollary 2
The examples in (a) follow from Theorem 6.2 of Mattila's book and differentiation. (b) is immediate. In Corollary 2 the function (h(z)-h(w))/(z-w) is
bounded on D x D because h' is bounded on the disc D. The truncations converge because mu has no atoms. So C(mu) = H with H holomorphic in D, and Theorem 1 applies with U = D.

### 2.7 Theorem 3
(i) => (ii): the symmetrization (7.2) is right; the local L^{1/2} bound gives a normal family; the bound |z-a|^2|G| -> 0 uses nu({a}) = 0; the
degree count is right. (ii) => (i): (7.3) holds for a.e. radius, and right-continuity gives all radii for C_*. De Giorgi's theorem applies to {C nu = g}. The passage from good
radii to all radii is right. Parametrization: the difference s - C nu is entire with vanishing means at infinity, and the exclusion of atoms is right.
Uniqueness for positive nu: grad u . grad v = 0 and (u-c)^+ in W^{1,3} with compact support is an admissible test function, since grad v is in L^3_loc.
Correct, and different from the source. *Sources:* Lemma 5.5 of Martinez-Finkelshtein–Rakhmanov (arXiv:0902.0193v3) says: a finite signed
mu with (C^mu + r)^2 = R a.e. "is supported on a union of analytic arcs, that are trajectories of the quadratic differential -R(z)dz^2, with possible mass
points at A", and if the poles of r are simple with real residues, "the number of connected components of supp(mu) is finite". With r = 0 it applies. Uniqueness for
positive mu is their Proposition 5.23.

## 3. Attempts to break Theorem 1

1. *Absolutely continuous part plus an outer measure.* C(mu) - h has dbar-derivative pi rho. On a set of positive area where it vanishes the
   approximate derivative is 0, so rho = 0 there. This is the known case.
2. *Cantor measures of dimension s in (1,2).* Here C(mu) is continuous. If K is totally disconnected, polynomials approximate -C(mu) uniformly on K
   (Lavrentiev), and Step 2 turns them into positive measures on a circle. So there are positive measures mu + sigma_n whose field tends to 0 uniformly on K. They do not
   contradict Theorem 1: the mass of sigma_n must blow up (R3). The scripts `near_counterexample.py` and `adversary_nnls.py` show this. An optimized
   outer mass of about 2000 lowers the median field on a set of mass 1 only from about 1.6 to about 0.9.
3. *Dimension 1 with vanishing density* (Cantor sets with densities theta_n -> 0, sum theta_n^2 < infinity). The truncations behave like a random
   series with independent steps of size theta_n. Such a series has a continuous distribution, so every constant value is taken on a null set. This agrees with
   Theorem 1.
4. *Equilibrium measures.* U is constant on the set, so this is the most dangerous class. Wolff (Ark. Mat. 31 (1993), 137–172) proved that planar harmonic measure lives on a set of
   sigma-finite length. So its points of zero linear density form a null set, and equilibrium measures give no counterexample.
5. *Point masses that accumulate at the good set.* They are smeared at a scale comparable to their distance to W. The near part of Lemma 2 sees only
   their total mass in B(y,4d).
6. *Signed measures.* Claim A persists, the lower bound fails (`check_lemma1.py`, last four lines). So the method does not extend to signed measures; the report does not claim this.

## 4. What I checked by computer (evidence only)

* Lemma 1: 16 positive configurations of C^2 bumps, up to 13 minima and 12 saddles, up to 6 saddles inside the support. Left and right side agree to 8e-6 or better;
  the index sum is 1; n_M(t) - n_S(t) >= 1 at every level; the lower bound holds. Radial and ring cases give equality. A pair with a degenerate critical point gives
  equality to 3e-9 and is the limit of its perturbations.
* Lemma 2: 160000 random pairs (z,s) for 40 atomic measures with strong concentration near W; the largest ratio to the bound is 0.52.
* Theorems 2' and 3: on the star {z^3 in [0,1]} and on a complex solution (segment and circle) C_eps decreases linearly in eps; the one-sided limits are
  ± pi g n.
* `code_A/check_log_identity.py`: rerun from a copy; the output is reproduced digit by digit.

## 5. Novelty

I searched arXiv and the web. I checked the titles of the works that cite Tolsa–Verdera, Melnikov–Poltoratski–Volberg, Tolsa 2007, Sandier–Serfaty 2003, Rodiac 2019, Carleson 1985,
Jones–Wolff 1988 (100 of 115) and Alessandrini–Magnanini 1992 (OpenAlex, December 2026). I read the relevant parts of all papers quoted below, except Král 1983 and Gardiner–Sjödin 2020
(quoted from arXiv:2109.10842, Section 4) and Wolff 1993 (quoted from arXiv:1809.08026).

* **Log identity: known in kind.** Carleson 1985, p. 121, for Green's function g of a Cantor region: "(1/2pi) int_{Gamma_n} (dg/dn) log|grad g| ds = sum_(n) g(zeta_nu) + Const. where zeta_nu are the
  critical points of g". Jones–Wolff 1988, (0.1): "(1/2pi) int (dG/dn) log(dG/dn) ds = gamma + sum_{grad G(z_j)=0} G(z_j)"; "The point is that the right side is explicitly bounded from below". Their
  Lemma 3.1 proves I(Gamma) >= -log 2 through sum_j G(rho_j) = int_0^infty (n(c) - 1) dc, n(c) the number of components of {G = c}. This is the
  mechanism of Claim C. See also Cufí–Tolsa–Verdera, arXiv:1809.08026. Alessandrini–Magnanini 1992, Theorem 1.2, (1.6), is the pointwise form for every C^2 function. **The lower
  bound for arbitrary positive densities: new as far as I can tell.**
* **Theorem 1: new as far as I can tell, for the singular part of mu.** For the absolutely continuous part it is known, also for complex mu: Tolsa–Verdera, Theorem 1;
  Melnikov–Poltoratski–Volberg, Corollary 4.4: "The set E = {C^mu = 0} has measure zero with respect to the absolutely continuous component of mu";
  Ambrosio–Ponce–Rodiac, Theorem 1.1: (Lap u)_a = 0 a.e. on {grad u = e}, in every dimension. For continuous C(mu) only the weaker uniqueness statement was known: maximum principle (Tolsa–Verdera, p. 480); a C^1
  function that is harmonic off its critical set is harmonic (Král 1983; Gardiner–Sjödin, Math. Bohem. 145 (2020), 71–73). The strategy is that of Jones–Wolff.
* **Theorem 2, first statement of Corollary 2: new as far as I can tell.** Jones–Poltoratski 2004, Corollary 1.5, needs positive lower density. Tolsa 2007 leaves exactly the part of zero density.
* **Theorem 2':** a reformulation. For critical measures the two conditions are Lemma 5.14 of Martinez-Finkelshtein–Rakhmanov.
* **Theorem 3:** close to known results. Melnikov–Poltoratski–Volberg, Theorem 2.2 and Section 3; Martinez-Finkelshtein–Rakhmanov, Theorem 5.1, Lemma 5.5, Proposition 5.23;
  Rodiac 2016 (SIAM J. Math. Anal. 48, 2495–2531): the support is locally a union of smooth curves if Lap h = mu in H^{-1} and the stress tensor is divergence-free in the sense
  of distributions.
* *Recent, no overlap:* Li, arXiv:2609.27133 (singular continuous parts of measures on the line that are reflectionless a.e. with respect to length); Chen–Liu–Liu, arXiv:2609.32179 (Riesz transforms, BMO sense);
  Peszek–Rodiac, arXiv:2404.13433 (criticality of limits of vortex systems).

## 6. Sheet patch

`code_audit_A/n054_sheet.diff` applies with `patch -p1` from the repository root (tested on a fresh copy). The patched sheet compiles: three runs of pdflatex, 5 pages, no error, no
undefined reference, no overfull or underfull box. I looked at all pages. The new section contains the disclosure sentence once and the line "Audit record". The status line assumes that the
blind reconstruction also ends with VALID; the coordinator must check this before applying the patch.

The coordinator applied this patch at 14:42 PT (commit be1a9e38). I checked that the pre-patch sheet plus the patch equals the committed sheet. F1–F5 concern `constructor_A.md`, which the sheet
cites for the full proofs; they are still to be applied there.

Finished: 14:44 PT.
