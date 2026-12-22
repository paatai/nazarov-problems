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
Open at that time: homotheties whose centre is not the centroid (settled below); dimension at least three without symmetry.

## Any centre of homothety: verdict of the coordinator, 2026-12-21 18:13 PT: VERIFIED

Theorem. Let K be a convex body in the plane, 0 < delta < |K|, and B_delta(K) = lambda K + a for some real lambda != 0 and some vector a. Then K is an ellipse. No symmetry, no smoothness, no condition on the centre of the homothety. This answers Question 2 of Zawalski (arXiv:2507.11850) for n = 2.

- Proof: `blind_reconstruction_A.md`, Sections 1–5 (md5 c3ba58c93c4911c38060e651d582b208). The coordinator read it line by line.
- Hostile audit C: `audit_hostile_C.md` (md5 848fd9d7b51f3d711fb292cd55be34ec): every step VALID; fixes of wording only, applied on the sheet. Numerical tests with 420 random non-symmetric bodies (2940 cases) found no violation of the two inequalities.
- Blind reconstruction D, level 2 (`blind_statements_D.md`: the theorem and the statements of the two inequalities): `blind_reconstruction_D.md` (md5 1f7aa9d019c4f3b0be31aa62c891c967 at the time of the verdict): the theorem and both inequalities VALID, with complete proofs. The final step differs: the origin is put at the Santaló point of K instead of the centre of the homothety. The coordinator read this proof, too.
- Blind reconstruction C, level 1 (`blind_statements_C.md`: the theorem alone): `blind_reconstruction_C.md` (md5 edf31c247f12f2c1295a436b4dcf2204), arrived at 18:21 PT, after the verdict: VALID with a third, shorter proof (Minkowski's inequality and a quantity that is monotone in the area of the caps and contains the affine perimeter). The coordinator read it line by line and checked the algebra. So the theorem has passed at level 1, too.

Known before: density 1/2 (centroid bodies; Petty, Balestro–Martini–Shonoda); bodies close to the disc, for positive lambda (announced by Shaw 2026).
Open: dimension at least three without enough symmetry.

## Affine images and an inequality for the affine perimeter: in checks since 18:23 PT

The proof in `blind_reconstruction_C.md` gives more than its task asked for: (D) if B_delta(K) is an affine image of K for one delta, then K is an ellipse; (E) Omega^3/area does not decrease from K to B_delta(K), where Omega is the affine perimeter, with equality only for ellipses.
Hostile audit: `audit_hostile_F.md`; blind reconstruction of level 2: `blind_statements_E.md`, `blind_reconstruction_E.md`. Nothing of this is on the problem sheet until both have passed.
