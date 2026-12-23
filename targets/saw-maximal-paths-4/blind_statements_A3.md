Curated by Paata Ivanisvili

# Blind statements A3 (N210, every dimension, above the percolation threshold)

Z^d, d >= 2, nearest neighbour edges, p_c = p_c^site(Z^d). (w_x) are i.i.d. with finitely many values, p = P(w_0 = max); a site is *open* if w = max. Pi_n = set of the self-avoiding paths with n sites from 0 that maximise the sum of w, N_n = |Pi_n|.

Boxes, M-boxes b, the concentric cube b* (side 9M), strands, link sets L_Q(s), open fillings, *places*: as in `constructor_A2.md` (Sections 3 and 4) of this folder. That file is verified and may be read and used completely (it proves the conjecture for P(max) >= 1-q_0(d)).

**(Pl)** For every pi > 0 there is M such that, with probability >= 1-pi, the open/closed configuration in b* has this property: for every box Q containing b*, every configuration outside b*, and every path s without ends in Q that visits b, is open in Q, and whose strands in Q are the unique longest open filling of L_Q(s), these strands have a place in b*.

> **Statement 1.** (Pl) holds for every d >= 2 and every p with p_c < p < 1.
>
> **Statement 2.** Let d >= 2, let the law of w_0 have finite support, and p_c < P(w_0 = max) < 1. There are delta > 0 and n_0 with P(N_n <= 2^{delta n}) <= e^{-delta n} for n >= n_0.

*Allowed:* the sheet N210; `constructor_A2.md`; for Statement 2 also `targets/saw-maximal-paths-2/constructor_A_part4.md` and `constructor_A_part5.md` (verified; Lemma 2.1: maximal paths have at most eps n closed sites); known results on supercritical site percolation (renormalized block estimates of Grimmett-Marstrand, Pisztora, Antal-Pisztora; one large cluster in every large box), the theorem of Menger, the structure theorem for sets of finite perimeter.

*If time is short:* Statement 1 has priority. Partial results are useful: for example (Pl) under an additional hypothesis that is stated exactly.
