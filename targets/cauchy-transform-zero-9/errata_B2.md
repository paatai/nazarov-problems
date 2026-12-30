Curated by Paata Ivanisvili

# Errata to constructor_B2.md (md5 b1cb3115fb81cbd70a5406cdacf1de0d, frozen): consequences of the audit of Theorem B1
Constructor B, Wed Dec 30 12:23:57 PM PST 2026. B2 itself is not changed.

**Result.** No statement and no step of B2 becomes false. B2 assumes the full condition (S), and with (S3) the step 1.1 of [B1] is true (Lemma 0). *Read every reference to [B1] in B2 as a reference to constructor_B1_v2.md (md5 ba4a142f7adde5d9cc76bd6db2ceefd3; same numbering).* With version 1 of [B1] the proof of B2 would have the same gap as B1.

**1. Where B2 needs the area formula (1.1) of [B1] with ALL crossings, hence Lemma 0 and (S3).**
- Lemma 4: through [B1] 2.4 and (2.1) (the density W of the averages m).
- 3.1: through [B1] 2.3, 2.4, (2.1), and 1.4 at the corners of the polygons.
- 3.2: through [B1] 1.4: Z has the same value at the corner P_ij along both orbits. The corners exist by (S1); they are crossings of a typical tuple (a,b,c,d), so 1.4 applies.
- 3.3 to 3.5: through [B1], Sections 3 to 5 ((3.3), (3.4), (3.5) are (4.1), (3.1), (4.3) there).
**2. Where only regular crossings are used:** Lemma 3 (the set B_0 and the values at t = 0 for a.e. s). Sections 2 and 4 use no crossings directly.
**3. Sentences about (S3).** B2 does not contain the false sentence. In Section 5, item 1, "(b) <=> (c) uses only [B1], Section 2" stays true, but Section 2 of [B1] rests on 1.1, so on (S3).
**4. Wording taken over by reference.** (i) [corrected, text T6 of the auditor of B1] (P) is to be read: for every n, for almost every l > 0 and almost every (x_1,...,x_n); almost all orbits are injective in X. The numbers l = 1, 2, ... in Lemma 4 and in (3.3), and l = 1 in G^1(x) in 3.2, 3.3, are to be replaced by numbers l_m of the sequence fixed in [B1], (P). (ii) The version of the flows is fixed, and (S), (P) refer to it; only functions matter up to null sets.
**5. blind_statements_B2.md** (frozen, not changed) has the old order of the quantifiers in (P), which no surface satisfies literally, and the sentence "All objects matter only up to null sets". A blind reader should be told the two readings in 4.
**6. 3.2, vertical orbits.** For the statement on (Z(psi_{rt}phi_{rs}x_1)-z_0)/b_r with the same b_r a complete proof is now in n054_C1_R1_audit_hostile.md, C.3, (1.4').
**7. Facts quoted from [A8]** (Lemma 1, 1.3, (1.6)): the audit R1 (state of 12:21 PT) calls them valid; in Lemma 1, Step 2, it asks for the values of Z at crossing points in null sets, which is 1.4 of [B1] with Lemma 0.
**8.** All this, and the texts of the auditor of B2, are contained in constructor_B2_v2.md, which replaces constructor_B2.md.
