Curated by Paata Ivanisvili

# Hostile audit B of `constructor_A.md` (reflectionless measures, s-Riesz transform; N052(a), N055, N047)

**Object:** md5 5b7bfee3ee863cacacdef634796fd4ee. Started 22 December 2026, 02:42 PT. First version 03:35 PT; the final version follows.

**Preliminary verdicts:** Theorems 1, 2, 3, 4, 5: no error found; VALID (possibly with minor fixes of wording, to be listed).

Checked so far, all by own derivation: Sections 3 (all), 4 (all), 5, 6, 7, 7B (Lemmas A, B, C, B.4-B.6), 8, 10.1, 10.2, 10.5. Sources opened: [JN18] (3.16), (3.18), (4.1), Lemmas 5.2, 7.1, 8.2-8.4; [JN19] Questions 1.2, 10.4, Section 2.3; [EN18] Lemma 2.2, Theorem 2.3. All agree with the use made of them.

Own numerical tests (`code_audit_B/`):
- `multiplier_check.py`: formula (3.1) from the definition of alpha, 40 random (d,s,kappa,l,xi), d = 3..7: relative error below 1e-13.
- `endtoend_nonradial.py`: Theorem 4(b) for non-radial and for signed densities in R^3, five pairs (s,kappa): relative error below 1e-13.
- `positivity_scan.py`: Theorem 4(c) on random parameters: no violation; the control d = 12, s = 6 is negative, as it should be; (3.6) is uniform for kappa -> 0.
