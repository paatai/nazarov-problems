Curated by Paata Ivanisvili.

# Target `buoyancy-homothety-planar` (N123, follow-up: Question 2 of Zawalski, arXiv:2507.11850, for n = 2)

Claim: a planar convex body with centroid 0 that is a multiple of its body of buoyancy for one density is an ellipse; in particular this holds for all origin-symmetric planar bodies.

- `constructor_A.md`: first proof (position in SL(2), key lemma on affine functions).
- `short_proofs.tex`: second, shorter proof with the restrictions of quadratic forms to the boundary, and a short proof of the planar theorem on flotation.
- `blind_statements_A.md`: statements for the blind reconstruction (level 1).
- `blind_statements_B.md`: the same statements with the lemmas (level 2).

## Verdict of the coordinator, 2026-12-21 17:43 PT: VERIFIED

- Constructor: `constructor_A.md` (md5 a8c77384510dd26a5e66ea9bbc5e273a) and `short_proofs.tex`.
- Hostile audit A (md5 7b6937cb08e0e7251dba4e8d2e504104): all statements VALID; fixes of wording only, applied on the sheet.
- Blind reconstruction A, level 1 (md5 6632ce14f6bae7e8d8d52d54cc41782d at the time of the verdict): P1, P2 and P3 VALID with a different proof (two sharp inequalities for averages of the first moments of the caps, and the planar Blaschke–Santaló inequality). The coordinator read this proof line by line.
- Blind reconstruction B, level 2 (md5 5c9e606b347e0d7e1a9a0fc5cd77418c at the time of the verdict): all lemmas and both theorems VALID.

Recorded on the sheet N123: a planar convex body with centroid 0 that is a multiple of its body of buoyancy for one density in (0, 1) is an ellipse. Known before: density 1/2 (announced by Petty 1955, proved by Balestro, Martini and Shonoda 2019), and bodies close to the disc (announced by Shaw 2026).
Open: homotheties whose centre is not the centroid; dimension at least three without symmetry.
