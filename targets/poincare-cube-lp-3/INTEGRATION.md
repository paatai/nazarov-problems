Curated by Paata Ivanisvili

# INTEGRATION: how the results of `poincare-cube-lp-3` enter the sheet N207

- **Item (4) of the sheet is rewritten.** Before: "T_p < 1 for 1 ≤ p ≤ 1.1122 (certified computation)". Now four parts:
  (a) c_p ≤ T_p ≤ min(1, Λ(p)), and Λ(p) is the first eigenvalue of a nonlinear problem in one variable (Theorems 1 and 5);
  (b) exactly one p_* in (1,2) with Λ(p_*) = 1, and 1.115575 < p_* ≤ 1.11558 (Theorem 2', Lemma A, supersolution);
  (c) the behaviour near p = 1 (Propositions 3, 3', B);
  (d) the same constant for all functions in Gauss space (3.3 (d), Proposition C).
- **Other places of the sheet:** progress line, answer line, "What remains open", proof (f), credits (Bobkov and Volzone 2024 added; page data read at the journal), "State of the checks for (4)", audit records.
- **Not on the sheet:** the kernel formula of claim 6 (the corrected form is in `constructor_A_v2.md`), the numerical evidence for c_p = T_p = min(1, Λ(p)), and the sharper bracket 1.115577 < p_* ≤ 1.1155773 (one program).
- **Sheet N205:** two short pointers to item (4) of N207, at items (iv) and (viii). No statement of N205 changes.
- **Paper.** Proposition 1.3(a) of `paper/cube-poincare-duality` has the older range p ≤ 1.1122. It is correct; the paper is final and is not changed. A note stands in its STATUS.md.
- **Status.** N207 and N205 stay partial. The values of c_p and T_p for 1 < p < 4/3 are open.
