Curated by Paata Ivanisvili

# N054, Theorem B3 (constructor_B3.md): hostile audit

Audited file: `n054_v2_audit_version/constructor_B3.md`, md5 dcb972e4962d9abfa254787a28d25101 (checked). Audit 30 December 2026, 14:01 to 14:16 PT. No blind reconstruction was read.

## 0. Verdict table

All verdicts are relative to the statements that are quoted: [A8] = constructor_1_v2.md, [2] = constructor_2_v2.md, [B2] = constructor_B2_v2.md (1.1 to 1.3, Theorem B2), the sheet ((A)(a), (B), (M), Theorem 1).

| Statement | Verdict | Remarks |
|---|---|---|
| **Theorem B3** (complex measures, no atoms, nu(C) = 0) | **VALID** | issue 3 (Theta(nu) as a definite set) and issue 4 (references) are corrections of the wording |
| Proposition 1, Lemmas 1, 2, 3, (1.2) | VALID | 3.1, 3.2 below |
| 3.1 (embeddings and invariant sets), 3.2 (density), 3.3 (Baire) | VALID | 3.3 below |
| **Theorem B3+** (positive measures: typical combs have one embedding, P = Q for typical nu in SP(B)) | **VALID** | 3.4 below; it depends on the sheet and on Lemma 2(a) of [A8] only |
| Lemma 2+, Lemma 3+, Proposition 1+ | VALID | |
| **Theorem B3e** (all measures that are solutions off their atoms; also without atoms, any total mass) | **VALID WITH FIXES** | issues 1, 2, 4: one clause on Lemma 12, two additions in the questions, references |
| Section 6 (remarks) | VALID | item 4 read as a remark only |
| Blind statements | agree with the theorem | Section 4 |

**No fatal issue, no gap, no alarm.**

## 1. Step log

**14:13 PT. Sections 1 to 3 (Theorem B3), every formula derived again.**

| Step | What I checked | Result |
|---|---|---|
| 0 | SS closed: (A)(a) of the sheet (closure of the elementary solutions without atoms), nu(C) = 0 and "no atoms" are closed conditions; Theta(nu) must be a definite set, see issue 3 | OK |
| (1.1) | (1.6) of [A8] on M_+; Z_phi = 1/F, Z_psi = i/F for eps = 1 | OK |
| Lemma 1 | k(phi_. psi_t x_0) -> k(phi_. x_0) in C([-l,l]) for most t; images of small sets in the window have area o(\|b_r\|^2), because d_sz^r 1_{U_r} converges in L^2; the window covers the disc; all radii by b_{eta r}/b_r -> eta; the same limit for jumps along phi and psi, since it is a limit in the plane | OK |
| Lemma 2 | 1_{M_+}k', 1_{M_+}k'_phi in L^1 from int_{K not 0}\|F\|^2 < oo; om(1/F)+i om(i/F) = 2b/conj(F); signs, see 3.1 below; kap in L^1; KF-Cc lam entire, tends to 0 | OK |
| (1.2) | tail O(1/R) from \|lam\|(B(x,r)) <= Cr; sign: upper half-plane, density d on R: -pi i d; lam' singular: \|lam'\|(B(x,r)) = o(r) at H^1-a.e. x of Gam | OK |
| Lemma 3 | F -> -q, q; KF -> -K_*q, K_*q; the sum is 2C(lam)(x) = 0 | OK |
| 2.1 | Lemma 2(a) with L = \|\|sig_n\|\|^{-1/2}: bounds \|\|sig\|\|^{1/2}, \|\|sig\|\|^{3/2}; chi_nF_n -> F_0 in L^2(B(0,2R)); (2.3) | OK |
| 2.2 | compactness of Cauchy transforms of bounded measures in a fixed disc; division by F_0 (not 0 a.e.); diagonal sequence in R | OK |
| 2.3 | H^1(Gam\Gam_n) -> 0 because d_0 is not 0 a.e.; \|\|K_{n*}nu_n-g_n nu_0\|\| <= \|\|sig_n\|\|; three terms of A_n; exponents 3/10+1/2 = 4/5 | OK |
| 2.4 | dbar W = om^{0,1} and both real, so dW = om | OK |
| 2.5 | (i) L^{3/2}, (ii) weak type for measures not on Gam, (iii) trace of W^{1,5/4} on Gam is compact into L^1; weak limit = limit in measure (Egorov, Mazur); equal traces; removable points | OK, see 3.2 below |
| 3.1 (b) | indicator functions of invariant sets are Dirichlet functions with D = 0 | OK |
| 3.1 (a) | Hersch; D of a coordinate <= 8 pi/3; barycentre 0 excludes a constant limit; product of a boundedly convergent and a weakly convergent sequence; Lap f = -2f_x x f_y recomputed; degree 1 | OK |
| 3.2 | deg P <= N-1 is kept (N+1 arcs, degree <= N-1, resp. N); h_c -> 1 with the right branch; mass on I tends to \|m\|; residue at oo; C = 0 on the arcs because all boundary values are opposite | OK |
| 3.3 | supremum over theta and Z'; open balls, dense union; three points determine L; F not 0 a.e. from Z' = Z_nu | OK |

**14:13 PT. Section 4 (Theorem B3+), against the definitions of combs and embeddings in the sheet.**

| Step | What I checked | Result |
|---|---|---|
| 4.1, definition | classes C_u(v) have positive length for a.e. v with H(v) < u, by (T*); so on every level at most countably many classes fill {H < u} up to a null set; the values w(e,v) exist by (iii) | OK |
| Example (1) | (E1) on a class: Z'(u,.) is absolutely continuous in the length of C, chain rule; D <= int\|d phi\|^2; e' is a function of e, because exactly two lines end at a.e. point and e'(tau(v)) = e'(v) (Theorem 1(d), (E3)) | OK |
| Example (2) | uniform convergence up to the ends for a.e. v (int\|d_u(phi_j(Z)-phi_k(Z))\|^2 summable, H > -oo); limits at v and tau(v) agree; (ii) for a.e. u | OK |
| Lemma 2+ | int_C k_v dv = 0 for every class; int k_u du = -k(e,v); factor 2 pi from nu = e_*(dv/2pi) | OK |
| Lemma 3+ | one-sided limits of W: a-c_1/q, a+c_1/q; of W^2: a^2-c_2/q, a^2+c_2/q; sum of squares: c_1 = 0. (1.2) at a.e. point of a Lipschitz arc | OK |
| 4.2, 2.1-2.4 | energy of (S_n)_*nu_0-nu_0 tends to 0 (both have the mass m, continuous potential, \|log\|S_nz-S_nw\|-log\|z-w\|\| <= 2s_n); weak limit of (S_n)_*(g~_n nu_0) | OK |
| 4.2, 2.5 | (i) holomorphic dependence on zeta for truncation in the parameter, uniform bounds for chord-arc curves, Cauchy's estimate; (ii) uniform constant; (iii) Phi_n -> 0 in L^5 | OK, see 3.4 below |
| 4.3 | neighbourhoods in SP; density by (B) (the inverse of a motion of size d is a motion of size d/(1-d)); SP(B) closed, supports in the closed disc, so P, Q are defined; (E4) gives L(oo) = oo | OK |

**14:13 PT. Section 5 (Theorem B3e) and Section 6.**

| Step | What I checked | Result |
|---|---|---|
| SA closed | the maps "part with atoms", "part without atoms" are contractions; C(nu_n) -> C(nu) in measure on every C^1 arc; g_n(x) not 0 for large n if g(x) not 0 | OK |
| Density | [2], Lemma 12: stated in a section with the assumption nu(C) = 0 (issue 1); slit h -> 1 at the poles | OK with issue 1 |
| Section 1 with atoms | (1.2) for nu with atoms; the integration by parts takes place where int\|F\|^2 < oo; lam has no part at the atoms | OK |
| Section 2 with poles of F_0 | h = 0 near the poles c_l of nu_0; other atoms of nu_n belong to sig_n and lie where chi_n = 0; h -> 1 off the poles, points are removable | OK |
| Section 3 with ends | (E1)-(E3), 1.3, (1.6) hold ([2], 1.4) | OK |
| Remarks | atoms in a given disc: open and dense property; questions (i), (ii): two words are missing (issue 2) | OK with issue 2 |

## 2. Issues, with the complete text of every fix

No fatal issue and no gap. No statement changes.

**1. To be fixed (Section 5, "Dense sets", one clause).** Lemma 12 of [2] is in a section that begins with "so let nu(C) = 0". *Replace* "By [2], Lemma 12," *by* "By [2], Lemma 12 (stated there for nu(C) = 0; the total mass is not used in its proof),". [I checked the steps of the proof: they use only C(nu) = 0 on a compact set K, bounds for g and C_*nu on K, and duality.]

**2. To be fixed (Section 5, "Two questions", three words and one clause).** (i) *Replace* "For which surfaces" *by* "For which connected surfaces". (ii) *Replace* "the balance points a_j of one embedding must agree in the sense of (0.4) in [2] (Theorem B2, Section 5, item 4)." *by* "the balance points a_j of one embedding must agree in the sense of (0.4) in [2], and the limits in (0.2) there must exist after the common point has been sent to oo ([2], Theorem 5(c); Theorem B2, Section 5, item 4)."

**3. To be fixed (Section 0): Theta(nu) should be a definite set.** "The countable set of directions excluded in [A8], Theorem 2" depends on choices in that proof (approximating sequences). *Replace the sentence by:*
> "For nu in SS, nu not 0, let Theta(nu) be the set of all theta for which e^{i theta}nu is not given by exactly one item (M,iota,eps,Z) with (S), (P), (N), up to isomorphism; by [A8], Theorem 2, it is countable."

[This set is contained in every excluded set, so the theorem becomes a little stronger; the proof needs only that M(nu,theta) with Z_nu is an item of e^{i theta}nu.] The same for SA in Section 5 with [2], Theorem 5(b) and (N_e).

**4. To be fixed (references).** [A8] is now constructor_1_v2.md (md5 5ae0c8649b7487d615d47b7d670e9b02), and Lemma 8 is repaired there (3.9, "The version of the flows"): delete the clause on note_Lemma8.md. [2] is now constructor_2_v2.md (md5 d909d652002483d80f1b98ce6a993c88). All numbers that are quoted are unchanged. In the first line of Section 4 add Theorem 1(d) of the sheet (used in 4.1, Example (1)).

**5. Cosmetic (3.3).** Take r(nu_0,k) <= ||nu_0||; so 0, for which d is not defined, is in none of the balls.

**6. Optional (2.5, the sentence "both limits agree").** *Text:* "[Take a subsequence with sum_n H^1(Gam\Gam_n) < oo along which the right side converges a.e. By Egorov's theorem there are sets Gam' in Gam with H^1(Gam\Gam') as small as we like that are contained in Gam_n for all large n and on which the right side converges uniformly. So C(g_n nu_0) converges uniformly on Gam', and the limit is the weak limit C(g nu_0).]"

## 3. The points that decide the validity, with my own derivation

**3.1. Lemma 2 (product rule), signs.** M_+ has infinite measure in general, but int_{M_+ n {K(Z) not 0}}dmu = int_{K not 0}|F|^2dA < oo, so 1_{M_+}k' and 1_{M_+}k'_phi are in L^1(M). Integrate (1_{M_+}k')(phi_1 x)-(1_{M_+}k')(x) = int_0^1(1_{M_+}k'_phi)(phi_s x)ds+sum of (jump of 1_{M_+}) k' over M: int_{M_+}k'_phi = -D_phi 1_{M_+}(k'). With int f dnu = (1/2pi)(D_phi+iD_psi)1_{M_+}(f o Z) and Lemma 1 the right sides give -2 pi int h K_*dnu. On M_+ om(Z_phi)+i om(Z_psi) = 2 om^{0,1}/conj(F), and dmu is |F|^2dA; so the left side is 2 int F om^{0,1}_{k'}dA. Hence int(dbar h)KF dA = -pi int h dlam. *Test:* for K smooth this is dbar(KF) = K dbar F+F dbar K = pi(K nu+(1/pi)F dbar K dA). The point is Lemma 1: K_* is a value in the plane (approximate limit), and it is the value of k at the jump, for the jumps of both flows. This is where it is used that k is continuous along the orbits that cross the support.

**3.2. The passage to the limit on the arcs (2.3, 2.5).** F_n does not converge near the support of nu_n in any strong sense, but three facts are enough: (1) nu_n charges almost all of Gam [int_{Gam\Gam_n}|d_0|dH^1 <= ||sig_n|| and d_0 not 0 a.e.]; (2) at |nu_n|-a.e. point of Gam C(lam_n) = 0, exactly and not only approximately; (3) lam_n = g_n nu_0+(1/pi)B_n dA+rho_n with ||rho_n|| -> 0. The three parts of C(lam_n) on Gam behave as follows. C(g_n nu_0): bounded and weakly convergent in L^{3/2}(Gam), because g_n d_0 -> g d_0 weakly there (d_0 has singularities t^{-1/2}, so it is in L^{3/2}). Cc(B_n dA): B_n = (dbar h)WF_0+hF_0om_n^{0,1} is bounded in L^{5/4}, since 1/(10/3)+1/2 = 4/5 and 10/3 < 4; dbar^{-1} maps L^{5/4} into W^{1,5/4}, whose traces on Gam are compact in L^1. C(rho_n) -> 0 in measure. So C(lam) = 0 a.e. on Gam. Then (1.2) for lam: the one-sided limits of WF_0 are -pi i d_lam/tau and +pi i d_lam/tau, those of F_0 are -q and q; the quotients are equal. So W has equal traces. Together with dW = om off Gam (2.4) this excludes a jump part. *Why no orbit has to be followed:* the condition "no jump" is C(lam_n) = 0 a.e. on Gam_n, a linear condition that is stable under the convergence in (1) to (3).

**3.3. Compactness and Baire (3.1, 3.3).** The coordinates of L_n o Z'_n are Dirichlet functions with D <= int_{S^2}(1-x_3^2)dA = 8 pi/3. The limit f satisfies int f dP = 0 and |f| = 1, so it is not constant; f_y = f x f_x and f_x = -f x f_y give Lap f = f_y x f_x-f_x x f_y = -2f_x x f_y; so f is smooth, holomorphic, and has degree 1 by int h(f)|f'|^2 <= int h. Hence L_n o f_n -> id for suitable L_n. For the Baire argument one needs only the statement "for every nu_0 and k there is a ball in which d < 1/k", which follows by contradiction, with theta_n and Z'_n arbitrary. So the exceptional set does not depend on theta: d(nu) is the supremum over all theta not in Theta(nu). In the limit e(Z') = 0 gives L_j(f(z)) -> z a.e., and three points with different images fix lim L_j. F not 0 a.e. follows from e(Z_nu) >= P{F = 0}.

**3.4. Positive measures (Lemma 3+, 4.2).** *Squares.* For combs there are no windows, so the two one-sided values of W at x are not known to be equal. Let W_-, W_+ be the limits on the left and on the right. Lemma 2+ and (1.2) for w give W_- = a-c_1/q, W_+ = a+c_1/q with a = w_*(x), c_1 = C(lam)(x); for w^2 (admissible, with the end value a^2) W_-^2 = a^2-c_2/q, W_+^2 = a^2+c_2/q. Adding, W_-^2+W_+^2 = 2a^2, and also = 2a^2+2c_1^2/q^2. So c_1 = 0. (c_1, c_2, q may be complex; W_-, W_+ are real, which is not needed.) The condition (iv), that the end value depends only on the point e(v), is what makes lam a measure with one density at x; so (iv) is essential.
*Motions.* In the plane ||nu_n-nu_0|| does not tend to 0, only ||nu_n-(S_n)_*nu_0||. Weak limits are not affected. The one delicate point is C(g_n nu^_n) at S_n(x), a singular integral on a moving curve. With the parametrization a(t) of an arc the kernel is 1/(z_zeta(t)-z_zeta(t')), z_zeta = a+zeta(S_n o a-a)/s_n, zeta = s_n. S_n o a-a has the Lipschitz constant s_n Lip(a), so for |zeta| <= c_0 all difference quotients of z_zeta stay in a compact set that does not contain 0. The operators with the truncation |t-t'| > e in the parameter are bounded on L^{3/2} uniformly in e, zeta, n (Coifman, McIntosh, Meyer; Coifman, David, Meyer), and holomorphic in zeta; so ||T_{zeta}^e-T_0^e|| <= C|zeta|/c_0. The truncation in the plane gives the same principal value at points where z_zeta is differentiable and at Lebesgue points of f. So ||T_n-T|| <= Cs_n. **Correct.**

**3.5. Ends (B3e).** The atoms of nu do not disturb Lemma 2, because K lives where int|F|^2 < oo; then dbar(KF) has no atom at x_j. In the proof of Proposition 1 there are two kinds of atoms of nu_n: those near which nu_0 has a pole (they are at the same points c_l, since ||nu_n-nu_0|| is small) - there h = 0; and the others, which belong to sig_n, have a small total mass and are cut off by chi_n = 0 (the potential of |sig_n| is -oo there). W is bounded, so the points c_l are removable. nu_0 may consist of atoms only (Gam empty); then 2.5 is void and the proof is still correct.

**3.6. Consistency with the exceptional solutions.** By (M)(c) of the sheet every neighbourhood in SP contains solutions with a hidden full continuum N of positive capacity c(N), and all full continua of the same capacity occur. Proposition 1+ says that for nu_n -> nu_0 all embeddings are close to each other after Moebius maps; so c(N_n) -> 0 is necessary. A heuristic check: the lines of nu_n that come to N_n end on the arcs around N_n, and their flux is about |F_0| times the size of N_n; if N_n had a fixed size at a place where F_0 is not 0, nu_n would have a fixed mass near N_n that nu_0 does not have, against nu_n -> nu_0. The sheet says the same: N runs through the continua of one capacity, which depends on the neighbourhood. So the two results agree: exceptional solutions are dense, but their continua are small.

## 4. Blind statements: do they agree with the theorem?

File `EX/blind_inputs/n054_B3.md`, md5 50626c9baa51b460c5dd6a513c8a3d0a (the md5 in MAIN_READY_B3.txt). **Yes.**
- *Theorem B3:* the same statement; the last sentence (all solutions with this surface and branch are Moebius images; (a) to (d) of Theorem B2) is left out. It is a corollary.
- *Theorem B3+, B3e:* the same statements; in B3e the closedness of SA and SA_0 is a part of the claim, and it is proved in Section 5.
- *Black boxes:* (BB1) = (A)(a) of the sheet; (BB2) = [A8], Theorems 1, 2, Lemma 1, 1.3, (1.6); (BB3) = item (2) of the sheet; (BB4) = the sheet; (BB5) = [2], Theorem 5(b), Lemma 12 (here for all nu(C), see issue 1). The cut-off lemma 2(a) of [A8] is not given; a reader has to find it or to replace it.
- *Definitions:* (S) is taken from [B1], version 3, without the sentence "no exceptional crossings" of [A8], version 2. The surfaces M(nu,theta) of [A8] satisfy both forms (see n054_v2_delta_B2.md, FIX 3, last paragraph), so (BB2) is true as stated. (P) is the form with almost every l and injective orbits, as in [A8], version 2.

## 5. What was not checked

- [A8] (Theorem 2 with 3.9 to 3.14, Lemma 1, Lemma 2(a)), [2] (Theorem 5, Lemma 12: only the use of nu(C) = 0), the sheet ((A)(a), (B), (M), Theorem 1): their statements are taken as given.
- Standard theorems: Calderon, Coifman-McIntosh-Meyer; weak type estimate and principal values for general measures (Mattila-Melnikov); Hersch; regularity (Wente, Helein); Egorov.
- Section 6, item 4 (dense lists with free parameters): plausible, read only as a remark.

## 6. Relation to the question of the sheet; novelty

**The question.** The sheet asks for a description of all solutions. B3+ answers one question that the sheet asks explicitly after Theorem 1 ("we do not know whether P = Q for its comb"): for a typical positive solution without atoms the comb determines the measure up to maps z -> az+b, also if the support is not compact. B3 and B3e say the same for complex measures with "surface and branch" in place of "comb". So the embedding, the part of the list that is not free data, is redundant for typical solutions. Not answered: which solutions are typical in this sense [a test is (b), (c) of Theorem B2, not a geometric condition]; a description of the embeddings of the exceptional solutions; typical *solutions* with atoms (B3e speaks of measures that are solutions off their atoms). The label of the sheet does not depend on B3.

**Novelty and credit.** Two short searches (30 December 2026). I found no statement of this kind for reflectionless measures or for combs. The nearest results are on conformal weldings, and there typical objects behave in the opposite way: flexible curves are residual in the space of Jordan curves (Pugh and Wu 2012, with Beurling), and a flexible curve is not determined by its welding (Rodriguez, arXiv:2601.14125); there the topology is that of uniform convergence, here it is total variation (after small motions), which is much finer, so there is no contradiction. A dichotomy like that of Theorem B2 for weldings (one Moebius class or continuum many) is in Hu and Liu, arXiv:2612.41680 (25 December 2026; I read the abstract only); it could be cited in B2 and B3. The tools (Cauchy integrals on Lipschitz curves, weak type estimates for measures, Hersch's lemma, Baire) are standard and are named in the text. New, as far as I can tell: the product rule for functions that are continuous along the orbits (Lemma 2, 2+), the condition "principal value 0" as a stable form of "no jump" (Lemma 3, Proposition 1), and the theorems themselves. [For combs the product rule for the map f and its square is already in the sheet, proof of Theorem 1(c).]
