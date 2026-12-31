Curated by Paata Ivanisvili

# Second reading (letter B) of the changed places in constructor_A_ends2_final.md (md5 ba9d6ec598872de0074fc4eaddb4750c)

21:31 PT, 30 December 2026. Read: the list in Section 14 (32 changes) and all changed places; completely: Section 11 (new proof of Theorem E5, remark on the space (i)), Lemma 16', the second proof of Theorem E6 (c), 12.5 (4). Not read again: the unchanged parts.

**Result.** No statement is wrong. Changes 1 to 8, 10 to 13, 15 to 32: right. Change 9 (Theorem E5): right, one sentence to add (R1). Change 14 (Remark on the space (i)): a small gap, repaired in R2.

| place | what I checked | result |
|---|---|---|
| 10.8, a.e. convergence (5) | bounded energies from (10.6), l = 1; bounded in measure by the closed graph theorem; Mazur | right |
| 11 (i), (ii) | laws with densities; crossing times have densities by the last sentence of (S2); values at the vertices | right |
| 11 (iii) | passing to A^{k_i}, sum_{j > i}C_j -> 0 | right |
| 11 (iv) | variation of 1_{A^k} in a cylinder that is not in the list is >= t'-o(1); if Re m = 0 or Im m = 0 one takes the other flow | right, see R1 |
| 11 (1) to (3) | density of the f_i; C: 2(64 pi/rho_1^2)+2 int|S_phi|^2, max n(4/9)^n = 4/9 at n = 1, Parseval with the ratio (2/3)^{2n} | right |
| 11 (vi), (vii) | both lists contain the same ends; k_m -> k a.e. by the polygons (0) | right |
| Lemma 16' | log|w|-log^+|w| = min(0,log|w|); u = m_1 log|q_1|; U(z) <= m log(1+|z|); 2e^{-(u-K)/m} for u > K+m | right |
| E6 (c), second proof | compact sections, Novikov (Kechris 28.8) | right |
| 12.5 (4) | k(a) = int(log^+|w|+min(log a,-log|w-x_1|))dnu; limits -oo, oo; H = J = 1 without atoms is impossible, since U = log cap-int log^+|w| <= 0 on the support | right |

**R1 (Section 11, (iv), (2), (vi); one sentence).** The surfaces in AA_1 and AA_2 need not satisfy (S), so [1], 1.3 ("Z is injective off a null set") cannot be quoted there. Add in (iv): "[On the cylinders this follows from (E2) alone: Z is holomorphic in the coordinate of a cylinder, and by (E2) the number of the preimages in the union of all cylinders is <= 1 for a.e. value; so Z is injective on every cylinder, and disjoint cylinders have disjoint images.]" In (2) the bound 64 pi/rho_1^2 for the integral of |h_phi|^2 off the disc also follows from (E2) alone: a.e. value w with |w-c| > 8/rho_1 is already taken in the disc, so h_phi = 0 a.e. off the disc where |h-c| > 8/rho_1, and the rest is (E2) for the function 1_{|w-c| <= 8/rho_1}.

**R2 (Remark on the space (i)).** AA_1 and AA_2 have to be disjoint in the whole space of measures. The text shows that nu determines sig only if nu is a solution off its atoms and th is not exceptional, because Lemma 9 of [1] compares a second pair of flows with the flow that is constructed in [1], 3.1 to 3.8. For other nu both sets could contain the same nu with different surfaces. *Repair:* add to the data of AA_1 and of AA_2: "nu is a solution off its atoms (a Borel condition), a sequence of algebraic solutions nu_n -> nu and a choice of the lines as in [1], 3.1 to 3.7 ([2], Section 3), for which |Y_th| = 0 and |Y_{th-pi/2}| = 0." These data exist for every nu in the Remark, they are given by countably many limits, and with them the flow of [1], 3.8 exists; so by Lemma 9 sig is this flow, for every nu that has the data. Then AA_1 and AA_2 are disjoint. The Remark is not used elsewhere.
