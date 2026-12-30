Curated by Paata Ivanisvili

# N054, target cauchy-transform-zero-7, Theorem A' (text "7A2", version 1.1): hostile audit

Text audited: n054_7A2_audit_version.md, md5 ff61f9b9b6411789c191d271bcf1a484. Definitions: n054_7_DEFINITIONS_V2.md, md5 89e58fe26812211e18622084b8af9a59. Quoted from n054_7B_audit_version.md (md5 f9da7d660322b42edbf0425f57e7d20a): only Lemma 13' and what it uses. Started 04:51 PT, finished 05:01 PT, December 30, 2026.
Not read: any other report on 7A2, 7B, 7D.

# Verdict line
**Theorem A': VALID WITH FIXES.** No fatal error, no open gap. Five short places need a sentence that the reference "as in [A]" does not supply (fixes 1-5: Prop. 4' (ii), (iii); 4.4 twice; 4.6); all are closed below. (a), (b), (c), (d) hold as stated.

| section | verdict |
|---|---|
| Section 1, Lemma 0 | VALID |
| Section 2 (2.1, Lemma 1', B, 2', C) | VALID (cosmetic: fix 6) |
| Lemma 13' of 7B (hypothesis (N)), circle A2 - B2 | VALID (read with Lemmas 7-13 of 5B); NO CIRCLE |
| Section 3 (uniqueness up to a rotation, Lemma 3', J, Prop. 4') | VALID WITH FIXES (fixes 1, 2) |
| Section 4 (existence; atoms; tails) | VALID WITH FIXES (fixes 3, 4, 5) |
| Section 5, 6 | VALID; Remarks 1-4 correct (Remark 4 also checked numerically) |

# Issues (fatal: none)
**Fix 1 (Prop. 4', (iii), last sentence, and (iv)).** "By (L1), (L3) and the area formula Z^ is injective off a null set, so a is injective off a null set." The area formula needs approximate differentiability of Z^ in v, i.e. (E2) for Z^ AND (T0) for J^; (T0) for an arbitrary system of lines has not been shown. *Closing, simplest:* delete the sentence; injectivity is not needed. In (iv) the length of c^ is int_{C^}|Z^_u(u,v)|dv = int_{C^} dv/|F(Z(u,a(v)))| = int_C dw/|F(Z(u,w))| = ell, because a preserves length and C^ = a^{-1}(C). s^ is absolutely continuous, s^' > 0 a.e. and its total variation is ell; so it runs around R/ell Z exactly once and is an increasing homeomorphism. The rest of (iv), (v) is unchanged. [Alternative: J^(v,w) = J(a(v),a(w)), so its classes a^{-1}(C) have positive length, a.e. v is a point of density of its class, (T0) holds, and the area formula applies.]
**Fix 2 (Prop. 4', (ii)).** The number w = w(u,v) must satisfy (i) (no meeting of the lines w and tau(w)). (i) holds for a.e. v not in A; so S_3 has to be chosen such that (i) holds for every v in S_3 \ A. Add this to the definition of S_3.
**Fix 3 (4.4, "(E2) ... proved as in [A]").** In [A], 4.5 the left side of (3.1) is dominated because |Z_n| <= R_1 for u < c. This is false now. *Closing:* let E_q be a set with |S \ E_q| < q on which e_n -> e uniformly and |e| <= R_1 (Egorov). If v1 is in E_q and J_n(v1,v2) < u < c, both Z_n(u,v1) and Z_n(u,v2) are on the boundary of the component of {U_n < u} that contains e_n(v1); by Lemma 0(a) it lies in B(0,R'), R' independent of n. So use test functions psi(u,v1,v2) with support in {v1 in E_q, u < c}; the left side is bounded by 2R', and (E2) follows for a.e. v1 in E_q; q -> 0.
**Fix 4 (4.6, (G3)-(G5)).** [A], 5.5 used that the lines are close to oo for u > c. Now, for u > c, g^n_v may come back to bounded sets. The remark in brackets that 4.5 makes for Lemma 6 is needed here too: *choose c > 1+sup U on the closed discs B(x,r) about the ends in question and on the arcs P, P'; by Hartogs' lemma U_n < c there for large n, and U_n = u > c on the part of g^n_v above c; so this part does not meet the discs and the arcs, and on [-oo,c] the convergence is uniform.*
**Fix 5 (4.4, "for a.e. finite tuple there is a subsequence ... for every c").** Fatou's lemma for each c separately gives a subsequence that depends on c, and one cannot pass to further subsequences for fixed v. *Closing:* apply it to Phi_n(v) = sum_c 2^{-c}(1+A_c)^{-1} int_{u<c}|d_uZ_n(u,v)|^2du, c = 1, 2, ...; int_S Phi_n <= 1, so liminf Phi_n < oo a.e. (the same for sums over a tuple), and along a subsequence all energies are bounded.
**Fix 6 (cosmetic; first lines of Section 2).** The list of what is used of the comb omits (G6); Lemma 2' uses it to see that the points x_j are different. (In 4.4 it is available from 4.3.)


# Step table
| step | what I checked | result |
|---|---|---|
| Lemma 0(a) | equilibrium measure of a crossing curve; three ranges of w; r >= 16 makes (1/2)log r - log 4 >= 0; bound depends on omega only | correct |
| Lemma 0(b) | |w| <= 2R+8 and > 2R+8; r <= 1; C = m log(8(2R+8)) does not depend on the atom | correct |
| Lemma 0(c) | l_k with (k+2)+1 from log^+ and the far part; Jensen for the exponential; sum of 2^k exp(-mk/(8 omega_k)) | correct |
| 2.1 | lines end at a finite point (E4'), so the closed curve is bounded and Z_u in L^2 on it for a.e. v; curves are not constant because |Z| -> oo by (E5') | correct |
| Lemma 1' | test function vanishes for u > m log(1+R)+K; entire function E: L^1 norm on B(0,R) is O(R (log R)^{1/2}), so E = 0; L -> oo weakly with equal mass gives L^1_loc convergence of Cc; U(Z) > -oo by the polar set argument | correct; the behaviour at oo is handled by (E5') alone |
| Lemma B | U non-decreasing on lines (Lemma 1'), component of {U < k+1} bounded by Lemma 0(a) | correct, (N) not used |
| Lemma 2', constant | k(v) = k(w) if v, w are in one class of a good level; J < oo a.e. | correct |
| Lemma 2', J | psi_i normalized by a(v) = const (needs J < oo a.e.); partial sums converge by Poincare on a set of positive area; e(v) in D_u(v) because {U < u} is open and U(e(v)) < u | correct |
| Lemma C, Corollary | L -> oo; masses of nu|_{D_u} and omega_i equal; both sides holomorphic in D_u; F = m_j/(z-x_j) - m_j k_j/c_j + ... | correct (I recomputed k_j) |
| Lemma 13' | windows at v_0 in A allowed; (3.1) replaces the bound on Z; Lemma 8, 10 (case 1), 11 (Steps 1-4), 12, 13 of 5B re-read: only (E1), (E2), (E3), (T0), (ii'), (iii') and boundedness on one class are used | correct |
| 3.1, 3.2 | proof of [A], 2.1 with S \ A: end pieces lose only o(h), o(h'); d(v,w) = 0 and lambda_j(v) = lambda_j(w) force w = v or tau(v), by density points of A_j or S \ A | correct |
| Lemma 3' | circulation at x_j is phi(x_j) int_{A_j} chi = 0; k in L^2 off the points x_j, j in I, because u is bounded below there by Lemma 0(b) and above by (E5'); q = Xi via classes with |S \ C| -> 0 | correct |
| Lemma J (1)-(3) | positive length of a common part contradicts injectivity of Z(u,.); every bounded component other than D is free of lines, so U = u there; winding numbers and vector measures | correct |
| Prop 4' (i)-(v) | a(v) by a connectedness argument; (L3) for Z and Z^ on the same set gives |a^{-1}(E)| = |E|, H^ = H o a; common parametrization of the Jordan curve, dlambda = |F|ds for both; u -> oo | correct with fixes 1, 2 |
| 4.1 | tight approximation with full atoms; kernel log|z-w|-log^+|w| continuous and -> 0 at oo, so U_n -> U in W^{1,p}_loc; (4.1) by truncated kernels | correct |
| 4.2 | boxes avoid x_1..x_{J_k}; lines at the other atoms cost <= 2 pi eps_k; labels j: x_j is not on an edge I_lambda; no alternation | correct |
| 4.3 | compactness in measure; (4.3) by reverse Fatou and equal lengths; J > -oo between different atoms by (4.4), u_0 uniform for |x_j| <= R; (T0) with the unreduced sets | correct |
| 4.4 | tightness of Z_n from Lemma 0(a), energies from Lemma 0(c); U(Z) >= u by descent and <= u by the derivative <= 1 off A; on A (N) | correct with fixes 3, 5 |
| 4.5 | nu_c on G; atoms near x0 have mass o(rho); lines of atoms cannot pass G (Lemma 5(a)); Q_j outside A | correct |
| 4.6, 4.7 | P = {x_j} for pairs in one A_j; a.e. other line avoids x_j; (T) off A local | correct with fix 4 |
| 5.1 | change of variables under e | correct |
| circle | 7B Lemma 13' <- 7A2 Lemma B <- Lemma 1', Lemma 0(a) (no (N)); 7A2 4.4 <- Lemma 13'; 7B (3.2) <- Lemma 2' only after Lemma 13'; tau is not used in any of them | no circle |

# Derivations and test cases

**T1. Atom and segments (atom_lines.py, own program).** Remark 4 with a = 1, b = 2: atom 1/2, C(nu)(0) = 0. Finite sums with the full atom and n random points: for n = 60, 240, 960 the share of lines that end at the atom is 0.5000 each time; the set A_n differs from A = {||v|-pi/2| < pi/4} on 0.083, 0.022, 0.011 of S; mean of |e_n-e|: 0.156, 0.042, 0.017.
**T2. The same with an atom that is not balanced.** F = z^{-1}((z+1)(z-3/2)/((z+2)(z-2)))^{1/2}: atom 0.6124, segments 0.2723 and 0.1153, C(nu)(0) = 0.1021, C(nu) = 0 on the segments. Share of the atom 0.611, 0.614, 0.614; A_n differs from A on 0.000, 0.042, 0.008 of S; mean of |e_n-e| 0.014, 0.086, 0.016. So the comb exists without balance, as Remark 2 says.
**T3. One atom.** nu = m delta_0: A = S, J = -oo, Z = exp((u+iv)/m); Lemma J: circles; Proposition 4' gives exactly the rotations. Two atoms: J(A_1,A_2) = U(saddle), Lemma C at A_1: both sides are m_2/(x_1-x_2).

# The changes against Theorem A
*Tails at infinity.* No mass is lost: e_n(v) is tight, so e(v) is finite for a.e. v and nu = e_*(dv/2pi) has the full mass m. The behaviour of U at oo enters only through U <= m log(1+|z|), i.e. (E5'): it gives |Z| -> oo on every line, and in Lemma 1' the entire function is 0 because the L^1 norms on B(0,R) are o(R^2). Boundedness of the components of {U < u} (Lemma 0(a)) replaces compactness of the support in Lemma B, in Lemma 2', Step 4, and in the tightness of Z_n; finite area of {U < u} (Lemma 0(c)) replaces the bound pi R_1^2. J may be unbounded; J < oo a.e. is enough everywhere (normalization of psi_i and of q, |S \ C_u| -> 0).
*Atoms.* The lines of x_j form A_j, |A_j| = 2 pi m_j, in the cyclic order lambda_j; A_j need not be an arc. Near x_j everything is controlled by Lemma 0(b). (T) at v in A_j means J(v,w) = -oo for w near v off a set of measure o(r): this is density of A_j, it holds by itself, and no reflection exists there. The only fact that is not available from the approximation is Z_u not 0 on A: along a line of A there is no level at which U(Z) is known. So (N) is needed exactly there. [The energy balance does not help: int_{-L<U<u} |F|^2dA = 2 pi int (u-max(U,-L))^+dnu holds also if lines of A rest on some levels, because along such a line U(Z) still runs once through (-L,u).]
*Uniqueness up to a rotation.* (L4) is what fixes the cyclic order; Lemma J makes the comparison on one level curve possible. Correct with fixes 1, 2.
*No circle.* 7A2 uses from 7B only Lemma 13'; its proof uses from 7A2 only Lemma B (with Lemmas 1', 0(a)), and none of them uses (N) or tau.

# Section 6, item 5: the nine points
(1) Lemma 1': correct. (2) Lemma B: (N) not used. (3) Constants in Lemma 2': correct, k_0 = 0 off A by 4.4. (4) Lemma 3' at atoms with chi not 0: correct, (X2) is the vanishing circulation. (5) Lemma J: correct. (6) Prop. 4', (iii), (iv): fixes 1, 2. (7) J > -oo: correct. (8) (N): used once, on A. (9) 4.6: fix 4.

# 1. Does this answer the question of the source? What stays open
Together with the converse (7B, not audited here except Lemma 13') it extends the description by combs and embeddings to all finite positive measures, i.e. to the full class of the source; the equation at the atoms remains a separate condition, the balance (d). For purely atomic measures the theorem contains only existence and uniqueness of the lines; the equation is the balance alone. *Open:* a condition on the comb that decides whether it has a balanced embedding.

# 2. Novelty and credit
No statement of this kind found (searches of today for targets -5, -6). To be cited as before: Nazarov, Sodin, Volberg (gradient lines of log|f|), Hamilton, Leung, Bishop, Lin and Rohde (welding and laminations), Strebel. For atoms with fixed positions: Martinez-Finkelshtein and Rakhmanov (critical measures).

# What I did not check
Items (1), (2) and part (G) of the sheet; text [A] beyond my own audit of it; text 7B except Lemma 13'; text 5B except Lemmas 7-13 (read once).
