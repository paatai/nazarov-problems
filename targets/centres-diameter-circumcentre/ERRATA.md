Curated by Paata Ivanisvili

# Corrections to `constructor_A.md` (from the hostile audit `audit_hostile_A.md`)

No proof changes. F1 to F4 concern remarks, K1 to K3 are cosmetic. The complete replacement texts are in Section 3 of the audit. The file `constructor_A.md` is the audited version and was not edited.

- **F1 (Section 5, last bullet).** The reason given for the asymptotics of h*_d is wrong: Corollary 3 (c) alone gives only (1/√2)(1−(3/2+√2)/d). Read: "By Corollary 3 (b), h*_d ≥ (1/√2)(1−4/d)+O(d⁻²); by Theorem 2, h*_d ≤ Δ_d, so the formula of the sheet gives h*_d = (1/√2)(1−4/d)+O(d^(−3/2))."
- **F2 (Conjecture, second half; last line of Section 11).** "h*_d = h_{m,d} with m = max{1, ⌊(d−1)/2⌋}" is contradicted by numbers for d = 11, 13, 15, where m = 4, 5, 6 gives larger values than ⌊(d−1)/2⌋ = 5, 6, 7. Read: "Δ_d = h*_d for every d ≥ 2" as the conjecture, and as a numerical remark: the maximum over m is attained for m = 1 (d ≤ 4), 2 (d = 5, 6), 3 (d = 7, 8), 4 (d = 10, 11), 5 (d = 12, 13); for d = 9 the values for m = 3 and m = 4 are nearly equal. Some values of the table in Section 5 for m ≥ 3 can be raised (table in F2 of the audit).
- **F3 (Section 6, after Lemma 5; ledger L5).** "Only the heights s_j enter" holds for C = 1, and over the full simplex for every C. Over a proper face and for C ≠ 1 the shape of the contact simplex enters, too.
- **F4 (Section 11, sentence after the theorem).** "Numerically this is so" says too much. The experiments cover regular contact simplices, tilts up to 0.4 and special families of bodies. Also h*_4 = c_4/2 is numerical.
- *K1 (Section 11).* T ≢ 0, and K is named in the theorem.
- *K2 (Section 3).* After "upper semicontinuous version": T² ≤ q_m remains true, because q_m is continuous.
- *K3 (Lemma 5).* The points p_0, …, p_n are affinely independent with 0 in the relative interior of their hull.

Theorem K of the sheet uses the texts of F1, F2, F4 and K1. Lemma 5 and Sections 6 to 8 are not on the sheet.
