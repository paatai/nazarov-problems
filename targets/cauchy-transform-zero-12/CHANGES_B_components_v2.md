Curated by Paata Ivanisvili

# constructor_B_components_v2.md (md5 d8a62bb1575d3c0e02d58d66c3ffebd4) against constructor_B_components.md (md5 c9865cfa948e963976ec28ad6c018bfc)

Made at 21:37 PT, 30 December 2026, from n054_components_audit_hostile_1.md (R1: 0.1, H1, H2, Lemma 3, H5: VALID WITH FIXES) and n054_components_audit_hostile_2.md (R2: H3, H4, H6: VALID WITH FIXES). Program: make_B2_v2.py with parts_B2/replacements.py (22 replacements; every old text occurs exactly once). Numbering unchanged; new: 4.6, 5.4. The frozen file is unchanged.

**Statements that change**
1. **H3 (c)** (R2, Issue 1): the hypothesis "X has at least one end" was missing; without ends (c) is false (example in the text: q_0 = zeta+c zeta^2, |c| >= 2). H3 (d) covers surfaces without ends. The proof is the same.
2. **Corollary to H2, second sentence** (R1, F5): "M_i has a bounded embedding" means "the domain O_i is not in O_SB" only if a.e. orbit stays in O_i. If orbits leave O_i, it can be false: new example 5.4 (due to auditor 1; read line by line by me: right). Theorem H2 and the first sentence of the Corollary are not affected.
3. **H6** (R2, Issue 6): addition "the numbers R_c cannot be omitted", with proof in 4.6 (due to auditor 2; checked by me).
4. The sentence after H3 says now which part of H3 is used for (1) and (2) of H2 (R2, Issue 2).

**Reasons and details that were missing**
5. 0.1: why an isolated end lies in one component (R1, F1); why the surfaces of measures satisfy (N_e) in the form used here (R1, F2). 6. Section 1 (a): [B1], 5.1, uses (S2) (R1, F3). 7. End of the proof of Lemma 1: orbits stay outside of the free disc at all times (R1, F4). 8. 5.2, (N_e): the radii del_j = min(del,rho_j/2) (R1, F6). 9. 4.5: the component X_0 in the inequalities with i >= 1 (R2, Issue 3). 10. 4.4: k_1 = k_2 = 0, the matrix L_2 (R2, Issue 4). 11. 0.2: when the first inequality in (0.2) is needed (R2, Issue 5). 12. 2.3, 5.3: two half sentences (R1, C1, C4); 5.2: om for the direction, th for the angle (R1, C2).

**Credit** (R2, Issue 7; bibliographic data checked by me). Nehari (Trans. Amer. Math. Soc. 75, 1953), Bazilevich (Math. USSR Sb. 13, 1971, 626-629: necessary and sufficient condition for bounded injective functions by the same idea), Lebedev (Trudy Mat. Inst. Steklov 60, 1961, 211-231); Jurchescu (Pacific J. Math. 8, 1958).

*Not included:* remarks of the two blind readers (not opened by me). In blind_statements_B2.md Theorem H3 (c) has the same missing hypothesis.
