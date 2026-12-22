Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): `saw-maximal-paths-2`, problem N210, Statements A, A′, B, C

Statements file: `blind_statements_A.md`, md5 2d7d8932a17bb1f3e8f50828bbddcb7d. Started 22 December 2026, 07:44 PT; first version 08:58 PT.
Level 1: only the statements file, the rules, and arXiv:1801.05777 (Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, read completely) were opened. No other file of the target folder, no other target, no sheet, no git history.

## 1. Verdicts (first version)

| Statement | Verdict |
|---|---|
| **B** (deterministic, plane) | **VALID in the combinatorial form** (Section 2): alternative (a) always holds; (b) is not needed. The re-pairing lemma is proved; the insertion of r and the lattice drawing in the frame of width 6 are outlined and checked by computer only in the combinatorial model |
| **C** (reduction) | **NOT RECONSTRUCTED.** Smallest missing step: the length. The conclusion (a) or (b) gives no control of the number of sites of s′, while the maximisation is over SAW_n (Section 3) |
| **A** | **NOT RECONSTRUCTED** (would follow from B and C) |
| **A′** | **NOT RECONSTRUCTED.** It asks for changes that keep every visit of s to int(Q) in place and of the same length. Statement B does not give this: s′ may connect the outside pieces in another order (Section 4) |

## 2. Statement B

**2.1 Ports.** Write s as a sequence of maximal pieces outside Q and inside Q: O_0, I_1, O_1, I_2, …, where O_0 starts at 0. A *port* is an end of an outside piece at which s steps into Q; its *entry site* is the neighbouring site of the outer ring of Q (the port has exactly one neighbour in Q). If a corner of Q is a one-site visit of s (between its two outside neighbours), it is glued to the two outside pieces; the same for a corner whose two neighbours in the ring are entry sites of other ports (then s goes from the corner directly to one of them, and this two-site visit is glued). After this the entry sites are different sites of the ring. The outside pieces are disjoint simple curves outside the disk Q, so on the circle of ports they form a non-crossing matching E (plus O_0, which ends at the port a, and, if s ends outside Q, the last piece, which starts at a port b). Every path s′ that contains O_0 and all other outside pieces as sub-paths is given by an interior matching of the ports by disjoint curves in Q, such that E and the interior matching together form a single path that starts at a. All steps of s between two sites outside Q are then steps of s′.

**2.2 Arcs and levels.** If the interior curves avoid D, they lie in the frame Q∖D, an annulus of width 6. Each curve can be drawn along the outer ring on one of its two sides; the curves are given by a laminar family of arcs of the circle. The *level* of an arc is 0 if it contains no other arc, and one more than the largest level of the arcs inside it otherwise. An arc of level j can be drawn in the j-th and following layers of the frame.

**Lemma 1 (re-pairing).** *Let E be a non-crossing matching of all ports except two ports a ≠ b. Then there is a laminar family of arcs of level at most 1 whose endpoints are all ports, such that E and the arcs form a single path from a to b.*

*Proof.* Induction on the number of chords of E. No chord: take the arc between a and b. Otherwise the chords cut the outside of the circle into faces, and the dual graph is a tree with at least two leaves; a leaf face is bounded by one chord (u,v) and an arc α of the circle without ports, except possibly a, b.
*Case 1: some leaf face has neither a nor b on its boundary.* Then u and v are neighbours on the circle. Remove them and take the family of the induction hypothesis for the rest. Let g be the gap where u, v were.
 (i) If an arc covers g, let (x,y) be the smallest one. No arc inside it covers g. Replace it by the two arcs (x,u) and (v,y) inside it. Levels do not grow, and the path …x–y… becomes …x–u–v–y….
 (ii) If no arc covers g, let y be the port next to g and let (x,y) be its arc; it does not cover g, and it is not inside another arc (an arc containing it would cover g). Replace it by (y,u) and (x,v), where (x,v) runs along (x,y), over g and u to v. The arc (x,v) contains the arcs inside (x,y), which have level 0, and (y,u), which has level 0. So its level is 1. The path …x–y… becomes …x–v–u–y….
*Case 2: every leaf face has a or b on its boundary.* As a tree with at least two nodes has at least two leaves, there are exactly two leaves, one with a and one with b, and the dual tree is a path. So the cyclic order is a, u_1, …, u_k, b, v_k, …, v_1 with the chords (u_i, v_i). The arcs between neighbours (a,u_1), (v_1,v_2), (u_2,u_3), (v_3,v_4), … and finally between b and the last visited of u_k, v_k have level 0, and the path a–u_1–v_1–v_2–u_2–u_3–… ends at b. ∎

If s ends inside Q, there is one port less; add a further port b next to any port, apply Lemma 1, and drop the last arc: then s′ ends at the port before b.

**2.3 Insertion of r.** In case (a) the interior curve that carries r must reach D at the left side of D (rows m, m+1) and come back. This is possible if some arc covers this position θ and the outermost arc covering θ leaves its layer there towards D: the arcs inside it lie in outer layers, and no arc is deeper. *Claim:* the family of Lemma 1 can be chosen such that some arc covers a prescribed position. Exhaustive check (`depth2.py`, `lemma.py`): for all E with at most 12 ports and all positions, level at most 1 suffices. A written proof of this claim is not complete yet.

**2.4 Drawing in the frame.** Arcs of level 0 run on the outer ring between consecutive entry sites, arcs of level 1 on the third ring with access through the second ring, the carrier goes down to D through rings 4–6. Problems occur only near the corners of Q; with six rings there is room. This is not written in detail yet.

So for every s that visits D, alternative (a) holds; alternative (b) is not needed. (The case that s ends inside Q is included.)

## 3. Statement C: where I stop

*What is clear.* In subcritical site percolation (sites with w_x = max T), with probability at least 1 − e^{−δn} every path of n sites from 0 has at least εn sites with weight below max T: decompose a path with few such sites into open runs, use the BK inequality for the disjoint open runs, and the exponential decay of P(|C(x)| ≥ ℓ) for p < p_c; a generating function gives the bound. So maximal paths meet non-maximal sites with positive density.

*What is missing.* The natural proof is the multivalued map of the paper above: change the weights in about δn squares visited by a maximal path so that each change creates a bifurcation, and count preimages. For self-avoiding paths this needs, for a square Q visited by a maximal path s, a modified path in SAW_n. Alternative (a) or (b) gives a path s′ with s′∩D = r for every r, but the number of sites of s′ in Q∖D may depend on r, and the number of sites of s′ is not controlled. I found no way to use the hypothesis of C as stated to produce paths with exactly n sites, or to compare paths of different lengths.

## 4. Statement A′

A′ requires a path t with t_i = s_i for every i with s_i outside int(Q), and t_i in int(Q) for the other i. So every visit of s to int(Q) is replaced by a visit with the same first and last sites and the same length. Statement B cannot give this, because s′ may connect the outside pieces in another order. A′ implies A: changes in disjoint squares can be combined, so N_n ≥ 2^{⌈δn⌉}.

## 5. Files

`code_blind_A/`: `depth.py`, `depth2.py`, `odd.py`, `lemma.py`, `lib.py` (exhaustive checks of the combinatorial model; evidence only).
