Curated by Paata Ivanisvili

# STATUS: `paper/dilation-averages`

Status: DRAFT, paper audit pending

- **Title:** From the dimension-free dilation inequality to the sharp one: duality and averages over segments. **Version:** 0.9, 06:49 PT, 30 December 2026. **Pages:** 9, 12 references.
- **Problem:** N104 (Bobkov and Nazarov 2007, Section 1, p. 55).
- **Target:** `targets/dilation-averages/` (AUDIT.md there).
- **md5 of main.tex:** 243e125b6c987edb5a2ac256e0e0a284
- **Compilation:** `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, no overfull boxes.

## Sources
| File | md5 |
|---|---|
| `constructor_A.md` (version 2, corrected) | 18def2a113b85291edc554c221bbf630 |
| `constructor_A_v1_audited.md` | 88ed4c2abc6c8136e8000c13b06beb65 |
| `audit_hostile_A.md` | 30ae75128f034194bb0a970dbc08b2f7 |
| `blind_reconstruction_A.md` | 8ff150d66c2f963ac24a6696541bdd81 |

## Numbers here and in the target
| Paper | Target | Sheet |
|---|---|---|
| Theorem 1.1 (derivation) | Theorem 5 | Theorem 1 |
| Theorems 1.2, 4.1 (pair (K,C)) | Theorem 4 | Theorem 2 |
| Theorem 1.3 (discs) | Theorem 2 | Theorem 3 |
| Theorem 1.4 (duality) | Theorem 1 | Theorem 4 |
| Propositions 5.1, 5.3, Corollary 5.2 | Theorem 3, Proposition 7, Corollary 6 | paragraph after Theorem 4 |

## Where the paper differs from the audited text
1. Theorem 1.4, Step 2 (from functions to sets): the deterministic construction D1 of the hostile audit (fractional part of j|x|²+θ, Lemma 2.2) in place of random unions of balls. The addition "A may be a finite union of balls" is therefore not stated.
2. Theorem 1.4, Step 1: the right side of the minimax identity as in the blind reconstruction.
3. Theorem 1.3 (a): bound uniform in k, δ and R (as in the blind reconstruction, but with the constructor's geometry); the case of small R is separate.
4. Lemma 4.3 (compactness) has the proof of fix F4. Credits as in F3 (Section 1.5). Section 1.4 follows F2.

## Points that a paper auditor should attack
1. Lemma 2.2 and formula (2.1): one j for all segments and all θ. Only the integrator has checked D1 as a second reader.
2. Section 3.1: the estimate of the area of Q_R, X ≤ 1/2, the final constant; k large, δ small, short arcs.
3. Section 3.2: the choice of η, the order of the limits (first j → ∞, then ε → 0).
4. Lemma 4.2: gaps, infinitely many gaps, density unbounded at 0, κ < 0.
5. Proof of Theorem 4.1: use of the theorem of Fradelizi and Guédon (closed convex hull, Milman).
6. Section 1.4 and Section 6: is what (1.1) contributes described correctly, neither too much nor too little? Corollary 5.2 (iii) is a statement about a derivation.
7. Section 1.5: credits, above all to Fradelizi 2009.
