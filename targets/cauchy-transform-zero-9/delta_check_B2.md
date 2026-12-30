Curated by Paata Ivanisvili

# N054, version 2, part B2: last reading of constructor_B2_v2.md

Frozen file: `n054_v2_audit_version/constructor_B2_v2.md`, md5 b1ee45843e6141bf758cd3cc88bae54a (checked). Used: constructor_2_v2.md [2] (md5 d909d652...), constructor_1_v2.md [1] (md5 5ae0c864...), constructor_B1_v3.md (md5 3f4e40f1...). Read 30 December 2026, 14:01 to 14:16 PT. No blind reconstruction was read.

## 0. Verdict table

| Item | Verdict | Remarks |
|---|---|---|
| Theorem B2, all proofs | **OK** | the statement is the one that I audited; (P), (S) now as in B1, version 3 |
| Repairs of my issues 1 to 7 | **OK** | table in Section 1 |
| Section 5, item 3: surfaces with ends, criterion (c) | **OK** | decided with [2], Theorem 5(b) |
| Section 5, item 3, last sentence, and the clause in Section 0: "(c) is a criterion for the comb", "P = Q in another form" | **FIX 1** | not proved: the comb is the surface for theta = 0, which (P) excludes. My own fix in the first audit had missed this |
| Section 5, item 4: balance | **OK**, wording **FIX 2** | decided with [2], Theorem 5(c); the claim on two atoms is proved |
| References | **FIX 3** | [A8], [2] must point to version 2 |

No gap in Theorem B2, no alarm.

## 1. Issue -> repair

| My issue (n054_B2_audit_hostile.md) | Place in version 2 | Result |
|---|---|---|
| 1 (Corollary, direction theta) | Section 0, "For solutions" | done, my text |
| 2 (3.3, polygons chosen after the points) | 3.3 | done, my text, with the numbers l_m |
| 3 (same b_r; U_r from Step 4) | 3.2 | done |
| 4 (Example (2), M connected) | Section 0, Examples | done |
| 5 (connected up to null sets, mu(M) > 0; Sections 1 and 2 of [B1]) | Section 0; Section 5, item 1 | done |
| 6 (clause on positive measures; Example (3) directly) | Section 0 | done; but see Section 3 below (comb and theta) |
| 7 (credit) | Section 0, "Classical case" | done |

The rest of the text was compared word by word with version 1 (14:07 PT): there are no other changes except "l = l_m" (Lemma 4, 3.2, 3.3) and Section 5, items 3, 4, 7.

## 2. Section 5, items 3 and 4 (my two open items), checked with constructor_2_v2.md

**Item 3.** Theorem B2 uses (S), (P), connectedness, and from [1] Lemma 1, 1.3, (1.6). None of these uses (N) ([2], 1.4 says the same). So it holds for surfaces with ends, and an embedding is a map with (E1), (E2), (E3) as before (Lemma 10 only adds that the ends have end points). For nu(C) not 0 without atoms nu^ = nu-nu(C)del_oo has one atom, at oo; so there is one end x_1 = oo ([2], Theorem 5(b)). Another embedding L o Z gives a measure without atoms only if L(x_1) = oo ([2], Theorem 5(a): nu({x_j}) = m_j not 0 for x_j in C); so L(z) = az+b. **OK**, except for the last sentence (FIX 1).

**Item 4.** I checked [2], (4.1) and Theorem 5(c) again. With kap = -1/(x_j-a), a = L^{-1}(oo), one gets beta'_j = (beta_j-kap m_j)/L'(x_j), so beta'_j = 0 is beta_j = m_j/(a-x_j), that is a_j(Z) = x_j+m_j/beta_j = a. This agrees with the computation in version 1, item 4, that I had checked before.
- *(b) holds:* all embeddings are L o Z, and (0.4) depends on L only through a. So the balance is a condition on (M,iota,eps). At most one a for three or more ends: an end with x_j not in {a,a'} would give a_j = a and a_j = a'; two different points a, a' cover at most two end points.
- *At least two atoms:* for the solution nu itself beta_j = 0, a_j(Z) = oo at every atom in C. If L o Z gives another solution, one of the two atoms is not a, so a = a_j(Z) = oo and L(z) = az+b. **Proved.** With one atom x_1 this fails for a = x_1, as it should.
- *(b) fails:* the example [2], 4.4, was recomputed (h''(0) = -2 eta/p^3, a_1(Z_1) = -eta/p+(p^3/eta)(1-eta/p^2)^2): correct.

## 3. New problems, with the exact text of the fix

**FIX 1 (comb and direction).** The comb of a positive measure is the surface with the flows for theta = 0. There psi moves along the level lines, and the level line of a class C is closed with the period |C| (for the arcsine measure: v -> v+t on the circle u = const). So (P) fails for theta = 0, and Theorems B1, B2 do not apply. [Reader R5 found the same fact for the first page of [1] (n054_v2_delta_R5.md, N3 and Step 4, with the reason for all positive measures); I read that report after I had written this.] For theta not in Theta(nu) Theorem B2 applies to M(nu,theta), but it is not shown that an embedding of the comb (absolutely continuous along the lines and levels of theta = 0) is an embedding of M(nu,theta), or conversely. *Replace in Section 5, item 3* "For *positive* measures the surface is the comb with its copy; so (c) is a criterion for "only one embedding" also if the support is not compact, a case that the sheet lists as open." *by:*
> "For *positive* measures and theta outside of the countable set of [2], Theorem 5(b), (c) is a criterion for "only one embedding" of the surface M(nu,theta), also if the support is not compact. The comb with its copy is the surface for theta = 0. There almost all orbits of psi (the level lines) are closed, so (P) and this theorem do not apply to it. I do not prove that the embeddings of the comb and those of M(nu,theta) are the same."
[Optional remark for the author: if K is a Dirichlet function on M(nu,theta_1), then by Lemma 2 of constructor_B3.md the field K conj(e^{i theta}F) has, for every theta and after cut-offs, a finite measure as divergence. To see that K is absolutely continuous along the lines of the direction theta one needs that these lines are the only curves with this direction field, for measures on curves and not only for flows; [1], 3.11 (c), is the argument that would have to be adapted.]

*Replace in Section 0* "For positive measures with compact support this is, if the statements on ends in constructor_2.md are correct (Section 5, item 3), the criterion P = Q in Theorem 1(f) of the sheet in another form; here nothing is assumed about the support." *by:*
> "For positive measures with compact support the criterion P = Q in Theorem 1(f) of the sheet is the corresponding statement for the comb, that is, for the direction theta = 0, which (P) excludes (Section 5, item 3); here nothing is assumed about the support."

**FIX 2 (item 4, the bracket).** It is not clear whether the existence of the limits is an assumption or a part of the condition. *Replace* "the surface with this branch carries a solution if and only if for one (every) embedding Z there is such a point a [if the limits (0.3) exist and the limit in (0.2) exists after L]" *by:*
> "a surface with (N_e) and this branch carries a solution if and only if for one (every) embedding Z there is a point a with the following property: at all ends with x_j not a the limit (0.3) exists and a_j(Z) = a, and for L with L(a) = oo the limit in (0.2) exists at L(x_j) for L o Z"

**FIX 3 (references).** [A8] = constructor_1_v2.md (md5 5ae0c8649b7487d615d47b7d670e9b02), [2] = constructor_2_v2.md (md5 d909d652002483d80f1b98ce6a993c88); delete "being checked" when the round is finished. The numbers that are quoted (Definition 1, Lemma 1 with Step 4, 1.3, (1.6), Theorems 1, 2, 4(c); Definition 5, (N_e), (0.2) to (0.4), Theorem 5, 4.4) are the same in version 2. "countably many ends" -> "at most countably many ends".

**Optional credit.** For Jordan curves and conformal weldings a dichotomy like the one in Theorem B2 (one Moebius class or continuum many) is in R. Hu and H. Liu, arXiv:2612.41680 (25 December 2026; I read the abstract only). It can be cited in Section 0, "Classical case".

*Definitions.* (S) in [1], version 2, contains "no exceptional crossings" and another form of the small flux; (S) in [B1], version 3, does not contain the first one, but gets it from (S3) and injective orbits (Lemma 0 there). The flux condition of [1] implies that of [B1] [if {phi_a v : -1 <= a <= 0} meets k_s((-r,r))\H for a set of s of positive measure, take the half of [-1,0] that contains a set of these times of positive measure for s; then y = phi_a v for one of them is in P*, and v is in phi_{[0,1]}P*]. So the surfaces of [1] and [2] are surfaces in the sense of [B1], [B2], and the quoted lemmas of [1] hold for the latter.
