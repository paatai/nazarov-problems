Curated by Paata Ivanisvili

# STATUS: `paper/near-saddle-connections/` (problem N066)

Status: DRAFT, paper audit pending

**Version 1.0**, 30 December 2026, 02:16 PT. "Near-connections of saddles and the number of neighbouring basins of a Gaussian entire function". 14 pages, 7 references, `amsart`. Target: `targets/neighbour-tail-order-3/`; Theorem 1.2 and Proposition 1.3 are from `targets/neighbour-tail-upper/`.

| File | md5 |
|---|---|
| `main.tex` | 1ef49c631d3f972132b8c2e7b417586b |
| `main.pdf` (contains a time stamp) | 656d09e343246f5e3abcaa9fbb18bf2b |
| `code/variation_check.py` (evidence only), output in `variation_check_output.txt` | 2efa665fed9879b85342547c7373a26e |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes.

## The result is partial

Question 12.4 is not answered and the bounds exp(−CN^{7/5}) ≤ P{N_z ≥ N} ≤ Ce^{−cN} do not change. Section 1.4 of the paper says what is missing.

## Sources of the proofs

| Part | Source | Checks so far |
|---|---|---|
| Theorem 1.2 (thin saddles), Section 3 | `neighbour-tail-upper/constructor_A.md`, Section 4 | hostile audit of `neighbour-tail-order-3` (line by line), third reading by the integrator; no blind reconstruction |
| Proposition 1.3 (reduction) | the same file, Theorem 3 | integrator only |
| Theorem 1.6, Sections 4–6 | blind reconstruction, Section 3 (another proof than the constructor's, with the exponent 2) | statement: hostile audit; this proof: its author and the integrator |
| Theorems 1.7, 1.8, Corollary 1.9, Section 8 | blind reconstruction, Sections 4, 5; constructor, Section 9 | hostile audit, blind reconstruction, integrator |
| Propositions 7.1, 7.2 | blind reconstruction, Sections 1, 2 | the same |
| Proposition 2.4 (chains) | read off from the proof of Theorem 3.1 of `allocation-tails`; fix I1 of the hostile audit built in | hostile audit, integrator |

## Points that a paper auditor should attack

1. Lemma 5.3 (comparison lemma): signs, the arcs through several saddles, step (iii) (topology), and that c_1, c_2 do not depend on η.
2. Lemma 5.2: the direction of arcs that pass close to an inner saddle.
3. Lemma 6.1 and Section 6.1: compactness, the end saddle p = q_k(F), the closed sets.
4. Section 6.2: R depends on D, K only; the projection of f to a real span.
5. Theorem 1.2: the four exceptional events and their constants; the travel time for ALL points of B(e_k) ∩ D(s_k,1).
6. Proposition 2.4: what is quoted from `allocation-tails` (Steps 2 and 3, any large R_1).
7. Proposition 7.2: the order of the choices r, B, n_*; Lemma 7.3 and the use of the theorem of Khavinson and Neumann.
8. Quotations: [NSV07] (Lemmas 4.1, 4.2, Theorems 1.2, 1.4, 4.3, Lemma 7.2 compared with arXiv v3 by the integrator), [GB], [AT]; [Rud87, Theorem 20.5], [BLM13, Theorem 5.6] and [KN06, Theorem 1] were checked in texts found online.
