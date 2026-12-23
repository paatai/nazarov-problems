Curated by Paata Ivanisvili

# Hints of level 2 for the blind reconstruction of A3 (N210, one-box property for every p in (p_c,1), every d >= 2)
To be read only after an attempt with the statements alone. No proofs here; only the main idea and the order of the lemmas.

## Main idea
**Reservoir.** A typical box contains an open cube P with a closed cube in its middle. If the path s comes near the inner part K_0 of P, it has no bump and no free turn there (its pieces are the UNIQUE longest filling), so it comes close to every site of K_0 and reaches a flat face of the closed cube; there one finds the place. Otherwise K_0 is free of s, and it is a reservoir: a detour through K_0 can be made longer than any given constant.
**Two phases.** E = open sites not on the path. B = maximal 2-connected part of E that contains K_0; add to B the pieces that hang on B at one site and have no neighbour on the path (dead pieces): B'. H = the rest of the large cluster; it contains the path.
**Landings and half-strands.** A landing is a site y of the path joined to a site u of B (directly or through a live piece hanging at u). Two landings with different u are very far apart along the path, because the detour through K_0 would be longer. So N landings with different u, different y give 2N disjoint pieces of the path (half-strands) which leave every ball of the scale l.
**A plate and its translate.** Suppose that on the scale of a flat plate Pi the phase B' is almost everything below and H almost everything above. The largest number F of disjoint open crossings of Pi is at least c_1*area. Almost all of them start in B' and end in H, so they give about F landings, and 2F half-strands. These cannot leave through the bottom (there is no H) and only few leave through the lateral sides; so they cross the translate of Pi just above, which has a cut of about F sites. Contradiction. No flow constant is needed: a plate and its translate by a lattice vector have the same law, and the flow has small variance.
**Alternatives along the chain.** So at every regular place one of the phases has almost no share (otherwise the interface has finite area and positive share on both sides, and is flat somewhere on a large scale). At the face of P it cannot be B' (same count, with the face as interface); at the path it cannot be H, because H has positive density near the path. The alternative cannot change along a chain of small steps. Contradiction.

## Order of the lemmas
1. Reduction (Theorem 2 from Theorem 1): few closed sites on maximal paths (disjoint closed barriers, van den Berg-Kesten); the end of the path pays; exact surgery at a place; multi-valued map with a constant that does not depend on the size of the large boxes; union bound over the end points of the pieces.
2. Pattern: no large empty ball next to a path without bumps and free turns; a place at a flat face.
3. Blocks of a constant side with one large cluster K_z (renormalisation for p > p_c). Isoperimetric inequality for connected open sets X: fill the set of blocks that meet X; every good block on its boundary contains sites of X and sites not in X.
4. Both phases with positive share in a cube: many contacts (*-components of bad and mixed blocks; filled volumes).
5. Positive flow through plates with any normal (Peierls for a separating set of blocks). Small variance of the flow (Efron-Stein).
6. Contacts between B' and H; landings; half-strands. Perimeter bound: contacts in a ball <= C*(H on the next sphere). Density of H near the path: |X_{rho+1}|-|X_rho| >= c|X_rho|^{(d-1)/d} for the component X_rho of H in a ball around a site of the path.
7. No flat interface: choose the heights by Fubini; follow each crossing from its last site in B'; it meets the path, or it stays in a live piece up to the top; such pieces are thin except for a few, so they have many neighbours on the path; Hall's theorem gives different landing sites; count the half-strands.
8. Compactness: finite perimeter in the limit, reduced boundary, a flat ball of size at least eta_0*l.
9. Regular places, the corridor in front of the pattern, the chain, end of the proof. Order of the constants: block side, delta_1, delta_2 and delta_3, eta_0, l, R, M.
