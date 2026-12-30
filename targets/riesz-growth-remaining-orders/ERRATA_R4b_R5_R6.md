Curated by Paata Ivanisvili

# Corrections to constructor_R4b.md, constructor_R5.md, constructor_R6.md (after EX/n055_R456_audit_hostile.md: VALID WITH FIXES)

30 December 2026. I checked and accept all points. The audited files are not changed.

1. **R4b, (2.1).** Read: "(2.1) holds for t_2 <= r <= T_2. If r < T^{eps_1}t, then a|x_{N_1}-b_1| <= CT^{3eps_1}at^2/T = CT^{3eps_1}varpi t^2/(lam T) <= CT^{3eps_1-eps_*}varpi r, because lam T >= T^{eps_*}t_2 and t <= t_2 <= r." In Section 4, Case II, write eps_1 < eps_7 (so that 8rho_0 <= t_2).
2. **R5, definition of H_lam; R4b, Section 2.** The dyadic sums run over lam <= 2^i <= T/2 (not T/4), so that all charges of B(0,T/8) are counted. In R6 (y = 0) nothing changes.
3. **R6, Lemma 2.2.** Assume |q+F(x)-q'| <= G for x in E cap B(0,9R) (not 8R). In both applications this holds with another constant.
4. **R6, Section 4, regime F, the case h_2 < 1.** Add: "If T^{eps_4/2}h_2 < 1, then [H4, 5.1, 5.2] give en_1(4)+H_1^2 <= T^{eps'}(varpi t_2)^2, and Lemma 2.1 with R = 1 gives varpi t_2 >= T^{-eps'}. As varpi <= a <= C/T, t_2 >= T^{1-eps'}, so h_2 >= t_2^2/T >= T^{1-2eps'}, a contradiction."
5. **Cosmetic, R6.** In 2.2 the letter P is used in two meanings (read calP for MR^{1-s}+RG). In Section 5 the case rho_0 < 1 cannot occur (t^2 <= T gives t_3 <= T^{9/16}, but at_3^3 >= T^{1-eps'} needs t_3 >= T^{2/3-eps'}). s = 3 is not covered by R6. Section 2 holds for all real s > 5. The input (NG) is now proved: [H4, Theorem H5, 5.1, 5.2] (hostile audit: VALID).
