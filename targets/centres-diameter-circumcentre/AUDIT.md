Curated by Paata Ivanisvili

# AUDIT: centroid, circumcentre and diameter; the component orthogonal to the contact points (N121)

Problem N121 (`P139-Q3`), entry "c(K), o, diam K" of the table, dimensions d ≥ 4. Sheet: Theorem K. Paper: `paper/centres-circumcentre-high-dimensions` (draft), Theorem 5. Integrated 30 December 2026, 08:06 PT.

**The entry stays open for d ≥ 4.** What is proved is the sharp constant h*_d for the component of g−o that is orthogonal to contact points with o in their hull, and with it the lower bound Δ_d ≥ h*_d for Δ_d = sup |g−o|/diam K.

## Verdicts

| Claim (numbers of `constructor_A.md`) | Hostile audit | Blind reconstruction |
|---|---|---|
| Theorem 1: ⟨g−o,v⟩ ≤ h*_d diam K for every unit vector v orthogonal to contact points with o in their hull | VALID | PROVED, level 1 |
| Theorem 2: the constant is optimal; Δ_d ≥ h*_d | VALID | PROVED, level 1 |
| Corollary 3 (a): h_{1,d} = c_d/2 | VALID; also an elementary proof that quotes nothing (Section 4 of the report) | PROVED, with the quoted theorem on c_d |
| Corollary 3 (b), (c): bounds for h_{m,d} | VALID | PROVED |
| Corollary 4: explicit bodies | VALID | PROVED |
| Lemma 5 (identity and inequality in the tilted case) | VALID; a sentence after it is corrected (F3) | not asked |
| Conjecture Δ_d = h*_d | not proved for any d ≥ 4; its second half (the value of m) is contradicted by numbers (F2) | not claimed |

No computer is used in the proofs. All numbers for h_{m,d} with m ≥ 2 are floating point values.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b80cf7a92a68a500dd57653ad87c1edf | the audited text (07:10 PT) |
| `ERRATA.md` | 4741e49e160e186217292aceb20a7fae | corrections (F1 to F4, K1 to K3) |
| `blind_statements_A.md` | 87b31bbffc19d7b79a826ac255c6590a | input of the blind reader (no hint) |
| `audit_hostile_A.md` | 2b546b25d435134034c8fa20eaf67681 | hostile audit; programs in `code_audit/` |
| `blind_reconstruction_A.md` | b7be420b15f7258ef66fa59810fad829 | blind reconstruction; program in `code_blind/` |
| `code/` | | programs of the constructor that are named in the text (numerical experiments, no proof) |

## What the integrator checked

- Theorem 1 and Theorem 2 were derived again for the paper, and so were the bounds in Corollary 3. The elementary proof of h_{1,d} = c_d/2 in the audit report was read line by line; it is the proof in the paper.
- The lower bounds of Theorem B(c) of the sheet follow from Δ_d ≥ h*_d: m = 1 and m = 2 directly; for (d−1)/(√2(d+3)) take m = (d−1)/2 if d is odd and m = d/2 if d is even (then the inequality is 4d³+16d²+12d−16 > 0).
- `check_theorem1.py`, `code_audit/h_values.py` and `code_blind/check.py` were run again or compared with their outputs; the numbers agree with the reports.

## Literature

Short search on 30 December 2026 (Crossref, arXiv, web), made by the integrator. For the distance of the centroid and the circumcentre it shows only the planar papers of Eggleston (1969, diameter), Dutkevich (1976) and Scott (1989) (circumradius). Nothing was found for d ≥ 3 apart from the older results of this project.

## What is not claimed

The value of Δ_d for any d ≥ 4; that g−o is orthogonal to the contact points for an extremal body; h*_4 = c_4/2 (numerical only). The constructor is preparing a second part with two-sided bounds for Δ_d; it is not in this folder.

## Recorded

30 December 2026, 08:48 PT. This folder was published in commit 8685fcdce (08:43 PT). Entered: `problems.yaml` (N121, `our_status` and `papers`), `catalog/openness/D_convex.md` (P139-Q3; commit 2ad84ba5f), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**, literature status PARTIALLY SOLVED; no count changed.
