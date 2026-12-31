Curated by Paata Ivanisvili

# Delta check: constructor_C1_v2.md, constructor_C4_v2.md, constructor_C1_addendum_v2.md (N054, target cauchy-transform-zero-10)

Started: 30 Dec 2026 18:17 PST. md5: C1_v2 918ae8ae89fe9de053aa1e8d6dbdb469, C4_v2 873c6fe36049e91302da6ac4a4dc6512, addendum_v2 fdb87063ede77a8f46113a5cb58f0d42 (all agree with the task).

## 1. Is there any other difference?

I applied the listed replacements (16 for C1, 2 for C4, 13 for the addendum) by a program to the audited versions (md5 690810f0..., 337037921..., 9753884d1...). Every old text occurs exactly once; the results are identical, character by character, with the three new files. **So there is no other difference.**

## 2. constructor_C1_v2.md

| No. | Fix carried out? | New sentence right? |
|---|---|---|
| 1, 2 title, status | yes | yes; the published copies of [1], [2] (repository, targets/cauchy-transform-zero-8) have the same numbers of sections, lemmas and theorems as the versions used here (compared by a program) |
| 3 definition of "balanced" with (N_e) | yes (my Fix 1) | yes; for the connected surfaces of nu_T nothing changes |
| 4 SS = systems without (S) | errata | yes: 9.1 does not ask for (S); C2 speaks only about those S in SS that belong to solutions |
| 5 sentence after C2 | yes (Fix 3) | yes; the set of all solutions is Borel (Kechris 17.25) |
| 6 Idea, nodes of T^ | yes (Fix 4) | yes |
| 7 5.4, connected, (N_e) | yes (Fix 1) | yes; the proof of 9.2 (4) uses only 5.1, 5.3, so there is no circle |
| 8 7.1, x_v != oo | yes (Fix 2) | yes |
| 9 8.4, meaning of f', f'' at z_v in E | cosmetic | yes |
| 10 SS standard Borel | yes (Fix 4) | yes |
| 11, 12 9.2 (1), F_{T_n}/F_T -> 1 | errata | yes: near K the cuts are the same, the quotient is the product of the factors A_u, P_u of the nodes in exactly one of the trees, holomorphic near K, each 1+O(eps_u) |
| 13 9.2 (2), system for (z,h) | errata | yes: h^2 = q(z), dz/ds = 1/h give dh/ds = q'(z)/(2h^2); for psi both right sides get the factor i; h(0) = e^{i theta}F_T(z)del is continuous at points off the cuts; del at time s = h(s)/(e^{i theta}F_T(z(s))) |
| 14 Remark (5) | yes (Fix 3) | yes |
| 15 new Remark (6), means over (rho,2rho) | new | yes: nu_f has no mass between the circles of radius tau_i and 2tau_i about x_v, so C_r(x_v) is even constant there; for (i) the full limit implies the limit of the means |
| 16 used texts | yes (Fix 1) | yes |
**constructor_C1_v2.md: VALID.**
- 18:18: C1_v2 saved

## 3. constructor_C4_v2.md

1 (status): yes. 2 (Remark (4)): my Fix 1, word by word; correct. All other lines are identical. **VALID.** (If Theorem C6 passes its audit, the last sentence of Remark (4) can point to it.)

## 4. constructor_C1_addendum_v2.md

| No. | Fix carried out? | New sentence right? |
|---|---|---|
| 1 status | yes | yes |
| 2 definition of balanced by nu' in SOL | yes (Fix 2) | yes; for connected M it is the definition of C1_v2. For M not connected the two texts use two definitions [here: a solution nu' exists; C1_v2: (N_e) and nu' a solution]; (N_e) and the solution imply the definition here; no theorem depends on the difference |
| 3 coding of the elementary measures | yes (Fix 2) | yes |
| 4 references for the convergence of the flows | yes (Fix 2) | yes ([1], 3.13, first part; [2], 3.3) |
| 5 bracket in (c) | yes (Fix 2) | yes, with No. 2 it is the definition |
| 6, 7 Section 2, simple poles | yes (Fix 3) | yes; the formula was tested up to 1e-98 |
| 8 positive charges | yes (Fix 1) | yes |
| 9 to 13 paragraph and label | yes (Fix 4) | yes (style: two colons in No. 11) |
**VALID.** SHEET_paragraph.tex, which replaces the paragraph, was not part of this check.

## 5. Result

All fixes of the audits listed in the two CHANGES files are carried out, every new sentence is correct, and there is no other difference. **C1_v2, C4_v2, addendum_v2: VALID.** Nothing has to be changed.
- 18:18: finished
