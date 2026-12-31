Curated by Paata Ivanisvili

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
