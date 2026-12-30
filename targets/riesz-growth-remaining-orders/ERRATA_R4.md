Curated by Paata Ivanisvili

# Corrections to constructor_R4.md (after the hostile audit, EX/n055_R4_audit_hostile.md: VALID WITH FIXES)

30 December 2026. The audited file (md5 5b222d24934094936f23f489ef580887) is not changed. The following lines are to be used in the final text.

1. **Section 4, definition of U.** Read U(y,R) = sum_{R<=2^i<=T/2}u(y,2^i) (T/2 in place of T/4). Reason: a charge of B(0,T/8) may have the distance 9T/64 from y, and the largest dyadic number <= T/4 may be smaller. B(y,T/2) is contained in B(0,T), so U(y,R_*) <= CMR_*^{1-s} stays true. Nothing else changes. (The same reading in R4b, Section 2, and in R5, R6: there the sums over 2^i <= T/4 of theta or u are to be read as sums over 2^i <= T/2.)
2. **Section 1, a > 0 for all (s,d).** Add: "If a = 0, then E is contained in the closed ball of radius T/8. Take the local equation with a radius n > T; there F_n = 0. A field that is constant on E gives q_n = 0; a field that is equal to x on E gives (1/2)int int|x-x'|^{1-s}dmu dmu = 0. So mu = 0, a contradiction. (Proposition 10.2 of Jaye-Nazarov.)" No condition on (s,d) is used.
3. **Section 7, item 3 (what remains).** The list there is only a plan; it is superseded by R4b, R5, R6 and by the reports H4, H5 of constructor H.
4. **Cosmetic.** (a) In Section 5 the condition eps < eps_0/4 is only a convenience. (b) Remark after Lemma 3.2: the one-centre form in R^d can be negative for signed densities from d = 20 on, and (computation of the auditor) for positive measures from d = 36 on, s about d/2 to 0.65 d. (c) Proposition 4.2: assume that f is continuous on E (for the measurability of Y); this holds in both applications.
