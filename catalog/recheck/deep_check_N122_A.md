Curated by Paata Ivanisvili

# Deep check A of a claimed solution of N122 (n = 3, Meissner's conjecture)

Status: FIRST VERSION, 21 December 2026, 23:50 PT. The complete text (61 pages, TeX source) has been read and every lemma has been re-derived once. **Preliminary verdict: no gap found.** A second, hostile pass, further numerical tests and the final write-up are in progress.

Source: M. Liu, *The minimum volume of a body of constant width in three dimensions*, preprint, 12 December 2026, 61 pp., DOI 10.5281/zenodo.25122121, version v1 (the only version). md5 of the PDF: eadbb026e2964eb26a2485591fe35339; md5 of the source archive: 4e6b88361bc1a23d1436d2b660959a8d. Unrefereed. Automated assistance disclosed by the author.

## Structure of the proof

1. Section 2: a minimizer that contains a regular unit tetrahedron is one of the two Meissner bodies (reduction to Proposition 2.2, the rectangular comparison).
2. Section 3: first variation. A positive symmetric measure on the diameters ("pressure") and its behaviour along creases.
3. Sections 4 and 5: pressure at a vertex; there are three or four "high" vertices.
4. Section 6: contact graph; three possible configurations without a regular tetrahedron.
5. Sections 7 to 10: exclusion of the three configurations.
6. Section 11 and Appendix A: proof of the rectangular comparison.

No step rests on an enclosure computed by a program. All numerical statements are finite decimal comparisons that can be checked separately.

## Interim table

| Statement | Status |
|---|---|
| Lemma 2.1 (support map, A = 2V + 2 pi/3) | VALID |
| Patch formulas (2.3)-(2.9), admissibility of U and L, A_M and V_M | VALID |
| Lemma 2.4 (common mates, retained arcs), given Proposition 2.2 | VALID |
| Lemma 2.5 (cut by a unit triangle) | VALID |
| Proposition 3.1 (measure on the diameters) | VALID |
| Lemma 3.2 (crease measures) | VALID |
| Lemmas 4.1 to 4.6 (pressure at a vertex) | VALID |
| Lemmas 5.1 to 5.5 (high vertices, separation, no exterior triple contact) | VALID |
| Lemmas 6.1 to 6.4 (contact graph) | VALID |
| Lemmas 7.1 to 7.6, Proposition 7.7, Corollary 7.8 | VALID |
| Proposition 8.1, Lemma 8.2 (pendant edge) | VALID |
| Proposition 9.1 (three arms) | VALID |
| Section 10 (last three arcs), Theorem 1.2 | VALID |
| Lemma 11.1, Section 11, Lemma 11.2, Appendix A: Proposition 2.2 | VALID |
| Theorem 1.1 | VALID (preliminary) |

Numerical tests so far (own programs): all printed constants confirmed; separation table tested by constrained minimization; Lemma 11.2 on 2500 pairs (d,e) by direct quadrature; inequality (11.18) on 392 explicit competitors; 2025 random Meissner polyhedra with 4 to 40 vertices, none below V_M; the two Meissner bodies satisfy the balance identities of Sections 3 to 5 up to 1e-15.
