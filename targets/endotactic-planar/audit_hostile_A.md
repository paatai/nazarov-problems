Curated by Paata Ivanisvili

**Checked:** `constructor_A.md` (md5 ca4fdff67e01f158afa12ff605a5077a), all statements and proofs read once line by line (Lemmas 0–7, Proposition 5, Theorems 1–3), definitions compared with Craciun–Nazarov–Pantea and Pantea at the source.
**Found:** no error in the proofs so far; two corrections of side remarks and credits (below). The numerical tests in `code_audit_A/` were not finished: only a first run on 10 random networks was completed (no failure); the longer run was interrupted and gives no result.
**Stopped** at 22:34 PT, Monday 21 December 2026, by decision of the coordinator, because the full statement is proved in the literature according to a first independent reading (a second reading is under way); the partial result for dim S ≤ 2 would then not be new. This is not a completed audit and gives no final verdict.

## Notes from the part that was done

1. The remark after Theorem 3 ("contains the facet theorem of Anderson and Shiu, Theorem 3.4") is not correct as stated. Their theorem fixes one class P and allows siphons whose face in P is empty; condition (C) is required for all critical siphons. Example: A ⇌ A+C, A ⇌ A+D, A ⇌ 2A+B, C ⇌ D in the class a − b = 1. Every siphon contains A, so every siphon face is empty and Theorem 3.4 applies; but for Z = {A,B,C,D} (critical, dim π_Z(S) = 3) and w = (2,1,1,1) the minimizing complexes C, D form a linkage class, so (C) fails. Repair: require (C) only for siphons Z that are the zero set of a point of the closure of the class of x(0); the proof uses nothing else.
2. Credit for Theorem 3: siphon faces of codimension two are excluded for bounded trajectories of weakly reversible networks with variable rates by Pantea (SIAM J. Math. Anal. 44 (2012), Theorem 6.2); the condition "not a union of linkage classes" is Lemma 3.18 of Gopalkrishnan–Miller–Shiu (SIAM J. Appl. Dyn. Syst. 13 (2014)) for all w.
3. Permanence for dim S = 2 is quoted as known, with reference to Pantea's paper, in several later papers (e.g. arXiv:1412.4662, 1906.08384, 2004.06576, 2006.08735, 2303.08781); Theorem 5.1 there assumes bounded trajectories and lower-endotactic stoichiometric subnetworks.
