# Hostile audit (with literature duty): skeleton-topology (P037-Q6, N068)

Curated by Paata Ivanisvili

Status: DRAFT (being filled in; verdict table is current).

Target: Nazarov-Sodin-Volberg, GAFA 17 (2007), Question 12.5. Audited files: `NOTE.md`, `constructor_A.md`
(all sections, with the audit points of its section 7), `code_A/cert_square.py`, `cert_hex.py`, `cert_tri.py`, and the
lemmas cited from `paper/gef-basins/main.tex` and `paper/basin-tails/main.tex`.

## FINAL VERDICT (current)

| claim | verdict | novelty |
|---|---|---|
| C1 | VALID WITH FIXES | to be filled |
| C1' | VALID WITH FIXES | to be filled |
| C1'' | VALID WITH FIXES | to be filled |
| C2 | VALID | to be filled |
| C3 | VALID WITH FIXES | to be filled |
| C4a | partly VALID WITH FIXES, partly INCOMPLETE | to be filled |
| C4b | VALID WITH FIXES | to be filled |
| C4d | VALID WITH FIXES (local analysis); the stated equivalence is INCOMPLETE | to be filled |
| C5a | VALID (independently re-certified) | to be filled |
| C5b | VALID | to be filled |
| C6 | VALID | to be filled |

## C5a computations (done)

* Reruns of `cert_square.py`, `cert_hex.py` and `cert_tri.py 0.1 0.2` reproduce the stored outputs exactly.
  The stored `cert_tri_output.txt` was produced with the undocumented arguments `RHO = 0.1`, `R0 = 0.2`.
* `code_audit/indep_weierstrass_cert.py` is an independent rigorous recheck. It uses Arb's Weierstrass zeta and wp
  functions, not the theta series. It covers the fundamental triangle enlarged by 1e-6 with exact rectangle
  enclosures, and for each of the three models it certifies that the only critical points are the saddle and the
  maximum vertex (see `indep_weierstrass_cert_output.txt`).
* `code_audit/replay_box_containment.py` reruns the constructor's covers. Every ball returned by `box()` contains
  its rectangle, with slack at least 4.8e-12 coming from Arb's upward rounding of radii. So the runs are rigorous,
  although `box()` is not rigorous by construction.
