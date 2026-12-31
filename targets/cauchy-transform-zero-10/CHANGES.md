Curated by Paata Ivanisvili

# CHANGES: published texts of target cauchy-transform-zero-10 (problem N054)

| published text | md5 | made from | md5 | changes |
|---|---|---|---|---|
| constructor_C1_v2.md (Theorems C1, C2) | 918ae8ae89fe9de053aa1e8d6dbdb469 | earlier_versions/constructor_C1.md, the audited text | 690810f0081bac97c5482e54b6c7d85b | 16, list A |
| constructor_C4_v2.md (Theorem C4) | 873c6fe36049e91302da6ac4a4dc6512 | earlier_versions/constructor_C4_point_charges.md, the audited text | 337037921e0294d7529595b49df0ad58 | 2, list B |
| constructor_C3.md (Theorem C3, remarks on point charges) | c44b016512a627d668bb80004016284a | earlier_versions/constructor_C1_addendum_v2.md; before it earlier_versions/constructor_C1_addendum.md, the audited text | fdb87063ede77a8f46113a5cb58f0d42, 9753884d1cb8b215686c96f7c1484e4b | 13, list B; then list C |

`constructor_C5_positive_line.md` (Theorems C5, C6; md5 70226357eceead78434d9386cf5b84f6) is the audited text itself; nothing had to be changed. Its status line ("checked by nobody else yet") is the one of the time before the audit.

No statement of a theorem changes. An auditor compared versions 2 with the audited texts by a program: every listed replacement is carried out, and there is no other difference (`delta_check.md`: all three VALID).

**List C: constructor_C1_addendum_v2.md -> constructor_C3.md** (by the editor, no mathematics). Title; status line; references to version 2 of the two other texts (two places); one sentence for the blind reader is removed; Section 3, a draft of a paragraph for the sheet, is removed, because the sheet itself replaces it.

# List A

# constructor_C1.md (audited) -> constructor_C1_v2.md: all changes

"audit 1" = n054_NB_audit_hostile.md, "audit 2" = n054_NB_audit_hostile_2.md, "errata" = n054_NB_audit_version/errata_C1.md. No statement and no estimate is changed. Everything that is not listed here is identical.

**1. title** (audit 2, cosmetic (a))
*Old:* # N054, measures with atoms: no Borel condition on the surface and the sign replaces the equation at the atoms (Theorem C1)
*New:* # N054, measures with atoms: no Borel condition decides whether a surface with a sign has a balanced embedding (Theorems C1 and C2)

**2. first lines** (status)
*Old:* *Status: written by one constructor, checked by nobody else yet.* [1] = constructor_1_v2.md, [2] = constructor_2_v2.md (target -8). Quoted are: [2], Theorem 5(a), (b) and Lemma 10 (surfaces with a sign, embeddings, end points);
*New:* *Status: version 2. Version 1 (constructor_C1.md, md5 690810f0081bac97c5482e54b6c7d85b) has two independent hostile audits (VALID, small fixes) and a blind reconstruction of level 1 with another construction. The fixes are carried out here; CHANGES_C1_v2.md lists them with the old and the new texts.* [1] = constructor_1_v2.md, [2] = constructor_2_v2.md (target -8; the published copies constructor_1.md, constructor_2.md have the same numbers). Quoted are: [2], Theorem 5(a), (b), Lemma 10 and 5.1 (surfaces with a sign, embeddings, end points; for a connected surface the condition (N_e) does not depend on the embedding);

**3. Section 0, definition of "balanced"** (F2; audit 1, Fix 1)
*Old:* If Z' is another embedding of (M,iota), then (M,iota,eps,Z') gives another measure nu' in U. Z' is called *balanced* if C(nu')(x) = 0 at every atom x in C of nu', that is, if nu' is a solution.
*New:* If Z' is another embedding of (M,iota) and (N_e) holds for it - this is so for every embedding if (M,iota) is connected ([2], 5.1), and the surfaces of the measures nu_T below are connected (9.2 (4)) -, then (M,iota,eps,Z') gives another measure nu' in U. Z' is called *balanced* if (N_e) holds for it and C(nu')(x) = 0 at every atom x in C of nu', that is, if nu' is a solution.

**4. Section 0, the space SS** (errata E2)
*Old:* Let SS be the set of all surfaces with a half-turn and a sign on the fixed set C x {1,-1}, with the topology of convergence in measure (the definitions are in 9.1).
*New:* Let SS be the set of all systems (measure, eastward flow, northward flow, half-turn, sign) on the fixed set C x {1,-1}, with the topology of convergence in measure (the definitions are in 9.1; the condition (S) is not required, so SS is larger than the set of the surfaces).

**5. Section 0, after Theorem C2** (F3; audit 1, Fix 3)
*Old:* So the equation at the atoms cannot be replaced by a Borel condition on the measure, and not by a Borel condition on the surface and the sign.
*New:* So one cannot decide by a Borel condition on nu in U, nor by a Borel condition on the surface and the sign, whether the surface carries a solution: the words "there is an embedding" cannot be removed. (For a given measure the equation at its atoms *is* a Borel condition, and the set of all solutions is a Borel subset of M(C). What is not Borel is the existence of an embedding that satisfies these equations.)

**6. Section 0, Idea** (audit 1, Fix 4)
*Old:* E_T consists of segments ("holes") H_u, one for every node u of T, and of limit points.
*New:* E_T consists of segments ("holes") H_u, one for every node u of T^ that is not a root (T^ consists of two copies of T, Section 2), and of limit points.

**7. 5.4** (F1; audit 1, Fix 1)
*Old:* **5.4. The measure.** (5.1) follows from
*New:* **5.4. The measure.** M is connected (9.2 (4); the proof there uses only 5.1 and 5.3). So (N_e), which holds for Z, holds for every embedding f o Z, too ([2], 5.1), and [2], Theorem 5(a), can be applied to (M,iota,eps,f o Z); it gives a finite measure. (5.1) follows from

**8. 7.1, last lines** (audit 1, Fix 2)
*Old:* All x_v are different from oo (Lemma 5), so C_r(x_v) -> 0 as r -> 0 for all v.
*New:* All x_v are different from oo: x_v is a limit of values of f at points of D_j\E (along an orbit that tends to z_v), so it lies in the closed set Del_j, which does not contain oo. So C_r(x_v) -> 0 as r -> 0 for all v.

**9. 8.4, after (8.8)** (audit 2, cosmetic (c))
*Old:* If z_v is not in E, f'(z_v) and f''(z_v) are the derivatives of f.
*New:* If z_v is not in E, f'(z_v) and f''(z_v) are the derivatives of f; if z_v is in E, they are defined by the series in 8.2 and above.

**10. 9.1** (audit 1, Fix 4)
*Old:* This topology is given by a metric.
*New:* This topology is given by a metric. SS is a standard Borel space (a Borel subset of a product of spaces of measurable maps, with the convergence in measure); so "Borel" has its usual meaning.

**11. 9.2 (1)** (errata E1)
*Old:* and F_{T_n}^2 -> F_T^2 uniformly on K.*
*New:* and F_{T_n}/F_T -> 1 uniformly on K; in particular F_{T_n}^2 -> F_T^2 uniformly on K.*

**12. 9.2 (1), bracket** (errata E1)
*Old:* the factors A_u^2, P_u^2 of all these u differ on K from 1 by at most eps_u.]
*New:* the factors A_u, P_u of all these u are holomorphic in a neighbourhood of K and differ there from 1 by at most eps_u.]

**13. 9.2 (2), bracket** (errata E1)
*Old:* along a trajectory e^{i theta}F_T del is the continuation of a square root of e^{2i theta}F_T^2, so this is the continuity of the solutions of differential equations with respect to parameters and initial values.]
*New:* along a trajectory h = e^{i theta}F_T del is the continuation of a square root of q = e^{2i theta}F_T^2, and (z,h) solves dz/ds = 1/h, dh/ds = q'(z)/(2h^2) (for psi: with the factor i on the right sides). By (1) q, q' and the starting value h(0) depend continuously on (T,theta,x). So this is the continuity of the solutions of differential equations with respect to parameters and initial values. If z(s) is not on a cut, then del at the time s is h(s)/(e^{i theta}F_T(z(s))), so it converges, too.]

**14. Section 10, Remark (5)** (audit 1, Fix 3)
*Old:* is not equivalent to any condition that is a Borel condition on the measure, in particular not to a Borel condition on the surface and its sign.
*New:* is not equivalent to any Borel condition on the measure nu in U, and, by Theorem C2, not to a Borel condition on the surface and its sign.

**15. Section 10, new Remark (6)** (audit 2, Section 3, item 4)
*Old:* **Not claimed.**
*New:* (6) *How the limit at an atom is taken.* Section 7 uses the equation only at the radii tau_i, and the computation in Lemma 5(b) is the same, with the same error, for all radii in (tau_i,2tau_i); Section 8 gives the limit over all radii. So Theorems C1 and C2 are also true if "balanced" is defined by the limit of the means over the radii in (rho,2rho), [2], (0.3).
**Not claimed.**

**16. Section 10, used texts** (audit 2, cosmetic (b); audit 1, Fix 1)
*Old:* [1], proof of Lemma 1, first lines; [1], 5.2 with its Remark; [2], Theorem 5(a), (b), (d) and Lemma 10.
*New:* [1], proof of Lemma 1, first lines; [1], 1.3 (Z is injective on M/iota) and (P); [1], 5.2 with its Remark; [2], (0.1), Theorem 5(a), (b), (d), Lemma 10, 1.4 and 5.1.

# List B

All changes after n054_C4_audit_hostile.md. Everything that is not listed is identical.

# constructor_C4_point_charges.md -> constructor_C4_v2.md

**1. First lines** (status)
*Old:* *Status: written by one constructor, checked by nobody else yet; tested numerically (code/test_point_charges.py).
*New:* *Status: version 2. Version 1 (constructor_C4_point_charges.md, md5 337037921e0294d7529595b49df0ad58) has a hostile audit (VALID; one remark changed) and a blind reconstruction of level 1; tested numerically (code/test_point_charges.py, code/test_C4_constants.py).

**2. Section 5, Remark (4)** (Fix 1)
*Old:* There is no such theorem for them: if all m_j > 0 and the sum of m_j m_l|x_j|/|x_j-x_l| is finite, then (0.1) gives 0 = sum_j m_j x_j sum_{l not j}m_l/(x_j-x_l) = (1/2)sum_{j not l}m_j m_l > 0.
*New:* For them this text decides nothing. If all m_j > 0 and the sum of m_j m_l|x_j|/|x_j-x_l| is finite, then (0.1) gives 0 = sum_j m_j x_j sum_{l not j}m_l/(x_j-x_l) = (1/2)sum_{j not l}m_j m_l, so there is only one charge. Without this summability there are infinite sets of positive charges in equilibrium, for example x_j = tanh(ju), m_j = 1/cosh(ju), j in Z, u > 0 [1/(x_j-x_l) = cosh(ju)cosh(lu)/sinh((j-l)u); found by the auditor]. Whether the sets of positions of positive charges in equilibrium form a Borel set is not decided here.

# constructor_C1_addendum.md -> constructor_C1_addendum_v2.md

**1. First lines** (status)
*Old:* *Status: written after the version of 3:54 PM PT was frozen; checked by nobody else yet.*
*New:* *Status: version 2 (version 1: md5 9753884d1cb8b215686c96f7c1484e4b), with the fixes of a hostile audit (Theorem C3: VALID WITH FIXES).*

**2. Theorem C3, statement** (Fix 2)
*Old:* So BAL is a complete analytic set.*

*New:* So BAL is a complete analytic set.*
Here an embedding Z' is called balanced if there is nu' in SOL with Cc nu'(Z'(x)) = eps(x)/Z'_phi(x) for a.e. x in M and Cc nu' = 0 a.e. off Z'(M). If M is connected, this is the definition of C1, since then (N_e) holds for every embedding ([2], 5.1), and [2], Theorem 5(a), gives exactly one such measure.


**3. (b), elementary measures** (Fix 2)
*Old:* They form a standard Borel space, and
*New:* They form a standard Borel space (coded by the arcs as C^1 embeddings of [0,1], the atoms and the polynomials), and

**4. (b), bracket** (Fix 2)
*Old:* [For subsequences, which may depend on theta: [2], 3.1 and 3.2, and [1], Lemma 7. If the whole sequence did not converge for uncountably many theta, we choose for these theta subsequences that stay away from the flows of the surface of e^{i theta}nu; but for all of these theta but countably many a further subsequence converges to flows of an item of e^{i theta}nu, and these are unique by [2], 3.5, a contradiction.]
*New:* [[1], 3.13, first part, and [2], 3.3; the proof of 3.7 in [1] allows any choice of the subsequences.]

**5. (c), bracket** (Fix 2)
*Old:* [By [2], Theorem 5(a), the measure of (M_nu,iota,eps,Z') is the only one with this property; the embedding is balanced iff it is in SOL.]
*New:* [This is the definition of a balanced embedding.]

**6. Section 2** (Fix 3)
*Old:* The construction of C1 cannot be copied: it uses
*New:* I do not know how to copy the construction of C1: it uses

**7. Section 2** (Fix 3)
*Old:* one has (Cc nu)^2 = sum_j m_j^2/(z-x_j)^2, without simple poles.
*New:* one has (Cc nu)^2 = sum_j m_j^2/(z-x_j)^2, without simple poles (if the double sum diverges, simple poles can occur at limit points of the atoms: for x_j = tanh(ju), m_j = 1/cosh(ju), M = sum m_j one has (Cc nu)^2 = sum_j m_j^2/(z-x_j)^2+(M^2-sum_j m_j^2)/(z^2-1)).

**8. Section 2, last lines** (Fix 1)
*Old:* no such theorem; with the summability just named only a single charge is in equilibrium (C4, Remark (4)).
*New:* not decided in C4 (C4, Remark (4)).

**9. Section 3, title** (Fix 4 (a))
*Old:* **What is known on solutions with atoms.**
*New:* **What is known on complex solutions with atoms.**

**10. Section 3** (Fix 4 (b))
*Old:* The same is true for point charges alone. For finitely many points it is linear algebra whether they can carry charges, all different from zero, in equilibrium. For infinitely many points no Borel condition on the positions decides it, not even on a line.
*New:* For point charges alone there is a similar result on the positions: for finitely many points it is linear algebra whether they can carry charges, all different from zero, in equilibrium; for infinitely many points and real or complex charges of finite total variation this is again a complete analytic question, even for bounded sets of isolated points on a line.

**11. Section 3** (Fix 4 (c))
*Old:* with one end, near which the sign has no jumps, a balanced embedding always exists;
*New:* with one end a balanced embedding always exists: send the end point to infinity;

**12. Section 3, last sentence** (Fix 4 (d))
*Old:* *Not covered by this paragraph:* the same question for positive measures and folded combs with atoms.
*New:* *Not covered by this paragraph:* positive measures; for them it is not known which folded combs with atoms have a balanced embedding, and nothing is proved here on the sets of positions of positive charges. [This paragraph is replaced by SHEET_paragraph.tex.]

**13. Section 3, label** (Fix 4 (e))
*Old:* With atoms a complete list up to one equation at every atom, and a proof that
*New:* With atoms a complete list up to one equation at every atom and, for complex measures, a proof that
