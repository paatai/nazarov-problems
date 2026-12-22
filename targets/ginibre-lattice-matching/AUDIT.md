Curated by Paata Ivanisvili

# Audit record: invariant matching of the lattice with the infinite Ginibre process, tails C exp(-cR^4) (N063, part (iii))

| File | md5 | Result |
|---|---|---|
| `constructor_A.md` | 179a9e8140e5d920bfd0bc55643ac009 | complete proof (Theorem 1, Corollary 2, Proposition 3; Theorem 4 is a criterion for other processes) |
| `audit_hostile_A.md` | c3d4b3d010be9c3899bf0f2b09808348 | VALID; no mathematical fix; one credit worded more precisely |
| `blind_reconstruction_A.md` (level 1: statements only) | 246d2c6442448a56e68a5adeefdb76f5 | G1, G2, G3 VALID by a different proof (variance of the tilted law by Hormander's estimate, a fractional matching, Hall's theorem, averaging over shifts) |

- The statement was claimed before in an unrefereed manuscript of 15 December 2026 that was removed from its repository (see the sheet). So no priority is claimed for the statement; no other available proof is known. That manuscript was not audited, and nothing was taken from it.
- G. Pete announced in October 2026 (talk at the University of Washington, joint work with A. Timar) "an almost sharp discrepancy condition" for factor matchings of a point process with the lattice. The abstract does not name the zeros or the Ginibre process, and no text was found. The sheet mentions it.
- Theorem 4 of the constructor (every translation-invariant simple process of intensity 1/pi with sub-Gaussian smooth statistics) was audited, but at 18:06 PT it had not been reconstructed independently; see the second verdict.
- Part (iii) for Gaussian perturbations of the lattice is Theorem 1.1 of Elboim, Spinka and Yakir (IMRN 2026).

**Coordinator's verdict (2026-12-21 18:06 PT): VERIFIED.** With parts (i), (ii) (`targets/weakly-correlated-lattice/AUDIT.md`) all three parts of N063 are answered affirmatively. N063 is recorded as solved.

## Second verdict (18:49 PT, 21 December 2026): Theorem 4 VERIFIED
Theorem 4 of `constructor_A.md`: the matching and the transportation with tails C exp(-cR^4) exist for every translation-invariant simple point process of intensity 1/pi with sub-Gaussian smooth statistics at all scales l >= 1; the constants depend only on C_0.
- Hostile audit A (`audit_hostile_A.md`): VALID.
- Blind reconstruction B, level 1 (`blind_statements_B.md`, `blind_reconstruction_B.md`, md5 2f8beface3a8e3a9f138c91a8f97c877): VALID. The worker of blind reconstruction A got the statement only and adapted the own proof, which differs from the constructor's.
Recorded on the sheet N063. The paper `paper/gef-zeros-weakly-correlated-lattice` does not contain the theorem.
