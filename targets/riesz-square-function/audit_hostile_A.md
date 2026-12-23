Curated by Paata Ivanisvili

# Hostile audit A: the s-Riesz transform as a sum of square functions (N041, N045, N046, N050, N056, N037)

Audited files: `constructor_A.md` (md5 267d8152812c8b2f0ca3ec6e19e51d28) and `constructor_A2.md` (md5 304690596c789f0bf0359966102f2e5d).
Work: Monday 21 December 2026, 21:45–23:45 PT. No `blind_*` or `code_blind_*` file was opened. Notation as in `constructor_A.md`. Scripts and outputs: `code_audit_A/`.

---

# 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (good pairs = condition (G); all s if d <= 11; min(s,d-s) <= 3 for every d) | **VALID**. Proved by hand for all l and all tau; no intervals and no numerics are used |
| Theorem 2: (a) identity, (b) multiplier, (c) sign and size, (d) failure for bad pairs | **VALID**. The multiplier was recomputed by a different method, agreement to 20 digits or more |
| Theorem 2' (truncated identity for measures with growth; positivity of Q_{x,delta}) | **VALID** |
| Theorem 3 (square functions bounded by the Riesz transform) | **VALID** |
| Theorem 4 (a)–(d) (Wolff energy, s not an integer, good pairs) | **VALID**, self-contained |
| Theorem 5 (a), (c) (integer s, good pairs) | **VALID** (published theorems used with their exact hypotheses) |
| Theorem 5 (b) (finite H^n measure) | **VALID**; use Lemma A.4 in the last step |
| Theorem 6, Corollary 7 | **VALID** |
| Proposition A.1 (upper bound, two-sided estimate) | **VALID** |
| Proposition A.2 (exact identity for finite Wolff energy) | **VALID** |
| Lemma A.4 (positive lower density) | **VALID**. The quotation of Edelen–Naber–Valtorta, Theorem 2.11 U), is correct |
| Section C, LaTeX of the six sheets | **VALID WITH FIXES** (small additions, Section 6) |
| Novelty | New as far as I can tell, except the points listed in Section 8 |

The results are complete answers only for good pairs. For d >= 12 and s_d < s < d - s_d nothing is proved. Section 7 gives numerical evidence that this gap can be closed at least up to d = 22 by a small change of the kernel.

# 1. Required fixes

1. *Credit (N041).* The device "fix a centre, use the Mellin transform and spherical harmonics, find that a quadratic form with the Riesz transform is positive" is not new as a technique: P. Balodis, A. Córdoba, *An inequality for Riesz transforms implying blow-up for some nonlinear and nonlocal transport equations*, Adv. Math. 214 (2007), no. 1, 1–39, DOI 10.1016/j.aim.2006.07.021. Their form is different and contains no measure. Add one sentence and the reference.
2. *Credit (N046, N050).* Mayboroda and Volberg (C. R. Math. Acad. Sci. Paris 347 (2009), 1051–1056, arXiv:0906.2664) wrote that the problem of Guy David is "essentially reduced to the passage from (6) to (4)", from bounded truncations to a finite square function. Theorem 3 is an L^2 form of this passage. Say so.
3. *8.3 of the main file.* Replace [AT15, Theorem 7.1] by Lemma A.4 (as said in Section D of the second file).
4. *N041, wording.* "(… Farag for integer s, also for other powers)": say "in every L^k norm"; as written it can be read as "for non-integer s", which Farag did not treat (Mateu–Prat–Verdera did).
5. *N037, wording.* In (b) and (c) write "if and only if, for some constant C, …".
6. *N046, status.* Keep "UNCLEAR" as literature status and keep the sentence on the preprint.
7. *"Open" and "what remains".* Every headline "solved" must be followed by its range. "Open" for the other pairs means: open in the literature and not reached by this kernel. Theorem 2(d) shows that this kernel fails there; it is no evidence against the conjectures (see also Section 7).

None of these touches a proof. I found no error in a proof.

---

# 2. The identity and the multipliers (attack points 1 and 2)

**2.1. Antisymmetry and convergence.** For real rho in L^1 ∩ L^infinity every separate term of B_x is absolutely integrable with respect to |mu|^3 (s < d at the singularities, the mean value theorem for the two difference terms). The first term changes sign under x <-> y (p fixed, q <-> r), the second one under x <-> z. So (a) holds with the factor 2(s-1). Correct.

**2.2. General measures.** No principal value is used anywhere. ∫|R^s mu|^2 dmu appears only for bounded densities or as ∫|R^s_delta nu|^2 dnu with a sharp truncation. In 5.2 the set U = {p,q,r > delta} is invariant under permutations, there all terms are bounded and the antisymmetric terms integrate to 0.
What remains is the set E = {p,q > delta, r <= delta}, where 1/2 <= p/q <= 2, and both kernels integrate to at most C Lambda^2 nu(R^d) by growth alone (this needs |B_x| <= C p^{-s-1} r^{1-s} near the diagonal, (4.2), and s-1 < s). Correct for all 1 < s < d.
Theorem 3, Theorem 4(a) and the first half of Theorem 5(c) need only liminf ∫|R^s_eps mu|^2 dmu < infinity for the single measure mu (testing on mu alone). The operator norm enters only through the restrictions mu|_Q and through 6.5.

**2.3. The multiplier by another method.** With U = |.|^{1-s} * mu the form is Q_0 = 2∫|y|^{-s-1}[U(y)-U(0)-y.grad U(y)]dmu(y). Expand |y-z|^{1-s} in powers of |y|/|z| (Funk–Hecke coefficients of |rho w - w'|^{1-s}):

    a_j = |S| ((s-1)/2)_l/(d/2)_l * (l+(s-1)/2)_j ((s+1-d)/2)_j / ( (l+d/2)_j j! ),

apply 1 - rho d/drho, subtract the value at 0, use the homogeneity for |y| > |z| and integrate term by term. For all l >= 0 this gives, without Hecke's identity and without analytic continuation,

    (2.3)   b_l(tau) = (tau^2/pi) Σ_{j>=0} a_j [ 1/((l+2j-1)^2+tau^2) - 1/((l+2j+s)^2+tau^2) ].

It agrees with c(s,d) tau Im k_l(tau) at 1920 points: 40 pairs (s,d) (among them s = 1.0001, 1.01, d - 0.001, d - 0.01, integer s, (11/2,11), (5,12), (4,15), (6,12), (4,16), (15,30)), l in {0,1,2,3,7,20}, tau from 1e-6 to 30; largest relative difference 4e-20 (`aud1_multiplier.py`). So the constant c(s,d), the subtraction for l = 0 and the cancelled pole for l = 1 are right.
For s >= d-1 all a_j are >= 0 and the sign is visible term by term; for s = d-1 only j = 0 remains (Weiss). For s < d-1 the coefficients with j >= 1 have changing signs, and positivity needs the argument of Section 3.
Limits: b_1(0) = 2c Γ((1+s)/2)/[Γ((1+d-s)/2)Γ((d+2)/2)]; b_l(tau) tau^{d+1-s} -> 2c MN 2^{d+1-s}, M = (s+1)/2, N = (d-s+1)/2. Both checked.

**2.4. Positivity.** I checked 3.1–3.8 line by line.
- theta_l > 0: the four arguments are a+M, a+N, a, a+M+N with a = (l-1)/2 >= -1/2 and M > 1, so |u+n| < |u+n+M| in the series. Correct, also for l = 0, where a < 0.
- (3.3): A(a) = A(a+2) - T(a) - T(a+1); for l = 0, T(-1/2)+T(1/2) = pi. Correct.
- Lemma 3.4 and the chain in 3.5: Chebyshev's inequality for the weights (u+n)^{-2}, with 1/g(v) = (1+c/v)^2+eta^2/v^2. Correct; the last inequality is strict. So (G), which is the condition for l = 0 and tau -> 0, implies E_l(eta) > 0 for all l and eta.
- 3.6 (necessity), 3.7: g(11) = 4 log 2 - pi + 199/420 = 0.1048..., g(12) = -0.01616...; both are elementary. Integer cases recomputed.
- The case of equality in (G) in 4.7 (Taylor expansion of A' to order eta^3, monotonicity of Psi'''/Psi') is correct. It never occurs for integers.
- Numerical control (30 digits, arguments computed from the product formula and from log Γ): 250 random pairs with real d < 60, no mismatch with (G); s_12 = 5.35471, s_13 = 4.58471, s_14 = 4.27603, s_15 = 4.08365, s_16 = 3.94750; for 16 <= d <= 40 the good integers are exactly min(n,d-n) <= 3 (`aud4_goodness.py`).

So positivity is proved by hand for all tau and all l. This was the point where I expected a gap; there is none.

**2.5. (4.2), (4.9), 5.3.** The terms of order e^t and e^0 of beta cancel as claimed (recomputed). Lemma 4.9 and 5.3 use completeness of ⊕L^2(b_l dtau), hence positivity; this is stated. The mollification argument is correct: domination by |y-z|^{1-s}, which is nu' x nu'-integrable by growth, and the diagonal is a null set.

**2.6. Independent tests of (a), of the sign and of 5.3.**
- Sums of thin anisotropic Gaussians in R^4 near one 2-plane and near two transversal 2-planes, s = 1.5, 2, 2.5, everything reduced to two-dimensional integrals without the spectral formula: ∫Q_x dmu = 2(s-1)∫|R^s mu|^2 dmu with relative differences about 1e-8 (`aud2_gaussians.py`).
- The same formulas for 1300 random mixtures with weights of both signs, 13 good pairs up to (11/2,11): Q_x > 0 always. Log-periodic positive radial mixtures: Q_x < 0 for (6,12), (5.5,12), (4,16) and Q_x > 0 for (5,12), (5.5,11), (4,15), (3,30), as the criterion says.
- A singular measure of codimension two, surface measure on the annulus delta < |y| < 1 of a 2-plane in R^4, s = 2, x = 0. The form is explicit: 4 pi [V(delta)/delta - V(1)], V = U - U(0), complete elliptic integrals. It agrees with the sum over all l of (5.4) to about 1e-8 for delta = 1/2, ..., 1/256; the limit delta -> 0 is 16 pi^2 - 32 pi (`aud5_disc.py`).

# 3. From the identity to the consequences (attack point 3)

**3.1. What remains positive.** For fixed x the full family of square functions: all degrees l, all frequencies tau, with weights that vanish only at tau = 0 for l != 1. The degree l = 1 without any cancellation condition is exactly the square function S_mu of Jaye–Nazarov–Tolsa; l = 0 is the oscillation of the density; l >= 2 the higher moments. This is what the known geometric theorems need.

**3.2. Theorem 3.** |phi~|^2 <= C b_l holds because phi~ decays rapidly, b_l only like |tau|^{-(d+1-s)}, and phi~(0) = 0 when b_l(0) = 0 (two moments in the case of equality in (G), l = 0). (5.5) is Plancherel for a finite signed measure on R. The passage from nu' to nu for psi = u phi_0 costs C Lambda^2 nu(R^d). Correct.

**3.3. Rigidity (6.1).** Homogeneity of degree s about every point of the support, no atoms, and D'D = translation by (1-1/lambda)(y'-y) with 1-1/lambda running over (-infinity,1): the group generated contains all real multiples. Then nu = c H^k on an affine k-plane and k = s. Correct; the exceptional case l = 0 is handled by the sign of T_00.

**3.4. Compactness (6.3) and domination (6.4).** N and eta depend only on d and s. Condition (iii) excludes the point mass (s > 1/2 is enough). W_delta < infinity, so the absorption is legitimate; (6.2) and both exchange arguments are correct; the scaling V^psi_t nu(y) = V^psi_{rt}mu(x+ry)/theta(x,r) is correct. So Theorem 4(a) has a complete proof of about two pages that uses no theorem on square functions.

**3.5. Sources, checked in the texts.**
- [JNT18] arXiv:1612.04754: Theorems 3.1 and 3.2 are stated "for any measure mu satisfying sup_Q D_mu(Q) < infinity"; no operator is assumed bounded; the bump phi is 1 on [0,1) and supported in [0,2); (2.2), (2.3) are for finite mu; Theorem B and Theorem D (the converses) as quoted. The integrand of their Jones energy equals beta_{mu,2}^2 mu(B)/r^n. So 6.8 and 8.2 are correct.
- [Tol15] arXiv:1310.0658, Theorem 2.5: BWGL is equivalent to uniform rectifiability for AD-regular measures of every dimension and codimension, with the family of cubes bbeta(B_Q) > eps, B_Q = B(z_Q,3l(Q)). The two remarks in 8.1 (cubes, bounded support) are correct.
- [AT15] arXiv:1501.01572v2: Theorem 1.1 (p = 0, full proof), Theorem 7.1 (any p >= 0, sketch). I followed the sketch: in a tree the density is at least tau times the density of the top cube, so the weight costs a constant factor; it looks right. With Lemma A.4 it is not needed.
- [ENV10] arXiv:0801.1855: definition of gamma_{s,+}, (11.7), (11.8), the last paragraph of Section 11, the T1 theorem in the form (5.3) (cubes, norm on mu|_Q, growth). [JNV13] Section 7: gamma_s there is defined with positive measures, so (7.4) is about the same capacity. [JN16], [JN19], [JNRT20]: statements as quoted.
- [CGLT] arXiv:1401.3382, Theorem 1.2: for n-AD-regular mu, uniform rectifiability is equivalent to a Carleson condition for smoothed density differences with the profiles e^{-|x|^{2N}} or (1+|x|^2)^{-a}, a > n/2. These profiles are smooth at 0, their Mellin transforms decay rapidly and vanish at tau = 0, so the proof of Theorem 3 covers them after a localization of the tails. This is a further route to N046; it is not needed.
- Not available to me: David–Semmes 1993, Mattila 1995, Adams–Hedberg; quoted through the papers above.

**3.6. Theorem 4(d).** The vector field F_0 is in L^1 (its multiplier is homogeneous of degree d-s > 0 at 0), the signs in K(x-y).F_0 are right, so ||R^s mu||_infinity <= 1 gives growth and, by (5.7), sup_eps |R^s_eps mu| <= C everywhere. The capacity statement follows by Wolff's inequality with alpha = 2(d-s)/3, p = 3/2. Correct.

**3.7. Theorem 6.** Correct. The equivalence itself holds for all 1 < s < d; positivity of the quantity is what is special for good pairs.

# 4. The second file

**4.1. Proposition A.1: VALID.** Part 1/e <= p/q <= e: r^{1-s} = (s-1)∫_r^R u^{-s}du + R^{1-s} and p^{-s-1} = (s+1)∫_p^infinity w^{-s-2}dw give the kernel e^{a-b} on {b >= a - log 8}, both marginals are bounded by 8, so Schur's test applies. The other part is a convolution with 2^{-|j-k|}. The two-sided estimate follows with Theorem 2' and Theorem 4(a). It holds for every growth constant Lambda. The one-sided estimate is known (Mateu–Prat–Verdera; [ENV10, Theorem 4.6]).

**4.2. Proposition A.2: VALID.** |B_x| is nu^3-integrable by A.1 and there are no atoms. The error of 5.2 is the integral over E_delta; its first part tends to 0 by dominated convergence, the second one is at most C Lambda ∫theta(y,delta)dnu(y), and theta(y,delta) -> 0 where W^nu(y) < infinity.
The remark that this fails for smooth surfaces is correct. For an n-plane the error per unit of mass is 2|S^{n-1}|(h(0)-h(delta))/delta, h the potential |.|^{1-n} * H^n|_{B(0,delta)}, a positive constant (8 pi(pi-2) for n = 2). Monte Carlo for a square in R^4: 6.7, 12.4, 17.6, 24.5, 26.9, 28.0 for delta = 0.5, ..., 0.003, against 28.69 (`aud6_error_term.py`).

**4.3. Lemma A.4: VALID.** I read the final form with the source (N. Edelen, A. Naber, D. Valtorta, arXiv:1612.08052v3, Definitions 2.1, 2.5, Remark 2.2, (2.11), Theorem 2.11, proof of part U) on pp. 61–62).
- *Quotation.* Theorem 2.11 is stated for a non-negative Borel-regular measure in B_1 and any covering pair (C,r_x), C closed, C ⊃ supp mu, r_x <= 1. Hypothesis (2.13): mu{z in B_1: ∫_{r_z}^2 beta^2 dr/r > M} <= Gamma. Conclusion U): if the lower density with respect to (C,r_x) is at most b for mu-a.e. x in C, then mu(B_1) <= c(n)(eps_beta + b + M) + Gamma. By the line after (2.11), for r_x > 0 and finite mu this density is (r_x/50)^{-k} mu(closed B(x,r_x/50)). With eps_beta = 0 (allowed by Remark 2.2) the beta-numbers are the ordinary ones, with the normalization r^{-k-2}∫dist^2. The quotation is exact.
  (The proof of U) in the source applies Theorem 2.6 with radii s_x that may be smaller than r_x, down to r_x/50. This is harmless: for r_x/50 <= r <= r_x, beta(x,r)^2 <= C∫_{r_x}^{2r_x}beta^2 dr'/r', so M is replaced by CM.)
- *Radius function.* It may be any positive function on C; no measurability, continuity or lower bound is required. r_z = 25 rho(x)/R lies in (0,1/2]. The exceptional set in (2.13) is empty on C, so Gamma = 0 and no measurability question arises.
- *The stopping radius.* rho(x) = sup{r <= 2R: theta(x,r) <= kappa}. It is positive because the lower density is 0, it is at most 2r_0 because theta >= 200^{-n}a_0 > kappa on [2r_0,2R], and theta(x,rho(x)) <= kappa by left continuity (open balls). On (rho(x),2R] theta > kappa, so the weight theta^p can be removed at the price kappa^{-p}; with the bound kappa^{p+1} on (0,r_*), 2R = 200 r_0 <= r_*, this gives kappa. The closed ball of radius rho/2 lies in the open ball of radius rho, so b = 2^n kappa. All correct.
- *Final inequality.* nu(B_1) >= 100^{-n}a_0/3 against c(d)(2^n + 1)kappa. The constants kappa, then r_*, then r_0 are chosen in the right order; c(d) does not depend on mu.
- *Measurability.* (x,r) -> mu(B(x,r)) is lower semicontinuous; for a fixed plane L so is ∫_{B(x,r)}dist(y,L)^2 dmu; the infimum over L may be taken over a countable dense set of planes. So beta and the integrals are Borel, and Egorov's theorem and the density theorem apply.
- *p = 1.* The proof is uniform in p >= 0. For p = 1 and mu = H^n|_E the hypotheses hold by Theorem 5(c) (finite integral a.e.) and by 2^{-n} <= Theta^{*n} <= 1 a.e. So the lower density of H^n|_E is positive a.e., and [AT15, Theorem 1.1] (or [ENV25, Theorem 2.19]) gives rectifiability.
So Theorem 5(b) rests only on theorems with complete published proofs.

**4.4. A.3 and B.** The statement on Eilertsen's theorem agrees with the abstract of the source. The bibliographic data of [ENV25], [Eil00], [Wei99], [Far99], [Far00], [MV09] agree with Crossref.

# 5. N046: is it too good to be true? (attack point 5)

**What is proved.** For good integer pairs, bounded R^n_mu and AD-regularity imply uniform rectifiability, with constants that depend only on d, n, C_AD, C_R: all 2 <= n <= d-2 for d <= 11 (first new case d = 4, n = 2); n in {2,3,d-3,d-2} for every d; n in {4,d-4} for d <= 15; n in {5,7} for d = 12. Routes from Theorem 3: compactness and BWGL (8.1, self-contained up to David–Semmes); [JNT18, Theorem 3.2] and David–Semmes 1991; and, after a localization, [CGLT, Theorem 1.2].

**Independence.** The unrefereed preprint of 24 September 2026 (DOI 10.83295/x64v-efgw) proves propagation of flatness by a fractional energy of normalized heights and then a packing estimate. It contains no monotonicity formula, no multiplier and no square function identity (read: introduction, outline; searched: whole text). Our proof uses none of its statements. It covers only good pairs, the preprint claims all pairs; the preprint has only AD-regular measures.

**Sanity checks.**
- *Planes.* In the null space: b_l(0) = 0 for even l. The truncated form stays bounded (exact values in 2.6).
- *Codimension one.* b_l(tau) = 4d c tau^2/[((l-1)^2+tau^2)((l+d-1)^2+tau^2)]. The identity is the integrated Weiss formula; I recomputed the constant d/((d-2)^2|S|) and the boundary terms in 4.10. The chain gives a short new proof of the theorem of Nazarov, Tolsa and Volberg. As late as September 2025 a leading expert published a note with the only aim of replacing one deep step in the known proof (Tolsa, arXiv:2509.26547), so this shortness is surprising; but every step is elementary and I could not break it.
- *Two transversal 2-planes in R^4.* The union is uniformly rectifiable, so R_mu is bounded. At a point x of one plane the form Q_x is bounded, although beta(x,r) does not tend to 0 for r >> |x|. There is no contradiction: only averages over x in B(0,r) are controlled by the beta-numbers, and for |x| comparable to r the measure is not conical about x.
- *Discrete tests in R^4, s = 2 (`aud3_sets.py`):* flat square, two transversal squares, torus S^1 x S^1, graph of z^2, a self-similar Cantor set with 16 maps of ratio 1/4. For every x and delta the pointwise bounds S_1(x)^2 <= C_1 Q_{x,delta}, S_0(x)^2 <= C_0 Q_{x,delta} with the explicit constants from the multipliers hold with ratios at most 0.66. The difference in Theorem 2' stays bounded (for the flat square it grows towards the exact interior value 8 pi(pi-2) per unit of area); for the Cantor set both sides grow linearly in the number of scales.

# 6. Sheet by sheet (attack point 4) and Section C

Range (R): non-integer s in (1,d) with d <= 11, or d >= 12 and min(s,d-s) <= s_d. Range (R_int): integers 1 < n < d with d <= 11, or min(n,d-n) <= 3, or min(n,d-n) = 4 and d <= 15, or min(n,d-n) = 5 and d = 12.
All six blocks compile inside the present sheets (checked in temporary copies: no errors, no overfull lines, no undefined references). If the older part of N041 is removed, the entries GPT06, DT26, Dav91 become unused.

**N041 — complete answer for d <= 11; partial for d >= 12.** The quantities are the same as in the sources: non-atomic locally finite mu, no doubling, all cubes, W(mu,Q) with mu restricted to Q; gamma_{s,+} with positive measures and the L^infinity(R^d) norm (Lebesgue measure). All seven formulations are answered in range (R). Together with Mateu–Prat–Verdera (0 < s < 1) this is the whole conjecture for d <= 11.
Accepted: block C.N041 with three changes:
(i) in "Novelty and credit", after the sentence on Weiss, insert "The positivity of quadratic forms with Riesz transforms about a fixed centre, proved with the Mellin transform and spherical harmonics, goes back to Balodis and C\'ordoba~\cite{BC07}, for a different form." and add
`\bibitem{BC07} P.~Balodis, A.~C\'ordoba, \emph{An inequality for Riesz transforms implying blow-up for some nonlinear and nonlocal transport equations}, Adv.\ Math.\ \textbf{214} (2007), no.~1, 1--39. DOI~10.1016/j.aim.2006.07.021.`;
(ii) "also for other powers" -> "in every $L^k$ norm";
(iii) the last sentence of "What remains": "For them the form $B_x$ is not non-negative, even on smooth non-negative densities; this limits the method and is not evidence against the conjecture."
Accepted headline: "The conjecture holds for every non-integer $s\in(1,d)$ if $d\le11$, and for $\min(s,d-s)\le s_d$ if $d\ge12$, where $s_d>3$ is the root of an explicit equation."

**N045 — complete answer for d <= 11; partial for d >= 12.** Both forms of the problem are answered: bounded operator implies mu = 0, and ||R^s mu||_infinity = infinity for every finite mu != 0 with H^s(supp mu) < infinity (growth follows from 7.1, so it need not be assumed).
Accepted: block C.N045 as it is.

**N046 — complete answer for d <= 11, partial for d >= 12; literature status stays UNCLEAR.** If the unrefereed claim is right, our result is only an independent second proof for good pairs.
Accepted: block C.N046 with one addition at the end of "Novelty and credit": "Mayboroda and Volberg~\cite{MV09} had reduced the qualitative problem to the passage from bounded truncations to a finite square function; the identity gives this passage in $L^2$ for the pairs above." (entry MV09 as in C.N050).
Accepted headline: "The answer is yes for all $2\le n\le d-2$ if $d\le11$; for $d\ge12$ it is yes if $\min(n,d-n)\le3$, if $\min(n,d-n)=4$ and $d\le15$, and if $\min(n,d-n)=5$ and $d=12$. The proof is independent of the unrefereed preprint \cite{UR26}, which claims all pairs."

**N050 — complete answer for d <= 11, partial for d >= 12.** E is H^n-measurable with 0 < H^n(E) < infinity; no lower density assumption; growth follows from boundedness. Not claimed elsewhere, as far as I can see.
Accepted: block C.N050 with the last sentence of "Novelty and credit" replaced by: "The step from square functions to rectifiability is due to \cite{JNT18,AT15}; Mayboroda and Volberg~\cite{MV09} obtained a version of it for sharp truncations and named the passage from bounded truncations to a finite square function as the missing step. New is this passage in $L^2$ for the pairs above."

**N037 — complete answer for n <= 11, partial for n >= 12.** The source does not prescribe the form of the criterion. The formulation of the sheet (Jones energy, necessary and sufficient) is (c). Statement (b) is the closest analogue of the condition c^2(mu|Q) <= C mu(Q): for fixed x it is a sum of squares, not a pointwise non-negative function of three points, as the block says.
Accepted: block C.N037 with "if and only if, for some constant $C$," in (b) and (c). The sentence "by Farag such a function does not exist for $m\ge2$" is correct: a cubic form determines the symmetrization of its kernel, and the symmetrized Riesz kernel changes sign.

**N056 — complete answer for d <= 11, partial for d >= 12.** Only the d Riesz kernels are used. For d >= 12 and bad pairs the question about all homogeneous kernels stays open, and there it is a different question from N041.
Accepted: block C.N056 as it is.

**N058 — no change.** Theorem 3 gives a direct implication "R^s_mu bounded implies the testing condition for S_mu" for good pairs, without geometry. The implications asked for, (iii) => (ii) and (ii) => (i), are not touched. At most a remark.

Suggested literature-status lines (Section C, first paragraph): accepted. "Our progress" at the top of each sheet: after the blind reconstruction, "verified (passed hostile audit and blind reconstruction)" followed by the range.

# 7. A lead for the bad pairs (mine; numerical evidence, NOT a proof)

The kernel can be changed without changing the triple integral. Let P = |x-y|^2, Q = |x-z|^2, R = |y-z|^2 and V_x = P d_P - Q d_Q + (P-Q) d_R (this is d/dt, t = log(|x-y|/|x-z|), at a fixed angle at x); V_y, V_z are its cyclic images. Then R V_x + Q V_y + P V_z = 0 and V_x R + V_y Q + V_z P = 0.
So for every antisymmetric lam(P,Q,R), homogeneous of degree -(s+1), the function N_lam = V_x(lam R) is symmetric in y,z, and its sum over the three vertices is 0 (checked exactly). It may be subtracted from B_x. Its multipliers vanish at tau = 0 for l != 1, as they must, because planes must stay in the null space.

*One explicit choice.* lam = antisymmetrization of P^{-H} Q^{1-H} R^{-1}, H = (s+1)/2. With N = (d-s+1)/2, x_l = (l-1)/2, eta = tau/2 and C(b) = pi^{d/2}Γ((d-b)/2)/Γ(b/2) the multiplier of B_x - N_lam is 2 tau C(s-1) Im[G Z],

    G = Γ(x_l+H-1+i eta) Γ(x_l-i eta) / [ Γ(x_l+H+N+i eta) Γ(x_l+N+1-i eta) ],
    Z = (x_l+H-1+i eta)(x_l+N-i eta) + (x_l-i eta)(x_l+H+N-1+i eta) - N(H-2).

arg G is the phase theta_l of Theorem 1 for the pair (s-2,d). At l = 0, tau -> 0 the critical slope of the phase is 2 + 2/(d-s) - D_G, D_G = Ψ(3/2)+Ψ((d+1)/2)-Ψ(s/2)-Ψ((d-s)/2); so it is positive for every bad pair (D_G < 0).
On a grid (l <= 400, 1e-4 <= eta <= 2e4, all bad s in steps of 0.05 and all integers) arg G + arg Z lies in (0,pi) for all bad pairs with 12 <= d <= 22; the maximum is always at l = 0 (0.51 pi for d = 12, 0.96 pi for d = 22). For d = 23 it fails.
With other null forms of this kind, found by linear programming, all bad pairs that I tried up to d = 30, and (4,200), were positive on the grid; for (15,60) a two-parameter family was needed, and for (30,60) the families I tried were not enough.

So the failure of B_x for d >= 12 is a property of this kernel, not of the problem. What is missing for 12 <= d <= 22: a proof that arg G + arg Z is in (0,pi) (by Lemma 3.4-type monotonicity in l it should reduce to l = 0), and the estimates (5.2), (5.3) for N_lam; its singularities are of the same order as those of B_x. Then 5.2, 5.3 and Theorems 2'–6 go through with the same proofs, and the range in the sheets becomes d <= 22. Scripts: `lead_null_forms.py`, `lead_closed_form.py`.

# 8. Novelty (attack point 6)

**Verdict: NEW AS FAR AS I CAN TELL** for: the decomposition of ∫|R^s mu|^2 dmu into non-negative square functions for s > 1, the criterion (G), Theorems 2', 3, 6, Theorem 4 for 1 < s < d-1, Theorem 5(b),(c) for 2 <= n <= d-2, Corollary 7, Proposition A.2, Lemma A.4 as a short reduction. Theorem 5(a) for 2 <= n <= d-2: no refereed proof is known; claimed in full by the unrefereed preprint. Known: the case s = d-1 of the identity up to integration (Weiss), Theorem 4 for d-1 < s < d (Jaye–Nazarov–Reguera–Tolsa), Theorem 5 for n = d-1 (Nazarov–Tolsa–Volberg; Dabrowski–Tolsa), the upper bound in A.1. The technique (Mellin transform and spherical harmonics about a fixed centre) is that of Balodis–Córdoba 2007.

*Searches (21 December 2026, evening).* Web: Weiss formula with Riesz transform and rectifiability; the Mateu–Prat–Verdera conjecture 2026; Riesz transform and square function in higher codimension; positive formula for the L^2 norm, analogue of Menger curvature for s > 1; David–Semmes problem November–December 2026; sets of finite H^n measure in higher codimension 2026; monotonicity for Riesz energies with Mellin multipliers.
arXiv listing search, all fields: "Riesz transform" with "uniform rectifiability" (6), "David-Semmes" (13), "Wolff energy" (4), "s-Riesz transform" (5), "Mateu-Prat-Verdera" (1), "signed Riesz" (5), "Riesz transform" with "Mellin" (1, unrelated), with "square function" (2), with "general measures" (2), with "polynomial growth" (1), "fractional Riesz transform" (12), "Lipschitz harmonic capacity" (4), "monotonicity formula" with rectifiability (6), reflectionless measures (50); some queries failed on the server. Author lists since 2024: Tolsa, Jaye, Nazarov, Dabrowski, Mourgoglou, Volberg, Eiderman, Puliatti, Prat, Verdera, Hoffman, Chousionis, Azzam, Girela-Sarrión. Works citing Mateu–Prat–Verdera since 2016 (OpenAlex). The public collection that contains the preprint on N046 (787 titles): nothing on N041, N045, N050, N056, N037.
Opened: Tolsa, arXiv:2607.16457 (Question 4.4 and the qualitative question are open for 1 < n < d-1), arXiv:2509.26547, arXiv:2512.14534; Chen–Liu–Liu, arXiv:2609.32179; Cao, arXiv:2612.21895; Farag 1999, 2000; Mateu–Prat–Verdera (sign change for 1 < alpha < n on p. 4 of the arXiv version); Mayboroda–Volberg, arXiv:0906.2664; Balodis–Córdoba 2007; Eilertsen 2000 (abstract).
No earlier or parallel result of this kind was found. Because the identity is short, an independent appearance elsewhere is quite possible; the sheets should keep "as far as we can tell".

# 9. Numerical record (evidence only)

| Script | Content | Result |
|---|---|---|
| `aud1_multiplier.py` | b_l(tau): closed form against the series (2.3), 40 digits | 1920 values, largest relative difference 4e-20; negative values only for (6,12), (4,16), (15,30) |
| `aud2_gaussians.py` | identity (a) near planes in R^4; sign of Q_x without the spectral formula | differences about 1e-8; 1300 positive values for good pairs; negative for (6,12), (5.5,12), (4,16) |
| `aud3_sets.py` | Theorem 2' and explicit pointwise bounds for five 2-dimensional sets in R^4 | ratios at most 0.66; differences bounded |
| `aud4_goodness.py` | Theorem 1, thresholds, Lemma 3.4 | no mismatch |
| `aud5_disc.py` | (5.4) for an annulus in a 2-plane of R^4, exact values | differences about 1e-8 |
| `aud6_error_term.py` | error term of Theorem 2' for a square in R^4 | converges to 8 pi(pi-2) |
| `lead_null_forms.py` | Section 7: null forms, multiplier formula by quadrature, linear programmes | positive on the grid for the bad pairs tried up to d = 30 |
| `lead_closed_form.py` | Section 7: one explicit null form, scan of all bad pairs with d <= 24 | phase in (0,pi) for 12 <= d <= 22 |
