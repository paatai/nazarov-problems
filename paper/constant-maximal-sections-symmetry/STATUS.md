Curated by Paata Ivanisvili

# STATUS: `paper/constant-maximal-sections-symmetry`

Status: DRAFT, paper audit pending

- **Title:** Convex bodies with partial symmetries, constant maximal sections and constant projections. **Version:** draft 1, 30 December 2026, 01:27 PT. **Pages:** 19, 24 references, `amsart`.
- **Problem:** N110 (Bonnesen's question). **The question stays open**; the abstract, Sections 1.1, 1.2 (1) and 11 say so.
- **Target:** `targets/constant-maximal-sections-2/` (text A5).
- **md5 of `main.tex`:** e7a0b8b9bc6c6bbd82f8df10e5105765

## Sources (md5)

- `constructor_A5.md` 108543b58c1775d563179cbbc36bc70c; hostile audit `audit_hostile_A5.md` dcbf30bf080bbd1797f4413785a42660; blind reconstruction `blind_reconstruction_A5.md` b0a69d13210e8211587a0b7d85cc9b06.
- For $SU(3)$ also `paper/constant-projections-maximal-sections` (Section 8).

## Statements and checks

| Statement | Source of the proof in the paper | Checks before the paper audits |
|---|---|---|
| Theorem 1.1 (polar groups) | blind reconstruction, Section 1 | statement (weaker: K is a ball if both functions are constant) in the hostile audit with another ending of the proof; the conclusion "K is O(E)-invariant" in the blind reconstruction and read by the integrator |
| Theorem 1.2 for SO(3) | blind reconstruction, Sections 2 to 6 (local proof) | the statement of A5 (constancy on the whole S(E)) has two different complete proofs: constructor (hostile audit VALID) and blind reconstruction. **The local proof used here was read line by line by the integrator only** |
| Theorem 1.2 for SU(3) | Section 6: coefficients from Harish-Chandra's formula in the scheme of Section 4 | the statement: hostile audit and blind reconstruction (both by integration of `constructor_A3.md` of `maximal-sections-cartan` over the slices). **The text of Section 6 is new, by the integrator**; the coefficients are mentioned in the blind reconstruction and were tested numerically (`code/check_su3.py`) |
| Lemma 9.11 (computer-assisted) | `code/verify_bulk.py` (blind reconstruction, ball arithmetic) and `code/pair_inequality.cpp` (integrator, interval arithmetic) | two independent programs; both were run by the integrator |
| Theorem 1.4 | A5, Corollary 28; blind reconstruction, Section 8 | hostile audit and blind reconstruction. The exceptional case is stated with orbits, so no classification of groups is needed |

## Points that a paper auditor should attack

1. Proposition 4.9 and the end of the proof of Theorem 1.2: Fatou's lemma, the use of the hypothesis on P_K - M_K only near one orbit, the case eps_* = 0.
2. Lemma 5.4: signs of c, b, D. (Q1) for normals on the walls: Section 6.2 (SU(3)) and Lemma 7.9 (SO(3), D = infinity).
3. Section 8: the weight kappa^{-3/2}, in particular (8.6).
4. Section 9: Lemma 9.3 (d), the reduction (9.10), the hand proof for kappa <= 0.02, and the programs for Lemma 9.11.
5. Section 6.3: the bound C/kappa.
6. Section 10: that all level sets are single orbits; the case j = 1 with E_2.
7. Section 1: what is claimed to be new; the statements about d <= 4.

## Programs (`code/`)

`verify_bulk.py`, `pair_inequality.cpp` with outputs: Lemma 9.11. Tests only: `check_identities.py` (Lemma 7.6, symbolic), `check_expansion.py` with `loc.py` (Lemma 5.4 for SO(3)), `check_su3.py` ((6.4)). Exploration only: `check_other_groups.py` with output (Section 1.2, comment (4): for $Sp(3)$ and $F_4$ the coefficient $D$ is negative for some pairs of orbits; not a proof).

**Build:** three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes.
**References not opened:** [PT88], [Hum90], [Roc70], [Gro96], [Sch14], [Mun80], [Mun81], [Car39], [IZ80] (standard facts, data as in the other papers of the repository or from memory). Opened (abstract page or text): [Dad85], [Joh17].
