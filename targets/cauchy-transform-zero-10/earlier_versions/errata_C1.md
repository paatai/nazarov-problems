Curated by Paata Ivanisvili

# Errata to constructor_C1.md (frozen version, md5 690810f0081bac97c5482e54b6c7d85b)

Constructor B, 30 December 2026, 16:16 PT. My own second reading of all sections, line by line, is finished. No statement changes. Two corrections, both in connection with Theorem C2. Theorem C1 (Sections 1 to 8) is not affected.

**E1 (Section 9.2, (1) and (2): the sign of F at the starting point).** In (2) the starting value of the square root is e^{i theta}F_T(z)del. So one needs the convergence of F_{T_n} itself on K, not only of F_{T_n}^2. It is true for the same reason.
*In (1) replace* "and F_{T_n}^2 -> F_T^2 uniformly on K.\*" *by*
"and F_{T_n}/F_T -> 1 uniformly on K; in particular F_{T_n}^2 -> F_T^2 uniformly on K.\*"
*In the bracket after (1) replace* "the factors A_u^2, P_u^2 of all these u differ on K from 1 by at most eps_u.]" *by*
"the factors A_u, P_u of all these u are holomorphic in a neighbourhood of K and differ there from 1 by at most eps_u.]"
*In the bracket after (2) replace* "along a trajectory e^{i theta}F_T del is the continuation of a square root of e^{2i theta}F_T^2, so this is the continuity of the solutions of differential equations with respect to parameters and initial values.]" *by*
"along a trajectory h = e^{i theta}F_T del is the continuation of a square root of q = e^{2i theta}F_T^2, and (z,h) solves dz/ds = 1/h, dh/ds = q'(z)/(2h^2) (for psi: with the factor i on the right sides). By (1) q, q' and the starting value h(0) depend continuously on (T,theta,x). So this is the continuity of the solutions of differential equations with respect to parameters and initial values. If z(s) is not on a cut, then del at the time s is h(s)/(e^{i theta}F_T(z(s))), so it converges, too.]"

**E2 (Section 0, the space SS).** SS as defined in 9.1 contains all triples (density, two flows with the symmetry), also those that do not satisfy the condition (S) of a flat surface.
*Replace* "Let SS be the set of all surfaces with a half-turn and a sign on the fixed set C x {1,-1}, with the topology of convergence in measure (the definitions are in 9.1)." *by*
"Let SS be the set of all systems (measure, eastward flow, northward flow, half-turn, sign) on the fixed set C x {1,-1}, with the topology of convergence in measure (the definitions are in 9.1; the condition (S) is not required, so SS is larger than the set of the surfaces)."

*Remarks for readers of the reference files.* "[1]" and "[2]" are ref1_constructor_1.md and ref2_constructor_2.md of this folder. All numbers that are quoted ([1]: proof of Lemma 1, 1.3, 5.2 with its Remark; [2]: Theorem 5, Lemma 10, 1.4) are the same there.
